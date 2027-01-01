---
title: "A8. Errata & Change Log"
short_title: "Appendix A8. Errata & Change Log"
label: app-a8-errata-change-log
---

# A8. Errata & Change Log

## A8 Errata & Change Log

This document was generated on June 7, 2026. Since its initial release in June 2025, the following changes have been carried out, in addition to minor text and formatting fixes:

• The downloadable pdf file size has been reduced by re-working a handful of embedded photo files;

• Appendix A6 on Notation (p. 319) has been re-worked for clarity;

• Appendix A7: *Mental Health for the Engineering Student* has been added, page 320.

• The text in §1.3 is clarified. Thanks to Patrice Krakow.

The most recent version of this book, its full change log, and a contact form to report any remaining errors to the author can all be found on the book's website, https://thermodynamicsbook.com/. The author can also be reached by email at olivier@cleynen.fr.

## Web Rendering Differences

The web version of this textbook (built with MyST Markdown) differs from the original PDF in several ways due to the automated conversion process from PDF to structured markdown. Readers comparing the two versions should be aware of the following known differences:

### Body Text in Math Blocks

During the PDF-to-markdown conversion, some body text and explanatory passages incorrectly ended up enclosed in math blocks (`:::{math}` directives). These passages are semantically body text or problem descriptions, not mathematical equations. Examples include:

• Explanatory text preceding an equation (e.g., "We will denote power by placing a dot above the symbol...")
• Problem statement introductions (e.g., "What is the energy supplied to the spring...")
• Unit descriptions and labels (e.g., "joules per kilogram (J kg^{-1})")
• References and cross-references within equations

**Impact**: The affected text may render with different styling (monospace font or code-like appearance) in the web version compared to normal prose in the PDF. The content is still readable and intelligible, but the visual presentation differs.

**Frequency**: This occurs in approximately 10–15 instances across the ten chapters, most notably in chapters 1–5 where the conversion process was more challenging.

### Problem and Answer Pairing

In the PDF, exercises and their answers appear on facing pages or in close proximity due to the two-column layout. In the web version, each problem (marked with `{exercise}` directives) includes its answer in a collapsible dropdown section, which changes how readers discover and engage with solutions compared to paging through the PDF.

**Impact**: Readers expecting to find answers adjacent to problems on the same screen may need to click to expand the answer dropdown. This is intentional and improves interactivity on smaller screens, though it differs from the PDF's side-by-side presentation.

### Merged Heading and Body Text

A small number of page breaks in the original PDF caused section headings to merge with the opening lines of body text. During conversion, these were parsed as single text blocks and required manual cleanup. A few instances may remain where:

• A heading appears to have extra body text attached to it
• An opening sentence of a paragraph appears separated from the rest of the text

**Frequency**: Fewer than five instances, primarily in appendices and front matter.

### Minor Layout Differences

• Footnote positioning and styling may differ from the PDF
• Indentation and spacing around figures and code blocks may vary
• Table rendering is optimized for web display and may wrap differently than in the PDF's two-column format

### Conversion Defects: Found and Fixed (2026-08-23)

The issues described below were identified by a comprehensive audit of the PDF-to-Markdown conversion, and have now been **corrected by hand against the original source PDF**, equation by equation. They are kept here as a record of what was wrong and how it was resolved, not as an outstanding list.

**Broken equations and derivations.** In chapters 1–5, 7, 8, 9, and 10, a number of equations were fragmented across multiple `:::{math}` blocks during conversion, sometimes with numerators, denominators, or integral bounds left empty or stranded in their own block (e.g. `\frac{}{T}`, an orphaned `A` or `B` next to an integral, a bare digit in its own block). These have been reconstructed as single, correctly-formed equations checked against the PDF, including:
- Chapter 1: the specific-energy relation $e \equiv E/m$ (1/3), and the exercise 1.8/1.9 problem statements and answers, which had been interleaved with each other by the column-based extraction.
- Chapter 2: the spring/pressure-volume work derivation (2/14), the heat-quantification section heading and equations 2/16–2/17 (which had been scrambled into a garbled heading "## System for a closed system."), a duplicated and broken copy of exercise 2.5's answer, and an unclosed `prf:example` fence that had silently swallowed the following worked example and several unrelated sections into one block.
- Chapter 3: the enthalpy equations (3/12–3/15, including a Stodola pull-quote that had absorbed two of the equation numbers), and the nozzle-exit-velocity worked example (ex-3-2).
- Chapter 4: the reversible-adiabatic derivation and relations 4/35–4/39, equations 4/8–4/9, and a worked example whose final velocity calculation was missing an exponent.
- Chapter 5: the constant-pressure and constant-volume process derivations (5/7–5/9, 5/11–5/14).
- Chapter 7: the refrigerator and heat-pump efficiency equations (6/7, 7/7, 6/9, 7/8), where the absolute-value bars `|...|` had been mis-extracted as literal `|||` characters.
- Chapter 8: the entropy definition and its ideal-gas consequences (8/1–8/13), a duplicated/garbled copy of that same derivation left over from conversion, and examples 8.2, 8.8, and 8.9, one of which had been split into two disconnected example blocks with a misplaced attribution line in between.
- Chapter 9: the efficiency prose in §9.2.1, where several sentences and equation 6/4 had been wrongly enclosed in `:::{math}` blocks (rendering as code instead of prose), and a stray, unmatched closing fence before the Problems section.
- Chapter 10: the compressor isentropic-efficiency relation (10/5–10/6), which had an empty `\frac{1}{}`.

**Misplaced diagram captions and figures.** A figure attribution line in chapter 2 (figure 2.5) was missing while an identical, unrelated line sat several paragraphs later; a figure caption in chapter 8 (figure 8.7) was truncated mid-sentence. Both have been restored to their correct locations, and a diagram belonging to chapter 2's example 2.5 (previously unreferenced in the book) has been placed correctly.

**Result**: all equations, worked examples, and problem/answer text identified as broken during the audit now match the original PDF.

### Missing End-of-Chapter Exercises: Found and Restored (2026-08-23)

Independently of the equation-level defects above, a structural check of every chapter's Problems section (comparing labeled exercises against the source PDF's numbering) turned up a real, separate class of content loss: **27 end-of-chapter exercises across 8 chapters were entirely absent from the web edition**, not merely mis-rendered — in most cases the problem statement, the worked answer, or both were missing outright, and in a few cases the statement survived as unlabeled, out-of-order floating text with no answer at all.

Restored, with problem statement and answer checked against the PDF:
- Chapter 1: exercise 1.5 (*Preparing a Bath*).
- Chapter 2: exercises 2.1 and 2.2 (*Simple Processes*, *Arbitrary Processes of a Gas in the Laboratory*).
- Chapter 3: exercise 3.7 (*Steam Turbine*).
- Chapter 4: exercises 4.1, 4.3, 4.6, 4.7, and 4.8, plus the chapter's Problems-section preamble (air properties and equations 4/36–4/38, 4/29), which was missing entirely.
- Chapter 5: exercises 5.3 and 5.4 (*Simple Recap Exercise*, *High-Pressure Steam Generation*).
- Chapter 6: exercises 6.1, 6.2, 6.3, 6.5, and 6.6, plus the missing Problems-section preamble.
- Chapter 7: exercises 7.1, 7.2, 7.4, and 7.6, plus the missing Problems-section preamble (including equations 7/6–7/8, which chapter 7's own worked examples already depended on).
- Chapter 8: exercises 8.3, 8.4, 8.5, 8.6, 8.8, 8.9, and 8.10, plus the missing Problems-section preamble, and the second half of exercise 8.7's statement, which had been left stranded as orphaned text after its own answer and figure.

Several exercises that were present but garbled have also been repaired in the same pass, including scrambled or duplicated answer text for exercises 2.5, 4.5, 6.4, 7.3, 7.5, and 7.7.

A `scripts/verify_book.py` structural check (comparing labeled exercise numbers per chapter against the PDF-derived `outline.json` counts) now passes for all ten chapters; it did not before this fix.

### Historical Asides: Correction of a Previous Errata Entry

A previous revision of this document (dated 2026-08-23, earlier the same day) claimed that 74 of 84 "A Bit of History" sidebar sections were missing their content, calling it "critical content loss." **That claim was incorrect and has been retracted.**

On inspection of the source PDF directly, the book contains exactly **ten** "A Bit of History" essays — one per chapter — and all ten were already present, in full, in the web edition (labeled `hist-1-4` through `hist-10-13`). What the previous audit mistook for "74 missing essays" were 73 empty `admonition` placeholder blocks scattered through the chapters, each containing only the heading and the boilerplate attribution line "*Engineering Thermodynamics* by Olivier Cleynen," with no title, author, or body text. These placeholders did not correspond to any content in the PDF at any point — they were spurious blocks produced by the conversion pipeline (most likely a false-positive match against the shaded-box fill color also used for an unrelated footer decoration that repeats on every page), not evidence of lost text.

These 73 spurious placeholders have now been removed from all ten chapters. Each chapter retains exactly the one genuine "A Bit of History" essay that exists in the source book.

### Technical Notes on the Conversion Pipeline

For future PDF re-conversions, the defects found in this audit point to a few recurring failure modes in `scripts/extract.py` / `scripts/mathtext.py`:
- Fractions and integral bounds spanning a layout boundary (e.g. a page or column break) were sometimes split into separate blocks instead of being re-joined.
- Absolute-value bars (`|...|`) were occasionally tripled (`|||...|||`) by the glyph-extraction step.
- The shaded-box color used to detect "A Bit of History" sidebars is also used by a decorative footer bar repeated on every page, which appears to have caused the pipeline to emit an empty history placeholder far more often than the source actually contains one.
- Two-column problem/answer pages occasionally had adjacent exercises' text interleaved during column reconstruction.

These are noted for anyone improving the pipeline; they do not affect the current, hand-corrected text.

### Chapters 1–2: Line-by-Line Audit Against the PDF (2026-08-23)

A full page-by-page comparison of chapters 1 and 2 against the source PDF (using `scripts/qa/pdf_columns.py`, which separates each page's body/margin/caption text by font size) was carried out, covering both correctness and a specific structural defect: pull-quotes from historical figures that belong in the margin column of the PDF, and should therefore be set apart from body prose as `:::{aside}` blocks in the Markdown, exactly as the book already does elsewhere.

**Nested aside block.** In chapter 1, §1.4.2 ("Heat"), a James Joule quote (1845) and a Rudolf Clausius quote (1850) — two separate margin items on PDF page 20 — had been merged during conversion into one nested `:::{aside}` block, with the Clausius quote's aside opening before the Joule quote's aside had closed. This rendered as one quote box containing a smaller box, instead of two sequential boxes. Split into two sibling `:::{aside}` blocks. Every other margin quote in chapters 1 and 2 (Feynman, Thomson, Clausius, Clapeyron, Pambour ×2) was checked against the PDF and found already correctly wrapped, with matching text.

**Missing exercise content.** Chapter 2, exercise 2.5 ("Cycle of a Gasoline Engine"), had its problem statement truncated mid-sentence, right after the description of the C→D expansion step; the D→A cooling step and all 8 numbered questions (present on PDF p.54) were missing entirely from the web edition. Restored from the PDF.

**Orphaned extraction artifacts.** Two single-character lines (`A`, `B` — leftover axis labels from margin figures) had been stranded in chapter 2's body prose, immediately before unrelated equations (§2.4.1, §2.4.2). A stray `.7**` fragment (debris from the `**2.7**` exercise-enumerator label) sat as its own line at the top of exercise 2.7's answer block. All removed.

The audit cross-referenced `pdf_columns.py`'s margin-column output against each chapter's `:::{aside}` blocks. The same method was subsequently applied to chapters 3–10, as recorded below.

### Chapters 3–4: Line-by-Line Audit Against the PDF (2026-08-23)

The same page-by-page audit (chapter 3 against PDF pp.59–80, chapter 4 against PDF pp.81–112, using `scripts/qa/pdf_columns.py`) was carried out for chapters 3 and 4.

**Margin pull-quotes.** All margin-column epigraphs in both chapters were checked against the PDF and found already correctly wrapped in standalone `:::{aside}` blocks, with matching text and no nested-aside merging: chapter 3 (Aurel Stodola ×2, §3.2.1 p.61 and §3.3.3 p.65) and chapter 4 (Sadi Carnot ×3, Émile Clapeyron, Richard Feynman, Louis Joseph Gay-Lussac, James Prescott Joule, Rudolf Diesel — §4.1.2 p.83 ×2, §4.1.4 p.85, §4.3.2 p.90, §4.3.3 p.91, §4.4.4 p.98, §4.4.5 p.99). No changes needed.

**Split exercise statements (problem text stranded after its own answer).** Two exercises in chapter 3 had their problem statement broken across the point where the PDF places a figure mid-problem: the conversion pipeline kept only the first half of the statement inside the `{exercise}` fence (immediately followed by the answer and the figure), while the second half of the statement — additional data and the final numbered sub-questions — was left as orphaned body prose *after* the figure and *after* the exercise had already closed, making it look like ordinary paragraph text rather than part of the question:
- Chapter 3, exercise 3.4 (*Turbine Engine Nozzle*, PDF p.76): the outlet-condition data (internal energy, temperature, specific volume) and both numbered questions, which follow figure 3.13 in the PDF, were stranded as body prose after the exercise's answer/closing fence. Merged back into the problem statement, ahead of the answer; the figure now again follows the complete exercise block, matching the pattern used by every other exercise in the chapter.
- Chapter 3, exercise 3.9 (*Compressor and Turbine of a Turboprop Engine*, PDF p.78): the entire second half of the problem — the turbine's inlet/outlet properties and questions 4–5 — sat as orphaned prose after figure 3.17, disconnected from the exercise that already contained their answers (items 4 and 5 were present in the answer key, but the questions themselves were not part of any `{exercise}` block). Merged back into the problem statement.

**Missing exercise continuation (chapter 4, exercise 4.9).** Exercise 4.9 (*Elementary Processes: Vocabulary*, PDF p.107) ends its problem statement with "...undergoes the following processes:"; the second half of the question ("Among the processes above, which ones are: 1. at constant temperature...? 2. at constant volume...?") had been left as a floating, unlabeled paragraph between exercise 4.9's answer and exercise 4.10, rather than inside exercise 4.9's own problem statement, ahead of its answer. Moved back into place.

**Stray enumerator-label fragments.** As in chapters 1–2, several answer blocks had a leftover fragment of the bold `**N.M**` exercise-number label sitting as its own line at the top of the answer, debris from the label being split across the extraction boundary: chapter 3 exercises 3.2 (`.2**`) and 3.8 (`.8**`); chapter 4 exercises 4.10 (`10**`), 4.11 (`11**`), and 4.12 (`12**`). All removed.

**Stray footer boilerplate inside an answer.** Chapter 3, exercise 3.9's answer ended with a stray `*Engineering Thermodynamics* by Olivier Cleynen` line and a doubled closing `$$` — both leftover page-footer/glyph artifacts of the kind already documented above (see "Historical Asides" and "Technical Notes" sections). Removed, and the unmatched `$$` corrected to a single closing `$`.

**Orphaned equation subscript (chapter 4, exercise 4.12 answer).** The answer to exercise 4.12 item 3 had lost the `B` subscript on $v^{-1.5}$ (rendering as bare `kv^{-1.5}`), with the subscript instead stranded as an orphaned single-letter line before the next value; the answer's introductory word had also been garbled to `Wth`. Restored to $kv_{\mathrm{B}}^{-1.5}$ and removed the stray line break.

**Swapped equation numerator/denominator.** Chapter 4, exercise 4.13 restates the reversible-adiabatic relation 4/36 as a starting point; its `v_1/v_2` had been swapped relative to the PDF and relative to the same equation's correct form given earlier in the chapter's Problems preamble (4/36: $(T_1/T_2)=(v_2/v_1)^{\gamma-1}$). Corrected to `v_2/v_1`.

No other content-loss, garbling, or orphaned-artifact defects were found in chapters 3–4; `scripts/verify_book.py`'s structural exercise-count check continues to pass for both chapters after these fixes.

### Chapters 5–6: Line-by-Line Audit Against the PDF (2026-08-23)

The same page-by-page audit (chapter 5 against PDF pp.113–148, chapter 6 against PDF pp.149–174, using `scripts/qa/pdf_columns.py`) was carried out for chapters 5 and 6.

**Margin pull-quotes.** All margin-column epigraphs in both chapters were checked against the PDF and found already correctly wrapped in standalone `:::{aside}` blocks, with matching text and no nested-aside merging: chapter 5 (Sadi Carnot, Rudolf Clausius ×2, François-Marie Guyonneau de Pambour ×4 — §5.1.2 p.115, §5.1.4 p.118, §5.2.1 p.119 and p.120, §5.2.3 p.124, §5.4.2 p.131, §5.5.3 p.138) and chapter 6 (Sadi Carnot — §6.2.4 p.162). No changes needed.

**Stray enumerator-label fragments.** As in chapters 1–4, several answer blocks had a leftover fragment of the bold `**N.M**` exercise-number label sitting as its own line at the top of the answer, debris from the label being split across the extraction boundary: chapter 5 exercises 5.10 (`10**`) and 5.11 (`11**`); chapter 6 exercises 6.8 (`.8**`) and 6.9 (`.9**`). All removed.

**Missing exercise continuation (chapter 6, exercise 6.10).** Exercise 6.10 (*Industrial Refrigeration*, PDF p.168) ends its problem statement with "...pays 0.15 AC per kWh on average for electricity."; the final question of the problem ("What would be the annual financial savings generated by changing the refrigerator model?") had been left as a floating, unlabeled paragraph between exercise 6.10's answer and exercise 6.11, rather than inside exercise 6.10's own problem statement, ahead of its answer. Moved back into place.

**Stray footer boilerplate interleaved into body text.** As in chapter 3, three more instances of a stray `*Engineering Thermodynamics* by Olivier Cleynen` page-footer artifact were found spliced into running text: chapter 5, Example 5.5's solution (§5.2.4 p.126, after "...the saturation temperature is 133.52°C."); chapter 5, exercise 5.13's answer (PDF p.147, after "$W_{turbine}=-71\ MW$."); and chapter 6, exercise 6.7's answer (PDF p.166), where the footer text had also split the hyphenated word "refrig-erator" across a line break. All three removed, and the chapter 6 word rejoined as "refrigerator".

No other content-loss, garbling, or orphaned-artifact defects were found in chapters 5–6; `scripts/verify_book.py`'s structural exercise-count check continues to pass for both chapters after these fixes.

### Chapters 7–8: Line-by-Line Audit Against the PDF (2026-08-23)

The same page-by-page audit (chapter 7 against PDF pp.176–207, chapter 8 against PDF pp.208–239, using `scripts/qa/pdf_columns.py`) was carried out for chapters 7 and 8.

**Margin pull-quotes.** All margin-column epigraphs in both chapters were checked against the PDF and found already correctly wrapped in standalone `:::{aside}` blocks, with matching text, correct attributions, and no nested-aside merging: chapter 7 (Sadi Carnot ×3, Rudolf Clausius, Émile Clapeyron, William Thomson ×2, Rudolf Diesel — §7.2.1 p.179, §7.3.1 p.182, §7.3.2 p.183, §7.3.3 p.184, §7.4.4 p.192 and p.194, §7.5.1 p.195 ×2) and chapter 8 (Rudolf Clausius ×4, Sadi Carnot, Richard Feynman, William Thomson — §8.2.2 p.212, §8.3.2 p.217, §8.4.1 p.224, §8.4.1 p.225, §8.4.3 p.226, §8.5.3 p.230 ×2, §8.5.4 p.232). No changes needed.

**Orphaned equation-bound artifacts (chapter 8, §8.2.2).** The integral-sign superscript/subscript bounds "A" and "B" (from $\int_{\mathrm{A}}^{\mathrm{B}}$) had been stranded as bare single-letter lines around three consecutive equations defining entropy change (the unlabeled equation before 8/2, and equations 8/7 and 8/8), leaving the equations themselves missing their bounds entirely (rendering as plain $\int(\ldots)$). Restored the `\int _{\mathrm{A}}^{\mathrm{B}}` bounds inside each equation and removed the orphaned "B" / "A B" / "A" lines around them.

**Stray enumerator-label fragments.** As in chapters 1–6, several answer blocks had a leftover fragment of the bold `**N.M**` exercise-number label sitting as its own line at the top of the answer, debris from the label being split across the extraction boundary: chapter 7 exercises 7.8 (`.8**`) and 7.10 (`10**`); chapter 8 exercises 8.11 (`11**`) and 8.13 (`13**`). All removed.

**Stray footer boilerplate inside an answer.** Three more instances of a stray `*Engineering Thermodynamics* by Olivier Cleynen` page-footer artifact were found spliced into running text: chapter 7, exercise 7.10's answer (PDF p.205); and chapter 8, between example 8.2's solution and example 8.3's problem statement (§8.3.3 p.219), and again in exercise 8.14's answer (PDF p.239). None of the three instances split a word across a line break. All removed.

**Truncated figure alt text (chapter 8, figure 8.15).** The `:alt:` text for figure 8.15 (a public air-pump photo, exercise 8.11) was cut off mid-sentence ("...ensures the temperatures calcula"), while the figure's own caption text immediately below it carried the complete sentence. Restored the alt text to match the full caption ("...ensures the temperatures calculated in this problem are never attained.").

No other content-loss, garbling, or orphaned-artifact defects were found in chapters 7–8; `scripts/verify_book.py`'s structural exercise-count check continues to pass for both chapters after these fixes.

### Chapters 9–10: Line-by-Line Audit Against the PDF (2026-08-23)

The same page-by-page audit (chapter 9 against PDF pp.239–266, chapter 10 against PDF pp.267–302, using `scripts/qa/pdf_columns.py`) was carried out for chapters 9 and 10, the last chapter pair before the appendices.

**Margin pull-quotes.** All margin-column epigraphs in both chapters were checked against the PDF and found already correctly wrapped in standalone `:::{aside}` blocks, with matching text, correct attributions, and no nested-aside merging: chapter 9 (Sadi Carnot, François-Marie Guyonneau de Pambour, and — outside the usual historical-quote pattern — a first-person narrative aside by Jacques Darolles, 1998 — §9.1 p.241, §9.3.1 p.243, §9.5 p.263) and chapter 10 (Rudolf Diesel, Sadi Carnot, Louis Joseph Gay-Lussac, Aurel Stodola — §10.3.3 p.274, §10.4.1 p.278, §10.4.4 p.282, §10.5.2 p.285). No changes needed.

**Orphaned equation-bound artifacts (chapter 9, §9.3.1).** As in chapter 8, the integral-sign bounds "A" and "B" (from $\int_{\mathrm{A}}^{\mathrm{B}}$) had been stranded as bare single-letter lines around two equations (the restatement of equation 3/22, and equation 9/4 for reversible-pump work), leaving both equations missing their bounds. Restored the `\int _{\mathrm{A}}^{\mathrm{B}}` bounds inside each equation and removed the orphaned "B" / "A" lines, rejoining the sentences that continued after them.

**Split equation (chapter 10, equation 10/3) and mangled fraction (equation 10/4).** The compression-ratio definition $\varepsilon \equiv v_{\mathrm{A}}/v_{\mathrm{B}}$ (10/3) had been split into two separate, consecutive `{math}` blocks — one holding the numerator, the other the bare denominator — instead of a single fraction. Merged into one block as $\varepsilon \equiv \frac{v_{\mathrm{A}}}{v_{\mathrm{B}}}$. Immediately after, the Otto-cycle efficiency equation 10/4 had lost its fraction bar entirely, rendering as $\eta_{\mathrm{Otto}} = 1 - \varepsilon^{\gamma-1}1$ (a stray "1" tacked onto the exponent instead of forming $1/\varepsilon^{\gamma-1}$). Corrected to $\eta_{\mathrm{Otto}} = 1 - \frac{1}{\varepsilon^{\gamma-1}}$, matching the PDF's margin-column rendering of the same relation.

**Stray enumerator-label fragments.** As in chapters 1–8, three answer blocks in chapter 10 had a leftover fragment of the bold `**N.M**` exercise-number label sitting as its own line at the top of the answer, debris from the label being split during column reconstruction: exercises 10.3 (`.3**`), 10.5 (`.5**`), and 10.6 (`.6**`). All removed.

**Stray footer/appendix boilerplate spliced into running text.** Four more instances of the recurring page-footer artifact were found:
- Chapter 9, exercise 9.3's answer (PDF p.266) — a stray `*Engineering Thermodynamics* by Olivier Cleynen` line spliced in mid-answer. Removed.
- Chapter 10, after equation 10/10 (PDF p.282, §10.4.4) — the same footer line spliced between the equation and figure 10.14. Removed.
- Chapter 10, exercise 10.6's answer (PDF p.301–304) — the worst instance found in this pass: the footer line, a stray page number ("303"), the entire front-matter table of contents for the Appendix section (Appendix A1–A11, PDF p.303), a second stray page number ("304"), and the footer line again, had all been spliced onto the end of the answer, after "...an interesting compromise!". None of this belongs inside chapter 10 — it is chrome and next-section front matter from the two blank/transition pages (PDF pp.302–304) between chapter 10 and Appendix A1. All removed, restoring the answer's proper ending.

**Ligature/OCR-style word garbling in running text.** Several words in chapter 9 and chapter 10 body prose (not figure captions) were garbled versions of the correct PDF word, of the same "fi"/"fl"-ligature-transposition kind documented in `scripts/qa/fix_ligatures.py`, but in forms its regexes did not catch (an inserted space, or a swapped letter, rather than a same-word transposition): "fin ally" → "finally" (ch.9 §9.4.4); "ef-fi ciency" → "efficiency" (ch.9 exercise 9.1); "fin ite" → "finite", "ffity" → "fifty", "fti tightly" → "fit tightly", "briefly )" → "briefly)" (ch.10 §10.2.1/§10.3/§10.3.1); "inful ence" → "influence" ×2, ```orifcie``` → "orifice" (ch.10 §10.4.2/§10.4.4). Each was confirmed against `doc.get_text()` on the source PDF page before correcting. A pre-existing PDF-native typo ("the the painful reality", example 9.2; "air a as a working fluid", chapter 10 introduction; "to the the fact", eq. 10/4 discussion) was confirmed present in the raw PDF text itself and left untouched, as it is a source-document error rather than a conversion artifact.

No other content-loss, garbling, or orphaned-artifact defects were found in chapters 9–10; `scripts/verify_book.py`'s structural exercise-count check continues to pass for both chapters after these fixes.

### Formula and Spacing Corrections (2026-12-29)

**Misplaced rate dots.** In chapters 3 and 5–10, the dot of $\dot{Q}$, $\dot{W}$ or $\dot{m}$ had been placed beside its symbol, over a neighboring symbol, or lost. Each formula was corrected against the PDF.

**Lost and scrambled answers (chapter 9).** Exercise 9.1 had lost its answers 4–6, and its question 6 had been left outside the exercise. Answers 3–5 of exercise 9.2 were scrambled. All were restored from the PDF (pp. 264 and 266).

**Split values and symbols.** "0.04 bar" (exercise 8.12) and "29 and 0.75 bar" (exercise 9.3) had been split by math delimiters, and the euro sign in exercise 6.10 was garbled. Missing spaces around inline math were added throughout the chapters.

**Correction to the source (exercise 9.2, answer 5).** The PDF divides $\dot{Q}_{\mathrm{received\ by\ the\ air}}$ by $\rho _{\mathrm{fuel}}c_{\mathrm{fuel}}\eta _{\mathrm{boiler}}$. The heat received by the air is already the heat released by the fuel, and the printed result of $17.7\,\mathrm{m^{3}\,h^{-1}}$ is obtained only without $\eta _{\mathrm{boiler}}$, so this edition omits that factor. The result is unchanged.

### Units (2026-12-30)

**Upright, spaced units.** Units inside formulas had been set in italics and without spaces, so that they ran together and looked like variables. They are now upright and separated by thin spaces, as described in Appendix A6 and as printed in the PDF.

**Steam table excerpts.** The column headings of Tables 5.2 and 8.1 were scrambled, and their $u$ and $h$ columns were merged. The units of $u$, $h$ and $v$ were missing from Tables 5.3 and 5.4. All were restored from the PDF.

### Broken Formulas and Corrections to the Source (2026-12-30)

**Broken formulas.** Fractions and exponents had come apart in examples 7.1, 8.1, 8.2, 8.4, 8.5 and 9.2. Example 8.2 also appeared twice, once garbled. All were restored from the PDF (pp. 189, 218–222 and 249).

**Lost answer and split headings.** The efficiency at the end of example 7.1 was missing. The headings of §5.1.3 and of three sections in chapters 7 and 8 had been split in two.

**Text set as formulas.** The Clausius quotation in §8.5.4, the caption of figure 9.18 and a sentence in §5.1 had been partly set as formulas.

**Digit grouping.** Thin spaces between groups of digits had been lost inside formulas. They follow Appendix A6 again.

**Corrections to the source.** The PDF contains these errors, which this edition corrects:

- Appendix A5, equations A5/1 to A5/6: the two units were swapped in the conversions for the inch, foot and mile.
- Appendix A5, equation A5/21: the factor was printed as $2.067\,099 \times 10^{-6}$. The inverse of equation A5/22 is $2.952\,998 \times 10^{-4}$.
- Example 7.1: $w_{3\rightarrow 4}$ is $-359\,\mathrm{kJ\,kg^{-1}}$, not $-359\,\mathrm{J\,kg^{-1}}$.
- Example 8.6: the heat is $+5139\,\mathrm{kJ}$, not $+5.139\,\mathrm{kJ}$.

### Split Examples (2026-12-30)

**Examples in several boxes.** Nineteen worked examples had been split into two or three boxes, and the later parts carried stray numbers such as "Example 2". Each example is one box again, with its diagram inside. The missing diagram of example 3.4 was restored from the PDF (p. 70).
