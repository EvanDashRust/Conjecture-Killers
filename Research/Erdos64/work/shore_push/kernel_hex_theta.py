"""Expand the small folding DAG into direct Lean proofs about arbitrary relations."""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
# Oriented boundary, independent of the producer's face union. Chord is edge 2--12.
PERIMETER = [0, 11, 4, 14, 7, 15, 5, 12, 6, 13, 3, 10, 2, 9, 1, 8]
COLORS = [1, 0, 1, 0, 2, 1, 2, 0, 2, 1, 0, 2, 0, 2, 0, 2]
EDGES = [(*sorted((u, v)), c) for u, v, c in zip(PERIMETER, PERIMETER[1:] + PERIMETER[:1], COLORS)] + [(2, 12, 1)]
assert len(set(PERIMETER)) == 16


def check_chart():
    # Recover absolute coordinates independently by walking the colored boundary.
    shifts = [(0, 0), (1, 0), (0, 1)]
    xy = {0: (0, 0)}
    for u, v, color in zip(PERIMETER, PERIMETER[1:] + PERIMETER[:1], COLORS):
        dx, dy = shifts[color]
        sign = 1 if u < 8 else -1
        p, q = xy[u]
        xy.setdefault(v, (p + sign*dx, q + sign*dy))
        assert xy[v] == (p + sign*dx, q + sign*dy)
    assert len({(v < 8, *p) for v, p in xy.items()}) == 16
    face_edges = Counter()
    for x, y in ((0, 0), (1, 0), (0, 1), (0, 2)):
        face = [(0,x,y), (1,x+1,y), (0,x+1,y), (1,x+1,y+1), (0,x,y+1), (1,x,y+1)]
        for a, b in zip(face, face[1:] + face[:1]):
            face_edges[tuple(sorted((a, b)))] += 1
    cooked = {((0,*xy[a]),(1,*xy[b])) for a,b,_ in EDGES[:-1]}
    assert cooked == {e for e,k in face_edges.items() if k==1}
    assert xy[2] == (0,2) and xy[12] == (1,2)
    assert abs(PERIMETER.index(2) - PERIMETER.index(12)) == 5


def vertex(i):
    return ("x" if i < 8 else "y") + str(i % 8)


def term(i):
    return "T." + vertex(i)


def equality(i, j):
    return f"{term(i)} = {term(j)}"


class Congruence:
    def __init__(self):
        self.eq = [[] for _ in range(16)]

    def add(self, a, b, proof):
        self.eq[a].append((b, proof))
        self.eq[b].append((a, f"(Eq.symm {proof})"))

    def path(self, a, b):
        q = deque([(a, "rfl")])
        seen = {a}
        while q:
            v, proof = q.popleft()
            if v == b:
                return proof
            for w, step in self.eq[v]:
                if w not in seen:
                    seen.add(w)
                    q.append((w, step if proof == "rfl" else f"(Eq.trans {proof} {step})"))
        return None


HEADER = """import Std

namespace Erdos64.HexTheta

set_option linter.unusedSimpArgs false

universe u v

/-- The three colors are partial matchings. Parallel edges of distinct colors are allowed. -/
structure Matchings (X : Type u) (Y : Type v) where
  adj : Fin 3 → X → Y → Prop
  fromX : ∀ {c x y z}, adj c x y → adj c x z → y = z
  fromY : ∀ {c x y z}, adj c x y → adj c z y → x = z

variable {X : Type u} {Y : Type v} (G : Matchings X Y)

private theorem moveY {c x x' y y'} (h : G.adj c x y) (k : G.adj c x' y')
    (e : x = x') : y = y' := by
  cases e
  exact G.fromX h k

private theorem moveX {c x x' y y'} (h : G.adj c x y) (k : G.adj c x' y')
    (e : y = y') : x = x' := by
  cases e
  exact G.fromY h k

private theorem transport {c x x' y y'} (h : G.adj c x y)
    (e : x = x') (f : y = y') : G.adj c x' y' := by
  cases e
  cases f
  exact h

/-- Two labeled steps at a time, the visited row and column recorded once. -/
inductive Trace : X → List (X × Y) → X → Prop where
  | nil (x : X) : Trace x [] x
  | step {x y x' tail z} {a b : Fin 3} (different : a ≠ b)
      (incoming : G.adj a x y) (outgoing : G.adj b x' y)
      (rest : Trace x' tail z) : Trace x ((x,y) :: tail) z

/-- A simple alternating closed circuit of 2, 4, 8 or 16 edges.
For two edges the two colors must be distinct, as required by Trace.step. -/
def HasCircuitOf (allowed : List Nat) : Prop :=
  ∃ x pairs, Trace G x pairs x ∧ (pairs.map Prod.fst).Nodup ∧
    (pairs.map Prod.snd).Nodup ∧ pairs.length ∈ allowed

abbrev HasShortCircuit := HasCircuitOf G [1,2,4,8]
abbrev HasSmallerCircuit := HasCircuitOf G [1,2,4]

private theorem short_of_smaller (h : HasSmallerCircuit G) : HasShortCircuit G := by
  obtain ⟨x, pairs, walk, rows, cols, len⟩ := h
  exact ⟨x, pairs, walk, rows, cols, List.mem_append_left [8] len⟩

/-- An arbitrary colored homomorphic placement of the (1,5,11) theta.
The sixteen named sites need not be distinct. -/
structure Placement where
"""


def main():
    check_chart()
    data = json.loads((HERE / "hex_chart.json").read_text())
    assert data["theta"] and data["root"] == len(data["nodes"]) - 1
    states = {tuple(row[0]): i for i, row in enumerate(data["nodes"])}
    lines = [HEADER.rstrip()]
    for i in range(16):
        lines.append(f"  {vertex(i)} : {'X' if i < 8 else 'Y'}")
    for k, (a, b, c) in enumerate(EDGES):
        lines.append(f"  e{k} : G.adj {c} {vertex(a)} {vertex(b)}")
    lines.extend(["", "variable (T : Placement G)", "include T", ""])
    rows = ", ".join(term(v) for v in PERIMETER[::2])
    cols = ", ".join(term(v) for v in PERIMETER[1::2])
    lines += ["/-- All eight sites on each side have distinct images. -/",
              f"def InjectivePlacement : Prop := [{rows}].Nodup ∧ [{cols}].Nodup", "",
              "private def Alternative : Prop := HasSmallerCircuit G ∨ (InjectivePlacement G T ∧ HasShortCircuit G)", ""]
    branches = 0
    for i, (part, route, labels, children) in enumerate(data["nodes"]):
        assert all(part[t] == t for t in route)
        baseline = [(a, b) for a, b in enumerate(part) if a != b]
        parameters = [f"(_h{a} : {equality(a,b)})" for a, b in baseline]
        lines += [f"private theorem node{i} " + " ".join(parameters) + " : Alternative G T := by", "  classical"]
        alternatives = set()
        ne = []
        for u, v in combinations(route, 2):
            if (u < 8) != (v < 8):
                continue
            g = Congruence()
            for a, b in baseline:
                g.add(a, b, f"_h{a}")
            name = f"test{u}_{v}"
            ne.append(name)
            lines.append(f"  by_cases {name} : {equality(u,v)}")
            g.add(u, v, name)
            reasons = []
            while True:
                count = len(reasons)
                for (k, e), (j, f) in combinations(enumerate(EDGES), 2):
                    if e[2] != f[2]:
                        continue
                    for kside, lemma in ((0, "moveY"), (1, "moveX")):
                        reason = g.path(e[kside], f[kside])
                        a, b = e[1-kside], f[1-kside]
                        if reason and not g.path(a, b):
                            m = f"z{len(reasons)}"
                            reasons.append(f"have {m} : {equality(a,b)} := {lemma} G T.e{k} T.e{j} {reason}")
                            g.add(a, b, m)
                if len(reasons) == count:
                    break
            p = tuple(next(b for b in range(a+1) if g.path(a, b)) for a in range(16))
            j = states[p]
            assert j < i
            alternatives.add(j)
            branches += 1
            args = [g.path(a, b) for a, b in enumerate(p) if a != b]
            reasons.append(f"exact node{j} G T " + " ".join(args))
            lines += ["  · " + reasons[0]] + ["    " + s for s in reasons[1:]]
        assert alternatives == set(children)
        pairs = ["(" + term(a) + ", " + term(b) + ")" for a, b in zip(route[::2], route[1::2])]
        if i == data["root"]:
            assert route == PERIMETER
            allowed = "[1,2,4,8]"
            lines += ["  right", "  refine ⟨?_, ?_⟩",
                      "  · constructor <;> simp_all [List.nodup_cons]"]
        else:
            allowed = "[1,2,4]"
            lines.append("  left")
        lines.append("  refine ⟨" + term(route[0]) + ", [" + ", ".join(pairs) +
                     f"], ?_, ?_, ?_, by change {len(pairs)} ∈ ({allowed} : List Nat); decide⟩")
        g = Congruence()
        for a, b in baseline:
            g.add(a, b, f"_h{a}")

        def edge(x, y, c):
            for k, (a, b, label) in enumerate(EDGES):
                if label == c and part[a] == x and part[b] == y:
                    return f"(transport G T.e{k} {g.path(a,x)} {g.path(b,y)})"
            raise ValueError((x,y,c))

        proof = "(Trace.nil _)"
        for j in reversed(range(len(pairs))):
            x, y = route[2*j:2*j+2]
            z = route[(2*j+2) % len(route)]
            c, d = labels[2*j:2*j+2]
            proof = f"(Trace.step (by decide : ({c} : Fin 3) ≠ {d}) {edge(x,y,c)} {edge(z,y,d)} {proof})"
        lines.append("  · exact " + proof)
        # All inequalities above are oriented in route order, as required by Nodup.
        for side in range(2):
            if len(pairs) == 1:
                lines.append("  · simp")
            else:
                lines.append("  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]")
        lines.append("")
    lines += ["/-- Any proper same-side collision forces a cycle of 2, 4 or 8 edges. -/",
              "theorem rigidity : HasSmallerCircuit G ∨ (InjectivePlacement G T ∧ HasShortCircuit G) :=",
              "  node" + str(data["root"]) + " G T", "",
              "/-- All colored homomorphic images of the chart have a simple short circuit. -/",
              "theorem image_has_short_circuit : HasShortCircuit G :=",
              "  (rigidity G T).elim (short_of_smaller G) (fun h => h.2)",
              "", "#print axioms rigidity", "#print axioms image_has_short_circuit", "", "end Erdos64.HexTheta", ""]
    (HERE / "HexThetaImage.lean").write_text("\n".join(lines), encoding="utf-8")
    print("expanded", len(states), "states and", branches, "individual collision implications")


if __name__ == "__main__":
    main()
