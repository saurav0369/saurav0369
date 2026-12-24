"""Draws the venue strip on the profile page. Edit VENUES and run:

    python3 assets/venues.py

Writes venues.svg (side by side) and venues-narrow.svg (stacked, for phones).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENUES = [
    ("ICAIF ’26", "IAFM workshop", "Milan, Nov 2026", "#1d4f91"),
    ("ICAIF ’26", "Private-markets workshop", "Milan, Nov 2026", "#1d4f91"),
    ("AAAI-27", "MATH4AI workshop", "Montréal, Feb 2027", "#0f6b63"),
]
W, H, GAP = 270, 156, 18
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def tile(x, y, venue, workshop, where, fill):
    return f"""<g transform="translate({x} {y})">
<rect width="{W}" height="{H}" rx="8" fill="{fill}"/>
<path d="M23 31l5 5 9-10" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
<text x="46" y="37" font-size="17" font-weight="600">Accepted</text>
<text x="21" y="85" font-size="42" font-weight="700">{venue}</text>
<text x="22" y="113" font-size="17.5">{workshop}</text>
<text x="22" y="136" font-size="17.5" fill-opacity=".8">{where}</text>
</g>"""


def row(y, venue, workshop, where, fill):
    return f"""<g transform="translate(0 {y})">
<rect width="340" height="70" rx="7" fill="{fill}"/>
<path d="M15 35l4.5 4.5 8-9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="38" y="44" font-size="25" font-weight="700">{venue}</text>
<text x="166" y="31" font-size="12.5">{workshop}</text>
<text x="166" y="49" font-size="12.5" fill-opacity=".8">{where}</text>
</g>"""


def svg(width, height, tiles):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}" fill="#fff">\n' + "\n".join(tiles) + "\n</svg>\n")


if __name__ == "__main__":
    n = len(VENUES)
    wide = [tile((W + GAP) * i, 0, *v) for i, v in enumerate(VENUES)]
    narrow = [row(80 * i, *v) for i, v in enumerate(VENUES)]
    (HERE / "venues.svg").write_text(svg((W + GAP) * n - GAP, H, wide))
    (HERE / "venues-narrow.svg").write_text(svg(340, 80 * n - 10, narrow))
