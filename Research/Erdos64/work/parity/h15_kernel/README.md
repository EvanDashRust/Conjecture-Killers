# Abelian voltage rigidity for the H15 graph

Give every oriented edge of the 15-vertex graph H15 a voltage in any additive abelian group A, with the reverse edge carrying its negative. The group may be infinite or have torsion.

`AbelianVoltage.H15.arbitrary_rigidity` proves that the resulting graph on the vertex set `Fin 15 × A` has a simple cycle of length 8, 16 or 32, or is isomorphic to a cover with a nonzero voltage permitted only on one named edge. There are 17 named edges. The graph isomorphism translates within each fiber. The proof first grounds a spanning tree by an explicit isomorphism, expressing the seven chord voltages as signed integer sums of the original 21 edge voltages. The graphs, walks, cycle predicate, and graph isomorphisms are Mathlib objects.

The proof checks all 229 states of the integer certificate, all 660 child transitions, and all 72 distinct projected walks. Each row combination uses integer multiplication and addition, preserving torsion. Each walk check computes oriented chord sums and all proper returns to a projected vertex from its literal vertex sequence. The finite checks use kernel reduction. The final axiom audit reports `propext`, `Classical.choice`, and `Quot.sound`.

## Replay

Use Lean 4.33.1 and Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`. Supply the path to that Mathlib checkout with its compiled dependencies in the Mathlib Lake build directory. With Python 3 and the pinned `lake` and `lean` executables on the path, run the following commands in this folder.

```text
python verify_h15_certificate.py
python generate.py
python replay.py /path/to/mathlib4
```

The Python verification is an independent finite replay. The Lean replay also works directly from the included generated sources. On Windows, `LAKE` and `LEAN` may specify absolute paths to the executables. The script writes compiled objects into a local build directory.

## Theorems

| Source | Result |
| --- | --- |
| `AbelianVoltageWalk.lean` | `cycle_of_prefixes` and `cycle_of_literal` turn a voltage-balanced projected walk with nonzero proper return gaps into a Mathlib simple cycle of the claimed length. |
| `H15Methods.lean` | Arithmetic over arbitrary additive abelian groups, a projected-walk inference rule, and integral kernel generators for the coedge conditions. |
| `H15Rigidity.lean` | `rigidity` and `rigidity_on_chords` combine the checked walk and integer matrix certificates. |
| `H15Gauge.lean` | `rigidity_gauge` identifies the coedge on every original edge. `rigidity_single_edge` constructs the graph isomorphism. |
| `H15Ungrounded.lean` | `arbitrary_rigidity` removes the grounding hypothesis by checking every edge in the universal integer voltage lattice and transporting the resulting isomorphism. |

H15 has three degree-two vertices. This theorem is local to H15 voltage covers. The Erdős–Gyárfás conjecture for arbitrary finite graphs of minimum degree three remains open.
