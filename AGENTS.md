# AGENTS.md

## Standard

<!-- Bindery standard -->
This book follows the [QuadriviumPress MyST baseline](https://github.com/QuadriviumPress/bindery/blob/main/doc/myst-baseline.md) and the [presentation skill](https://github.com/QuadriviumPress/bindery/blob/main/skills/quadrivium-myst-presentation/SKILL.md).

Run `npm ci` before using the shared tools. Both `build` and `check` run
`myst-tools check-site`. Keep the page slugs in `scripts/site-check.json`
aligned with the TOC when renaming pages. For reviewed JPEG photographs,
`npx myst-tools photos images/photo.jpg` writes a sibling AVIF. Preserve
the original and its attribution.
<!-- End Bindery standard -->

## Commands

```bash
npm run start
npm run build
npm run verify
npm run check
npm run convert
```

`npm run check` is the production-equivalent verification and HTML build.

## Intentional differences

- Print exports: `build:exports`, `build:pdf`, `build:docx`.

- `verify` runs `myst-tools structure` for labels, references, links, images, footnotes and fences. `check:project` (`scripts/verify_book.py`) holds the checks that only this book needs: the outline, source counts and OCR residue.
- `convert` (`sh scripts/build.sh`) rebuilds the book from the source edition. It is not part of `check`.
- Chapters now hold hand corrections (figure captions, alternative text and small
  text fixes) that `convert` does not know about. Running it overwrites them.
  Convert into a copy and compare before replacing any chapter.
- The converter drops the diagrams in the answers. They were placed by hand from
  the source PDF, some with new crops (`art-p146-4`, `art-p172-*`, `art-p235-1`
  and `art-p235-6`). An unused `art-p*` image may be missing content, so check it
  against the PDF before deleting it.
- Answer 3.2 has no diagram on purpose. The source repeats the diagram of answer
  2.2 there (`art-p078-2.svg`), which does not match the problem.
- In solutions, a `% numbering gap` comment marks a step without a written answer.
  Keep it: without the comment the page renumbers the steps that follow.
- `numbering.equation: false` in `myst.yml` hides automatic equation numbers. Give an
  equation its source number with `:enumerator: 3/23`. Break long equations over
  several lines with `aligned`, so that they fit the text column.
- Units in formulas are upright, with thin spaces: `$500\,\mathrm{kJ\,kg^{-1}}$`,
  `$20\,{}^{\circ}\mathrm{C}$`, `$3\,\mathrm{bar}\ (43.51\,\mathrm{psi})$`. The source
  PDF prints units in gray, which tells a unit from a variable (`m`, `L`, `W`).
- Front and back matter are split out of `chapters/`.

## Presentation gap

Worked examples use `{prf:example}`. Exercises retain their source labels and numbers. Each existing answer is a linked `{solution}` dropdown. Exercise 10.1 has no supplied answer.
