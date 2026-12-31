# A linear count of proper prices out of one specified entrance

31 December 2026 UTC. This version of [two-deletion counting](two_deletion_count.md) works in a private component with many exterior labels and a **specified entrance**. It has no 3-connectivity assumption. All prices are actual contacts, not prices of passages visiting an intermediate label.

## 1. Statement

Let W be a nonempty connected open interior with \(r\ge2\) distinct exterior contacts forming a set C. Each has at least one edge into W. Keep W and the edges between W and C, with no edges within C. Assume this finite simple graph H is dyadic-free, of order at most the one-defect minimum N. Write d for the number of sites of W below degree three in H, with no condition on the contact degrees.

Fix one \(x\in C\). For \(u\ne v\) in C let \(A_{uv}\) be the set of lengths of proper \(u,v\) passages, with all internal sites in W. Put
\[
           b=\max_{u\ne v}\max A_{uv},\qquad
           K=\sum_{u\in C-\{x\}} |A_{xu}|.
\]
There is an absolute constant C' such that
\[
                    b\le C' (K+d+r^2\log(2+b)).                \tag{1}
\]
In particular for bounded r, \(b=O_r(K+d)\). When \(d=o(b)\) and r is bounded, some one fixed destination furnishes \(\Omega_r(b)\) different lengths at the original x. This differs from using the whole graph allowing repeated boundary visits. It is also a quantitative extension of the bounded-contact case in [one-deletion counting](one_deletion_fan.md#4-records-with-few-distinct-boundary-sites), without any hypothesis on the number of physical incidences to a retained contact.

## 2. Counting all the extra powers

Choose \(z\in C-\{x\}\) with longest proper \(x,z\) price m at least \(b/2\). For this, if x is not already an end of a longest proper passage, take an x approach in W to its first internal hit on that passage. One of the two halves of the passage from the hit suffices. The approach need not be used in any other test.

Delete the other contacts \(Y=C-\{x,z\}\) for the choice of P, a longest \(x,z\) path in the resulting graph. We still keep their incident edges in H for all comparison and degree checks. Any path between the ends of P avoiding Y has price in \(A_{xz}\). Work directly on the vertices of this physical path.

A **spoke** here goes from a site of P to a label \(y\in Y\), with open interior off P and inside W, and has power length, allowing one or two. From any family disjoint off P and Y with distinct edges, allowing repeated contact sites on P, there are at most
\[
                        K+O(r\log(2+b))                        \tag{2}
\]
spokes. Indeed except at the terminal z, append one such spoke to the prefix of P from x to its foot. This is a proper passage from x to y. For fixed y all the resulting lengths are distinct: equality at different feet gives a dyadic cycle at twice the larger power using the two spokes and the intervening rail portion. At an equal foot the same comparison holds, since equal unit edges there would be duplicates. At z, every spoke to y itself has price at most b as a proper \(z,y\) passage. There is at most one per power and y, by the same test. The argument works unchanged with P replaced by any other proper \(x,z\) passage, even a nonmaximal one.

We use the ordinary assignment on P. Chord ends cost \(O(|A_{xz}|)\) by [the chord bound](power_ear_count.md). Direct incidences to Y are paid by (2). At most d interior sites on P need be left unassigned. Assign each other remaining internal site to an incident component U of \(W-V(P)\). If a components receive assignments, the total assigned sites are at most \(4a+O(|A_{xz}|)\) by [the tree estimate](tree_normalization.md#an-ordinary-terminal-count) with P longest after deletion of Y. Thus the components containing one of the original d defects cost \(O(d+|A_{xz}|)\) assignments. Keep one distinct assigned site per remaining component.

Every such U has a power passage between two different contacts from \(V(P)\cup Y\), in H with all its real incidences retained. Otherwise the [full-component fold](linear_terminal_unbounded.md#2-keep-the-assigned-foot-and-every-powered-tip) gives a smaller one-defect graph. A sole contact is impossible by the same comparison after possible leaf pruning. The comparison is strict because other sites of P are omitted. Bounded m may of course be handled directly in (1).

* Components with any power passage between two **different** Y sites are at most \(O(r^2\log(2+b))\). Use one such per component. It has price at most b. At any fixed Y pair and price two different witnesses would give a dyadic by doubling that power. In fact the fixed-power graph on Y is simple and dyadic-free, so the stronger bound \(O(r\log(2+b))\) holds by 2-degeneracy of a projection of order strictly below N. Either bound suffices for (1).
* Components with any power between Y and P are paid by (2), choosing one per component.
* All remaining ones have a power between P sites. There is **no** powered passage involving a Y site in any of them.

## 3. The last class

Apply [two-deletion counting §4](two_deletion_count.md#4-the-ordinary-power-hull-proof-with-one-additional-exterior-label), using the **entire Y** as extra exterior labels. We give the changes. For each U take the P hull of the assigned site and every powered tip between P sites. Wide records cost \(O(|A_{xz}|)\) using only the retained P contacts and the P power witnesses via [the wide-record calculation](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records). No label in Y is present on a tested terminal path.

At the narrow records the [one-sided and whole-hull folds](linear_terminal_unbounded.md#5-narrow-records-and-a-safe-joint-fold) merge every exterior contact, including all Y contacts of U, and at most one further extreme contact. Any new dyadic or duplicate opens between two distinct merged contacts. Two P contacts would supply a powered tip outside the hull. At least one Y contact would be one of the classes already omitted, **including when both are in Y**. The retained leaf edges cannot be on a cycle. Thus the folds are safe. Full internal degrees hold because all U incidences were included. The other marking and clipping costs and order bounds are as in the cited proof, with a single folded label regardless of the number of contacts in Y.

We therefore have the same disjoint replacements with a linear supply of private service at their internal sites, each ending either on P or at an actual member of Y. Select disjoint spans and the random subfamily keeping target sites as in [the last step of the ordinary proof](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path). The new rail is still a proper \(x,z\) passage. True power spokes to Y are counted by (2) on that rail. The others return to the rail and are paid by the relative diameter, power and unit-step test there, with \(O(|A_{xz}|)\) positions. These tests are separate; a retained Y spoke has an actual physical endpoint and no internal visit to any other contact. This bounds the remaining records and proves (1). The fixed-power projection noted above in fact allows \(r\) in place of \(r^2\).
