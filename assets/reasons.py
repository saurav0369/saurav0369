"""Draws the small figure under Reason-Code Shopping on the profile page.

    git clone https://github.com/saurav0369/reason-code-shopping
    pip install -r reason-code-shopping/requirements.txt
    python3 assets/reasons.py path/to/reason-code-shopping

The applicant comes from hero_case() in that repository, which picks one
simulated denial by a fixed rule and stops if the paper's numbers don't
reproduce. Writes reasons-light.svg and reasons-dark.svg next to this file.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(sys.argv[1] if len(sys.argv) > 1 else "../reason-code-shopping").resolve()
sys.path.insert(0, str(REPO / "figures"))
from make_figures import FEATURES, hero_case  # noqa: E402

PANELS = [
    ("all", "all applicants"),
    ("approved", "approved applicants"),
    ("chosen", "few delinquencies"),
]
THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "on": "#1f5fa8", "off": "#d5dbe2", "axis": "#8c959f"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "on": "#5ea3ec", "off": "#323a45", "axis": "#656c76"},
}
LABEL, PANEL, ZERO, UNIT = 138, 164, 34, 88     # label column, panel width, zero line, px per log-odds
TOP, ROW, BAR = 32, 17, 10                      # header height, row pitch, bar height
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def draw(case, t):
    width, height = LABEL + PANEL * len(PANELS), TOP + ROW * len(FEATURES)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           f'font-family="{FONT}" font-size="12.5">',
           f'<text x="0" y="13" fill="{t["muted"]}">Compared with</text>']
    for i, name in enumerate(FEATURES):
        out.append(f'<text x="0" y="{TOP + ROW * i + BAR - 0.5}" fill="{t["text"]}">{name}</text>')
    for p, (key, title) in enumerate(PANELS):
        zero = LABEL + PANEL * p + ZERO
        out.append(f'<text x="{zero}" y="13" fill="{t["text"]}" font-weight="600">{title}</text>')
        reasons = {int(j): r + 1 for r, j in enumerate(case["top2"][key])}
        for i, v in enumerate(case["contrib"][key]):
            y, w = TOP + ROW * i, abs(v) * UNIT
            x = zero if v >= 0 else zero - w
            fill = t["on"] if i in reasons else t["off"]
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{BAR}" fill="{fill}"/>')
            if i in reasons:
                out.append(f'<text x="{zero + w + 5:.1f}" y="{y + BAR - 0.5}" fill="{t["text"]}" '
                           f'font-weight="600">{reasons[i]}</text>')
        out.append(f'<path d="M{zero} {TOP - 4}V{height - 3}" stroke="{t["axis"]}"/>')
    return "\n".join(out + ["</svg>", ""])


if __name__ == "__main__":
    case = hero_case()
    for name, theme in THEMES.items():
        (HERE / f"reasons-{name}.svg").write_text(draw(case, theme))
    print("wrote reasons-light.svg and reasons-dark.svg")
