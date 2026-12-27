# Short private returns on every portion of a path above a large gap

This is a strengthening of the occupied-cell conclusion of [the section argument](logical_gap_sections.md). We use the full fixed-slot and growing-order inputs there, including the [total price bound](dyadic_sweep.md) and [arbitrary-return result](logical_arbitrary_return.md). We do **not** perform an additional connected deletion inside the given terminal subgraph. The paths constructed here must actually be usable in the original length-gap test.

## Statement

Use the connected logical graphs \(W\subseteq X\subseteq H\) with H simple and 3-connected. Use the true-slot data \(J_0,\delta_0,L\) of [the geometry](logical_gap_sections.md#data-and-the-polynomial-input). Both W and X have \(O(B^{1-\delta})\) original sites losing H incidences for some fixed \(0<\delta\le1\). The expansion of X is simple and dyadic-free of order at most N. Here \(B\to\infty\) bounds the maximal physical lifts of **all** simple logical circuits of X. Take two distinct logical terminals in W with a genuine outside path between them in X. Let a physical terminal path in W have length p with no physical terminal price in \((p-g,p)\) in W, where
\[
                    B^{1-o(1)}\le g\le p\le B .
\]
Use P for the logical projection with its actual physical coordinates. An ear below must have two distinct ends on P, use no edge of P and have all its interior off P in W. Its price bound is the sum of its **slot maxima** unless expressly indicated otherwise.

There are fixed \(0<\alpha<e/10\), depending only on \(\delta\), with the following property eventually. Put
\[
                         q=B^{1-e},\qquad R=B^{1-\alpha}.
\]
On every interval of P of physical length at least R there is a logical site x and an ear from x to a site y on P with price at most q and with **physical P separation at least g**. It can be required to miss any previously specified union of at most \(B^\alpha\) connected logical sets off P of total order at most \(B^{1-e+\alpha}\) **in its interior**. The sets must be connected in W and contained there. One can choose this ear successively for up to \(\lfloor B^\alpha\rfloor\) such intervals, even adaptively, keeping the interiors private. The endpoints may repeat or be on another interval.

For definite parameters take
\[
 e=\min(10^{-12},\delta/10^5),\quad \gamma=e/4,\qquad
      0<\alpha<\min(e/10,\Xi(\gamma)/10,\chi(\gamma)/10,
                         \chi(\min(\delta,\Xi(\gamma)))/10),
\]
where \(\Xi\) denotes the exponent of [the arbitrary-return theorem](logical_arbitrary_return.md#result) and \(\chi\) that of [(4) in the sweep proof](dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit).

Every P edge has maximum \(o(q)\) by [the nonbridge estimate](logical_polynomial_interval.md#consequence-for-the-largest-individual-slot), since it lies on a circuit using the exterior. It is taken at minimum on P since otherwise one can shorten by a positive amount smaller than g. The same bound on the maximum applies to any logical edge on a P ear, since the ear closes with the P span.

Select a logical interval I inside the given interval with physical length in \([R/2,3R/4]\) by rounding inward. All estimates below are uniform in this choice. Keep the end strips of width \(2q\) free of selected starts. Any ear of price at most q from the remainder to \(P-I\) has span greater than q. A span below g would give a forbidden positive saving smaller than g, proving the required separation. Call the union of previously specified sets U.

## Either a large linkage or a cut to actual P labels

Clean W protecting P by [the logical fan operation](logical_gap_sections.md#logical-cleaning-and-the-rail-test). Use the original W in all tests of an alternative passage. On the cleaned graph test vertex-disjoint paths from I to \(P-I\). Suppose the maximum is at least \(B^{1-e/3}\). Trim them to P ears, allowing as exceptions just the two boundary edges of I. Discard those two, all paths meeting U and any with a start in the two end strips. This costs
\[
                       O(1+|U|+q)=o(B^{1-e/3})
\]
since the tips are distinct and physical P coordinates at distinct positions are at least one apart. Keep the same one of the two tails for their far tips.

If none is short, take a monotone subsequence of at least a fixed multiple of \(B^{(1-e/3)/2}\) rungs. Use the [long-rung argument](logical_gap_sections.md#logical-cleaning-and-the-rail-test) on the two subintervals spanned by their tips. For this use give all edges their **maximum** prices instead of the minimum metric. We explain the checks.

* All used cycle inequalities are valid at these lengths by simultaneous lift on each circuit. Every rung has negligible jumps by the preceding nonbridge bound. We only use the proof on these particular disjoint long rungs. The rails need not be shortest, and the hypothesis about short alternatives is needed only inside a private component.
* With index threshold \(J=\lceil 2B/q\rceil+4\), the [nonlocal link estimate](distant_rails.md#ordered-rungs) uses the intermediate rungs, each of length above q. A connection from a rung interior to another off the rails gives two returns to the individual rails of combined length over \(2q\), as before. For a private component omit those hitting the rest of P or U. There are at most \(3+B^\alpha\) such private components, since the remainder of P has at most three connected portions off the rails and every connected set defining U is wholly off the rails. A private component contains just the one rung interior by definition.
* If a surviving private component has a short crossing between the rails, this is the required ear with interior avoiding U. Otherwise a logical rung site is at distance at least \(q/3\) from both rails within that component with its incidences, by taking the first site at this distance from the first rail. Its jump is \(o(q)\). Its original three-fan to P is confined there up to the first P hits. Two fans to one rail give a return of length at least \(2q/3\). All such returns are tested inside W even if other comparisons go through a blocked site.
* Thus other than the omissions and the \(O(J)\) end indices we can use a long return at every rung. Selecting ranks with gaps greater than \(3J\) gives disjoint returns by the original index argument. Replace disjoint rail segments in the outer circuit at those ranks. Their count is \(O(B/q)\). This bounds the monotone subsequence by \(O((1+B/q)^2+B^\alpha)\), too small.

A bare edge cannot be one of the long rungs. In the last bullet the \(O(B/q)\) count concerns the selected ranks, before multiplying by the greedy spacing cost. This proves the large-linkage case.

Otherwise take a Menger separator C of at most \(B^{1-e/3}\) sites including possible ends. In the cleaned graph minus C keep components meeting \(I-C\), and restore C except for \(Y=C\cap(P-I)\), keeping all of I and all induced edges including edges between restored sites. Mark the restored sites and surviving old losses. Keep the component F of I with its actual incidences to Y. An unmarked site in F sees no other losses. Crucially, **off-P separator sites are restored as marks**, never as additional targets. No site of \(P-I\) outside C lies in a retained component. Thus \(F\cap P=I\), and its number u of damaged sites apart from the Y incidences satisfies
\[
                       u+|Y|=O(B^{1-e/3}).
\]
We have not deleted U here. It will be avoided by choosing among sufficiently many simultaneous approaches.

## Paying for the sparse labels once

The spine I is geodesic in F for the minimum-price metric, since its physical length is below g and every shorter passage would give a forbidden saving. Every terminal path in F closes with a fixed outside return in X using the two tails of P. It has physical price at most B. All simple paths in F have polynomial logical length by [the cleaning bound](logical_gap_sections.md#logical-cleaning-and-the-rail-test).

There are more than \(B^{1-\gamma}\) disjoint approaches from I to Y, meeting I only at their starts and allowing repeated final labels. Indeed otherwise separate I from the F sites with an incidence to Y, at cost at most \(B^{1-\gamma}\), by trimming at last I visits before that incidence. In F minus the separation keep the components meeting surviving I sites. Restore the separator with all its edges to retained sites and keep the component of I, omitting label incidences. Every unmarked remaining site outside the separator keeps its H star. This graph has \(O(B^{1-\gamma})\) damages and the same outside return. It still contains I at its minimum physical distance. But [the arbitrary-return theorem](logical_arbitrary_return.md) gives logical distance at most \(B^{1-\Xi(\gamma)}\). The [short-path test](dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit) bounds the sum of maxima on that logical shortest route by \(o(R)\), a contradiction.

Shorten such a family with prescribed ends. The following modification of [the simultaneous shortening proof](logical_gap_sections.md#the-two-approach-bounds) is essential. Its original factor \(B^\nu\) per target would be too large here. Take
\[
                  r=\lceil B^{1-2e}\rceil,\qquad S=q/(4L).
\]
The loss is
\[
          O\big((B^{6e}+u+|Y|+B^{2e})\log(2B)\big).                \tag{1}
\]
In particular we are not invoking the original bound with \(\nu> (e/3)/10\) without a change to its proof.

1. Use the same total logical minimization, prefix marks at r, first foreign rail and prescribed-visit transversal. There are two disjoint exterior tails of P for the third-tip connections. The marked packing is \(O((1+B/r)^3)\) by the same stabbing and ladder argument. Denote the resulting cut by Z. Losing rails meeting Z and components bearing old marks costs \(O(B^{6e}+u)\).
2. The remaining individual folds have the same [three-socket description](logical_gap_sections.md#folded-sockets). Their failed openings cost \(O((|Y|+|Z|)\log(2B))\) by the polynomial logical path and expensive-edge forest tests. A successful piece with logical socket distance below \(S/2\) can be traversed in a total of at most S logical steps since \(r=o(S)\).
3. For the [large-distance pair exclusion](logical_gap_sections.md#excluding-pairs-of-large-logical-distances), at each dyadic floor D of the remaining distances bin **both** their starts along I and targets along their respective tails by logical step number, in bins of width D. Each rail has at most \(B+1\) sites. As \(D\ge S/4\), there are \(O_L(B^{2e})\) classes per D, including the choice of tail. Two in one class give the forbidden return by using the intervening tail portion between targets, trivial when they agree. It meets F nowhere, and the start segment on I is disjoint from it. The two fixed prefixes cost \(O(r)\) steps. With three damaged logical sites, the required polynomial comparison applies since \(B\le(S/2)^{1+10^{-8}}\) eventually. There are \(O(\log(2B))\) scales.
4. Among the shortened approaches of at most S steps, count those with sum of maxima above \(2LS\). Each such arm is on a circuit in the union of the tested arms and the **entire P** by closing along P. The only exceptions are the at most two spine edges at the ends of I. For t remaining expensive arms even-set averaging on the nonbridges gives \(2LS t\le L(B+tS)\), hence \(t=O_L(B^e)\). This proves (1).

Every term of (1) is \(o(B^{1-\gamma})\). The unused end strips and the arms hitting U also cost at most \(O(q+|U|)=o(B^{1-\gamma})\), since no internal sites are shared and all tips in I are distinct. This gives the required ear. Only its logical interior needs to join U for the next use. The number of sites added is at most q.

An earlier **single logical edge** may have no such interior. Forbid up to \(B^\alpha\) prescribed direct links as well. In the large-rank proof discard those links from the linkage before testing for long rungs. A short crossing found later in a private component uses an open site of that component, so cannot be one of these direct links. In the small-rank proof omit the prescribed links from the final simultaneous arms at cost at most \(B^\alpha\). Therefore one can also keep all the selected physical interiors private. No step demands different actual target sites, or that an end of one record never equal an end of another.

This statement is about the availability of real ears. Even a large collection of reverse-ordered ears need not give simultaneous variations on one route. The full degree conditions on unused vertices may still be necessary.
