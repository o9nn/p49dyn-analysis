#!/usr/bin/env python3
"""The 49 second-order patterns as Void and eight rings of six. Stdlib only.

python3 pattern_rings.py        check everything and list the rings
python3 pattern_rings.py --svg  redraw pattern-rings.svg

The First Order Chart stands six patterns in a hexagon round Source. Turn the
hexagon by one place. A second-order pattern is a (row, column) pair of the Matrix
Chart, so it moves too, to the next pair round. Six turns bring it back: that is its
ring. Source does not move, so Source x Source = Void does not either.

    (1 + 6)(1 + 6) = 1 + 6 + 6 + 36 = 1 + 8 * 6

Nothing is chosen here: which patterns share a ring follows from the two charts.
"""
import sys
from math import cos, pi, sin
from pathlib import Path

SOURCE = "Source"
# Order round the hexagon of the First Order Chart, anticlockwise from upper left.
# It is also the order of the rows and columns of the Matrix Chart.
HEXAGON = ["Dynamics", "Creativity", "Exchange", "Structure", "Polarity", "Rhythm"]
FIRST = [SOURCE] + HEXAGON

# PatternDynamics Matrix Chart v1.1, row by row. The columns run as in FIRST.
MATRIX = """
Void          | Harmony          | Elegance    | Flow       | Field      | Masculine/Feminine      | Resonance
Pattern       | System           | Evolution   | Process    | Holarchy   | Competition/Cooperation | Enantiodromia
Autopoiesis   | Spontaneity      | Emergence   | Uniqueness | Complexity | Order/Chaos             | Synchronisation
Power         | Feedback         | Growth      | Trade      | Network    | Flows/Stores            | Pulse
Transformity  | Synergy          | Adaptation  | Capture    | Hierarchy  | Input/Output            | Cadence
Resource      | Agency/Communion | Bifurcation | Balance    | Holon      | Concentration/Diffusion | Swing
Energy        | Iterate          | Seed        | Cycle      | Boundary   | Expand/Contract         | Repetition
"""
CHART = {(row, col): name.strip()
         for row, line in zip(FIRST, MATRIX.strip().splitlines())
         for col, name in zip(FIRST, line.split("|"))}

def turn(p, places=1):
    """A first-order pattern after turning the hexagon by this many places."""
    return p if p == SOURCE else HEXAGON[(HEXAGON.index(p) + places) % 6]

def ring(cell):
    """The six cells a second-order pattern passes through, starting with itself."""
    return [(turn(cell[0], k), turn(cell[1], k)) for k in range(6)]

# One ring per place Dynamics can meet: Source both ways round, then 0 to 5 places on.
RINGS = {
    "Source with each":       ring((SOURCE, "Dynamics")),
    "Each with Source":       ring(("Dynamics", SOURCE)),
    "Each with itself":       ring(("Dynamics", turn("Dynamics", 0))),
    "With the next round":    ring(("Dynamics", turn("Dynamics", 1))),
    "With the one after":     ring(("Dynamics", turn("Dynamics", 2))),
    "With its opposite":      ring(("Dynamics", turn("Dynamics", 3))),
    "Two places back":        ring(("Dynamics", turn("Dynamics", 4))),
    "One place back":         ring(("Dynamics", turn("Dynamics", 5))),
}
TRIPLES = HEXAGON[0::2], HEXAGON[1::2]
OPPOSITES = [(p, turn(p, 3)) for p in HEXAGON[:3]]

def check():
    assert len(CHART) == len(set(CHART.values())) == 49
    cells = [c for r in RINGS.values() for c in r]
    assert len(cells) == len(set(cells)) == 48 and set(CHART) - set(cells) == {(SOURCE, SOURCE)}
    for r in RINGS.values():
        for a, b in zip(r, r[1:] + r[:1]): assert (turn(a[0]), turn(a[1])) == b
        # apart from the two Source rings, a ring takes one pattern from every row and column
        assert {len({c[i] for c in r}) for i in (0, 1)} in ({6}, {1, 6})

    # The same thing in arithmetic. Number Source 0 and the hexagon 1 3 2 6 4 5, the
    # remainders of 1/7 = 0.142857..., so that a turn multiplies by 3 modulo 7. The 49
    # patterns are then the plane of number pairs mod 7, and the rings are the eight
    # straight lines through Void.
    num = {SOURCE: 0, **{p: pow(3, k, 7) for k, p in enumerate(HEXAGON)}}
    assert [num[p] for p in HEXAGON] == [1, 3, 2, 6, 4, 5]
    lines = {frozenset((r, c) for r, c in CHART if (r, c) != (SOURCE, SOURCE)
                       and (a * num[r] + b * num[c]) % 7 == 0)
             for a in range(7) for b in range(7) if a or b}
    assert lines == {frozenset(r) for r in RINGS.values()} and len(lines) == 8
    assert all((num[p] + num[q]) % 7 == 0 for p, q in OPPOSITES)
    assert all(sum(num[p] for p in t) % 7 == 0 for t in TRIPLES)

def svg(path):
    blue, orange, ink, grey, pale = "#257de0", "#f47230", "#191919", "#666666", "#d5d5d5"
    out = []
    def text(x, y, words, size=14, fill=ink, weight=400, anchor="middle"):
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{words}</text>')
    def tile(cx, cy, title, note, centre, names):
        text(cx, cy - 138, title, 16, ink, 600); text(cx, cy - 119, note, 13, grey)
        at = [(-60 * (k + 1)) % 360 for k in range(6)]  # clockwise from the top, as on the chart
        spots = [(cx + 66 * sin(a * pi / 180), cy - 66 * cos(a * pi / 180)) for a in at]
        out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in spots)}" fill="none" stroke="{pale}" stroke-width="1.5"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#fff" stroke="{ink}" stroke-width="1.5"/>')
        text(cx, cy + 20, centre, 12, grey)
        for k, (a, (x, y), name) in enumerate(zip(at, spots, names)):
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{orange if k % 2 else blue}"/>')
            if a in (0, 180): text(x, y - 13 if a == 0 else y + 24, name); continue
            parts = name.replace("/", "/ ").split()
            for i, part in enumerate(parts):
                text(x + (13 if a < 180 else -13), y + 5 - 8 * (len(parts) - 1) + 16 * i, part,
                     anchor="start" if a < 180 else "end")
    text(40, 44, "The 49 patterns as one centre and eight rings of six", 24, ink, 600, "start")
    text(40, 72, "Turn the First Order Chart by one place and every second-order pattern moves to the next one in its ring. "
                 "Only Void stays.", 15, grey, 400, "start")
    notes = ["Source row", "Source column", "the diagonal", "one place on", "two places on", "three places on",
             "four places on", "five places on"]
    tiles = [("The first-order patterns", "the hexagon being turned", SOURCE, HEXAGON)]
    tiles += [(title, note, "Void", [CHART[c] for c in r]) for (title, r), note in zip(RINGS.items(), notes)]
    for k, t in enumerate(tiles): tile(200 + 400 * (k % 3), 270 + 300 * (k // 3), *t)
    text(40, 1000, "Each dot sits where its row pattern stands. Blue and orange are the two triples: "
                   + " and ".join(", ".join(t) for t in TRIPLES) + ".", 13, grey, 400, "start")
    text(40, 1020, "Pattern names from the PatternDynamics charts by James Timothy Winton. The grouping into rings is "
                   "computed from the charts, not part of them.", 12, grey, 400, "start")
    path.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1040" viewBox="0 0 1200 1040" '
                    'font-family="Inter,Helvetica,Arial,sans-serif">\n<rect width="1200" height="1040" fill="#fff"/>\n'
                    + "\n".join(out) + "\n</svg>\n")

if __name__ == "__main__":
    check()
    if "--svg" in sys.argv:
        target = Path(__file__).with_name("pattern-rings.svg"); svg(target); print("wrote", target.name)
    else:
        print("first order:", " -> ".join(HEXAGON))
        print("opposites:  ", ", ".join(" / ".join(o) for o in OPPOSITES))
        print("triples:    ", "; ".join(", ".join(t) for t in TRIPLES), "\n")
        for title, r in RINGS.items(): print(f"{title + ':':21}", ", ".join(CHART[c] for c in r))
        print("\nVoid stays. All checks passed.")
