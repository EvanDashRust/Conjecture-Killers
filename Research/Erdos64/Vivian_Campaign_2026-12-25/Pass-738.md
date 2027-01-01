# Pass 738 — private near-antipodal switches in arbitrary near-cubic regions

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass turns part of the general short-cycle obstruction of [Pass 737](Pass-737.md) into real, independently selectable path-length choices.

For an arbitrary actual region U of order u in a true minimum, denote its ambient degree surplus by X and its outward **edge** cut by c. If X+c≤u/1000 and u is large enough for the explicit logarithmic short-cycle cutoff below, we produce
$$
                  \boxed{\text{at least }\frac{u}{144(g-1)}
                         \text{ private length switches},}
 \qquad g=2\left\lceil\log_{3/2}(u+1)\right\rceil+1.
$$
Thus the bank has order Ω(u/log u). Each switch uses a real induced cycle, has two actual exterior endpoints of original degree three, and provides two simple paths differing in length by one or two. All chosen cycles are disjoint, all endpoints are distinct and outside the entire chosen cycle family, and every endpoint retains **two real neighbors in the residual region** after deleting the chosen cycle bodies.

Applied to arbitrary radial balls, this gives a new alternative: a fixed two-layer increment, a substantial ambient high-degree surplus, or a sizeable private adjustable-path bank. We do not yet know how to assemble all these switches on one eventual cycle.

## 1. Notation and a different deletion economy

As in Pass 737, H is a true order- and edge-minimum dyadic-free graph in the ordinary class or the enlarged class allowing one bivalent site. Thus there are no high-high edges, where high means ambient degree at least four. We write d_0≤1 for the possible genuine degree defect.

Take any nonempty induced vertex region U, not necessarily a ball and with no bound on ambient maximum degree, and set
$$
 u=|U|,\quad X=\sum_{v\in U}(d_H(v)-3)_+,\quad
 c=|E_H(U,V(H)\setminus U)|.
$$
In particular the actual degree sum of H[U] is at least 3u+X-c-d_0. Here c is the **number of edges** crossing the cut, not the number of distinct outside labels. Later we use the proper-layer edge bound to recover a vertex-growth conclusion.

For an integer cutoff g≥4, choose a family of vertex-disjoint actual induced cycles of length less than g in H[U], of maximum cardinality, and among these minimize the total cycle length. This is a conceptual finite extremal selection, not a proposed exhaustive computer search. Denote by s the number of ambient low sites (degree at most three) in the entire chosen family.

Delete all their cycle edges, and delete additionally every U-edge incident to a high vertex of any chosen cycle. Because every cycle has at least half low sites, the first deletion costs at most 2s edges. Each ambient high site with degree d≥4 satisfies d≤4(d-3); hence the second deletion costs at most 4X edges, no matter how concentrated the high degrees are. Overlap between the two deletion lists only reduces the actual cost.

Let J be the graph remaining on the full vertex set U. Every selected low vertex has remaining degree at most one, and every selected high vertex has remaining degree zero. Every deleted edge has an endpoint on the chosen cycle union. Consequently every shortest remaining cycle, if one exists, avoids this union and retains all its chords from H[U]. A remaining cycle of length less than g would give an induced such cycle disjoint from the entire chosen family, contradicting maximum cardinality. Thus
$$
 \operatorname{girth}(J)\ge g,\qquad
       2e(J)\ge3u-7X-c-d_0-4s.                                \tag{1}
$$
Moreover
$$
                     Z(J)\le c+d_0+8X+4s,                    \tag{2}
$$
where Z is the sum of positive degree deficits relative to three.

This is a different deletion economy from Pass 737. There we left high labels in place and packed disjoint low supports, with possible sharing of high vertices. Here the cycle bodies really are vertex-disjoint. We pay for removing the high stars by the actual ambient surplus X. This avoids a factor proportional to g in converting a low-support pack to a vertex-disjoint pack.

Choose
$$
        r=\left\lceil\log_{3/2}(u+1)\right\rceil,\quad g=2r+1.
$$
The self-contained irregular Moore bound in Pass 737 gives average degree of J at most 1+u^{1/r}<5/2. Combining with (1),
$$
                     \boxed{4s+7X+c+d_0>u/2.}               \tag{3}
$$
This supplies substantial real vertex-disjoint short-cycle support in the low-cut, small-surplus regime. We now obtain the needed attachment geometry.

## 2. Near-antipodal low-label choices

Discard a cycle containing the actual bivalent defect, if present (at most g-1 vertices). Every vertex v on any remaining chosen induced cycle C has at least one incident edge leaving that cycle, because it has at least three ambient neighbors, but only its two cycle neighbors are in C.

Call a port v eligible if it has a spare actual neighbor x outside C with all three properties:
* x is in U;
* its ambient degree in H is exactly three;
* all three neighbors of x are in U.

At each eligible port fix one such label x. At each ineligible port fix any actual spare edge, which exists since we removed the defect cycle. The endpoint of this edge must fail one of the eligibility properties. Over all disjoint remaining cycle bodies, the number of ineligible ports is at most
$$
                              4X+4c+2.                       \tag{4}
$$
Indeed edges charged to a high label in U total at most its summed degrees, at most 4X. Edges charged outside U belong to the edge cut (at most c). A genuine defect label offers at most two incidences. Finally there are at most c degree-three labels in U with a neighbor outside U, and at most three incidences at each, costing at most 3c. These are counts of genuine edge incidences at the specified target labels. Repeated or reciprocal targets do not evade the accounting.

We need two eligible ports at a nearly antipodal separation whose chosen labels differ. This is stronger than merely knowing that some spare edge exists at each vertex.

**Port lemma.** If a chosen cycle of length n has fewer than n/5 ineligible ports, it has two eligible ports with distinct chosen labels and shorter cyclic distance
$$
                            d=\lfloor(n-1)/2\rfloor.
$$

Proof: form the shift graph on the n cycle positions, connecting positions differing by d modulo n. It consists of one or two actual cyclic components, according to the gcd of d and n; the only excluded small case n=4 is already forbidden in H.

Suppose every pair of adjacent eligible positions in this shift graph has the same chosen exterior label. Every consecutive run of eligible sites must then be monochromatic.

For odd n≥5, four steps in the shift direction have displacement 4d≡-2 modulo n. Hence a run of five eligible vertices with that same exterior label would give two vertices separated by two original cycle edges, both adjacent to the same outside label. They form a real square with the intervening original vertex, impossible. For even n≥6, two shift steps have displacement 2d≡-2, so the same argument rules out a run of three eligible vertices. A wholly eligible monochromatic shift component is also impossible for the same reason. For n=3, a monochromatic eligible component containing at least two distinct ports gives a square using the third original triangle vertex.

It follows that each shift component has an ineligible vertex, and its eligible runs have length at most four. Thus the total number of eligible sites is at most four times the number of ineligible sites. This makes the total cycle length at most five times the ineligible count, contrary to the hypothesis. The lemma is proved.

The disjoint family lets us apply (4) to all cycles that do not qualify for this lemma. Their total physical cyclic volume is at most 5(4X+4c+2). Thus the total cyclic volume V_good of qualifying cycles satisfies
$$
                V_{\rm good}\ge s-5(4X+4c+2)-(g-1).
                                                               \tag{5}
$$
We used s rather than the entire initial chosen order conservatively. This discard bound is based on actual ineligible-port incidences, so it does not multiply the loss by g for each individually bad port.

For every qualifying cycle choose one pair certified by the port lemma, and its corresponding two distinct actual labels. The two arcs between these ports have lengths d and n-d. Appending the actual spare edge at either end yields two real simple paths between the same two labels of lengths
$$
                        d+2,\qquad n-d+2.
$$
Their difference is exactly one when n is odd and exactly two when n is even. At this point these alternatives are genuine individually, but labels of different cycles may interact. Further separation is necessary.

## 3. Why chosen labels have unique incidence into their own donor

Let x be any chosen label of a qualifying cycle C. Its ambient degree is exactly three, and it is in U but outside C.

If x lies on another cycle in the entire extremal vertex-disjoint pack, its two cycle edges are inside that other body. Thus at most one of its incident edges can meet C.

Otherwise x is outside all bodies of the pack. Suppose it had two distinct neighbors in C. If |C|≥5, the shorter arc between the two neighbors plus their two edges to x forms a cycle of length at most floor(|C|/2)+2<|C|. The subgraph on its vertices contains a shortest induced cycle of still no greater length. Its vertices are all in C or at x, and therefore disjoint from the other original pack bodies. Replacing C by that shorter induced cycle preserves cardinality while reducing total cycle length, contrary to our tie-breaking minimum. If |C|=3, two such contacts form a square using the third triangle vertex, again impossible. The case |C|=4 was prohibited from the start.

We conclude that **every chosen label has exactly one neighbor in its own donor cycle**, not just one selected edge into that body. Its two other incident edges have endpoints in U by eligibility. This is why the minimum-total-length tie breaker matters: without it, an outside label could spend all three of its edges on the same donor and be isolated when that body was removed.

## 4. An independent bank with two remaining edges at each label

Let q be the number of qualifying cycles, called donor bodies. They are already pairwise vertex-disjoint. Make a simple conflict graph F on these q donors. Two distinct donors conflict if a chosen label of either:
1. lies in the other's body;
2. has a neighbor in the other's body; or
3. coincides with a chosen label of the other.

The last type is already included in type 2 because every chosen label is adjacent to its own donor. We explicitly count all physical conflicts, not merely incompatible abstract route labels.

For each of the two chosen label occurrences of a donor, the unique-incidence result supplies exactly one neighbor in its own donor, and at most two other neighbors. If the label itself is in another donor, two of its edges are the cycle edges in that other body; the membership and these two neighbors amount to one conflicting donor, not three. Otherwise at most two other donor bodies can contain its other neighbors. Thus each label occurrence is responsible for at most two conflicts. All conflicts have such an occurrence witness, so
$$
                         e(F)\le4q.
$$
There is an independent subfamily of size at least q/9: in a uniformly random order, every vertex earlier than all its neighbors gives an independent set of expected size Σ1/(1+d_F)≥q/(1+2e(F)/q)≥q/9, by convexity of 1/(1+d).

Retain such an independent subfamily. Its actual cycle bodies are disjoint by the initial packing. All selected labels are distinct and **outside the union of all retained donor bodies**, and each label is adjacent to exactly one vertex in that entire union. Its other two actual neighbors remain in U outside the retained donors.

Therefore we have a genuine switch bank: the two alternative label-to-label paths per donor are simple and physically realized by that donor; the interiors belonging to different donors are disjoint, avoid all chosen labels, and are free of the described cross-label obstructions. Choosing one alternative in one donor does not change the available alternative in another. The labels retain degree exactly two in H[U minus the retained donor bodies].

This does not assert all other residual vertices remain full-degree; some may lose edges to unselected ports of the deleted bodies. Nor does it assert the switch pairs are already connected by a common exterior path or cycle. Simultaneous *assembly* is still a distinct research problem.

## 5. Explicit elementary switch supply

Combining (3) and (5), and using d_0≤1, gives
$$
 \begin{split}
 V_{\rm good}
 &>u/8-\tfrac{87}{4}X-\tfrac{81}{4}c-(g+11).
 \end{split}                                                   \tag{6}
$$
This conservative expression absorbs the possible one defect, ineligible defect-label incidences, and discarded defect cycle.

If
$$
                  X+c\le u/1000,\qquad u\ge32(g+11),           \tag{7}
$$
then V_good>u/16. Since each good donor has at most g-1 vertices, q≥u/[16(g-1)]. The conflict selection of Section 4 yields
$$
          \boxed{k_{\rm private}\ge\frac{u}{144(g-1)}.}         \tag{8}
$$
This is a positive constant times u/log u, with actual independent paths and full two-neighbor residual endpoints. No ambient maximum-degree bound, specialized cell tiling, or search for counterexamples is involved. The price of high-degree vertices appears explicitly in X; the price of an incomplete region is the actual cut-edge count c.

### Radial consequence for arbitrary balls

Take U=B_r(v) of order u, with r≥1 and r+1 at most the eccentricity of v. Put A=|S_r|+|S_{r+1}|, the size of a complete pair of successive distance layers. Then
$$
                 c=e_H(S_r,S_{r+1})\le2A,
$$
since the graph of cross edges on those layers avoids the root, so has smaller order than H and is 2-degenerate by true order minimality. If A>u/4000, then |B_{r+1}|>(1+1/4000)|B_{r-1}|. Otherwise c≤u/2000.

Therefore, for u satisfying the size condition in (7), at least one of these occurs:

1. the complete two-layer block grows by more than the fixed factor 1+1/4000;
2. the interior ambient high-degree surplus exceeds u/2000;
3. the ball has the private switch bank (8), because c≤u/2000 and X≤u/2000 imply (7).

This is a stronger actionable structural alternative for slow near-cubic radial blocks than just requiring many short cycles. It isolates the high-surplus branch instead of pretending it has been dismissed. In the near-cubic slow branch the forced small cycles provide actual adjustable paths, rather than only a count of cyclic sites.

## 6. Conditional refinement using Ma's large-girth preprint

The following sharper lengths are contingent on the stated [Ma preprint, Theorem 1.4](https://arxiv.org/html/2612.42014v1#S1.SS2), as in Pass 737. We have not independently verified that theorem's full proof. The preceding result is independent of it.

The deletion economy in Section 1 works for any cutoff g and yields (2). With h(u)=1+log log(eu), the fixed-girth part of Ma's theorem, applied to dyadic-free J at the absolute cutoff g_0 (enlarged to at least four), would require
$$
                c+d_0+8X+4s>u/(100h(u)).
$$
The same qualifying-port accounting, minimal-length pack and independent selection are valid with this cutoff. Hence good mass is greater than
$$
      u/(400h(u))-22X-(81/4)c-(g_0+11).
$$
If X+c≤u/(20000h(u)) and u≥4000h(u)(g_0+11), good mass exceeds u/(1000h(u)); it produces at least
$$
                       \boxed{u/[9000h(u)(g_0-1)]}
$$
private switches on cycles of uniformly bounded length. This is Ω(u/log log u) actual switches, with unknown absolute girth constant.

Alternatively, for u≥n_0 and adaptive cutoff g=max{4,ceil(5000 log log u)}, the second part of Ma's theorem implies good mass greater than
$$
                       u/800-22X-(81/4)c-(g+11).
$$
If X+c≤u/100000 and u≥4000(g+11), this exceeds u/1600, hence there are at least
$$
                         \boxed{u/[14400(g-1)]}
$$
private switches of doubly-logarithmic cycle size. Again these are conditional sharper supply results, separate from the self-contained logarithmic-cutoff theorem. They do not independently prove the large-girth input.

## 7. How this advances the growth program

Pass 737 charged any stalled ball to a large bank of short-cycle low supports. The present pass shows that in a low-cut region where high-degree surplus is also sufficiently small, those cycles can be chosen with much stronger physical disjointness and attachment properties. The short-cycle obstruction then becomes an actual reservoir of singly- or doubly-adjustable paths with distinct, genuinely available two-neighbor residual endpoints.

The immediate next problem is to route many of these switches along a single real path or cycle, or to exploit the small separators that prevent doing so. It is essential to keep the condition about the unused residual labels, rather than assume any collection of independent switches constitutes one adjustable cycle. The high-degree-surplus alternative needs independent work as well. No unrestricted expansion multiplier, vertex ceiling, radius-seven floor or solution to the conjecture follows yet.

[Deterministic checker](check_pass_738.js), [receipt](check_pass_738.txt): near-antipodal shift-pattern checks (131,048 patterns, 1,209 rich patterns), 62,496 shorter-cycle replacement distance cases, 497 path-price checks, and 150 structured cubic cycle-body examples with 1,339 candidate donors and 625 retained switches. These supplemental finite controls check the local geometry and privacy accounting, not a graph census, an end-to-end Lean proof or a verification of Ma's preprint.
