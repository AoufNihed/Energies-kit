---
name: energies-references
description: References for MDPI Energies manuscripts in MDPI/ACS numbered style. Citation numbers in square brackets before punctuation, numbered in order of first appearance (including figure and table captions), reference list formats for journals, books, chapters, proceedings, theses, standards and websites, and DOIs. Never invents a reference. Use when inserting citations or formatting a reference list.
---

# Energies References

Source: MDPI Energies, Instructions for Authors, https://www.mdpi.com/journal/energies/instructions (sections "References" under Back Matter and "Free Format Submission"). Last confirmed 2026-12-06. The page also links a Reference List and Citations Guide and EndNote and Zotero style files; use the MDPI style file in the user's reference manager when they have one.

## 1. In the text

- Numbers in square brackets, placed before the punctuation: "as shown in [4]." Ranges and lists: [1–3], [1,3], [2,5–7].
- With page numbers: [5] (p. 10) or [6] (pp. 101–105).
- Numbered in order of first appearance in the text, and figure legends and table captions count where they appear. The first citation in the paper is [1]; a new source always takes the next unused number.
- A citation in Supplementary Materials must also appear in the main text and in the reference list.
- Cite only works the authors have read; do not copy references from other papers.

## 2. Reference list

Listed individually at the end, in numeric order, full titles (ACS recommendation). Patterns from the instructions page:

- Journal article: Author, A.B.; Author, C.D. Title of the article. Abbrev. Journal Name Year, Volume, page range. https://doi.org/xx
- Book: Author, A.; Author, B. Book Title, 3rd ed.; Publisher: Location, Country, Year; pp. 154–196.
- Book chapter: Author, A.; Author, B. Title of the chapter. In Book Title, 2nd ed.; Editor, A., Editor, B., Eds.; Publisher: Location, Country, Year; Volume 3, pp. 154–196.
- Conference: Author, A.B.; Author, C.D. Title of Presentation. In Proceedings of the Name of the Conference, Location, Country, Date of Conference; Publisher: City, Country, Year; pagination.
- Thesis: Author, A.B. Title of Thesis. Level of Thesis, University, Location, Date of Completion.
- Website: Title of Site. Available online: URL (accessed on Day Month Year).
- Unpublished but submitted: Author, A.B. Title. Abbrev. Journal Name year, submitted / accepted / in press.

Journal names in their abbreviated form and italic, year in bold, volume in italic, as the MDPI templates and style files apply them. These are typography inside the reference list only; they do not break the no-bold rule for prose.

Standards (common in Energies papers, not given as a pattern on the page): use the website or book pattern with the organisation as author, for example "IEC 61850-8-1:2011; Communication Networks and Systems for Power Utility Automation. Part 8-1. International Electrotechnical Commission: Geneva, Switzerland, 2011." Only write the edition year the user actually cites; otherwise `[CHECK]`.

## 3. DOIs

DOIs are not mandatory at free-format submission but are highly encouraged; give them for every item that has one, as https://doi.org/ links. Do not guess a DOI. If the user's bibliography has none, leave it out or mark `[CHECK]`; the review kit's `verify_dois` tool (Energies-review-kit) can confirm DOIs against Crossref.

## 4. Never invent

- No reference enters the list unless it is in the user's bibliography, notes or a source the user gave you. Where a claim needs support you do not have, write `[CITE]` or `[CITE: kind of source]` in the text and add nothing to the list.
- Do not complete missing fields (pages, volume, year) from memory. Mark `[CHECK]`.

## 5. Renumbering workflow

1. Walk the text from the title to the end of the back matter, including figure and table captions in their positions.
2. Assign numbers in order of first appearance; reuse the number for repeat citations.
3. Rebuild the list in that order; delete entries never cited, or ask the user.
4. Run `check_references` (energies-kit MCP) to confirm: first appearances are 1, 2, 3, ... with no jumps; every cited number is listed; every listed number is cited; no duplicates.

In LaTeX, the MDPI template's own bibliography style does the numbering when `\cite{}` keys are used in order; still run the check on the compiled text or the .tex.
