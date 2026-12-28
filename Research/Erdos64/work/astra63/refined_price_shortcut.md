# Replacing the scale-band deletion in the genuine-exit proof

Use [the integrated genuine-exit proof](refined_exits.md) with \(R=10^9,\ K=(2R+2)D\). Retain its real-contact deletion rule, chain-end cut proof and numerical loss accounting. With [whole circuit widths](whole_circuit_width.md) and [circuit interpolation](turn_cost_interpolation.md), one may take
\[
                          A=10^6(2R+2).
\]
Thus \(G>AD\) is exactly the earlier gate hypothesis \(G>10^6 K\). The following is a substitute for the two-scale deletion step. No priced bridges or weighted joins are needed here.

Keep **every** retained nonbare chain at levels zero and one as a link with interval \([\ell,2\ell+1]\). Its interior is private and the unit graph is the remainder. There is no width cut. In a central block the low hull has diameter at most \(2H_i\) and the distance in the hull between any two accessible exits is at most \(2D\). In the anchored case go through the common anchor, and otherwise use a direct shortest path in the hull.

In each retained exterior tree, each unit fragment contains at most one real contact. A path between two such leaves would cost at most \((2R+1)2D<2K\) by using the hull paths at each center, and a passage between consecutive real contacts would violate the relevant minimum of at least \(G/2\). This applies first at level one. Hence a level-one unit fragment can attach to the parent hull only once, and the same argument applies at level zero. The original count gives
\[
                            m\ge T/2-e_0-e_1 .
\]
Every nonbridge unit block is in S or one low hull, since unit fragments are glued at single sites in a forest of blocks. Its diameter is therefore at most \(2H_1\).

For clarity consider simple circuits of Q after contracting all unit components. Before identifying the contacts of each base, its own exterior trees contract to forests of links. Identifying all contact-bearing vertices with the same base vertex makes each simple projected circuit a path between two different contact-bearing fragments in one tree, with no internal contact-bearing fragment. This holds also for loops and digons. A level-one group meets the projection of the parent only at the single contracted site of its base hull, which is connected and unit. No simple projected circuit can mix two such groups or two different levels.

Hence each simple projected circuit has a lift paying at most \(2K\) fixed units through the exterior tree and at most \(2H_0\) through its base. The latter is a shortest S or level-zero hull return. Its exterior path between contacts is proper, since an internal contact would give an intervening contact-bearing fragment. Alternatively split at consecutive real contacts. Therefore
\[
        j(C)\le 30K,\qquad w(C)\ge\ell(C)\ge G/2-2K>100(30K).
\]
Only shortest turns and a bound for the **entire** link width on each simple projected circuit are used. Apply the cited price lemmas. This gives the strict lower inequality on every real circuit and fixes the preceding power on the shortest lifts. For the upper thresholds, use bounded first passage in the actual nonbridge unit blocks of diameter at most \(2H_1\). The needed paths have cost at most \(12H_1+3\), smaller than the relevant band gap \(w(C)+2\). Increase one turn block at a time to obtain the required upper test with the same power.

For the minimal unmarked two-edge shore J use [the full cut argument](refined_exits.md#cuts-after-the-refinements). Its base is restricted to witness paths of length at most L or \(H_0\), so the unit-cost argument applies inside J without shortcuts through its complement. Attached regions are whole. A child-base restriction uses just one exterior level, now with base diameter at most \(H_0\). The strict lower and upper comparisons transfer to the selected nonbridge block of J and give the same two-mark contradiction.

The connected and two-mark conclusions of damaged offsets now apply to the full retained graph with no change to the upper bounds for deletion costs. In particular the integrated arity sum estimate is valid with this A. The first accessible obstruction also gives [a compatible outside return](returned_exits.md) by using this version in its zero-exception contradiction. One may also charge two deleted incidences per nonbare chain left unpriced, as in [the missing-chain alternative](refined_mass.md), including a chain with a failing constituent. A charged chain need not itself have supplied a real interval.
