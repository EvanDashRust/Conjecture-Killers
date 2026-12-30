# A summed price bound even for hubs on the switch path

30 December 2026 UTC. This extends the [return entropy bound](switch_hub_entropy.md) to repeated arms with **occupied** endpoints, under the direct-arm privacy assumptions below. A marked site of the old path can lie between a proposed pair of contacts. The proof accounts for that obstruction when several shortcuts are used together.

## 1. Statement

Use the actual switch path of [the common-diameter result](switch_hub_load.md#1-actual-data-and-conclusion) in a finite simple dyadic-free graph. Thus the step from \(v_i\) to \(v_{i+1}\) has two actual paths of lengths \(d_i,d_i+2\), with disjoint supports between steps except consecutive joins. Take Q to be the union of just these paths, and \(x_j=\sum_{i<j}(d_i+1)\), \(L=x_s\). Select t distinct contacts from the boundary sites \(v_j\) with the regularity condition
\[
                         x_j-x_i\le A(j-i)
\]
for any two contacts in order, \(A\ge1\) fixed.

Each assigned contact has a positive length arm to one prescribed vertex y called its hub. The hubs are distinct from all assigned contacts. Different arms are disjoint except for common hubs, and every arm has open interior and edges off Q. A hub may be anywhere, including **inside a switch step** on Q. Write \(H_y\ge1\) for an upper bound on the arm lengths at y and \(n_y\) for its contact count. Then
\[
             \sum_y n_y\log_+(n_y/H_y)\le C_A(1+L).             \tag{1}
\]
As in [the exterior theorem](switch_hub_entropy.md#1-the-estimate), \(t\ge\delta(1+L)\) implies \(\sum H_y\ge c_{A,\delta}t\). In particular the bill uses the longest chosen arm per hub, not the sum of its arm lengths. For actual slots one sufficiently short simultaneous choice at each assigned access suffices. One may discard contacts which are themselves hubs at a loss of at most the number of hubs.

Give any hub in Q a coordinate \(z_y\), using the boundary coordinate if it is a boundary site and any point strictly inside the corresponding step interval otherwise. This use of a coordinate does not claim that an interior site lies on both paths of its step. Separate the contacts of a hub into at most four classes by the following two tests:

1. They have the same phase, the parity of their chosen arm length plus \(\sum_{i<j}d_i\) at \(v_j\).
2. When the hub lies on Q they are on the same side of \(z_y\).

In each class a pair of contacts has a return through its hub of price at most \(2H_y\), not using any other site of the section between those contacts. Whenever all the contacts being considered are in an interval J and all their hubs are outside its closed extent, apply the exterior theorem on the contact hull in J. In particular the **incidence bound of its Section 3** costs \(O_A(1+|J|)\) regardless of how many hubs there are, or how far they occur from J. We shall use this without any lower density hypothesis.

## 2. Modified coverage test

Set \(\epsilon=\theta=1/(1000A)\) and \(\xi=1/64\). Count incidences \((x,r)\) just as in [the entropy proof](switch_hub_entropy.md#3-counting-contact-scales), requiring a mate in the same class, distance \(d\in[r,2r)\) and \(d\ge 2H_y/\theta\). Here r runs over powers of two starting with one. Choose one interval K as witness per incidence. The greedy disjoint parent selection, the charge for witnesses crossing a parent boundary, and the entropy lower bound all carry over, with a constant factor change because of the four classes. It suffices to give the recursive bound inside one selected parent I of length w, whose closing hub is external to I by construction.

Use the same length-maximizing selection inside I, still using each hub at most once and avoiding the parent hub. Every interval has assigned contacts as its two ends. Intervals are pairwise disjoint including ends and have length at most \(\epsilon w\). Permit the following options.

* At a hub external to I, use all same-class returns spanning at least \(2H_y/\theta\).
* For a hub inside I let \(G_y\) be the gap between successive assigned contacts containing \(z_y\) in its open interior. Both of its endpoints are in I. Write \(g_y=|G_y|\). From x take the arm to y and continue from y **away from x** to the farther end \(a_y\) of that gap. Use the part of one option path containing y and then the necessary steps in the gap. Its continuation costs at most \(2g_y\), since a whole step has cost at most twice its midpoint increment. This gives a replacement on the interval from x to \(a_y\), with the continuation confined to that interval. Allow it when its actual cost is at most \(\theta\) times its span. It need not preserve parity.

These replacements can be made simultaneously. An internal hub used by an arm now lies in its own removed interval and does not obstruct the path elsewhere. Its continuation cannot pass through a different used internal hub because that other site would lie in a different removed interval. The old gaps are always measured between regular sites. The returns using external hubs visit no additional bank sites in I.

The selected intervals still cover less than \(3w/4\). Otherwise discard at most one parity-changing interval and use the remaining parity-changing intervals in pairs, the parity-preserving intervals singly. All intermediate cycles using the parent return are even. The center starts above a power \(D\in(w/3,2w/3]\), ends at most \((1/4+\epsilon+2\theta)w\), and drops by at most \(2\epsilon w\) in a step. At the crossing the unaltered length is greater than \(w/4\), so the same radius calculation as [the original coverage test](switch_hub_entropy.md#2-what-a-single-enclosing-shortcut-forbids) forces D.

## 3. Paying the escaping witnesses

Write U for the uncovered part and O for the union of intervals in I with uncovered fraction below \(\xi\). Again \(|O|\le25w/32\). Recurse only on witnesses lying in single components of O. A witness not so contained will be called escaping, and it has uncovered fraction at least \(\xi\). The same is true of every interval containing it.

All escaping witnesses of hubs **external to I** already cost \(O_A(w)\) by the exterior incidence bound on I. Thus consider only internal hubs. Pay all scales with \(d>\epsilon w/4\) directly for \(O_A(w)\) sites with scales. For the remaining K of a hub y define
\[
                    D=\max_{u\text{ end of }K}|u-z_y| .
\]
The ends are on one side of \(z_y\), so \(D\ge d\).

**Distant internal hub.** If \(D>\epsilon w/2\), both ends are at distance at least \(\epsilon w/4\) from the hub. Partition I into a fixed number of cells of length at most \(\epsilon w/8\). Witnesses crossing a cell boundary cost \(O_A(w)\) by integer counting near each boundary and geometric summation of r. For the witnesses in each cell the hubs are external to that cell. Use the exterior incidence bound there and sum. The total is \(O_A(w)\), including possible singleton cells.

**Large gap at the hub.** If \(g_y>\theta D/8\), both ends of K lie in one flank of \(G_y\) of length at most \(8g_y/\theta\), outside its open interior. For each distinct gap apply the exterior incidence bound in those two flanks, using together all hubs in the gap. The gap lengths sum to at most w and each is at least one, so this costs \(O_A(w)\).

In the remaining case the direct candidate from the farther end of K to \(a_y\) is available. Its interval P contains K, its length p lies between D and \(D+g_y\), and \(p\le\epsilon w\). Its cost is bounded by
\[
           H_y+2g_y\le \theta d/2+\theta D/4\le\theta p .
\]
Since P contains an escaping witness its uncovered part has length at least \(\xi p\).

**Large selected interval at an endpoint.** If any selected interval J of length at least \(\xi d/4\) contains an endpoint of K, the witness crosses its boundary. Charge \(O_A(|J|)\) by the boundary argument of [the entropy proof](switch_hub_entropy.md#3-counting-contact-scales). This includes the farther end of P when it is covered by a selected J of length at least \(\xi p/4\).

Suppose the other end \(a_y\) belongs to a selected J with \(|J|\ge\xi p/4\). By the preceding charge K is disjoint from J. Indeed if K met J it would pass from J toward its own farther end, or be contained in J, since \(a_y\in J\) lies beyond K. Both contacts of K are within \(4|J|/\xi\) of J. If \(z_y\in J\), use the exterior incidence bound in the two flanks of J up to this distance, clipped to I. If \(z_y\notin J\), the gap \(G_y\) is immediately adjacent to one end of J, as it contains no assigned contact in its interior. In this case K is beyond that gap on the same flank, allowing the nearer gap endpoint as a contact. Apply the exterior incidence bound in the portion of this flank beyond the gap, again only to distance \(4|J|/\xi\) from J. There are at most two such adjoining gaps per J. All uses group the hubs in the indicated interval together. This costs \(O_A(|J|)\) per J, hence \(O_A(w)\) in total.

**Remaining candidates.** Now the two ends of P meet selected intervals of length less than \(\xi p/4\) each, if any. Replacing all intersected selections and the possible previously selected interval of y by P proves that the selected length \(l_y\) at y is at least \(\xi p/2\). This uses only the coverage objective, before any parity discard. Thus both contacts of K lie within \(2l_y/\xi\) of \(z_y\). On each side of that coordinate the one-tree bound (3) of [the entropy proof](switch_hub_entropy.md) applies. It gives \(O_A(l_y^{1-\alpha}H_y^\alpha)\) possible contacts over both sides. For each, since \(2H_y/\theta\le d\le p\le2l_y/\xi\), the logarithmic number of scales is absorbed as before. This costs \(O_A(l_y)\) per selected hub and \(O_A(w)\) in total.

The total incidence count is therefore \(O_A(1+L)\) by the same disjoint recursion, proving (1). Nothing in the argument treats a hub lying inside an unchanged passage as an available outside endpoint. In particular an access through a further site of Q, or a pair of arms meeting before their designated hub, is not included merely by having bounded length.
