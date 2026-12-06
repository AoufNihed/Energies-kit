"""Download the official MDPI templates for Energies from MDPI's own servers.

They are not included in this repository: the Energies instructions page states
that the templates are for submission to the journal only and may not be posted
on other websites. This script fetches them into folders that .gitignore keeps
out of git.

Run from the repo root:  python -I scripts/fetch_mdpi_templates.py

If MDPI refuses automated downloads, the script prints the links so you can
download them in your browser instead.
"""

import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Links as they appear on https://www.mdpi.com/journal/energies/instructions (2026-12-06).
FILES = [
    ("https://www.mdpi.com/files/word-templates/energies-template.dot",
     ROOT / "templates" / "word" / "mdpi" / "energies-template.dot"),
    ("https://res.mdpi.com/data/MDPI_template_ACS.zip",
     ROOT / "templates" / "latex" / "mdpi" / "MDPI_template_ACS.zip"),
]


def main() -> int:
    failed = []
    for url, dest in FILES:
        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Energies-kit template fetcher"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
                f.write(r.read())
            print(f"saved {dest.relative_to(ROOT)} ({dest.stat().st_size:,} bytes)")
        except Exception as exc:  # network, 403, etc.
            failed.append(url)
            print(f"could not download {url}: {exc}")
    if failed:
        print("\nDownload these in a browser instead and save them in templates/word/mdpi/ "
              "and templates/latex/mdpi/:")
        for u in failed:
            print("  " + u)
        print("Instructions page: https://www.mdpi.com/journal/energies/instructions")
        print("LaTeX help: https://www.mdpi.com/authors/latex")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
