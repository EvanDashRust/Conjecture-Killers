from pathlib import Path

work = Path(__file__).resolve().parent
parts = ["HeptagonFan.lean", "HeptagonWalk.lean", "HeptagonSix.lean", "WalkAdapter.lean"]
header = """import Mathlib.Combinatorics.SimpleGraph.Paths

/-!
# Six heptagons force a cycle of length eight or sixteen

The graph theorem is `HeptagonFan.cycle_eight_or_sixteen` at the end.
Its hypothesis `Configuration G` asks for a copy of six disjoint heptagons
joined in the pattern of K₂,₄, with distinct attachment vertices on each
heptagon. Extra edges are allowed. The proof chooses two of the four routes,
finds suitable arcs, glues the arcs along the selected edges, and proves the
resulting Mathlib walk is a simple cycle. This settles a local case of Erdős 64.

`HeptagonFan.three_routes_can_fail` gives a sharp example for the number of
routes. Its bare three-route graph has degree-two vertices.

Checked with Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`, as pinned by the project.
-/
"""
sections = []
for name in parts:
    source = (work / name).read_text(encoding="utf-8")
    body = source.split("\n", 1)[1].strip()
    sections.append(body)
target = work.parent / "outputs" / "HeptagonCycles.lean"
target.write_text(header + "\n" + "\n\n".join(sections) + "\n", encoding="utf-8")
