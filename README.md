# Engineering Thermodynamics (MyST edition)

Web-native [MyST Markdown](https://mystmd.org/) edition of Olivier Cleynen's
*Engineering Thermodynamics*, converted from the free PDF at
[thermodynamicsbook.com](https://thermodynamicsbook.com).

## Status

Phases 0–6 complete: full book generated from the PDF, verified, building with
MyST, and deployed to GitHub Pages.

- **Live site**: [quadriviumpress.com/thermodynamics](https://quadriviumpress.com/thermodynamics/)
- **Pipeline**: PDF → `build/document.json` → 24 Markdown files (10 chapters,
  11 appendices, front/back matter); 321 figure images and selectable steam tables.
- **Conventions**: `{prf:example}`, `{exercise}` with collapsible `{dropdown}`
  answers, history admonitions, `(N/M)` equation labels; index omitted.
- **QA**: `npm run verify` checks structure against `outline.json` and flags OCR
  suspects with hunspell; `npm run build` produces static HTML.
- **CI/CD**: `.github/workflows/ci.yml` on pull requests;
  `.github/workflows/deploy.yml` publishes to GitHub Pages on pushes to `main`.

Known remaining polish (non-blocking): some body text still lands in `:::{math}`
blocks from PDF layout; problem/answer pairing on two-column pages is partial;
merged heading/body lines on a few pages.

## Source and license

© Olivier Cleynen (2015–2025), ISBN 9781446710067.
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Build

```bash
npm install
npm run start          # preview at :3000
npm run verify         # structural and conversion checks
npm run build          # static site in _build/html/
npm run check          # verify and build
```

## Convert from PDF

Fetch the original edition from the pinned Git revision with `curl` and
verify it with `sha256sum`. The script checks existing files in place and
leaves mismatches untouched. Regular site builds do not need the PDF.

```bash
sh scripts/fetch-source.sh
sh scripts/build.sh    # extract → figures → steam tables → markdown
npm run verify
```

Requires `PyMuPDF`, `Pillow`, `mutool` (`mupdf-tools`), `hunspell`, and Node ≥ 26.

For optional visual checks, use the [shared page renderer](https://github.com/QuadriviumPress/bindery/tree/main/skills/quadrivium-book-to-myst)
with Bindery checked out alongside this repository.

```bash
python3 ../bindery/skills/quadrivium-book-to-myst/scripts/pdf_to_images.py thermodynamics-free-textbook.pdf --out work/pages
```

## Layout

| Path | Role |
| --- | --- |
| `outline.json` | Page ranges and expected content counts |
| `myst.yml` | Project metadata and TOC |
| `scripts/` | PDF → MyST pipeline |
| `work/` | Scratch extracts and page renders (git-ignored) |

Conventions: problem answers as collapsible `{dropdown}` under each
`{exercise}`; index omitted; equation numbers like `2/16`.

## Individual chapter PDFs

With the full PDF in `exports/` (from `npm run build:pdf` or the Exports
artifact), run the following in a Python virtual environment before building
the site.

```sh
python3 -m pip install PyMuPDF==1.26.7 PyYAML==6.0.3
npm run build:chapters
npm run build
```

Each chapter keeps the book's printed page numbers and includes its attribution
page. Pages deployment runs the extraction automatically when a compatible
book PDF is available.
