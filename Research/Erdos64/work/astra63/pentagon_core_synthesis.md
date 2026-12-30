# Combining different direct pentagon components

30 December 2026 UTC. These are finite necessary conditions on one actual component. The donor counts at different components can be added on the same comparison cycle even when that cycle visits many components.

Use the [triangle–pentagon setting](pentagon_supplies.md) through order \(N_3\), with at most one P contact at every T. Let F be the graph of direct P–P seams, and let a pseudoforest mean a graph with at most one circuit per connected component.

## 1. A matching criterion and an average-degree consequence

A connected component C of F can be handled whenever it has a matching M with \(C-M\) a pseudoforest. Indeed omit M. Orient tree components away from a root, and orient branches of unicyclic components away from the circuit. On that circuit use [the two-sided opening](subcubic_pentagon_core.md#2-opening-the-cycles-that-use-a-single-end-of-a-dimer). If both contacts at some dimer lie on one end, omit another edge away from it and aim both resulting arms at that end. If there is no such dimer, every visit costs exactly two logical vertices after putting each unmatched center at its incoming contact on this circuit. These signs charge every retained seam nonpositively. A dyadic circuit restricted to this component would require a dyadic direct P circuit, already excluded by the price test.

Consequently it suffices for every nonempty subgraph H of C to satisfy
\[
                            3|E(H)|\le4|V(H)|.
\]
Indeed the [pseudoforest decomposition theorem of Grout and Moore](https://arxiv.org/abs/1905.02600), with \(k=d=1\), gives exactly a pseudoforest and a matching at maximum average degree \(8/3\). This is an application of an external theorem. The matching criterion above does not need that theorem.

One such component can even exceed this threshold if deleting a single site y of degree two makes the threshold hold. Take a matching as above on \(C-y\), reattach y by just one of its two edges, and omit the other edge xy. The reattachment keeps a pseudoforest. At y count xy as an ordinary omission, at x as a missing incidence. If x was not already matched it can also count xy as an ordinary omission. Use [the one-deficit implementation](two_excess_pentagons.md#2-omissions) of the same opening. This costs at most one bivalent globally.

## 2. Mixing the tests

For each component separately one can use any of the following.

* The matching criterion above, in particular when the maximum average degree is at most \(8/3\).
* [Independent high sites](pentagon_supplies.md#2-an-explicit-family-without-a-preassigned-certificate), with no restriction on the two-step contacts between them.
* [Excess at most one per core component](two_excess_pentagons.md), in particular any [subcubic core](subcubic_pentagon_core.md).
* [The chain test](pentagon_chain_cuts.md), using its charges including zero charges.

One global bivalent can also be used, either for the degree-two deletion just described or as in the [excess-two result](two_excess_pentagons.md). Every procedure permits independent orientation of its cyclic and acyclic parts. Every P menu has minimum deviation at most zero and maximum at least the negative of the total assigned charge used there, including the combined menu when a P is visited twice. The direct seams between these visits have charge sum at most zero. Each actual T receives at most one charge from the whole assembly, and any cycle using both types must use at least two T's. Their unit changes fill all gaps at cost twice the logical length. A cycle using only P sites stays within one component, where the individual proof applies. The resulting graph is smaller, and the [doubling estimate](two_excess_pentagons.md#3-the-second-doubling-stays-within-the-correct-order) handles the possible single bivalent.

Hence a surviving assembly under the T-contact hypothesis needs one component simultaneously failing all four ordinary alternatives. In particular that same component has a pair of adjacent sites of direct degree at least three, has a subgraph of average degree greater than \(8/3\), and has a core component with excess at least two. These requirements alone do not bound the order of this component.

The [control script](check_two_excess_pentagons.py) and [receipt](check_two_excess_pentagons.txt) separately check the protected matching assertions on small graphs and the charged local dimer menus of the chain test, including simultaneous visits. They do not verify the unrestricted conjecture.
