"""Build the README intro visual (dark + light SVG) in the Ordiq visual language.

Same design as the Energies Review Kit intro: many inputs flow into one output.
Colours: navy #0E1A3A, steel #8A94A6, white. Fonts: Manrope (headlines), Inter (text).
Run:  python -I docs/assets/build_assets.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
HEAD = "Manrope, 'Segoe UI', Helvetica, Arial, sans-serif"
BODY = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(ink="#FFFFFF", sub="#8A94A6", lab="#DEE1E6", accent="#FFFFFF",
                 mark2="#8A94A6", dot="#0E1A3A"),
    "light": dict(ink="#0E1A3A", sub="#5B6577", lab="#5B6577", accent="#0E1A3A",
                  mark2="#8A94A6", dot="#FFFFFF"),
}

INPUTS = ["notes", "data", "results", "references", "figures", "statements"]
OUTPUT = "Manuscript"
LABEL = "Notes, data, results, references, figures and statements flow into one output: Manuscript"


def intro(t):
    """Many inputs, one output: Manuscript."""
    w, h = 1280, 460
    p = []
    for i, word in enumerate(INPUTS):
        y = 92 + i * 56
        tgt = 206 + (i // 2) * 24
        delay = f"{-0.2 * i:.1f}s"
        p.append(f'<text x="330" y="{y + 10}" text-anchor="end" font-family="{HEAD}" font-size="30" '
                 f'font-weight="500" fill="{t["lab"]}">{word}</text>')
        p.append(f'<path class="flow" style="animation-delay:{delay}" '
                 f'd="M344 {y} C 388 {y}, 380 {tgt}, 418 {tgt}"/>')
    for k in range(3):
        p.append(f'<rect x="422" y="{199 + k * 24}" width="102" height="15" rx="7.5" fill="{t["mark2"]}"/>')
    p.append(f'<circle cx="566" cy="230" r="53" fill="none" stroke="{t["accent"]}" stroke-width="24"/>')
    p.append(f'<rect x="626" y="219" width="92" height="22" rx="11" fill="{t["accent"]}"/>')
    p.append('<circle class="dot" cx="638" cy="230" r="4.5"/>')
    p.append(f'<text x="744" y="252" font-family="{HEAD}" font-size="64" font-weight="700" '
             f'letter-spacing="-1.5" fill="{t["ink"]}">{OUTPUT}</text>')
    p.append(f'<text x="748" y="292" font-family="{BODY}" font-size="18" fill="{t["sub"]}">'
             f'for MDPI Energies</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{LABEL}">
<title>Many inputs, one output: {OUTPUT}</title>
<style>
  .flow {{ fill: none; stroke: {t['mark2']}; stroke-width: 2; stroke-linecap: round; stroke-dasharray: 4 7; animation: flow 1.2s linear infinite; }}
  .dot {{ fill: {t['dot']}; animation: signal 2.4s cubic-bezier(.22,1,.36,1) infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -22; }} }}
  @keyframes signal {{ 0% {{ transform: translateX(0); opacity: 0; }} 15% {{ opacity: 1; }} 70% {{ opacity: 1; }} 100% {{ transform: translateX(66px); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .flow, .dot {{ animation: none; }} .dot {{ opacity: 0; }} }}
</style>
<g transform="translate(40 0)">{''.join(p)}</g>
</svg>
"""


def main():
    for name, t in THEMES.items():
        f = OUT / f"intro-{name}.svg"
        f.write_text(intro(t), encoding="utf-8", newline="\n")
        print("wrote", f.name)


if __name__ == "__main__":
    main()
