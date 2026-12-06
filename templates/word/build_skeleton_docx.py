"""Build templates/word/energies-skeleton.docx with the standard library only.

The output is a plain Word document that lists the MDPI Energies sections in
order with short guidance. It is NOT the MDPI Word template: for submission,
paste your text into MDPI's energies-template.dot (see ../README.md).

Run from the repo root:  python -I templates/word/build_skeleton_docx.py
"""

import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent / "energies-skeleton.docx"

# (style, text). Styles: Title, Heading1, Heading2, Normal, Guide (grey italic hint)
CONTENT = [
    ("Title", "Title: concise, specific, no running title"),
    ("Normal", "Firstname Lastname 1 and Firstname Lastname 2,*"),
    ("Normal", "1 Department, Institution, City, Zip code, Country"),
    ("Normal", "2 Department, Institution, City, Zip code, Country"),
    ("Normal", "* Correspondence: [corresponding author e-mail]"),
    ("Heading2", "Abstract"),
    ("Guide", "About 200 words maximum, one paragraph, no headings: background and purpose; "
              "methods; main results; main conclusion. Write it last."),
    ("Normal", "Abstract text."),
    ("Heading2", "Keywords"),
    ("Guide", "Three to ten keywords, separated by semicolons."),
    ("Normal", "keyword one; keyword two; keyword three"),
    ("Heading1", "1. Introduction"),
    ("Guide", "Context and importance; state of the field with key references; gap; aim and "
              "contributions; main findings in the last lines."),
    ("Heading1", "2. Materials and Methods"),
    ("Guide", "Replicable detail; software name and version; code availability; GenAI use "
              "beyond grammar and spelling described here."),
    ("Heading1", "3. Results"),
    ("Guide", "Only what the data show. Insert each figure and table after the paragraph that "
              "first cites it. Figures preferably 600 dpi or more. Tables built with the Word "
              "Table tool. Equations with the Equation Editor or MathType."),
    ("Heading1", "4. Discussion"),
    ("Guide", "Results against previous studies; limitations; future directions. May be "
              "merged with Results."),
    ("Heading1", "5. Conclusions"),
    ("Guide", "Optional for Articles. No new results."),
    ("Heading2", "Supplementary Materials"),
    ("Guide", "Figure S1: title; Table S1: title. Delete if there is none."),
    ("Heading2", "Author Contributions"),
    ("Normal", "Conceptualization, X.X. and Y.Y.; Methodology, X.X.; Software, X.X.; "
               "Validation, X.X.; Formal Analysis, X.X.; Investigation, X.X.; Resources, X.X.; "
               "Data Curation, X.X.; Writing – Original Draft Preparation, X.X.; "
               "Writing – Review & Editing, X.X.; Visualization, X.X.; Supervision, X.X.; "
               "Project Administration, X.X.; Funding Acquisition, Y.Y."),
    ("Heading2", "Funding"),
    ("Normal", "This research received no external funding."),
    ("Guide", "Or: This research was funded by [name of funder], grant number [xxx]."),
    ("Heading2", "Data Availability Statement"),
    ("Guide", "Choose the MDPI wording that matches your case. Avoid 'data not shown'."),
    ("Normal", "[DATA]"),
    ("Heading2", "Acknowledgments"),
    ("Guide", "If GenAI was used beyond grammar, spelling, punctuation or formatting: During the "
              "preparation of this manuscript/study, the author(s) used [tool name, version "
              "information] for the purposes of [description of use]. The authors have reviewed "
              "and edited the output and take full responsibility for the content of this "
              "publication."),
    ("Heading2", "Conflicts of Interest"),
    ("Normal", "The authors declare no conflicts of interest."),
    ("Heading2", "References"),
    ("Guide", "Numbered in order of first appearance, [1] before punctuation, full titles, DOIs."),
    ("Normal", "1. Author, A.B.; Author, C.D. Title of the article. Abbrev. Journal Name Year, "
               "Volume, page range. https://doi.org/[CHECK]"),
]

CT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>"""

DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

CORE = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:title>Energies manuscript skeleton (Energies-kit)</dc:title>
<dc:creator>Energies-kit</dc:creator>
</cp:coreProperties>"""

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def style(sid, name, size_half_pts, bold=False, italic=False, color=None, based="Normal",
          space_before=0, keep_next=False, outline=None):
    rpr = (f'<w:rFonts w:ascii="Palatino Linotype" w:hAnsi="Palatino Linotype"/>'
           f'{"<w:b/>" if bold else ""}{"<w:i/>" if italic else ""}'
           f'{f"<w:color w:val=\"{color}\"/>" if color else ""}'
           f'<w:sz w:val="{size_half_pts}"/>')
    ppr = (f'<w:spacing w:before="{space_before}" w:after="120" w:line="260" w:lineRule="auto"/>'
           f'{"<w:keepNext/>" if keep_next else ""}'
           f'{f"<w:outlineLvl w:val=\"{outline}\"/>" if outline is not None else ""}')
    basedon = f'<w:basedOn w:val="{based}"/>' if sid != "Normal" else ""
    return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/>{basedon}'
            f'<w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>')


STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {W}>'
          + style("Normal", "Normal", 20)
          + style("Title", "Title", 36, bold=True, space_before=240, keep_next=True)
          + style("Heading1", "heading 1", 20, bold=True, space_before=240, keep_next=True,
                  outline=0)
          + style("Heading2", "heading 2", 20, bold=True, space_before=180, keep_next=True,
                  outline=1)
          + style("Guide", "Guide", 18, italic=True, color="7F7F7F")
          + "</w:styles>")


def para(sid, text):
    return (f'<w:p><w:pPr><w:pStyle w:val="{sid}"/></w:pPr>'
            f'<w:r><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def build(out: Path = OUT) -> Path:
    body = "".join(para(s, t) for s, t in CONTENT)
    sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1417" w:right="1531" w:bottom="1077" w:left="1531" '
            'w:header="1020" w:footer="850" w:gutter="0"/></w:sectPr>')
    doc = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W}>'
           f'<w:body>{body}{sect}</w:body></w:document>')
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in [("[Content_Types].xml", CT), ("_rels/.rels", RELS),
                           ("word/_rels/document.xml.rels", DOC_RELS),
                           ("word/document.xml", doc), ("word/styles.xml", STYLES),
                           ("docProps/core.xml", CORE)]:
            zi = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data)
    return out


if __name__ == "__main__":
    print(build(Path(sys.argv[1]) if len(sys.argv) > 1 else OUT))
