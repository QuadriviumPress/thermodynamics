"""Layout-aware reading of the thermodynamics source PDF.

The book is set in a single main column on A4 pages (595 × 842 pt).  There is
no tufte-style margin column; sidenotes are absent.  PyMuPDF's block
segmentation still breaks lines at equation numbers and scripts, so fragments
sharing a baseline are re-joined afterwards.
"""

from __future__ import annotations

import re
from functools import partial

from pdf_layout import (
    Char, Fragment, artwork_clusters as _artwork_clusters,
    attach_figure_text as attach_figure_text,
)


# --------------------------------------------------------------------------
# page geometry (points; page is 595.28 × 841.89)
# --------------------------------------------------------------------------

HEADER_Y = 55.0        # running heads live above this
FOOTER_Y = 820.0       # footer lines live below this
LEADING = 12.8         # body-text baseline separation
PARA_GAP = 15.6        # baseline separation that implies a new paragraph

# Single-column geometry (most body pages)
SINGLE_COLUMN = (56.0, 526.0, 526.0, 540.0)
# Two-column geometry (many problem pages: left + right body columns)
TWO_COLUMN = (56.0, 282.0, 300.0, 526.0)
COLUMNS = {0: SINGLE_COLUMN, 1: SINGLE_COLUMN}

# heading sizes, largest first
SIZE_PART = 24.0
SIZE_PART_LABEL = 18.6
SIZE_CHAPTER = 17.2     # section headings: 1.1, 1.2, …
SIZE_SECTION = 14.3     # subsection headings: 1.1.1, 1.1.2, …
SIZE_SUBSECTION = 12.0
SIZE_BODY = 10.0
SIZE_MARGIN = 7.8

# fill colours of shaded call-out rectangles
BOX_COLORS = {
    (0.95, 0.95, 0.95): "example",
    (0.83, 0.87, 0.95): "box",
    (0.99, 0.88, 0.93): "definition",
    (0.8, 1.0, 0.8): "explore",
    (0.71, 0.85, 0.96): "history",
}


def columns_for(page_index: int):
    return COLUMNS[page_index % 2]


# --------------------------------------------------------------------------
# data model
# --------------------------------------------------------------------------


class Frag(Fragment):
    body_size = SIZE_BODY


def _classify_column(x0, x1, geom, two_column=False):
    if x1 - x0 > 420:
        return "wide"
    if not two_column:
        return "main"
    m0, m1, g0, g1 = geom
    cx = 0.5 * (x0 + x1)
    mid = 0.5 * (m1 + g0)
    return "main" if cx < mid else "margin"


#: geometry of the back-matter pages, which run the full measure
WIDE_COLUMNS = (56.0, 525.0, 525.0, 540.0)


def page_frags(page, page_index, wide=False, two_column=False):
    geom = WIDE_COLUMNS if wide else (TWO_COLUMN if two_column else columns_for(page_index))
    out = []
    for block in page.get_text("rawdict")["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            chars = []
            for span in line["spans"]:
                for ch in span["chars"]:
                    if ch["c"] == "�":
                        continue
                    chars.append(Char(ch["c"], ch["origin"][0], ch["origin"][1],
                                      span["size"], span["font"], span.get("color", 0),
                                      ch["bbox"][2] - ch["bbox"][0]))
            if not chars:
                continue
            bbox = tuple(line["bbox"])
            if bbox[3] < HEADER_Y or bbox[1] > FOOTER_Y:
                continue
            # Ligatures: PyMuPDF gives the second character of an "fi"/"fl"
            # ligature an x-origin a fraction of a point *past* the character
            # that follows it, so a plain sort by x transposes them ("first"
            # -> "frist").  Round to a tenth of a point and break ties on the
            # original reading order.
            chars.sort(key=lambda c: round(c.x, 1))
            out.append(Frag(chars, bbox,
                            _classify_column(bbox[0], bbox[2], geom, two_column)))
    out.sort(key=lambda f: (f.bbox[1], f.bbox[0]))
    return out


# --------------------------------------------------------------------------
# shaded call-out rectangles
# --------------------------------------------------------------------------


def shaded_boxes(page):
    """Rectangles that mark Examples, History boxes, and other call-outs."""
    found = []
    for dr in page.get_drawings():
        fill = dr.get("fill")
        if fill is None:
            continue
        key = tuple(round(v, 2) for v in fill)
        kind = BOX_COLORS.get(key)
        if kind is None:
            continue
        r = dr["rect"]
        if r.width < 80 or r.height < 10:
            continue
        found.append((kind, (r.x0, r.y0, r.x1, r.y1)))
    merged = []
    for kind, rect in sorted(found, key=lambda kr: -(kr[1][3] - kr[1][1])):
        if any(k == kind and rect[0] >= m[0] - 2 and rect[2] <= m[2] + 2
               and rect[1] >= m[1] - 2 and rect[3] <= m[3] + 2 for k, m in merged):
            continue
        merged.append((kind, rect))
    return merged


# --------------------------------------------------------------------------
# figure artwork
# --------------------------------------------------------------------------

CAPTION_RE = re.compile(r"^(Figure|Table)\s+((?:[A-D]|\d+)\.\d+):")


artwork_clusters = partial(_artwork_clusters, header_y=HEADER_Y, footer_y=FOOTER_Y)
