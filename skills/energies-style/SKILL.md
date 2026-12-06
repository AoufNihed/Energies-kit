---
name: energies-style
description: Writing style for MDPI Energies manuscripts. Humanised academic prose in MDPI Word style, no em dashes, no bold emphasis in running text, claims matched to evidence, acronyms and SI units handled as the journal asks, and a strict rule never to invent references or numbers (gaps marked [CITE] / [DATA]). Use when drafting or editing any section.
---

# Energies Style

Journal rules here (acronyms, SI units, GenAI disclosure, objective abstract) come from MDPI Energies, Instructions for Authors, https://www.mdpi.com/journal/energies/instructions (sections "General Considerations", "Front Matter", "Research Manuscript Sections"; last confirmed 2026-12-06). The prose conventions (no em dashes, no bold emphasis, humanised tone) are this kit's house style, chosen to match how MDPI copy-edits papers; they are not quoted from MDPI.

## 1. Voice

- Plain, precise academic English. Short to medium sentences; vary length. One idea per sentence where possible.
- First person plural is fine ("we propose", "we measured"). Keep tense consistent: past tense for what was done and found, present tense for what is generally true and for what figures and tables show.
- Paragraphs open with the point, then the support. No paragraph that only announces what the next one will do.
- Write for an engineer outside the subfield (the instructions ask the Introduction to be readable by scientists outside the topic).

## 2. Remove the usual machine tells

Cut or rewrite on sight:

- significance inflation: "crucial", "pivotal", "paramount", "groundbreaking", "revolutionary", "unprecedented", "plays a vital role", "in today's rapidly evolving landscape"
- filler and signposting: "It is worth noting that", "It is important to highlight", "In this section, we will", "delve into", "shed light on", "a myriad of", "navigate the complexities"
- reflexive hedging stacked on hedging ("may potentially suggest")
- lists of three adjectives or three clauses used as rhythm rather than content
- summary sentences that repeat the previous paragraph

## 3. Punctuation and emphasis

- No em dashes (—) in prose. Use a comma, a colon, parentheses or two sentences. In LaTeX, never `---`.
- En dashes stay where MDPI uses them: numeric ranges (10–20 kV, [1–3], pp. 101–105) and the CRediT role names.
- No bold or italic used for emphasis in running text. Bold belongs to headings and table headers only; italics to variables, species names and journal names in references.
- Decimal point, never decimal comma. Numbers with five or more digits take a thousands comma (12,500; 1,000,000) in text, figures and tables. Four-digit numbers stay plain (4096).
- A space between number and unit (50 Hz, 3.2 ms), except % and degree signs per the template.

## 4. Claims matched to evidence

For every claim, ask what supports it and size the verb accordingly:

| Evidence in the paper | Verbs that fit |
|---|---|
| Measured or proved here, with the number shown | shows, reduces by [value], achieves |
| One dataset, one testbed, one simulation setup | on [dataset/testbed], indicates, suggests |
| Literature only | is reported in [n], has been studied [n] |
| Nothing yet | do not write it, or mark `[CITE]` / `[DATA]` |

- Every comparison names the baseline and the conditions.
- State limitations in the Discussion plainly; do not bury them.
- The abstract and conclusions claim nothing that the Results do not show.

## 5. Never invent

- No reference, DOI, author, year, standard number, dataset size, metric, p-value or percentage that is not in the user's material.
- Mark the gap instead: `[CITE]`, `[CITE: hint]`, `[DATA]`, `[CHECK]`. A visible gap is fine in a draft; an invented fact is not.
- If the user gives a number without its source, keep it and add `[CHECK]` once.

## 6. Journal-specific text rules

- Acronyms: define at first use, written-out form then acronym in parentheses, separately in the abstract, the main text and the first figure or table. Then use only the acronym.
- SI units throughout; convert imperial or US customary units.
- Equations editable (Word Equation Editor or MathType, or LaTeX), numbered, every symbol defined right after its first equation.
- Software named with version; say whether code is available.
- GenAI used beyond grammar, spelling, punctuation or formatting is described in Materials and Methods and declared in Acknowledgments (wording in `energies-structure`).
- References in the text as [1], [1–3] or [1,3], placed before the punctuation (see `energies-references`).

## 7. Self-check before handing over

With the `energies-kit` MCP server: `find_em_dashes_and_bold` and `find_gaps`. Then reread once for claim strength (section 4) and for the phrases in section 2.
