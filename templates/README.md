# Templates

| Folder | In this repo | Official MDPI file (not included) |
|---|---|---|
| `latex/` | `energies-skeleton.tex`: section order and back matter, compiles with the standard `article` class | `MDPI_template_ACS.zip` |
| `word/` | `energies-skeleton.docx` (built by `build_skeleton_docx.py`): section order with guidance in grey | `energies-template.dot` |

## Why the MDPI files are not here

The Energies Instructions for Authors (https://www.mdpi.com/journal/energies/instructions, section "Accepted File Formats", read on 2026-12-06) says the templates are meant only for submitting to the journal and may not be posted on preprint servers or other websites. A public GitHub repository is another website, so this kit links to them instead of copying them.

## Get the official templates

```
python -I scripts/fetch_mdpi_templates.py
```

This saves them to `templates/word/mdpi/` and `templates/latex/mdpi/`, which `.gitignore` keeps out of git. If MDPI blocks the download, the script prints the links:

- Word: https://www.mdpi.com/files/word-templates/energies-template.dot
- LaTeX: https://res.mdpi.com/data/MDPI_template_ACS.zip (help page: https://www.mdpi.com/authors/latex)
- Overleaf: the instructions page links an MDPI article template in the Overleaf (writeLaTeX) gallery.

## How to use the skeletons

1. Draft in the skeleton (or straight in the MDPI file if you already have it).
2. Run the checks: ask Claude to run `check_all` on your draft through the MCP server (export Word to .txt or .md first; the server reads .md, .txt and .tex).
3. Move the text into the MDPI template before submission. Word: one file, figures after the paragraph that first cites them. LaTeX: one ZIP with all sources and images so the Editorial Office can recompile.

The skeletons are released under this repository's MIT licence. MDPI's templates stay under MDPI's terms.
