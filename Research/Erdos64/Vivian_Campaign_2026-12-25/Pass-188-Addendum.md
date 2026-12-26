# Pass 188 addendum — separating minimal connected interactions and exact modular-witness size

Dec 26, 2026 UTC. Strengthens the [connected chord-family analysis](Pass-188.md) without claiming a general bounded-span theorem.

## A zero/one crossing cut decomposes actual connected interactions

Consider a fixed connected selection S from private chord excursions on one root rail, with root-terminal gain G(S). Cut the rail between two consecutive coordinates, separating the wholly left and wholly right selected chords L,R from the crossing set C. Assume both L,R are nonempty and |C|≤1.

Then L union C and R union C are both connected selections, and

```
G(S) = G(L union C) + G(R union C) - G(C).
```

Proof: if no selected chord crosses the cut, the actual path crosses exactly once on the rail; keeping its prefix and continuing on the bare suffix (or keeping its suffix and preceding it by the bare prefix) yields the two required actual connected paths. If one chord crosses, the actual path crosses exactly once on that chord: it cannot also cross on the rail, as the number of cut crossings is odd for root-terminal paths. The two partial paths can be completed with the bare outside rail after or before that crossing chord. The completed paths use exactly L union C and R union C, and are simple since the bare continuation lies on the opposite side from the retained partial path. The gain identity subtracts the duplicated crossing chord's gain; equivalently use the sum of individual detour gains and the pointwise overlap expression in Pass 188, whose contributions on the two sides separate exactly (a single chord has zero overlap). No physical crossing is assumed from merely overlapping intervals.

Consequently, if S is inclusion-minimal among connected selections breaking a given modulus, every cut having selected chords wholly contained on both sides has **at least two selected chords crossing it**. Otherwise the three smaller connected selections are all congruent, forcing the full selection congruent. This excludes single-crossing chains but does not exclude the spanning-plus-chain obstruction of Pass 188, in which the spanning chord and a chain chord cooperate across the middle. It is a necessary condition on a minimal interaction, not a sufficient condition or a bound on its order.

`ChordCutDecompositionControl.js` verifies the connectedness and overlap coefficient identity on all 11,463 perfect matchings through twelve endpoints: 4,282 connected full matchings, 1,177 qualifying zero-crossing cuts and 2,596 one-crossing cuts, all exact.

## Compute the smallest residue-breaking selection, not just the gcd

Extend the sweep algorithm of Pass 188: for a specified modulus h, store at each partial connectivity state and price residue r only the *minimum number of selected chord edges* of any literal partial path system attaining that pair of values, with a predecessor for a minimizing witness. On selecting outgoing edges add their price to the residue, and one to the count for every newly selected chord. At the same connectivity state and residue keep the candidate with smaller count. The state determines exactly the available future edge and connectivity transitions, so a larger count can never improve the final minimum. At closure take the minimum over residues differing from the bare rail length. If there is none, every actual path is congruent modulo h. Otherwise follow the saved predecessors, reconstruct the actual selected edges and check degree, connectivity, physical length and count. Unlike the affine gcd calculation this returns a specific minimum-size violating subset. The number of states increases by a factor at most h, for integer h, with the same finite frontier. It supplies an exact experimental method to search for minimal interactions even at long rails but does not establish any uniform bound on their size.

`ChordResidueWitness.js` compares the minimum size to independent literal simple-path enumeration in 11,464 systems with positive integer rail/chord prices, 408,941 paths, all match. Ten cases have no violation at their tested modulus; maximum 64 states in these small tests. The Pass 188 chain at k=10,100,1000,5000 and modulus 6 gives minimum exactly k and gain two in each case, peak ten states. The k=5000 case returns all 5,000 selected chord IDs and price 29,999, independently checks the reconstructed terminal path, and uses 94,972 transitions. The analytic family proof, rather than these controls, gives unbounded minimal interaction size. No unrestricted #64 proof.
