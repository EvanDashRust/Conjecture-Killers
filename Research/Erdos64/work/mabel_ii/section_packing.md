# A linear vertex packing of short cycles with repeated full sections

1 January 2027 UTC. This gives actual disjoint simple cycles with independently adjustable physical sections beyond a prescribed fixed price. The proof uses [the identical-section lemma](repeated_sections.md), [marked slot loss](../astra63/marked_slot_loss.md) and the written dependencies specified below. There is a direct proof for graphs below N. A second proof uses the existing physical path estimates to handle arbitrary ambient orders.

## 1. Statement

Let G be finite, simple and dyadic-free, of order n. Take a set Z of z vertices containing every vertex of degree below three and every cutvertex. In particular a 2-connected graph needs no marks beyond its bivalents. Use the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction) N, allowing infinity. Fix integers \(J\ge1,r\ge3\).

There are finite \(C,D\) depending only on J and r such that
\[
                        \boxed{n\le C(1+z+t+n/N).}                 \tag{1}
\]
Here t is the size of **any inclusion-maximal packing**, disjoint on all vertices and avoiding Z, of the following subgraphs W of order at most D.

* W is an ordinary 2-connected body below N. Its nonports have all their incidences in G inside W.
* A genuine simple cycle in W has r disjoint copies of the **same** ordinary body from the finite list \(\mathcal L_J\) of [repeated sections](repeated_sections.md). They have true maximum at least J. The cycle uses each between its two ports. Every tuple of through paths in those copies produces a simple cycle, with the same exterior.
* A terminal traversal of W uses those same r copies with the same simultaneous freedom. All the sections avoid the ports of W and have their original internal stars. One may use either direction through a section.

In (1) we use \(n/N=0\) for infinite N. At \(n\le2N-1\) the last term costs less than two, so the bound is \(O_{J,r}(1+z+t)\). In particular at sublinear z along a growing sequence in this range one obtains linearly many vertex-disjoint cycles of bounded length, **even after including all alternatives**. A second finite pigeonhole gives a linear family with the same W, same r sections, same exterior and same menu throughout the family. One can require the same oriented sections in cycle order, by choosing an orientation of the cycle through the selected slot. Maximality may instead be imposed just on the smaller cycle supports, with t then counting those supports. Mark all already used sites in either version.

The statement applies to a hypothetical least one-defect graph and to a least minimum-degree-three graph, at their **own** orders. The first is 2-connected. The second has order at most \(2N-1\) and has at most one cutvertex by [the two-side equality](../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). Its unique possible cutvertex can be included in Z. No maximum degree, post-deletion connectivity or half-density condition is used.

## 2. Local compression after a packing

Mark the union of Z and all used sites, at cost \(b\le z+Dt\). Take \(D=F(F(A))\) as in [repeated sections §4](repeated_sections.md#4-a-finite-list-and-two-actual-ways-to-close). A test is a simple dyadic-free graph of order strictly below N with marks E. All unmarked sites are full. They are distinct sites off the new marks in G. Their induced graph is literal and every edge at an unmarked vertex represents a different actual incidence there, allowing renaming only of its **marked** neighbors. In particular a full physical star in the unmarked part is an actual full star. We never unfold a cycle that goes through a renamed vertex.

Take the inclusion-maximal connected nonempty unmarked sets U with at most two outside neighbors. We recall the argument from [local compression](../astra63/folded_boundary_loss.md#3-one-successful-fold). Such a set has exactly two outside neighbors, by strict comparison on the set and a possible sole neighbor, pruning the latter if a leaf. Two intersecting maximal sets would have union boundary at most two by submodularity, since any component of their intersection needs at least two outside neighbors. Two adjacent disjoint ones absorb at least one neighbor of each. Both cases contradict maximality. So the maximal sets are disjoint and nonadjacent. Both contacts of each belong to the remaining vertices.

On the remaining sites use one logical edge at each pair supporting such pieces, grouping **all** pieces at that pair and any direct edge there. Other edges are bare. In each nonbare group both contacts have degree at most two, since degree three at one contact would give a smaller one-defect graph after possibly pruning the other if a leaf. By [the ordinary block-chain construction](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) the group has a chain of ordinary nonbridge blocks with actual unit joins or identifications. A branch at a single joint would itself violate strict comparison there. Two consecutive bridges would leave an extra low site. These observations also handle a direct edge grouped with a nonbare alternative.

**Every nonbridge block in such a slot has order at most D.** Otherwise [repeated sections §4](repeated_sections.md#4-a-finite-list-and-two-actual-ways-to-close) produces a W of order at most D strictly inside the block, missing both its chain poles. All possible marked sites of the block are poles. Thus every site of W is unmarked and its nonports have their real full stars, since all their neighbors in the test lie in W. It is an additional eligible packing member in G. This contradicts maximality even if one of the two contacts has very high degree in G or one marked name represents many sites. The same proof works for a maximal packing of cycle supports by using the support inside W.

An unmarked logical set with at most two outside neighbors would lift by including all incident pieces. A connected component containing a retained site contradicts maximal removal. Apply [the bounded-child test](repeated_sections.md#2-the-bounded-child-test) and marked slot loss to the simple remaining graph. Its order v satisfies
\[
                     v=O_D(1+|E|),\qquad e\le 2v                 \tag{2}
\]
for e logical edges. Indeed a subgraph of logical minimum degree three would restore to a forbidden physical subgraph of minimum degree at least three, using the private slots with all their internal stars. This proves 2-degeneracy. Every nonempty test has a mark by strict comparison, so the 1 in (2) is harmless.

## 3. Direct return bill below N

For a 2-connected G of order strictly below N take G itself as one test, padding to three marks. Its compression is bridgeless. To see this for a slot xy, take another retained site w. Reach x from w avoiding y and reach y from w avoiding x, stopping at first hit. Neither path needs any part of that slot, which has no other exits. Projecting and simplifying the union gives a real logical bypass. The same proof covers a bare edge. Padding keeps a third site.

On any simple logical cycle of length h let k count all its ordinary blocks, over all slots, and a count actual units. Then \(a\le h+k\). For \(k\ge D\) the unit pairs on D terms and the overlapping translates in [the bounded-child test](repeated_sections.md#2-the-bounded-child-test) give an interval with upper endpoint minus twice the lower endpoint at least
\[
                                k-h-3D^2 .
\]
The cycle lifts all the choices, so this is negative. Thus \(k\le(2+3D^2)h\), also for smaller k. Average over the uniform binary even edge set, first decomposing it into edge-disjoint **simple** cycles. Each edge has marginal one half by toggling a cycle through it. The sum of block counts over all slots is at most \((2+3D^2)e\). A nonbare slot has at most D times its block count in open sites since there are no consecutive bridges. This and (2) give \(n=O_D(1+b)\).

One can also stop with a local certificate for a general partial region at strict order. By (2) only \(O_D(1+b)\) logical sites and slots remain if there is no new packing member. The same sum bound holds over all **nonbridge** slots together, decomposing the even set as above. All further volume must be on bridge chains of bounded blocks. A long serial chain need not give a cycle through three of its blocks.

## 4. Arbitrary order by literal paths

This proof also covers arbitrary cutvertex sets as in §1. Put
\[
                 V=\min\{N,n/(1+b)\}.
\]
If V is bounded by an absolute constant depending on J,r, (1) follows. For large V use [the folded star cover](../astra63/folded_star_cover.md#1-statement) with all b sites as initial marks. It supplies a set Y of size \(O(n/V^\rho)\), containing the initial marks, and tests as in §2, of total marked count \(O(n/V^\rho)\), for absolute \(\rho>0\). Their unmarked parts partition \(G-Y\) with exactly the incidence convention of §2. Thus all remaining logical sites and edges together cost \(O_D(n/V^\rho)\).

In each nonbare slot choose one path between its contacts through its full block chain and remove the two contacts. Use a path with nonempty interior, possible also if a direct edge was grouped. With k nonbridge blocks the open part of the slot has at most Dk sites, and the open path has at least \(k-1\) sites. These open paths are **literal vertex-disjoint paths in G**, even across tests, since all internal sites are unmarked. The cost of adding one per slot is already paid in (2). No path joins two real sites by turning at a folded name.

Each nonsingleton path is inside a 2-connected block of G. Indeed it avoids every cutvertex, and a bridge between two noncutvertices could only form a whole component of order two, both sites initially marked. Pay singletons directly from (2). The [arbitrary-order path estimate](../astra63/all_scale_paths.md#1-the-result) bounds the total order of the remaining paths by
\[
       O_D\!\left(n\left(\frac{1+b}{n}+V^{-\rho}+\frac1N\right)^\delta\right)
\]
with absolute \(\delta>0\). Counting all open sites by the Dk estimate gives
\[
               n=O_D(n V^{-\delta'}),\qquad
                  \delta'=\min\{\rho,\delta,\rho\delta\}>0 .
\]
So V is bounded. This proves (1) with the **actual** order term. At arbitrary ambient order the statement can be vacuous for small finite N.

## 5. What an eligible cycle pays

Each member of the packing is a private physical subgraph. At sufficiently large absolute r, [the repeated-menu estimate](repeated_sections.md#5-cost-and-limits-of-the-packing) gives at least \(c rJ\) **other edges** on each cycle outside its r selected sections. They are paid on disjoint supports. In particular a family of t such members costs at least \(c rJt\) sites. This uses the actual single-cycle sum, with no assumption on the congestion of unused approaches. For r equal to three use the true three-menu addition test.

This gives the requested extra freedom at every fixed physical price threshold, even for arbitrarily large fixed numbers of copies. A packing of such cycles may occur inside expensive slots, and its proportionality constant can decrease with the threshold. The result gives no lower bound on the fraction of a **specified logical circumference** paid by these sections and no price-independent upper bound on their exterior toll. The [ceiling hypotheses](MabelRestart.md#1-what-to-use-at-a-maximizing-opening), the [order transfer](transfer.md) and a finite first-failure test remain separate.

The [finite checks](check_sections.py) and [receipt](check_sections.txt) cover the two-contact deletion and local three-neighbor test on atlas examples, the cut and joint compatibility alternatives, and actual disjoint or shared interfaces. The complete cycle enumerations use dyadic-free examples with extra bivalents. The numerical bounded-slot tests enforce the raw order bound \(p_i\le B-1\). The script does not verify the asymptotic comparison inputs.
