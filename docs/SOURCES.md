# Rule sources

Every journal rule in the skills and checks comes from the MDPI Energies Instructions for Authors, https://www.mdpi.com/journal/energies/instructions. MDPI changes the page; each rule carries the date it was last read there.

| Rule | Section of the instructions page | Used in | Last confirmed |
|---|---|---|---|
| Article: Abstract, Keywords, Introduction, Materials and Methods, Results, Discussion, Conclusions (optional) | Types of Publications | energies-structure, `energies_checklist` | 2026-12-06 |
| Review structure; scoping review follows PRISMA-ScR, checklist as supplementary, protocol registration encouraged | Types of Publications | energies-structure | 2026-12-06 |
| Abstract about 200 words maximum, one paragraph, structured without headings | Front Matter | `check_abstract` | 2026-12-06 |
| Three to ten keywords | Front Matter | `check_keywords` | 2026-12-06 |
| Back matter order: Supplementary Materials, Author Contributions, Funding, Data Availability Statement, Acknowledgments, Conflicts of Interest, References | Manuscript Preparation, General Considerations | `check_back_matter` | 2026-12-06 |
| CRediT role statement, funding sentences, GenAI acknowledgment wording, no-conflict sentence | Back Matter | energies-structure, `check_back_matter` | 2026-12-06 |
| DAS mandatory except Book Review, Editorial, Obituary, Correction, Retraction, Expression of Concern | Back Matter | `check_back_matter` | 2026-12-06 |
| GenAI use described in Methods; not listed as author | Front Matter, Research Manuscript Sections | energies-write, energies-structure | 2026-12-06 |
| References numbered by first appearance (captions included), [n] before punctuation, ACS full titles | Back Matter, References | `check_references` | 2026-12-06 |
| Figures preferably no less than 600 dpi, PNG/JPEG/TIFF, RGB 8-bit | Figures, Schemes and Tables | energies-figures-tables | 2026-12-06 |
| Thousands comma for numbers of five or more digits; decimal points; minus not dash | Figures, Schemes and Tables | energies-figures-tables, energies-style | 2026-12-06 |
| Tables with Word Table tool, headed columns, font not below 8 pt | Figures, Schemes and Tables | energies-figures-tables | 2026-12-06 |
| Equations editable, not pictures | General Considerations | energies-figures-tables | 2026-12-06 |
| Acronyms defined in abstract, main text and first figure or table; SI units | General Considerations | energies-style | 2026-12-06 |
| Templates for journal submission only, not to be posted on other websites | Accepted File Formats | templates/README.md | 2026-12-06 |
| Total files under 120 MB; Word as one file; LaTeX as one recompilable ZIP | Accepted File Formats | `energies_checklist` | 2026-12-06 |

House style (not an MDPI rule): no em dashes, no bold emphasis in running text, `[CITE]` / `[DATA]` / `[CHECK]` gap markers. Enforced by `find_em_dashes_and_bold` and `find_gaps`.

MDPI's site refuses most automated fetchers, so read the page in a browser. When you confirm or change a rule, update the date here and open a pull request.
