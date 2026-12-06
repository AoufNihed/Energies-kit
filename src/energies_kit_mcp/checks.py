"""Mechanical checks for MDPI Energies manuscripts (writing side).

Every rule comes from the MDPI Energies Instructions for Authors,
https://www.mdpi.com/journal/energies/instructions (last confirmed 2026-12-06),
except the em-dash and bold checks, which enforce this kit's house style.

Standard library only. Input is plain text, Markdown or LaTeX source.
"""

from __future__ import annotations

import re
from pathlib import Path

SOURCE_URL = "https://www.mdpi.com/journal/energies/instructions"

ABSTRACT_TARGET_WORDS = 200  # "about 200 words maximum"
KEYWORDS_MIN, KEYWORDS_MAX = 3, 10  # "Three to ten pertinent keywords"

# Back matter order for research manuscripts, as listed on the instructions page.
BACK_MATTER_ARTICLE = [
    "Supplementary Materials",
    "Author Contributions",
    "Funding",
    "Data Availability Statement",
    "Acknowledgments",
    "Conflicts of Interest",
    "References",
]
# Reviews: the page lists Author Contributions, Acknowledgments, Conflicts of Interest,
# References. DAS is mandatory for all types except a few non-research ones, and
# funding must always be disclosed, so both are kept (as required / recommended).
BACK_MATTER_REVIEW = [
    "Author Contributions",
    "Funding",
    "Data Availability Statement",
    "Acknowledgments",
    "Conflicts of Interest",
    "References",
]
OPTIONAL_BACK = {"Supplementary Materials", "Acknowledgments"}
REVIEW_RECOMMENDED = {"Funding"}

HEADING_ALIASES = {
    "Supplementary Materials": [r"supplementary materials?"],
    "Author Contributions": [r"author contributions?", r"authorcontributions"],
    "Funding": [r"funding"],
    "Data Availability Statement": [r"data availability( statement)?", r"dataavailability"],
    "Acknowledgments": [r"acknowledge?ments?"],
    "Conflicts of Interest": [r"conflicts? of interests?", r"conflictsofinterest"],
    "References": [r"references", r"bibliography"],
}

CREDIT_ROLES = [
    "Conceptualization", "Methodology", "Software", "Validation", "Formal Analysis",
    "Investigation", "Resources", "Data Curation", "Writing", "Visualization",
    "Supervision", "Project Administration", "Funding Acquisition",
]

GAP_PATTERN = re.compile(r"\[(CITE|DATA|CHECK)(?::[^\]]*)?\]")


# ---------------------------------------------------------------- helpers

def load_text(text: str | None = None, path: str | None = None) -> str:
    if text:
        return text
    if path:
        p = Path(path).expanduser()
        if p.suffix.lower() in {".docx", ".pdf", ".doc"}:
            raise ValueError(
                f"{p.suffix} files are not read by this server; pass the text, "
                "or a .md / .txt / .tex file."
            )
        return p.read_text(encoding="utf-8", errors="replace")
    raise ValueError("Give either 'text' or 'path'.")


def _strip_latex(s: str) -> str:
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\(cite|ref|eqref|label)\{[^}]*\}", "[x]", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)
    return s.replace("{", " ").replace("}", " ")


def count_words(s: str) -> int:
    s = _strip_latex(s)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,%/×–-]*", s))


def _heading_lines(text: str):
    """Yield (line_no, title) for Markdown, LaTeX or plain-text headings."""
    for i, line in enumerate(text.splitlines(), 1):
        st = line.strip()
        m = re.match(r"^#{1,6}\s+(.*)$", st)
        if m:
            yield i, m.group(1).strip()
            continue
        m = re.match(r"^\\(?:sub)*section\*?\{(.+?)\}", st)
        if m:
            yield i, m.group(1).strip()
            continue
        # MDPI LaTeX back-matter macros, e.g. \funding{...}
        m = re.match(r"^\\(authorcontributions|funding|dataavailability|acknowledgments|"
                     r"conflictsofinterest|supplementary)\{", st)
        if m:
            yield i, m.group(1)
            continue
        m = re.match(r"^(\d+(\.\d+)*\.?\s+)?([A-Z][A-Za-z &]+?)\s*:?\s*$", st)
        if m and len(st) < 60:
            yield i, m.group(3).strip()
        # Inline "Funding: ..." style (MDPI Word back matter)
        m = re.match(r"^([A-Z][A-Za-z ]{3,40}):\s+\S", st)
        if m:
            yield i, m.group(1).strip()


def _match_heading(title: str, name: str) -> bool:
    t = re.sub(r"^\d+(\.\d+)*\.?\s*", "", title).strip().lower()
    return any(re.fullmatch(p, t) for p in HEADING_ALIASES[name])


def _section_body(text: str, name_patterns: list[str]) -> tuple[int, str] | None:
    """Return (line_no, body) for a block that starts with a label like 'Abstract'."""
    lines = text.splitlines()
    pat = re.compile(r"^\s*(#{1,6}\s*)?(\\section\*?\{|\\begin\{)?(" + "|".join(name_patterns)
                     + r")\}?\s*[:.]?\s*(.*)$", re.I)
    for i, line in enumerate(lines):
        m = pat.match(line)
        if not m:
            continue
        rest = m.group(4).strip()
        body_lines = [rest] if rest else []
        for nxt in lines[i + 1:]:
            s = nxt.strip()
            if re.match(r"^(#{1,6}\s|\\section|\\end\{abstract\}|\\keyword|keywords?\s*[:.]|"
                        r"\d+\.\s+[A-Z])", s, re.I):
                break
            body_lines.append(nxt.rstrip())
        body = "\n".join(body_lines).strip()
        return i + 1, body
    return None


def _result(name, status, findings, **extra):
    out = {"check": name, "status": status, "findings": findings, "source": SOURCE_URL}
    out.update(extra)
    return out


# ---------------------------------------------------------------- checks

def check_abstract(text: str, is_abstract_only: bool = False) -> dict:
    """About 200 words maximum, one paragraph, structured but without headings."""
    if is_abstract_only:
        line_no, body = 1, text.strip()
    else:
        found = _section_body(text, [r"abstract"])
        if not found:
            return _result("abstract", "FAIL", ["No abstract found (look for a line starting "
                                                "with 'Abstract')."])
        line_no, body = found
    findings = []
    words = count_words(body)
    paragraphs = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    status = "PASS"
    if words > ABSTRACT_TARGET_WORDS:
        over = words - ABSTRACT_TARGET_WORDS
        status = "FAIL" if over > 20 else "PARTIAL"
        findings.append(f"{words} words; the limit is about {ABSTRACT_TARGET_WORDS} maximum "
                        f"({over} over).")
    if len(paragraphs) > 1:
        status = "FAIL"
        findings.append(f"{len(paragraphs)} paragraphs; the abstract must be a single paragraph.")
    heads = re.findall(r"(?:^|\n|\.\s)(Background|Purpose|Methods?|Results?|Conclusions?|"
                       r"Objectives?)\s*:", body)
    if heads:
        status = "FAIL"
        findings.append("Structured headings found (" + ", ".join(sorted(set(heads)))
                        + "); keep the structure but remove the headings.")
    if re.search(r"\[\d", body):
        findings.append("Citation numbers in the abstract; MDPI abstracts normally carry none.")
        status = "PARTIAL" if status == "PASS" else status
    if not findings:
        findings.append(f"{words} words, one paragraph, no headings.")
    return _result("abstract", status, findings, line=line_no, words=words,
                   paragraphs=len(paragraphs))


def check_keywords(text: str, is_keywords_only: bool = False) -> dict:
    """Three to ten keywords after the abstract."""
    if is_keywords_only:
        line_no, body = 1, text.strip()
    else:
        found = _section_body(text, [r"keywords?", r"\\keyword"])
        if not found:
            return _result("keywords", "FAIL", ["No 'Keywords' line found."])
        line_no, body = found
    body = re.sub(r"^\{|\}$", "", body.strip().splitlines()[0] if body.strip() else "")
    sep = ";" if ";" in body else ","
    kws = [k.strip(" .") for k in body.split(sep) if k.strip(" .")]
    findings = []
    status = "PASS"
    n = len(kws)
    if n < KEYWORDS_MIN or n > KEYWORDS_MAX:
        status = "FAIL"
        findings.append(f"{n} keywords; Energies asks for {KEYWORDS_MIN} to {KEYWORDS_MAX}.")
    if sep == "," and n > 1:
        findings.append("Keywords separated by commas; the MDPI templates use semicolons.")
        status = "PARTIAL" if status == "PASS" else status
    dup = sorted({k for k in kws if [x.lower() for x in kws].count(k.lower()) > 1})
    if dup:
        findings.append("Duplicate keywords: " + ", ".join(dup))
        status = "PARTIAL" if status == "PASS" else status
    if not findings:
        findings.append(f"{n} keywords.")
    return _result("keywords", status, findings, line=line_no, keywords=kws, count=n)


def check_back_matter(text: str, article_type: str = "article") -> dict:
    """Required back-matter sections present and in MDPI order, plus statement wording."""
    t = article_type.lower()
    expected = BACK_MATTER_REVIEW if "review" in t else BACK_MATTER_ARTICLE
    heads = list(_heading_lines(text))
    positions = {}
    for name in expected:
        for ln, title in heads:
            if _match_heading(title, name):
                positions.setdefault(name, ln)
    findings, notes, status = [], [], "PASS"
    for name in expected:
        if name in positions:
            continue
        if name in OPTIONAL_BACK:
            notes.append(f"Optional section absent: {name}.")
        elif "review" in t and name in REVIEW_RECOMMENDED:
            findings.append(f"{name} absent; funding must be disclosed, so add it "
                            "('This research received no external funding.' if none).")
            status = "PARTIAL" if status == "PASS" else status
        else:
            findings.append(f"Missing required section: {name}.")
            status = "FAIL"
    present = [n for n in expected if n in positions]
    order = sorted(present, key=lambda n: positions[n])
    if order != present:
        status = "FAIL"
        findings.append("Order differs from MDPI: found " + " > ".join(order)
                        + "; expected " + " > ".join(present) + ".")
    low = text.lower()
    # Author contributions: CRediT roles
    if "Author Contributions" in positions:
        roles = [r for r in CREDIT_ROLES if r.lower() in low]
        if len(roles) < 3:
            findings.append("Author Contributions does not look like CRediT roles "
                            "(Conceptualization; Methodology; ...).")
            status = "PARTIAL" if status == "PASS" else status
    if "Funding" in positions and not re.search(
            r"received no external funding|was funded by|funded by|grant", low):
        findings.append("Funding: use 'This research received no external funding.' or "
                        "'This research was funded by [funder], grant number [xxx].'")
        status = "PARTIAL" if status == "PASS" else status
    if re.search(r"data not shown", low):
        findings.append("'Data not shown' found; MDPI asks authors to avoid it.")
        status = "PARTIAL" if status == "PASS" else status
    if re.search(r"available (up)?on (reasonable )?request", low) and not re.search(
            r"(privacy|confidential|ethic|legal|restriction|proprietary|third part)", low):
        findings.append("'Available on request' without a stated reason for the restriction.")
        status = "PARTIAL" if status == "PASS" else status
    genai_used = re.search(r"\b(chatgpt|gpt-\d|claude|gemini|copilot|large language model|"
                           r"generative ai|genai|llm)\b", low)
    if genai_used and not re.search(r"during the preparation of this (manuscript|study)", low):
        findings.append("GenAI tool mentioned but no Acknowledgments statement "
                        "('During the preparation of this manuscript/study, the author(s) used "
                        "[tool, version] for the purposes of [...]...').")
        status = "PARTIAL" if status == "PASS" else status
    if "Conflicts of Interest" in positions and not re.search(
            r"declare no conflicts? of interest|conflicts? of interest:.*\w", low):
        findings.append("Conflicts of Interest: use 'The authors declare no conflicts of "
                        "interest.' or list each interest.")
    if not findings:
        findings.append("All required back-matter sections present in MDPI order.")
    findings += notes
    return _result("back_matter", status, findings, article_type=article_type,
                   found={k: positions[k] for k in present}, expected_order=expected)


def _expand(token: str) -> list[int]:
    nums = []
    for part in token.split(","):
        part = part.strip()
        m = re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a <= b and b - a < 200:
                nums.extend(range(a, b + 1))
        elif part.isdigit():
            nums.append(int(part))
    return nums


def _split_references(text: str) -> tuple[str, str, int | None]:
    lines = text.splitlines()
    for i in range(len(lines) - 1, -1, -1):
        st = lines[i].strip()
        if re.match(r"^(#{1,6}\s*)?(\d+\.?\s*)?(References|Bibliography)\s*:?\s*$", st, re.I) or \
                re.match(r"^\\section\*?\{References\}|^\\begin\{thebibliography\}", st):
            return "\n".join(lines[:i]), "\n".join(lines[i + 1:]), i + 1
    return text, "", None


def check_references(text: str) -> dict:
    """Numbered in order of first appearance, every cited number listed and vice versa."""
    body, refs, ref_line = _split_references(text)
    findings, status = [], "PASS"
    if ref_line is None:
        return _result("references", "FAIL", ["No 'References' heading found."])
    cited_seq = []
    for m in re.finditer(r"\[(\d+(?:\s*[–,-]\s*\d+)*)\]", body):
        cited_seq.extend(_expand(m.group(1)))
    first_order = []
    for n in cited_seq:
        if n not in first_order:
            first_order.append(n)
    listed = []
    for line in refs.splitlines():
        m = re.match(r"^\s*(?:\[(\d+)\]|(\d+)\.)\s+\S", line)
        if m:
            listed.append(int(m.group(1) or m.group(2)))
    bibitems = re.findall(r"\\bibitem\{", refs)
    if bibitems and not listed:
        listed = list(range(1, len(bibitems) + 1))
    # order of first appearance
    jumps = [f"citation no. {i} in reading order is [{n}], expected [{i}]"
             for i, n in enumerate(first_order, 1) if n != i]
    if jumps:
        status = "FAIL"
        findings.append("Not in order of first appearance: " + "; ".join(jumps[:5])
                        + (" ..." if len(jumps) > 5 else ""))
    cited_set, listed_set = set(first_order), set(listed)
    missing = sorted(cited_set - listed_set)
    uncited = sorted(listed_set - cited_set)
    dups = sorted({n for n in listed if listed.count(n) > 1})
    if missing:
        status = "FAIL"
        findings.append("Cited but not in the list: " + ", ".join(map(str, missing)))
    if uncited:
        status = "FAIL"
        findings.append("Listed but never cited: " + ", ".join(map(str, uncited)))
    if dups:
        status = "FAIL"
        findings.append("Duplicate numbers in the list: " + ", ".join(map(str, dups)))
    if listed and sorted(listed) != list(range(1, max(listed) + 1)):
        gaps = sorted(set(range(1, max(listed) + 1)) - listed_set)
        if gaps:
            findings.append("Numbers skipped in the list: " + ", ".join(map(str, gaps)))
            status = "FAIL"
    after_punct = re.findall(r"[.,;:]\s?\[\d+(?:[–,-]\d+)*\]", body)
    if after_punct:
        findings.append(f"{len(after_punct)} citation(s) placed after punctuation; MDPI puts "
                        "[n] before the punctuation.")
        status = "PARTIAL" if status == "PASS" else status
    entries = [l for l in refs.splitlines() if re.match(r"^\s*(\[\d+\]|\d+\.)\s+\S", l)]
    with_doi = sum(1 for l in entries if re.search(r"10\.\d{4,9}/\S+", l))
    if entries:
        findings.append(f"{with_doi} of {len(entries)} references carry a DOI "
                        "(encouraged when one exists).")
    if not jumps and not missing and not uncited and not dups and status == "PASS":
        findings.insert(0, f"{len(first_order)} cited, {len(listed)} listed, order OK.")
    return _result("references", status, findings, cited_in_first_order=first_order,
                   listed=listed, references_line=ref_line)


def find_em_dashes_and_bold(text: str) -> dict:
    """House style: no em dashes in prose, no bold emphasis in running text."""
    hits = []
    in_code = False
    for i, line in enumerate(text.splitlines(), 1):
        st = line.strip()
        if st.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        is_heading = bool(re.match(r"^(#{1,6}\s|\\(sub)*section)", st))
        is_table = st.startswith("|")
        for m in re.finditer("\u2014", line):
            hits.append({"line": i, "kind": "em dash", "context": line[max(0, m.start() - 30):
                                                                       m.end() + 30]})
        for m in re.finditer(r"(?<!-)---(?!-)", line):
            if re.fullmatch(r"\s*-{3,}\s*", line) or is_table:
                continue
            hits.append({"line": i, "kind": "LaTeX em dash (---)",
                         "context": line[max(0, m.start() - 30): m.end() + 30]})
        if is_heading or is_table:
            continue
        for pat, kind in [(r"\*\*[^*\n]+\*\*", "Markdown bold"),
                          (r"(?<![\w*])__[^_\n]+__(?![\w*])", "Markdown bold"),
                          (r"\\textbf\{[^}]*\}", "LaTeX \\textbf"),
                          (r"<b>[^<]*</b>|<strong>[^<]*</strong>", "HTML bold")]:
            for m in re.finditer(pat, line):
                hits.append({"line": i, "kind": kind, "context": m.group(0)[:80]})
    status = "PASS" if not hits else "FAIL"
    summary = (["No em dashes and no bold in running text."] if not hits else
               [f"{len(hits)} occurrence(s): replace em dashes with a comma, colon, parentheses "
                "or a new sentence; remove bold emphasis from prose (headings and table "
                "headers may stay bold)."])
    return {"check": "em_dashes_and_bold", "status": status, "findings": summary, "hits": hits,
            "source": "Energies-kit house style (see skills/energies-style)"}


def find_gaps(text: str) -> dict:
    """List [CITE], [DATA] and [CHECK] markers left in a draft."""
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in GAP_PATTERN.finditer(line):
            hits.append({"line": i, "marker": m.group(0),
                         "context": line.strip()[:120]})
    counts = {}
    for h in hits:
        k = h["marker"].split(":")[0].strip("[]")
        counts[k] = counts.get(k, 0) + 1
    status = "PASS" if not hits else "FAIL"
    msg = (["No gap markers left."] if not hits else
           ["Open gaps: " + ", ".join(f"{k} x{v}" for k, v in sorted(counts.items()))
            + ". The draft is not ready to submit until they are resolved."])
    return {"check": "gaps", "status": status, "findings": msg, "counts": counts, "hits": hits,
            "source": "Energies-kit drafting convention"}


CHECKLIST = {
    "common": [
        ("Front matter", "Title concise and specific; no running title; says if it is a systematic review, meta-analysis or replication."),
        ("Front matter", "Full first and last names; complete affiliations (city, zip, state/province, country); at least one corresponding author; no GenAI tool as author."),
        ("Front matter", "Abstract about 200 words maximum, one paragraph, structured without headings: background, methods, results, conclusion. Nothing absent from the main text, no exaggeration. [check_abstract]"),
        ("Front matter", "Three to ten keywords after the abstract. [check_keywords]"),
        ("Text", "Acronyms defined at first use in the abstract, the main text and the first figure or table."),
        ("Text", "SI units throughout."),
        ("Text", "No em dashes, no bold emphasis in running text (kit house style). [find_em_dashes_and_bold]"),
        ("Text", "No [CITE], [DATA] or [CHECK] markers left. [find_gaps]"),
        ("Equations", "Editable (Equation Editor, MathType or LaTeX), not pictures; numbered; symbols defined."),
        ("Figures", "Preferably no less than 600 dpi, PNG/JPEG/TIFF, RGB; sub-images combined; English text only; minus signs and decimal points."),
        ("Figures/Tables", "Inserted after the paragraph of first citation; numbered in order of appearance; every one cited."),
        ("Figures/Tables", "Short title and caption each; special marks (*, **, #) explained; thousands comma for numbers of five or more digits."),
        ("Tables", "Made with the Word Table tool or LaTeX tabular; every column headed; font not below 8 pt."),
        ("Figures/Tables", "Reprinted or adapted material has permission and a credit line in the caption."),
        ("References", "Numbered in order of first appearance (captions included); [n] in square brackets before punctuation; full titles; DOIs where available. [check_references]"),
        ("Back matter", "Author Contributions in CRediT roles with initials; all authors meet authorship criteria."),
        ("Back matter", "Funding: 'This research received no external funding' or funder + grant number; APC funding stated."),
        ("Back matter", "Data Availability Statement present and matching the real situation; no 'data not shown'."),
        ("Back matter", "Acknowledgments: GenAI statement with tool, version and purpose if GenAI was used beyond grammar, spelling, punctuation or formatting."),
        ("Back matter", "Conflicts of Interest statement; funder role declared."),
        ("Submission", "Prepared in the MDPI Word or LaTeX template (free format allowed at first submission, journal format at revision); Word as one file, LaTeX as one ZIP that recompiles; all files under 120 MB in total."),
        ("Submission", "Cover letter: significance, context against existing work, fit to scope; prior MDPI submissions acknowledged."),
        ("Submission", "Three suggested reviewers with the right expertise, entered in the submission system."),
    ],
    "article": [
        ("Structure", "Abstract, Keywords, Introduction, Materials and Methods, Results, Discussion, Conclusions (optional)."),
        ("Methods", "Replicable detail; software name and version; code availability; preregistration codes; GenAI use described here if beyond superficial editing."),
        ("Discussion", "Results interpreted against previous studies and hypotheses; limitations stated; future directions."),
        ("Back matter", "Order: Supplementary Materials, Author Contributions, Funding, Data Availability Statement, Acknowledgments, Conflicts of Interest, References. [check_back_matter]"),
    ],
    "review": [
        ("Structure", "Abstract, Keywords, Introduction, logically organised review sections, Discussion, Conclusions, Future Directions."),
        ("Content", "Critical and constructive; identifies gaps; gives recommendations for future research; no new unpublished data."),
        ("Back matter", "Author Contributions, Acknowledgments, Conflicts of Interest, References; keep Funding and Data Availability Statement too. [check_back_matter]"),
    ],
    "systematic review": [
        ("PRISMA", "Follows PRISMA (PRISMA-ScR for scoping reviews); checklist uploaded as Supplementary Materials; flow diagram in the main text or Supplementary Materials."),
        ("PRISMA", "Methods states that PRISMA was followed and gives the protocol registration (e.g., OSF, Inplasy) if available; registration before data extraction is encouraged."),
    ],
}


def energies_checklist(article_type: str = "article") -> dict:
    t = article_type.lower()
    items = list(CHECKLIST["common"])
    if "systematic" in t or "scoping" in t:
        items += CHECKLIST["review"] + CHECKLIST["systematic review"]
    elif "review" in t:
        items += CHECKLIST["review"]
    else:
        items += CHECKLIST["article"]
    md = ["| # | Group | Item |", "|---|---|---|"]
    md += [f"| {i} | {g} | {x} |" for i, (g, x) in enumerate(items, 1)]
    return {"check": "checklist", "article_type": article_type, "items": len(items),
            "markdown": "\n".join(md), "source": SOURCE_URL,
            "note": "Items with a tool name in brackets can be checked by this server; the rest "
                    "need a human. Confirm rules on the instructions page before submitting."}


def check_all(text: str, article_type: str = "article") -> dict:
    results = [
        check_abstract(text), check_keywords(text), check_back_matter(text, article_type),
        check_references(text), find_em_dashes_and_bold(text), find_gaps(text),
    ]
    table = ["| Check | Status | Main finding |", "|---|---|---|"]
    for r in results:
        table.append(f"| {r['check']} | {r['status']} | {r['findings'][0]} |")
    return {"summary": "\n".join(table), "results": results}
