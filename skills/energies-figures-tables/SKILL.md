---
name: energies-figures-tables
description: Figures, schemes, tables and equations for MDPI Energies. Resolution (preferably 600 dpi or more, PNG/JPEG/TIFF, RGB), placement after the paragraph of first citation, numbering, captions, English-only text, units and axis labels, thousands comma for numbers of five or more digits, editable tables and equations, copyright credit lines. Use when making or captioning a figure or table, or writing equations.
---

# Energies Figures, Tables and Equations

Source: MDPI Energies, Instructions for Authors, https://www.mdpi.com/journal/energies/instructions (sections "Accepted File Formats", "General Considerations", "Figures, Schemes and Tables", "Original Images Requirements"). Last confirmed 2026-12-06.

## 1. Figures and schemes

- Quality: preferably no less than 600 dpi; PNG, JPEG or TIFF. Colour in RGB at 8 bits per channel (no extra cost for colour).
- Export at the size the figure will be printed (take the text width from the template you use), so that 600 dpi holds at that size: a 15 cm wide figure at 600 dpi is about 3,550 pixels wide (15 / 2.54 × 600). Vector sources (SVG, PDF, EPS) are fine to keep; export a 600 dpi raster for Word.
- Combine sub-panels into one image; no editable parts inside the image. Label panels (a), (b), (c) and describe each in the caption.
- English text only. Correct mathematical symbols: a minus sign, not a dash; decimal points, not commas.
- No masked characters, red wavy spell-check lines or stray returns in screenshots.
- Numbers of five or more digits take a thousands comma in figures, schemes and tables (10,000), and scientific notation must be correct (1.2 × 10⁻³).
- Axis labels give the quantity and the SI unit, for example "Latency (ms)", "Frequency (Hz)". Legends readable at print size; font sizes consistent across figures.
- Prefer colour-blind-safe palettes and distinguish series by marker or line style as well as colour.

Python (matplotlib) export that meets the rule:

```python
fig.savefig("Figure_3.png", dpi=600, bbox_inches="tight")
```

## 2. Placement and numbering

- In Word, insert each figure, scheme and table in the main text after the paragraph where it is first cited. In LaTeX, keep the float close to the first citation.
- Number in order of appearance, separately per kind: Figure 1, Scheme 1, Figure 2, Table 1, and so on. Every one must be cited in the text.

## 3. Captions

- Every figure, scheme and table has a short explanatory title and a caption. Pattern: "Figure 3. [Title sentence]. [What the panels show, conditions, n, units if not on the axes]."
- Explain every special mark (*, **, #, †) in the caption.
- Define acronyms at their first use in the first figure or table, independently of the text.
- Reprinted or adapted material: decide whether permission is needed, obtain it, and add the credit line in the caption, for example "Reprinted from [n], with permission from [holder]" or "Adapted from [n] under CC BY 4.0". Do not reuse figures without this.

## 4. Tables

- Built with the Word "Table" tool (or LaTeX tabular), never pasted as an image.
- Every column has an explanatory heading, with the unit in the heading: "Delay (ms)".
- Smaller font allowed for large tables, but no smaller than 8 pt.
- Same number formatting rules as figures (decimal point, thousands comma for five or more digits, consistent decimal places within a column).
- Footnotes under the table for marks and abbreviations.

## 5. Equations

- Editable: Word Equation Editor or MathType in Word, native math in LaTeX. Never an image.
- Numbered on the right, (1), (2), ...; cited in the text as "Equation (2)" or "(2)" consistently.
- Define every symbol, with its unit, right after the equation where it first appears.
- Variables in italic, units and function names (sin, exp, max) upright, vectors and matrices as the template shows.

## 6. Images as data

The Editorial Office may ask for original, uncropped, unadjusted images. Keep the raw files. Adjustments must apply to the whole image and be described; cropped images may require the full original in the Supplementary Materials.

## 7. Checks

- `find_em_dashes_and_bold` also catches em dashes in captions.
- A quick dpi check in Python, if Pillow is available: `Image.open(p).info.get("dpi")`. The energies-kit MCP server does not inspect images.
