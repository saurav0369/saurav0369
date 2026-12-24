"""Draws the grid on the profile page from the data in jcrew-blockers.

    git clone https://github.com/saurav0369/jcrew-blockers
    python3 assets/blockers.py path/to/jcrew-blockers

Standard library only. Writes blockers-light.svg and blockers-dark.svg next to
this file, and stops if the counts differ from the ones in the paper.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(sys.argv[1] if len(sys.argv) > 1 else "../jcrew-blockers")
sys.path.insert(0, str(REPO / "stack"))
import stack_backtest as sb  # noqa: E402

PUBLISHED = {
    "J.Crew": 91, "Travelport": 91, "Revlon (American Crew)": 28,
    "Pluralsight": 28, "Del Monte": 14, "Xerox": 13, "Neiman Marcus": 12,
    "Bausch Health": 12, "Envision": 12, "PetSmart": 11, "Trinseo": 4,
}

THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "on": "#1f5fa8", "off": "#e4e8ed"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "on": "#5ea3ec", "off": "#262c36"},
}

LABEL, PITCH, TICK = 138, 5, 3.4        # label column, column pitch, tick width
ROW, HEIGHT, TOP = 20, 12, 4            # row pitch, tick height, top margin
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def load():
    blockers = json.loads((REPO / "data/blockers.json").read_text())
    events = json.loads((REPO / "data/events.json").read_text())
    prov = json.loads((REPO / "stack/stack_provisions.json").read_text())
    events = [e for e in events if e["in_test"] == "Included"]

    # One column per agreement: which of the eleven deals it stops.
    columns = []
    for b in blockers:
        _, hits, _ = sb.run([b], events, prov)
        columns.append(hits)
    totals = {e["event"]: sum(c[e["event"]] for c in columns) for e in events}
    if totals != PUBLISHED:
        sys.exit(f"counts differ from the paper: {totals}")

    rows = sorted(events, key=lambda e: (-totals[e["event"]], e["year"]))
    columns.sort(key=lambda c: (-sum(c.values()), [-c[e["event"]] for e in rows]))
    return rows, columns, totals


def draw(rows, columns, totals, t):
    width = LABEL + PITCH * len(columns) + 36
    height = TOP + ROW * len(rows)
    marks = {0: [], 1: []}
    text = []
    for i, e in enumerate(rows):
        y = TOP + ROW * i
        for j, c in enumerate(columns):
            marks[int(c[e["event"]])].append(f"M{LABEL + PITCH * j} {y}h{TICK}v{HEIGHT}h-{TICK}z")
        name, base = e["event"].split(" (")[0], y + HEIGHT - 1.5
        end = LABEL + PITCH * len(columns) + 7
        text.append(f'<text x="0" y="{base}" fill="{t["text"]}">{name}'
                    f'<tspan fill="{t["muted"]}" dx="5">{e["year"]}</tspan></text>')
        text.append(f'<text x="{end}" y="{base}" fill="{t["muted"]}">{totals[e["event"]]}</text>')
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'font-family="{FONT}" font-size="12.5">',
        f'<path fill="{t["off"]}" d="{"".join(marks[0])}"/>',
        f'<path fill="{t["on"]}" d="{"".join(marks[1])}"/>',
        *text,
        "</svg>", ""])


if __name__ == "__main__":
    data = load()
    for name, theme in THEMES.items():
        (HERE / f"blockers-{name}.svg").write_text(draw(*data, theme))
    print("wrote blockers-light.svg and blockers-dark.svg")
