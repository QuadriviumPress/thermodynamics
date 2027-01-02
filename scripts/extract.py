"""Turn the source PDF into a structured block stream, one entry per page.

Run ``python3 scripts/extract.py`` to write ``build/document.json``.
"""

from __future__ import annotations

import json
import os
import re
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pdf_blocks import (  # noqa: E402
    merge_baselines, icons, caption_blocks, fraction_bars, note_rules, horizontal_rules,
    rule_chains, assign_tables, table_rows, _coalesce_loose_artwork, _ink_rects,
    _split_shared_artwork, assign_clusters, _has_math, _math_density, _is_wide_page,
    _column_of, _container_of, _render_frags, _strip_eq_number,
)
from layout import (  # noqa: E402
    Char, FOOTER_Y, HEADER_Y, SIZE_BODY, SIZE_CHAPTER, SIZE_SECTION,
    TWO_COLUMN, WIDE_COLUMNS, Frag, artwork_clusters, attach_figure_text, columns_for,
    page_frags, shaded_boxes,
)
from mathtext import (  # noqa: E402
    render_fraction_region, render_line, render_math_only,
)

from config import PDF, BUILD, load_outline  # noqa: E402

DOT_LEADER = re.compile(r"\.\s?\.\s?\.\s?\.")


def usable_clusters(page, frags, boxes, pad=9):
    clusters = attach_figure_text(artwork_clusters(page, boxes, pad, frags), frags, pad)
    keep = []
    for c in clusters:
        w, h = c[2] - c[0], c[3] - c[1]
        if w < 14 or h < 12:
            continue
        if w * h < 900:
            continue
        keep.append((max(c[0], 14.0), max(c[1], HEADER_Y),
                     min(c[2], 530.0), min(c[3], FOOTER_Y)))
    return keep


# --------------------------------------------------------------------------
# line classification
# --------------------------------------------------------------------------

EQ_NUM_RE = re.compile(r"\((\d+/\d+[a-z]?)\)\s*$")
EQ_TRAIL_RE = re.compile(r"\((\d+/\d+[a-z]?)\)\s*$")
LIST_NUM_RE = re.compile(r"^(\d{1,3})\.\s")
BULLET_RE = re.compile(r"^[▶■]\s*")
BOX_TITLE_RE = re.compile(r"^Box\s+((?:[A-D]|\d+)\.\d+):")
DEF_TITLE_RE = re.compile(r"^Definition\s+((?:[A-D]|\d+)\.\d+\.\d+)\s")
EX_TITLE_RE = re.compile(r"^Example\s+((?:[A-D]|\d+)\.\d+)\s")
HISTORY_TITLE_RE = re.compile(r"^A Bit of History:")
MARGIN_NUM_RE = re.compile(r"^(\d{1,3}):\s")


def line_kind(frag, left, right, container, wide=False):
    raw = frag.raw.strip()
    size = frag.maxsize
    bold = any("Bold" in c.font or c.font.endswith("B") or "RB" in c.font
               for c in frag.chars if c.c.strip())
    if HISTORY_TITLE_RE.match(raw):
        return "history-title"
    if size >= SIZE_CHAPTER - 0.8 and bold:
        return "section"
    if abs(size - SIZE_SECTION) < 0.6 and bold:
        return "subsection"
    if frag.column != "margin" and not wide:
        indented = frag.bbox[0] > left + 32
        if indented and _math_density(frag) >= 0.3:
            return "equation"
        if EQ_TRAIL_RE.search(raw) and frag.bbox[2] >= right - 34 \
                and frag.bbox[0] > left + 8 and _has_math(frag):
            return "equation"
    return "text"


# --------------------------------------------------------------------------
# page processing
# --------------------------------------------------------------------------


def _is_two_column_page(frags):
    """Problem pages and a few others use a left + right body column pair."""
    body = [f for f in frags if len(f.raw.strip()) > 3]
    if len(body) < 6:
        return False
    left = sum(1 for f in body if f.bbox[2] < 290)
    right = sum(1 for f in body if f.bbox[0] > 298)
    # Problem pages often have a large figure or caption in the left column,
    # so the prose count there can be well below 18% even though the page is
    # clearly set in two columns (for example, the first problem page).  A
    # tenth is sufficient to distinguish those pages from ordinary captions.
    return left / len(body) >= 0.10 and right / len(body) >= 0.18


def process_page(doc, i):
    page = doc[i]
    frags = page_frags(page, i)
    wide = _is_wide_page(frags)
    two_col = not wide and _is_two_column_page(frags)
    if wide:
        frags = page_frags(page, i, wide=True)
        m0, m1, g0, g1 = WIDE_COLUMNS
    elif two_col:
        frags = page_frags(page, i, two_column=True)
        m0, m1, g0, g1 = TWO_COLUMN
    else:
        m0, m1, g0, g1 = columns_for(i)
    boxes = shaded_boxes(page)
    marks = icons(page)
    caps, cap_ids = caption_blocks(frags)
    wanted = sum(1 for c in caps if c["kind"] == "figure")
    clusters = usable_clusters(page, frags, boxes)
    for pad in (6, 4, 3, 2, 1):
        if len(clusters) >= wanted:
            break
        tighter = usable_clusters(page, frags, boxes, pad)
        if len(tighter) > len(clusters):
            clusters = tighter
    rules = horizontal_rules(page, boxes, clusters)
    spare = assign_tables(rule_chains(rules), caps)
    for cap in caps:
        if cap["kind"] == "table" and cap.get("region"):
            cap["rows"] = table_rows(cap["region"], frags, cap.get("header_y"))
        else:
            cap["rows"] = []
    for chain in spare:
        rows = table_rows(chain["rect"], frags, chain["header_y"])
        if len(rows) < 2:
            continue
        caps.append({"kind": "table", "number": None, "frags": [], "rows": rows,
                     "column": "main", "bbox": chain["rect"], "art": [],
                     "region": chain["rect"], "header_y": chain["header_y"]})
    assignment, leftovers = assign_clusters(clusters, caps)
    _split_shared_artwork(caps, assignment, leftovers, _ink_rects(page))
    leftovers = _coalesce_loose_artwork(leftovers)

    # fragments swallowed by artwork are figure labels, not prose
    art_rects = [r for lst in assignment.values() for r in lst] + leftovers
    art_rects += [c["region"] for c in caps if c["kind"] == "table" and c.get("region")]
    art_rects += [c["bbox"] for c in caps if c["kind"] == "table" and not c["number"]]
    consumed = set()
    for k, f in enumerate(frags):
        for r in art_rects:
            if f.bbox[0] >= r[0] - 3 and f.bbox[2] <= r[2] + 3 and \
               f.bbox[1] >= r[1] - 3 and f.bbox[3] <= r[3] + 3:
                consumed.add(k)
                break

    cap_frag_ids = {id(fr) for c in caps for fr in c["frags"]}
    # On two-column problem pages, caption matching can overreach into the
    # adjacent right-hand exercise column.  Preserve ordinary prose there;
    # only genuinely caption-like lines should be allowed to be swallowed by
    # a figure caption assignment.
    body = [f for k, f in enumerate(frags)
            if k not in consumed and (
                id(f) not in cap_frag_ids
                or (f.column == "margin" and not re.match(
                    r"\s*(?:Figure|Table|Photo|Diagram)\b", f.raw, re.I))
            )]
    notes = note_rules(page, (m0, m1, g0, g1))
    bars = fraction_bars(page, frags, clusters, notes)
    merged = merge_baselines(body, bars)
    _insert_caution_marks(merged, marks)

    items = []
    for cap in caps:
        cap["text"] = _render_frags(cap["frags"])
        cap["art"] = assignment.get(id(cap), [])
        items.append({"type": "caption", "obj": cap, "y": cap["bbox"][1],
                      "bbox": cap["bbox"], "column": cap["column"]})
    for r in leftovers:
        items.append({"type": "artwork", "bbox": r, "y": r[1],
                      "column": _column_of(r, (m0, m1, g0, g1))})

    lines = []
    for f in merged:
        container = _container_of(f, boxes)
        left = container[1][0] + 6 if container else (m0 if f.column == "main" else g0)
        right = container[1][2] - 6 if container else (m1 if f.column == "main" else g1)
        lines.append({
            "frag": f, "container": container[0] if container else None,
            "container_rect": container[1] if container else None,
            "left": left, "right": right,
            "kind": line_kind(f, left, right,
                              container[0] if container else None, wide),
        })
    return {
        "index": i,
        "wide": wide,
        "two_column": two_col,
        "notes": notes,
        "bars": bars,
        "columns": (m0, m1, g0, g1),
        "lines": lines,
        "items": items,
        "boxes": boxes,
        "icons": marks,
        "clusters": clusters,
    }


def _insert_caution_marks(frags, marks):
    """Put the caution triangle back into the text where it was drawn."""
    for kind, rect in marks:
        if kind != "caution":
            continue
        cx, cy = 0.5 * (rect[0] + rect[2]), 0.5 * (rect[1] + rect[3])
        inside = [f for f in frags
                  if f.bbox[1] - 6 <= cy <= f.bbox[3] + 6
                  and f.bbox[0] - 30 <= cx <= f.bbox[2] + 30]
        if not inside:
            continue
        host = min(inside, key=lambda f: min(abs(f.bbox[0] - cx), abs(f.bbox[2] - cx)))
        mark = Char("\u26a0", rect[0], host.baseline, host.size,
                    "LinLibertine", 0, rect[2] - rect[0])
        at = 0
        while at < len(host.chars) and host.chars[at].x < rect[0]:
            at += 1
        host.chars.insert(at, mark)


# --------------------------------------------------------------------------
# paragraph assembly
# --------------------------------------------------------------------------

MAIN_GAP = 15.6
MARGIN_GAP = 12.6


def page_blocks(pg):
    """Group a page's lines into paragraph-level blocks, in reading order."""
    cuts = pg.get("notes") or []
    out = []
    for stream, gap in (("main", MAIN_GAP), ("margin", MARGIN_GAP)):
        sel = [l for l in pg["lines"]
               if (l["frag"].column in ("main", "wide")) == (stream == "main")]
        sel.sort(key=lambda l: l["frag"].baseline)
        cur = None
        for l in sel:
            solo = l["kind"] in ("equation", "section", "subsection",
                                 "history-title")
            limit = gap if l["container"] is None else 16.5
            outdent = (cur is not None and cur["lines"]
                       and l["frag"].bbox[0] < cur["lines"][-1]["frag"].bbox[0] - 6)
            if not outdent and cur is not None and cur["lines"] and any(
                    cur["lines"][-1]["frag"].bbox[3] <= y <= l["frag"].bbox[1] for y in cuts):
                outdent = True
            if not outdent and cur is not None and cur["lines"] \
                    and LIST_NUM_RE.match(l["frag"].raw.lstrip()) \
                    and l["frag"].bbox[0] <= cur["lines"][-1]["frag"].bbox[0] + 4:
                outdent = True
            joinable = (
                cur is not None and not solo and cur["kind"] == "text"
                and cur["container"] == l["container"]
                and l["frag"].baseline - cur["lines"][-1]["frag"].baseline <= limit
                and not outdent
            )
            if joinable:
                cur["lines"].append(l)
                continue
            if cur:
                out.append(cur)
            cur = {"kind": l["kind"], "container": l["container"],
                   "container_rect": l["container_rect"], "stream": stream,
                   "lines": [l]}
            if solo:
                out.append(cur)
                cur = None
        if cur:
            out.append(cur)
    for b in out:
        b["y0"] = min(l["frag"].bbox[1] for l in b["lines"])
        b["note"] = bool(cuts) and b["stream"] == "main" and b["y0"] > min(cuts)
        b["y1"] = max(l["frag"].bbox[3] for l in b["lines"])
        b["x0"] = min(l["frag"].bbox[0] for l in b["lines"])
        b["x1"] = max(l["frag"].bbox[2] for l in b["lines"])
    main_blocks = sorted([b for b in out if b["stream"] == "main"], key=lambda b: b["y0"])
    margin_blocks = sorted([b for b in out if b["stream"] == "margin"], key=lambda b: b["y0"])
    return main_blocks + margin_blocks


# --------------------------------------------------------------------------
# whole-document extraction
# --------------------------------------------------------------------------

INLINE_BAR = 12.0
#: running text may contain wider stacked fracs (e.g. 1/10,000)
INLINE_BAR_TEXT = 36.0


def apply_inline_fractions(frag, bars, raised_only=False):
    """Replace a fraction set inside running text with an inline ``\\frac``."""
    limit = INLINE_BAR if raised_only else INLINE_BAR_TEXT
    narrow = [b for b in bars
              if b[2] - b[0] < limit
              and (not raised_only or frag.baseline - b[1] > 5.0)
              and frag.bbox[0] - 3 <= b[0] and b[2] <= frag.bbox[2] + 3
              and frag.bbox[1] - 3 <= b[1] <= frag.bbox[3] + 3]
    if not narrow:
        return frag
    chars = frag.chars
    for bar in narrow:
        lo, hi = bar[0] - 1.2, bar[2] + 1.2
        over, under, rest = [], [], []
        for c in chars:
            centre = c.x + (c.w or 0.0) / 2.0
            if c.c.strip() and lo <= centre <= hi and abs(c.y - bar[1]) < 14:
                (over if c.y < bar[1] else under).append(c)
            else:
                rest.append(c)
        if bar[3] == "sqrt":
            if not under:
                continue
            rest = [c for c in rest
                    if not (c.c == "\u221a" and abs(c.x + (c.w or 0.0) - bar[0]) < 4)]
            latex = "$\\sqrt{" + render_math_only(under) + "}$"
        elif not over or not under:
            continue
        else:
            # wider-than-usual bars: only treat as inline if both sides are
            # script-sized (1/10,000); body-sized unit fracs stay as glyphs
            if bar[2] - bar[0] >= INLINE_BAR:
                if any(c.size > 0.86 * SIZE_BODY for c in over + under):
                    continue
            body = "\\frac{" + render_math_only(over) + "}{" + render_math_only(under) + "}"
            raised = frag.baseline - bar[1] > 5.0
            latex = "$^{" + body + "}$" if raised else "$" + body + "$"
        marker = Char(latex, bar[0], frag.baseline, frag.size,
                      "LinLibertine", 0, bar[2] - bar[0])
        rest.append(marker)
        # Keep the same tie handling as ``layout.page_frags``.  PyMuPDF can
        # report the second glyph of an fi/fl ligature a tiny fraction past
        # the following glyph; sorting on the raw x-origin transposes text
        # (for example, ``first`` becomes ``frist``).
        chars = sorted(rest, key=lambda c: round(c.x, 1))
    return Frag(chars, frag.bbox, frag.column)


def block_records(doc, i):
    pg = process_page(doc, i)
    m0, m1, g0, g1 = pg["columns"]
    bars = pg["bars"]
    records = []
    for b in page_blocks(pg):
        right = b["lines"][0]["right"]
        eqnum = None
        texts = []
        for l in b["lines"]:
            frag = l["frag"]
            if b["kind"] == "equation":
                frag, num = _strip_eq_number(frag, right, EQ_TRAIL_RE)
                eqnum = eqnum or num
            frag = apply_inline_fractions(frag, bars) if b["kind"] != "equation" else frag
            own = [bar for bar in bars
                   if frag.bbox[0] - 3 <= bar[0] and bar[2] <= frag.bbox[2] + 3
                   and frag.bbox[1] - 3 <= bar[1] <= frag.bbox[3] + 3]
            if own and b["kind"] == "equation":
                lifted = [bar for bar in own
                          if bar[2] - bar[0] < INLINE_BAR and frag.baseline - bar[1] > 5.0]
                if lifted:
                    frag = apply_inline_fractions(frag, lifted, raised_only=True)
                    own = [bar for bar in own if bar not in lifted]
                if own:
                    texts.append("$" + render_fraction_region(frag.chars, own) + "$")
                else:
                    texts.append(render_line(frag.chars, sidenotes=False))
            else:
                texts.append(render_line(
                    frag.chars,
                    sidenotes=False,
                    italics=(b["container"] != "definition")))
        records.append({
            "page": i, "kind": b["kind"], "stream": b["stream"],
            "container": b["container"],
            "container_rect": [round(v, 1) for v in b["container_rect"]] if b["container_rect"] else None,
            "lines": texts, "eqnum": eqnum,
            "line_x": [round(l["frag"].bbox[0], 1) for l in b["lines"]],
            "note": b.get("note", False),
            "bbox": [round(b["x0"], 1), round(b["y0"], 1), round(b["x1"], 1), round(b["y1"], 1)],
        })
    for it in pg["items"]:
        if it["type"] == "caption":
            cap = it["obj"]
            records.append({
                "page": i, "kind": "caption", "stream": "main" if cap["column"] != "margin" else "margin",
                "container": None, "container_rect": None,
                "captionkind": cap["kind"], "number": cap["number"],
                "rows": cap.get("rows", []),
                "shared": cap.get("shared"), "slab": cap.get("slab"),
                "lines": [render_line(f.chars, sidenotes=False) for f in cap["frags"]],
                "art": [[round(v, 1) for v in r] for r in cap["art"]],
                "column": cap["column"],
                "bbox": [round(v, 1) for v in cap["bbox"]],
            })
        else:
            records.append({
                "page": i, "kind": "artwork", "stream": "main",
                "container": None, "container_rect": None,
                "art": [[round(v, 1) for v in it["bbox"]]],
                "column": it["column"],
                "bbox": [round(v, 1) for v in it["bbox"]],
            })
    records.sort(key=lambda r: (r["bbox"][1], 0 if r.get("stream") == "main" else 1))
    if pg.get("two_column"):
        main_recs = sorted([r for r in records if r.get("stream") == "main"],
                           key=lambda r: r["bbox"][1])
        margin_recs = sorted([r for r in records if r.get("stream") == "margin"],
                             key=lambda r: r["bbox"][1])
        records = main_recs + margin_recs
    for r in records:
        r["icons"] = [k for k, rect in pg["icons"]
                      if rect[1] >= r["bbox"][1] - 8 and rect[3] <= r["bbox"][3] + 8
                      and rect[0] >= r["bbox"][0] - 22 and rect[2] <= r["bbox"][2] + 22]
    return records


def main():
    doc = pymupdf.open(PDF)
    pages = []
    # Keep source page indices stable without extracting unused cover artwork.
    first = load_outline()["front"]["introduction"]["start_page"] - 1
    for i in range(len(doc)):
        if i < first:
            pages.append({"index": i, "blocks": []})
            continue
        try:
            pages.append({"index": i, "blocks": block_records(doc, i)})
        except Exception as exc:                      # pragma: no cover
            print(f"page {i}: {exc}", file=sys.stderr)
            pages.append({"index": i, "blocks": []})
        if i % 40 == 0:
            print(f"  page {i}", file=sys.stderr)
    os.makedirs(BUILD, exist_ok=True)
    with open(os.path.join(BUILD, "document.json"), "w") as fh:
        json.dump({"toc": doc.get_toc(), "pages": pages}, fh)
    print("wrote build/document.json")


if __name__ == "__main__":
    main()
