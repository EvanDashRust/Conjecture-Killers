# A forest outside the designations that removes every singleton cycle

1 January 2027 UTC. This sharpens the \(1/4\) estimate in [nonisolated layers §2](../astra63/nonisolated_layer.md#2-disjoint-accounting) for arbitrary designations. No maximum degree, matching or price hypotheses are needed. The argument first enforces a property of **every** remaining simple cycle. This lets us use accounting by even sets safely.

## 1. The theorem

In a finite simple 2-connected graph G designate any set F of at least two edges. There is a forest \(A\subseteq E(G)-F\) such that in \(A\cup F\)

* every designated edge lies on a cycle,
* every simple cycle has at least two designated edges.

Consequently, with **unit capacities on all edges**, a fractional packing by simple cycles through at least two designations gives every designated edge load **exactly one**. For any nonnegative weights on F an integral edge-disjoint packing of such cycles has weight at least
\[
                              \tfrac23\,w(F).                       \tag{1}
\]
The fraction in (1) is sharp, even for a matching in a simple cubic 3-connected graph. Use the three joining edges of a triangular prism. Every cycle taking any of them takes exactly two, and no two such cycles are edge-disjoint. These assertions concern the number of edges on one cycle, with separate cycles allowed to meet at vertices.

## 2. Deleting a minimal transversal in the outside forest

Take the forest H from [nonisolated layers §1](../astra63/nonisolated_layer.md#1-a-forest-chosen-for-a-set-of-edges), so every f in F lies on **some** simple cycle of \(H\cup F\) using another member of F. Each f whose ends are connected in H has just one singleton cycle \(C_f=P_f+f\), with \(P_f\) the unique forest path. Call these f local.

Call a forest edge a removable if it is on some \(P_f\) and a cycle through f omits a. Each local \(P_f\) contains a removable edge. Indeed the guaranteed qualifying cycle through f cannot contain all of \(P_f\) as well. Moreover if a is removable then for **every** local g with \(a\in P_g\) there is a cycle through g missing a. For g different from the witnessing f, take the symmetric difference of \(C_f\) and \(C_g\), which contains g and omits a, and decompose it.

Choose a set D of removable edges hitting all local paths, minimal by inclusion. For each \(a\in D\) there exists a private \(f_a\) with
\[
                               P_{f_a}\cap D=\{a\}.
\]
These are different designations. Set \(A=H-D\). This forest has no path between the ends of any f, so every cycle of \(A\cup F\) uses at least two designations.

Here is the remaining cyclicity check. For an arbitrary \(g\in F\) start with a cycle through g in \(H\cup F\). When \(g=f_a\) for some a, start with a cycle through g **omitting a**, available by removability. For each \(b\in D\) on the starting cycle toggle \(C_{f_b}\). This clears precisely that b from D, without ever toggling g. The result is even, contains g and uses no edge of D. Hence **one** simple cycle in its decomposition contains g. This proves the theorem on the forest. The private labels, or an equivalent independence argument, are needed when there is more than one deletion.

Equivalently, contracting the components of A gives a bridgeless, loopless multigraph on the designations. Parallel edges can occur. Their two-edge circuits do lift to simple cycles because G was simple. This is exactly where a third designation can still be lost.

## 3. Exact loads and an integral two-thirds

Drop all bridges of \(A\cup F\), which removes no designation. In a uniform even subset of the remaining graph every edge has probability one half, by toggling a cycle through it. Decompose each outcome into simple cycles. All qualify by §2. Averaging and doubling gives the stated loads, including unit loads on every retained outside edge.

For (1), on each remaining component put T equal to its odd-degree vertices. Every T-cut has odd size and hence size at least three. The vector with every coordinate \(1/3\) covers the T-cuts. Use the [Edmonds–Johnson T-join theorem as stated in Theorem 2.16](https://d-nb.info/120876487X/34#page=21), assigning weight zero outside F. There is a T-join of cost at most \(w(F)/3\). Its complement is even, and all cycles of its simple decomposition still qualify. This proves (1).

There is a sharper blockwise conclusion when no simple cycle uses three marks. In that case [the two trees](pair_tree.md) give a packing of any even subset of F, so only one lightest designation can be lost when \(|F|\) is odd.

## 4. Actual toll in the recurrence

For any nonnegative toll q and rewards w satisfying
\[
              \sum_{e\in C}q_e\ \ge\sum_{e\in C\cap F} w_e
\]
on the qualifying simple cycles, the sum of q on just the nonbridges of the constructed \(A\cup F\) is at least \(w(F)\). One may put zero cost on F. Every other outside edge can be omitted from this inequality. In particular, if every such cycle in one block obeys
\(\lambda |C\cap F|<\sum_{e\in C-F}q_e\), then \(\lambda |F|<q(A)\).

Apply this at the deletion threshold of [nonisolated layers §§3–4](../astra63/nonisolated_layer.md#3-a-consequence-for-incomplete-menus), after higher price slots have been removed, separately in every remaining block with at least two marks of scale \([s,As)\). These are real edges and all cycles used in a single test are in the block. Its interpolation gives \(\lambda=\gamma s/2\). The number of designations in the qualifying blocks is at most \(2Q/(\gamma s)\), improving the old \(8Q/(\gamma s)\). Thus for the same absolute block constant \(C_*\)
\[
                     h(s)\le {2Q\over\gamma s}
                            +C_*(1+z+h(As)).                     \tag{2}
\]
The [relative interval calculation](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) uses the identical replacement whenever the two designated menus give the interval needed there, including when an extra section inside those two slots pays the deficit. Use the **actual** \(\lambda\) furnished in that instance. Nothing in the new forest itself fills an arithmetic gap in a pair.

In [the repeated-section accounting](many_partners.md#5-a-separate-accounting-with-no-repeated-use-of-an-outside-edge), one may cover two thirds of the common class integrally, or all of it fractionally. Each paid pair exposes at least three physical sections using its two slots. The actual internal activation bill there persists. A third **distinct logical slot** on a cycle is a stronger requirement.

## 5. Checks

[PairForest.lean](PairForest.lean) proves the simultaneous deletion step in an abstract finite binary space. The input frame has a designated set meeting every nonzero vector and one support-minimal witness with a companion through each designation. These hold for the even subsets after the **initial** forest construction. The proof chooses a minimal hitting set, constructs the repairs and finds a support-minimal surviving vector through every mark. [The receipt](check_pair_lean.txt) lists the axioms on both toolchains. The graph construction of the initial frame, the T-join theorem and the averaging argument are separate written inputs.

[Finite controls](check_pair_tree.py) and [receipt](check_pair_tree.txt) use the actual cycles in all 2-connected atlas graphs through order six for all designations of size at least two. They construct the forest and carry out the simultaneous deletions, then check the weighted estimate and uniform loads on a subcollection by exact enumeration of even subsets. They also test the triple-free assertion through seven vertices.
