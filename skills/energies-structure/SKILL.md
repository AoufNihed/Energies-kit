---
name: energies-structure
description: Section structure for MDPI Energies manuscripts. Gives the required sections per article type (Article, Review, Systematic or Scoping Review), the front matter rules (title, authors, abstract of about 200 words in one paragraph, 3 to 10 keywords) and the back matter in MDPI order with the standard statements (CRediT Author Contributions, Funding, Data Availability, Acknowledgments with the GenAI statement, Conflicts of Interest).
---

# Energies Structure

Source: MDPI Energies, Instructions for Authors, https://www.mdpi.com/journal/energies/instructions (sections "Types of Publications", "Free Format Submission", "Manuscript Preparation", "Front Matter", "Research Manuscript Sections", "Back Matter"). Data Availability wordings: "MDPI Research Data Policies" on the same page and https://www.mdpi.com/ethics. Last confirmed 2026-12-06.

## 1. Sections per article type

Article (original research). Abstract, Keywords, Introduction, Materials and Methods, Results, Discussion, Conclusions (optional). Patents is optional when patents result from the work. Discussion may be combined with Results.

Review. Abstract, Keywords, Introduction, logically organised review sections and subsections, Discussion, Conclusions, Future Directions. A review is critical and constructive, identifies gaps and gives recommendations for future research. No new, unpublished data.

Scoping Review. Submitted as a Review, same structure. Follows the PRISMA extension for scoping reviews (PRISMA-ScR); the checklist goes in as Supplementary Materials; the flow diagram goes in the main text or the Supplementary Materials. Methods states that PRISMA was followed and gives the protocol registration (for example OSF or Inplasy) if there is one. Registration before data extraction is strongly encouraged.

Systematic Review. Treat like the scoping review with the main PRISMA statement and checklist. Say so in the title (the instructions ask the title to identify a systematic review or meta-analysis).

Free format is accepted at first submission, but the required sections must still be there (author information, abstract, keywords, introduction, methods, results, conclusions, figures and tables with captions, funding, author contributions, conflicts of interest and other ethics statements). At revision the manuscript must follow the journal format, so it is simpler to write in the template from the start.

## 2. Front matter

Order: Title, Author list, Affiliations, Abstract, Keywords.

- Title: concise, specific, relevant. No running title or short title. States if the work is a systematic review, meta-analysis or replication study.
- Authors: full first and last names, middle initials optional. Affiliations in full (city, zip code, state or province, country). At least one corresponding author. Equal contribution is marked with † and the sentence "These authors contributed equally to this work", and is reflected in Author Contributions. GenAI tools and LLMs cannot be authors.
- Abstract: about 200 words maximum, one paragraph, structured without headings, in this order:
  1. background: the question in a broad context and the purpose of the study
  2. methods: the main methods, with any preregistration number
  3. results: the main findings
  4. conclusion: the main conclusions or interpretations
  The abstract must not contain results that are not in the main text and must not exaggerate. Define acronyms at first use inside the abstract. Write it last.
- Keywords: three to ten, placed after the abstract, specific to the article yet common in the field. In the MDPI templates they are separated by semicolons.
- Graphical abstract (optional): original artwork, not a copy of a body figure, PNG, JPEG or TIFF, at least 560 × 1100 pixels (height × width), no "Graphical Abstract" heading inside the image.

## 3. Body sections (Article)

- Introduction: broad context and why it matters; purpose and significance; hypotheses if any; careful review of the state of the field with key publications; diverging views where they exist; end with the main aim and the main conclusions. Readable by scientists outside the topic.
- Materials and Methods: enough detail to replicate. Cite established methods, describe new ones in full. Give software name and version and say whether the code is available. Include preregistration codes. If GenAI was used beyond superficial editing (grammar, spelling, punctuation, formatting), describe how here.
- Results: concise and precise description of the results, their interpretation and the conclusions they support.
- Discussion: results against previous studies and the working hypotheses, implications in the broadest context the evidence allows, limitations, future directions.
- Conclusions: optional; useful when the discussion is long.

## 4. Back matter, in this order

Research articles: Supplementary Materials, Author Contributions, Funding, Data Availability Statement, Acknowledgments, Conflicts of Interest, References. Abbreviations and Appendices, if used, sit between Conflicts of Interest and References in the MDPI templates; check the template you downloaded.

Reviews: the instructions page lists Author Contributions, Acknowledgments, Conflicts of Interest, References. The Data Availability Statement is still mandatory for every article type except Book Review, Editorial, Obituary, Correction, Retraction and Expression of Concern, and funding must always be disclosed, so keep Funding and Data Availability in reviews too.

Standard statements (fill the brackets, never invent the content):

- Supplementary Materials: describe each item published online with the paper and name it as "Figure S1: [title]", "Table S1: [title]", and so on. The MDPI templates carry a lead-in sentence for the download link; keep the one in the template you use.
- Author Contributions (CRediT), with initials, in the instructions' pattern: "Conceptualization, X.X. and Y.Y.; Methodology, X.X.; Software, X.X.; Validation, X.X., Y.Y. and Z.Z.; Formal Analysis, X.X.; Investigation, X.X.; Resources, X.X.; Data Curation, X.X.; Writing – Original Draft Preparation, X.X.; Writing – Review & Editing, X.X.; Visualization, X.X.; Supervision, X.X.; Project Administration, X.X.; Funding Acquisition, Y.Y." The MDPI templates follow it with a sentence stating that all authors have read and agreed to the published version; keep it. Use only the roles each author really had; ask the user for them. Every author must meet the authorship criteria (substantial contribution, approval of the version, accountability).
- Funding: "This research received no external funding." or "This research was funded by [name of funder], grant number [xxx]." Use the funder's standard name (Crossref Funder Registry) and state any funds received to cover publication costs.
- Data Availability Statement: pick the wording that matches the real situation, for example
  - public repository: "The original data presented in the study are openly available in [repository] at [DOI/URL]."
  - data in the paper: "The original contributions presented in this study are included in the article/supplementary material. Further inquiries can be directed to the corresponding author."
  - restricted data: state the restriction and its reason (privacy, legal, ethical, third party). Avoid "data not shown" and avoid "available on request" without a reason.
- Acknowledgments: support not covered by contributions or funding (administrative, technical, materials). GenAI statement when GenAI was used for text, data, graphics, study design, or data collection, analysis or interpretation: "During the preparation of this manuscript/study, the author(s) used [tool name, version information] for the purposes of [description of use]. The authors have reviewed and edited the output and take full responsibility for the content of this publication."
- Conflicts of Interest: "The authors declare no conflicts of interest." Otherwise list each interest. When there is a funder: either describe its role in the choice of project, design, data collection, analysis, interpretation, writing or the decision to publish, or, if it had none, state "The sponsors had no role in the design, execution, interpretation, or writing of the study." Energies does not publish studies funded partly or fully by the tobacco industry.
- Institutional Review Board Statement and Informed Consent Statement: only when the work involves humans or animals. Most power-system papers write "Not applicable." Ask the user.
- References: see `energies-references`.

## 5. Checks

With the `energies-kit` MCP server: `check_abstract`, `check_keywords`, `check_back_matter(article_type)`. Without it, count the abstract words yourself and compare the heading order with section 4.
