"""Check the drawing, order, cycle, boundary sizes and aggregate counts in the source."""
import re
from pathlib import Path
from witness import adjacency, check, ORDER, EDGES

root = Path(__file__).resolve().parent
tex = (root / "Erdos64_Pathwidth5.tex").read_text()
drawing = (root / "half.tex").read_text()
adj = adjacency()
tables = [line for line in tex.splitlines() if line.startswith(("$v_i$ &", "$|B_i|$ &"))]
values = [list(map(int, row.rstrip("\\").split("&")[1:])) for row in tables]
check(values[0] + values[2] == list(ORDER), "wrong order")
sizes = [len(set().union(*(adj[v] for v in ORDER[:i])) - set(ORDER[:i]))
         for i in range(1, 43)]
check(values[1] + values[3] == sizes, "wrong boundary sizes")
walk = list(map(int, re.search(r"\n ([\d,]+)\.\n", tex).group(1).split(",")))
check(len(walk) == 17 and len(set(walk)) == 16 and walk[0] == walk[-1], "bad cycle")
check(all(v in adj[u] for u, v in zip(walk, walk[1:])), "missing cycle edge")


def records(key):
    line = next(s for s in drawing.splitlines() if s.startswith("\\foreach " + key + " in"))
    return [tuple(map(int, a.split("/"))) for a in line.split("{")[1].split("}")[0].split(",")]


half = set(records(r"\a/\b"))
for u, v, w in records(r"\u/\v/\w"):
    half.update([(u, v), (v, w), (u, w)])
seams = {(1, 40), (19, 22), (20, 41)}
check(half | {(u+21, v+21) for u, v in half} | seams == set(EDGES), "drawing mismatch")
rows = [list(map(int, s.split())) for s in (root / "frontier.txt").read_text().splitlines()[1:]]
lines = [s for s in tex.splitlines() if re.match(r"^(\$\d+\$(?:--\$\d+\$)?|Total) &", s)]
check(len(lines) == 8, "missing summary rows")
for i, line in enumerate(lines):
    group = rows[5*i:5*i+5] if i < 7 else rows
    totals = [sum(row[k] for row in group) for k in (4, 5, 6, 7, 9)]
    check(totals == [int(x.strip().replace(",", "")) for x in line.rstrip("\\").split("&")[1:]],
          "incorrect totals")
print("Drawing edges, vertex order, boundary sizes, cycle and table totals verified.")
