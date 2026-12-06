<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/intro-dark.svg">
  <img src="docs/assets/intro-light.svg" alt="Notes, data, results, references, figures and statements flow into one output: Manuscript" width="100%">
</picture>

# Energies Kit

**Every section. One writing flow.**

Claude skills, an MCP server and templates to write manuscripts for **MDPI _Energies_**, from outline to back matter. The companion of [Energies Review Kit](https://github.com/AoufNihed/Energies-review-kit), which reviews them.

[Quick start](#quick-start) · [What's inside](#whats-inside) · [Install](#install) · [Usage](#usage) · [Tools](#mcp-tools) · [Templates](#templates)

![License: MIT](https://img.shields.io/badge/license-MIT-0E1A3A) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-8A94A6) ![MCP](https://img.shields.io/badge/MCP-server-0E1A3A) ![No dependencies](https://img.shields.io/badge/dependencies-none-8A94A6)

</div>

---

## Quick start

1. In Claude Code, add the plugin:

   ```
   /plugin marketplace add AoufNihed/Energies-kit
   /plugin install energies-kit@energies-kit
   ```

2. Ask Claude:

   > Draft the Methods and Results of my Energies Article from `results/` and `notes.md`.

You get each section as text ready for the MDPI template, written in plain academic prose, with every missing reference or number left as a visible `[CITE]` or `[DATA]` instead of being made up.

## What's inside

| Part | What it does |
|---|---|
| `skills/energies-write` | Orchestrator: intake, outline, then drafts Methods, Results, Discussion, Introduction, Conclusions, Abstract and back matter in that order, and runs the checks |
| `skills/energies-structure` | Sections per article type (Article, Review, Systematic and Scoping Review), front matter, abstract of about 200 words in one paragraph, 3 to 10 keywords, back matter in MDPI order with the standard statements |
| `skills/energies-style` | Humanised academic prose, claims matched to evidence, no em dashes, no bold in running text, never invent references or numbers |
| `skills/energies-references` | MDPI/ACS numbered style, order of first appearance, reference formats, DOIs |
| `skills/energies-figures-tables` | 600 dpi figures, captions, units, thousands comma, editable tables and equations |
| MCP server (`src/energies_kit_mcp`) | The mechanical checks, so Claude reports line numbers instead of guessing. Standard library only |
| `templates/` | LaTeX and Word skeletons in MDPI section order, plus a script that fetches the official MDPI templates |

> The kit drafts from your material and checks form. The science, the numbers and the references stay yours.

Every rule is taken from the [Energies Instructions for Authors](https://www.mdpi.com/journal/energies/instructions) and dated in [docs/SOURCES.md](docs/SOURCES.md).

## Install

You need Python 3.10 or newer. The server has no dependencies, so there is nothing else to install.

### A. Claude Code plugin (skills + MCP server together)

```
/plugin marketplace add AoufNihed/Energies-kit
/plugin install energies-kit@energies-kit
```

For a local copy, use the folder path instead: `/plugin marketplace add C:/path/to/Energies-kit`.

### B. MCP server only (Claude Desktop, Claude Code, Cursor, any MCP client)

Clone the repository, then register the server.

Claude Code:

```
claude mcp add energies-kit -- python -I C:/path/to/Energies-kit/src/energies_kit_mcp/server.py
```

With [uv](https://docs.astral.sh/uv/) you can skip the clone:

```
claude mcp add energies-kit -- uvx --from git+https://github.com/AoufNihed/Energies-kit energies-kit-mcp
```

Claude Desktop: add this to `claude_desktop_config.json` (Settings → Developer → Edit Config), then restart Claude Desktop:

```json
{
  "mcpServers": {
    "energies-kit": {
      "command": "python",
      "args": ["-I", "C:/path/to/Energies-kit/src/energies_kit_mcp/server.py"]
    }
  }
}
```

### C. Skills only

Claude Code: copy the folders under `skills/` into `~/.claude/skills/` (or `.claude/skills/` in your paper's project). On claude.ai or in Claude Desktop, zip each folder under `skills/` and upload it under Settings → Capabilities → Skills.

## Usage

> Outline an Energies Review on IEC 61850 GOOSE security from my Zotero export `refs.bib`.

> Write the Discussion from `results/table3.csv`. Compare with the papers in `refs.bib` only.

> Write the abstract and keywords, then run the Energies checks on `draft.md`.

> Fill the back matter: two authors, no funding, data on Zenodo, ChatGPT used for language editing only.

> Renumber my references in order of first appearance and tell me which ones are never cited.

A test run on the sample draft in `tests/fixtures/` (`python -I tests/smoke_mcp.py`):

```
| Check | Status | Main finding |
|---|---|---|
| abstract | FAIL | Structured headings found (Background, Conclusions, Methods, Results); keep the structure but remove the headings. |
| keywords | PARTIAL | Keywords separated by commas; the MDPI templates use semicolons. |
| back_matter | FAIL | Order differs from MDPI: found Author Contributions > Funding > Conflicts of Interest > Data Availability Statement > References; expected Author Contributions > Funding > Data Availability Statement > Conflicts of Interest > References. |
| references | FAIL | Not in order of first appearance: citation no. 2 in reading order is [3], expected [2]; citation no. 3 in reading order is [2], expected [3] |
| em_dashes_and_bold | FAIL | 2 occurrence(s): replace em dashes with a comma, colon, parentheses or a new sentence; remove bold emphasis from prose (headings and table headers may stay bold). |
| gaps | FAIL | Open gaps: CHECK x1, CITE x1, DATA x2. The draft is not ready to submit until they are resolved. |
```

## MCP tools

Each tool takes `text` or `path` (a `.md`, `.txt` or `.tex` file) and returns a status (PASS / PARTIAL / FAIL), findings and line numbers.

| Tool | Purpose |
|---|---|
| `check_abstract(text \| path, abstract_only)` | Words against about 200 maximum, one paragraph, no structured headings, no citations |
| `check_keywords(text \| path, keywords_only)` | 3 to 10 keywords, semicolons, duplicates |
| `check_back_matter(text \| path, article_type)` | Required sections present and in MDPI order; CRediT roles; funding, data, GenAI and conflict statements |
| `check_references(text \| path)` | Order of first appearance, cited but not listed, listed but not cited, duplicates, `[n]` before punctuation, DOI count |
| `find_em_dashes_and_bold(text \| path)` | Em dashes (and LaTeX `---`) and bold emphasis in running text |
| `find_gaps(text \| path)` | Every `[CITE]`, `[DATA]` and `[CHECK]` left in the draft |
| `check_all(text \| path, article_type)` | All of the above as one table |
| `energies_checklist(article_type)` | The writing checklist for Article, Review, Systematic or Scoping Review |

The server reads text only. For a Word draft, save it as plain text or Markdown first.

## Templates

| Folder | In this repo | Official MDPI file |
|---|---|---|
| `templates/latex/` | `energies-skeleton.tex` (standard `article` class, MDPI section order) | `MDPI_template_ACS.zip`, fetched, not included |
| `templates/word/` | `energies-skeleton.docx` and the script that builds it | `energies-template.dot`, fetched, not included |

MDPI's instructions page says its templates are for submission to the journal only and may not be posted on other websites, so this repository does not copy them. Fetch them locally:

```
python -I scripts/fetch_mdpi_templates.py
```

Details and manual links: [templates/README.md](templates/README.md).

<details>
<summary><b>Develop</b></summary>

```
python -I -m unittest discover -s tests -v
python -I tests/smoke_mcp.py      # starts the server over stdio and calls its tools
python -I templates/word/build_skeleton_docx.py
```

```
.claude-plugin/        plugin + marketplace manifests
.mcp.json              starts the MCP server when installed as a plugin
skills/                the five SKILL.md files
src/energies_kit_mcp/
  checks.py            every check (one function each) and the checklist
  server.py            stdio MCP server (JSON-RPC, standard library)
templates/             LaTeX and Word skeletons
scripts/               fetch_mdpi_templates.py
tests/                 unit tests, sample draft, MCP smoke test
docs/                  rule sources with dates, README visual and its build script
```

</details>

## Disclaimer

This kit is not affiliated with or endorsed by MDPI. The rules summarise MDPI's public author instructions; always confirm them on the journal's own pages before you submit. The skills draft from the material you give them and mark what is missing; you remain responsible for every claim, number and reference in your manuscript, and for declaring any GenAI use as the journal requires. The MCP server runs locally and contacts no network service; only `scripts/fetch_mdpi_templates.py` downloads, and only from MDPI.

Licensed under [MIT](LICENSE).

---

<div align="center">

Built by **Nihed Aouf**, Doctoral Researcher @ INLEC, Algeria.

[Portfolio](https://nihed-aouf.vercel.app) · [Ordiq](https://ordiq.online) · [LinkedIn](https://www.linkedin.com/in/nihed-aouf/) · [GitHub](https://github.com/AoufNihed)

</div>
