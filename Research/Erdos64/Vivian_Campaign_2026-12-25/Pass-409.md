# Pass 409 — high-minimal full packings, generalized cycle banks, and packed-high boundary

29 December 2026 UTC. This continues the full-graph packing alternative in [Pass 408's addendum](Pass-408-Addendum.md). The high-containing packed cycles are no longer all excluded from the mixed-phase counting method. A small additional mark budget makes their unmarked stretches alternating rails, giving the same signed-arc control. More importantly, choosing a maximum packing with the fewest high anchors first gives an exact return prohibition: a low ear returning to one packed cycle must have **every high anchor of that cycle among its own two endpoints**, or a high anchor could be removed from the packing. This constrains multiple-high parent cycles, permits quantitative private access counts even when high labels themselves lie on packed cycles, and localizes the residual high-boundary multiplicity. No unrestricted bound on the number of packed high anchors or their incident connections is claimed.

## 1. High-minimal maximum packing and its exact exchange rule

Use the actual opened rigid atom G of the least failed ordinary singleton (Pass 364). High anchors H are independent, and every nonmarker low anchor is cubic. Fix genuine chosen weak intervals on all active slots, and bare prices one. In the finite logical graph choose a collection of vertex-disjoint simple cycles with lexicographic priorities:

1. maximize the number of cycles;
2. minimize the total number of original high anchors used by the collection;
3. minimize the sum of the chosen-lower preceding dyadic phases of the cycles.

Here a bare triangle has phase two; every other cycle lower avoids powers >=4, so its preceding phase is well-defined. All comparisons use the fixed slot choices. The complement of this **full** packing is a forest. Write r_C for the number of high vertices on a packed cycle C.

The following exchange rule will be used repeatedly. A collection of m genuinely vertex-disjoint simple logical cycles whose intersections with the original packing meet exactly t original packed cycles can replace those t cycles, keeping all the other packed cycles. Hence m<=t. If m=t, their total number of high anchors is at least the sum of r_C on the t cycles they replace; if that count is equal, their chosen phase sum is at least the sum of the displaced phases. This is an actual finite selection argument, not a contraction of a cycle into a fictitious vertex with the same menu. In particular it cannot be invoked on two cycles that merely have disjoint edge sets but share a high vertex.

**Exact low-return restriction.** Let C be one packed cycle and Q an ear with two distinct ends x,y on C, using no edge of C and with open interior consisting only of low sites outside the entire packing. Q and either arc of C form a real simple cycle meeting no other packed cycle. If any high site of C is different from both x and y, choose the arc omitting that site. The resulting cycle contains strictly fewer than r_C high anchors, contradiction to the second priority. Therefore

    H intersect V(C) is a subset of {x,y}.                 (1)

If a closed low return through one high vertex v of C meets C only at v (a real cycle, not a walk), replacing C by it similarly gives r_C<=1. Thus:

* On a cycle with at least three high anchors, there is **no** distinct-contact low return ear or same-high closed low return.
* On a cycle with exactly two high anchors, every distinct-contact low return joins those two particular high sites; no same-high closed return is possible.
* On a cycle with exactly one high anchor, every distinct-contact low return must use that high anchor as one of its ends.

A direct unused chord is a low-interior ear with empty open interior. Since high sites are independent, a packed cycle with at least two high anchors has no direct chord at all. With one high anchor, a chord can only be incident to it. This conclusion is independent of the cycle phase and of every actual physical slot price.

Let F_0 be the induced low graph outside the full packing. It is a forest. In a component of F_0 with two token edges to distinct sites of one packed cycle, the unique tree path between those edges gives such an ear. If both contacts are to the same high vertex and distinct token neighbors, it gives a closed return. Therefore a component has at most one contact incidence to any fixed packed cycle with r_C>=3. For r_C=2, if it has at least two token incidences to C, they are exactly one to each high site. For r_C=1, it may have repeated contacts to the sole high anchor and at most one additional distinct low contact of C. This is a concrete boundary restriction for the full-packing forest pairing of Pass 408. It does not require the open forest component to have any prescribed size or depth.

## 2. Marked high-containing cycles also have the signed-arc license

The mark set X_0 on the low graph in Pass 405 is the set of original nonterminal low sites, charged exceptions and omitted terminal run ends. For an arbitrary packed cycle C, whether low-only or not, extend the marks by all its actual high anchors and their two adjacent cycle sites. The total mark count across the disjoint full packing is at most |X_0|+3|H|, since the cycles are vertex-disjoint.

Every unmarked site is now a clean exclusive low terminal whose high spoke is bare and **not used on C**. Its two low incidences are used on C. Every unmarked stretch of C is therefore a subpath of a clean alternating rail. The same argument as Pass 405 shows, for a cycle with x<=X generalized marks, that the chosen whole sign is at most 3X, and the absolute sign of any fixed arc is at most 3X+1. If no marks exist a whole alternating cycle is forbidden; hence x>=1 in an avoiding graph. For a nontriangle write

    A=D+j,   D>=4 dyadic,   1<=j<=floor((3X-1)/2)

for its chosen lower. Its chosen upper is strictly below 2D. A bare triangle has phase two and is kept separately. These are genuine physical intervals with private actual slot interiors.

Consequently the mixed-phase sector comparison of [Pass 407, Sections 1–2](Pass-407.md) holds on all such marked cycles, including high-containing cycles, **provided the connectors' actual open supports miss every cycle involved and every circuit has distinct contact vertices per node**. It uses the arc signs and actual physical independence only, not the original degrees of the cycle sites. We will not use packed high vertices with many surplus incidences as if their contacts were distinct nodes of the same cycle.

For the same reason Pass 407's phase-minimal low return comparison and its multiplicity (8) hold for these cycles when the ear interior is low and outside the full packing. An ordinary smaller-phase replacement using one of the two arcs of C and a low ear cannot increase the count of high anchors: it uses only a subset of those on C. It either already violates priority two or, at equal count, violates priority three. Thus that argument remains valid despite the inserted high-count tie-break; no permission to add free high sites in such a replacement is assumed.

## 3. Radial ears from a parent's own high anchor

Fix one packed cycle C with x<=X generalized marks, chosen lower A=D+j, and D>16KZ for K>=4, Z>=3X+1+P. Take private paths from a high v on C to distinct low contacts on C, with low open interiors missing all packed cycles. The fixed chosen interval on each path has sign<=P, actual chosen lower w>0 unrestricted. A direct unused spoke is allowed. By (1) these paths are impossible unless r_C=1.

For such a path let a<=A/2 be the short chosen-lower arc from v to its other contact. As in [Pass 407, Section 5](Pass-407.md#5-phase-minimal-maximum-packing-eliminates-ordinary-low-return-ears), the two real cycle lowers w+a and w+A-a have signed cost <=Z. Put J=floor((Z-1)/2), delta=A-2a. If delta<=2J the tip is within J of v's antipodal cumulative coordinate. Otherwise the two phases must differ, and the preceding phase of the long-arc cycle is D or 2D. The D case would give a strictly smaller phase for the short-arc cycle. Both contain at most the one original high anchor v, with no new high interiors, so that replacement is prohibited by the first three priorities. The 2D case gives

    a <= (J+j-1)/2 <= Z,

and the connector gain w-a equals D+e-j with 1<=e<=J. Thus this remaining path is a costly local return whose short contact lies within chosen-lower distance Z of v.

All distinct low contacts of the radial family lie in the arc of width 2J at the antipode of v or the arc of width 2Z around v. Their integer coordinates are distinct, and so

    #radial paths at one packed high v <=4Z+4.             (2)

No assumption of mutually distinct starts at v is needed: this bound just counts the other contacts using the phase and high-minimal replacement individually. It does require distinct other contacts; that is automatic for an edge-disjoint bank incident to low cycle vertices. For a single bare spoke w=1 the costly local case is impossible at this large D (w-a cannot be near D). Therefore bare spokes back to their own parent can only lie near the antipode. No whole-cycle replacement using a new high vertex has been made.

## 4. Incidence counts and logical order of large-phase marked cycles, including packed highs

Take q packed cycles (possibly containing high anchors), all with generalized x<=X and D>16KZ. For the high-to-cycle path bank require genuine private interiors missing **all** packed vertices and all named high labels, and distinct low contacts on each receiving cycle. The other ends are labels in H and may be packed or free. Use the fixed chosen slot intervals for these paths, sign<=P (automatic for at most P logical slots); set Z=3X+1+2P. The path family is not restricted to a common phase or bounded physical price.

First count paths whose high label is not on their receiving cycle. Independently classify each of the q good cycles as active or host with probability 1/2. Keep only paths with an active receiving cycle and a high label outside all active cycles. High labels on excluded cycles or outside the full packing may always be used; no high label lying on an active cycle is used. Every off-parent path survives with probability at least 1/4: if its label lies on another one of the q cycles, that cycle must be host; otherwise only the receiver must be active. In a realized selection, high labels are entirely outside the active cycle supports. Their private two-path connections satisfy the mixed-phase and sector arguments of [Pass 408, Sections 1–3](Pass-408.md), because the actual arc signs of Section 2 are identical to the low-only setting. The proof of the high-to-cycle incidence bound does not need the phase-minimal ear exclusion on a path through a new high label; it uses only avoiding real cycles and the private contact geometry. Choose K>=4 with (5/4)^K>h+q, as there. Thus expectation bounds the whole off-parent path population by

    1200(4Z+1)(h+q).

The remaining paths return from a packed high to its own cycle. They are bounded by (2), over at most h such labels. Thus the full high-to-good-cycle path bank has size at most

    B_gen(h,q,Z) =1200(4Z+1)(h+q)+(4Z+4)h.                (3)

This depends on signed cost and generalized marks only, not physical price or phase diversity. The random active/host selection avoids the invalid construction of a connector through a high vertex on another cycle that is also being traversed by that circuit.

For the direct bare spokes of unmarked terminal sites one can use the smaller all-spoke incidence bound of Pass 407 (5). Put Q=4X+8, Z_s=3X+3, choose K also to satisfy its label-side breadth-first threshold, and use the same active/host selection. Off-parent raw bare spokes then number at most 40Q(h+q). This counts every contact including repeated labels. Indeed the P407 repeated-label rule and mixed-phase graph proof use genuine cycles and sector/residue prices only, not absence of high sites from active cycles. Same-parent bare spokes satisfy (2) with Z_s (for these they are near-antipodal only), so their total is <=(4Z_s+4)h. Every unmarked cycle site has one of these unused bare spokes. Consequently for the actual **full** marked good cycle collection,

    sum_i |C_i|_logical
       <= Xq+40Q(h+q)+(4Z_s+4)h.                          (4)

In particular if h=O(q), a positive fraction have size O(X), without first excluding high-containing cycles. Small-phase marked cycles have chosen physical lower <=D+3X/2, as before. One can apply this with the generalized total mark budget |X_0|+3h on a maximum full packing, splitting by marks and by small versus large phase. The exposed short large-phase supports then obey the actual full-menu forbidden-annulus/large-gap/dominant-slot theorem of Pass 406 under its named charged margin. That theorem uses actual signed intervals on a cycle and does not require its logical sites all be low. This removes the automatic exclusion of high-containing parent **logical lengths** from the near-cycle extraction. It does not bound the marks of individual high-rich cycles or count the high degree boundary by logical size.

## 5. Where the packed-high surplus can still hide

Use the full packing and its complementary forest, as in [Pass 408's addendum](Pass-408-Addendum.md). Let F_0 be the induced low graph outside the full packing, f its size. The free high anchors and F_0 together induce a forest. Keep q good marked packed cycles as in Section 4, and write b_low for the number of low sites in the other packed cycles. Now treat **every** high anchor, packed or free, as an actual named label for purposes of token pairing. Tokens to good **low cycle sites** have their cycle as the other end type; tokens to other packed low sites are excluded boundary tokens. In particular a token to a packed high site is not simply discarded as an unbounded surplus.

Apply the P408 Section 4 grouping of residual forest tokens in subtrees of three or four leaves. It gives >=(f-6)/4 genuinely private paths with no same-high triangle loops, and at most f/P long paths of length greater than P. This grouping, rather than the simpler full-complement pairing, is needed because a token to a packed high lies outside that complement and may create a closed triangle. At most b_low paths touch an excluded packed low site, which has at most one surplus incidence. All other short paths are of three types:

* both ends at good low cycle contacts: by the generalized arc argument and the high-minimal return exclusion, their number is bounded by the P407 expression
      A(q,Z)=625 max(0,2q-3)(4Z+5)+q(114Z+50);
  an interior-low return on a high-containing cycle cannot exploit an illicit extra high anchor;
* one high and one good low cycle contact: bound (3);
* both ends high: this is a genuinely private high-high connector bank in the graph induced on F_0 union all H, outside every packed **low** vertex.

Take P>=8, and K simultaneously large enough for the intercycle and high-to-cycle bounds. If m_H denotes the number of short high-high paths in the paired bank, we have

    (1/4-1/P) f <= b_low+A(q,Z)+B_gen(h,q,Z)+m_H+3/2.     (5)

Unlike the earlier full-packing estimate, high-containing good cycles do not contribute their whole low length or the degree surplus of their high sites as a single discarded term. Instead all remaining uncharged packed-high incidences are actual short high-high paths in this expression. They can be counted by the Pass 378 exterior near-rank bound m_H<=2h+R at offset floor((P(2ceil(log_2(h+1))+1)-1)/2); here R is rank in F_0 union H (allowed to meet packed high labels, but not any packed low site). More informative is the parent projection constraint below. Neither (5) nor (4) asserts that m_H or the generalized marks are uniformly bounded.

## 6. Parent-cycle constraints on the high-high projection

Construct a projected multigraph on the actual high labels, one edge per genuine private high-high path; closed returns are loops, with no three-edge bare triangles in the selected bank. Every simple projected circuit (including loop and parallel pair) lifts to a real simple cycle. Its intersections with the full packing are precisely its high vertices lying on packed cycles. A projected circuit cannot use only free high labels, because their paths would give a cycle in the full-complement forest.

Let g count the high-containing packed parent cycles. For any vertex-disjoint family of projected circuits, the actual realizations are vertex-disjoint (open low interiors are private across the entire bank). If the family has m circuits, it touches t<=g distinct parents. The exchange rule of Section 1 forces m<=t, and at equality the number of high sites in the projected cycles is at least the total r_C on these t parents. At equality of this count, the phase sum is also bounded below by their original phase sum. This applies to genuine disjoint labels, not merely to edge-independent projected cycles.

There are two immediate finite consequences.

**(a) Short-cycle endpoint cover.** Let L_h=2 ceil(log_2(h+1))+1. Greedily choose a projected circuit of length <=L_h and remove all its high vertices; continue until no such circuit exists. The chosen circuits have disjoint high vertices and therefore number at most g. Their high vertex set S has size <=g L_h. The remaining projected multigraph has girth >L_h and is simple and 2-degenerate, by the earlier breadth-first count. It has at most 2h edges. Thus all but at most 2h of the short high-high paths in (5) are incident to a genuine high label set of size <=g L_h. This replaces an unlocalized large rank with a parent-dependent endpoint cover when g is small; it does not bound the degrees of the covering labels.

**(b) Loops and parallel pairs at high-rich parents.** Let g_R be the number of packed parents with at least three high vertices, and restrict to the projected graph on their high vertices and free high labels. Form a witness graph with a loop for every label admitting a true closed path and one undirected edge per pair of labels admitting at least two true private connectors. A matching in this graph (loops use their single vertex) gives disjoint actual cycles using at most two highs each. If it has m members, it touches t of those high-rich parents. If m>t, cardinality increases; if m=t>0, the new cycles use at most 2m<3t highs, contrary to the tie-break. Hence for g_R>=1 every matching has size <=g_R-1; if g_R=0 no witness can lie wholly in the free forest. The endpoints of a maximal such matching give a vertex cover of all these loops and double pairs of size at most 2 max(0,g_R-1). This concentrates all parallel or closed-return multiplicities in the restricted high-rich/free region. It does not charge paths involving other parent types as if they belonged to this cover.

There are also direct restrictions not depending on the phase. A high-high path between two different high vertices of one parent with r_C>=3 is itself a prohibited low return by (1). A closed path through any packed high whose parent r_C>=2 is prohibited because it uses only one high. A parallel pair of paths hitting only one parent with r_C>=3 would replace it by a two-high cycle, impossible. The remaining problematic repeated connections therefore include single- and two-high parents, and pairs crossing distinct parents; not every packed high has the same role.

## 7. Large-child locations at a single- or two-high parent

A genuine short closed path through the high of a single-high parent (and no other packed vertices) uses one high, so its fixed chosen phase must be >= the parent's phase by priority three. Similarly a real cycle consisting of a parallel pair of high-high paths that meets just a two-high parent uses two high labels. The new count equals the parent's r_C, so its chosen phase must be >= that parent's phase. This includes a pair from a packed high to a free high if just that two-high parent is touched. It is not a phase-floor assertion for a two-high new cycle replacing a single-high parent, nor for a circuit touching two different parents (cardinality would decrease).

A closed short path uses at most P logical edges, and a cycle from two such paths at most 2P. Write C_0=2P. Its fixed interval has sign at most C_0. If the parent phase exceeds

    C_0 ((C_0-1)/gamma+1)

under the named charged slot margin gamma, the new near-cycle has at least that phase and at most C_0 logical slots. Apply the forbidden-annulus calculation of Pass 406 using its actual chosen sign c<=C_0: either a genuine proper constituent has a large consecutive price gap at least half the cycle phase minus the sign error, or a unique dominant escaping slot carries the phase with all other slot maxima bounded by (C_0-1)/gamma+1. Distinct selected connector paths, or distinct pairs of paths drawn without reusing an edge support, give separate actual slot/child occurrences even if their cycles share a high endpoint. This provides a real large-child localization in part of the formerly opaque packed-high boundary. The sector and phase arithmetic say nothing about a phase floor when the replacement would use more high anchors or fewer cycles, so the remaining cross-parent and single-high-to-free multiplicities are kept separate.

The full upper-vise obstacle is now concentrated in the actual population and generalized mark burden of the packed parents and the true high-high boundary paths, with the refined endpoint covers and phase-floor cases above. The user needs a uniform M bound or a strict finite comparison; none follows from an endpoint cover with uncontrolled degrees. **The unrestricted vertex ceiling remains open.**

The [control source](Pass409Control.js) and [receipt](Pass409Control.json) independently test the generalized marking and arc signs, radial-return price arithmetic including unbounded numerical prices, lexicographic maximum/high-minimal/phase-minimal cycle packings in small weighted graphs, actual parent-replacement constraints and synthetic explicit one- and two-high parent examples. These checks are finite arithmetic and small graph selection tests, not a dyadic-free graph census or Lean certification. Latest branch heads at start: Mabel 109dba464184e0fd5e8f71c8ccc4e1301ee9707e, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf.
