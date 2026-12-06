---
name: energies-write
description: Orchestrator for writing an MDPI Energies manuscript (Article, Review or Systematic/Scoping Review) section by section. Plans the paper, drafts each section with the structure, style, references and figures skills, then runs the MCP checks before handing over. Use when the user asks to draft, outline or finish a paper for Energies.
---

# Energies Write (orchestrator)

Source for every journal rule used here: MDPI Energies, Instructions for Authors, https://www.mdpi.com/journal/energies/instructions (last confirmed 2026-12-06). MDPI updates that page; if a rule below looks outdated, re-read the page in a browser before relying on it.

This skill drafts. It does not invent. Every factual claim, number and reference comes from the user's material (notes, data, results files, bibliography, earlier drafts). When something is missing, write a visible gap marker and keep going:

- `[CITE]` a claim that needs a reference the user has not supplied
- `[CITE: what kind]` the same, with a hint, for example `[CITE: IEC 61850-8-1 standard]`
- `[DATA]` a number, result or detail that must come from the user's experiments
- `[CHECK]` something the user stated that you could not verify from the material

## Sub-skills

| Skill | Use it for |
|---|---|
| `energies-structure` | Which sections the article type needs, front matter, abstract, keywords, back matter order and wording |
| `energies-style` | Humanised academic prose, claim strength, no em dashes, no bold in running text |
| `energies-references` | MDPI/ACS numbered references, order of first appearance, DOIs |
| `energies-figures-tables` | Figures (600 dpi), tables, captions, units, numbers, editable equations |

If the `energies-kit` MCP server is connected, use its tools for the mechanical checks (word counts, numbering, back matter, dashes). If it is not, apply the same rules by reading the text.

## Workflow

1. Intake. Ask for, or find in the files the user points to:
   - article type: Article, Review, Systematic Review or Scoping Review (the last two are submitted as Review and follow PRISMA)
   - working title and the one-sentence contribution
   - the material: results tables, figures, logs, code, bibliography file (BibTeX, RIS, Zotero export), notes
   - output format: Word (MDPI Word style) or LaTeX
   - target length if the user has one (the instructions page sets no word limit for Articles; do not invent one)
   Do not start drafting a section whose evidence is missing; draft the ones you can and list the rest.

2. Outline. Produce the section list for the article type from `energies-structure`, with two to four bullet points per section saying what goes there and which file or result supports it. Show the outline to the user before long drafting.

3. Draft section by section, in this order, because later sections depend on earlier ones:
   1. Materials and Methods (what was actually done, software name and version, code availability, GenAI use if any beyond grammar and spelling)
   2. Results (only what the data show, with figure and table callouts)
   3. Discussion (interpretation against earlier studies, limitations, future work; may be merged with Results)
   4. Introduction (context, gap, aim, contributions, last paragraph says what the paper found)
   5. Conclusions (optional for Articles; short, no new results)
   6. Abstract (written last, about 200 words, one paragraph) and keywords (3 to 10)
   7. Back matter in MDPI order
   For a Review, replace steps 1 to 3 with the logically organised review sections, then Discussion, Conclusions and Future Directions. For a systematic or scoping review, Methods states PRISMA (or PRISMA-ScR) and the protocol registration if any.

4. After each section, apply `energies-style`, then hand the section to the user with its gap markers listed at the end.

5. Final pass, with the MCP tools when available:
   - `check_abstract` and `check_keywords`
   - `check_back_matter` with the article type
   - `check_references` on the whole manuscript
   - `find_em_dashes_and_bold`
   - `find_gaps` to list every remaining `[CITE]`, `[DATA]`, `[CHECK]`
   - `energies_checklist` and walk the items that need a human
   Report results as a short fix list. Do not declare the manuscript ready while any gap marker remains.

## Hard rules

- Never fabricate references, DOIs, authors, years, numbers, p-values, dataset sizes or results. A plausible-looking reference you have not seen in the user's material is a fabrication.
- Never upgrade claim strength beyond the evidence (see `energies-style`).
- Do not list GenAI tools as authors. If the user used GenAI beyond grammar, spelling, punctuation or formatting, the instructions page asks for a description in Materials and Methods and a statement in Acknowledgments (wording in `energies-structure`).
- Keep the user's terminology, symbols and variable names consistent across sections; keep a running list of acronyms and define each at first use in the abstract, the main text and the first figure or table.
- Prefer the user's own earlier wording when it is correct; edit rather than rewrite.

## Output

Deliver each section as plain text ready to paste into the MDPI Word template, or as LaTeX if the user asked for LaTeX. Templates in this kit: `templates/word/` and `templates/latex/`.
