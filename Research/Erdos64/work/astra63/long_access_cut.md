# Long approaches to one-exit pieces can be cut at an intermediate price

In [the moving price argument](deepest_price.md) one can remove the upper threshold on the approach length altogether, for links in the return core. We use one external input, [Kakimura, Kawarabayashi and Marx, *Packing Cycles through Prescribed Vertices*, Theorem 2.1 in the March 2011 version](https://www.cs.bme.hu/~dmarx/papers/kakimura-jctb-scycles.pdf#page=2). For disjoint sets S,T of vertices in an undirected graph, if at most p disjoint paths with two distinct ends in T meet S, there is a vertex set of size at most 2p hitting all such paths. We may require the interiors to avoid T by trimming about the designated hit. Everything below concerns physical graph paths, including a re-pairing needed because the theorem gives no control over their ends.

## Statement

Use exactly the host, order, sparse cut C and packing assumptions of [the price proof](deepest_price.md). Write \(T=A-C\). Let D be the induced return core in \(X-C\), on T and all sites on paths between distinct T sites. Each component outside D with a neighbor there has a unique such neighbor. Indeed two different D sites have disjoint links in D to distinct members of T, allowing trivial links, by Menger. After deleting one site at least one of the two surviving starts still reaches T along a portion of its defining path. An excursion between those D sites would therefore put its interior in D.

Take distinct sources \(a_i\in T\), disjoint approaches in D from them to distinct joints \(x_i\), trimmed to meet T only at the source, and a component \(V_i\) hanging there. Let \(M_i\) be the largest price to C as in the price proof. If \(\min M_i\to\infty\), the number of these records simultaneously having **disjoint bounded changes** near their sources is \(o(m)\), for every fixed bound on size and distance. There is no length restriction on the approaches and no requirement on the identity or location of their labels in C. The same follows if the internal longest lengths in the bodies tend uniformly to infinity. Indeed each nonbridge block in the hanging component plus joint has a route from its entrance to a label via a different block site. This gives at least half its circumference as a contribution to \(M_i\). A chain of j blocks directed away from the joint gives a route to C of length at least j, since the last branch sees C. An arbitrary simple path therefore uses edges in at most \(2M_i+2\) blocks, each contributing at most \((2M_i)^2\) edges by the vine bound.

## Optimal private approaches

Suppose \(\Omega(m)\) records have the bounded changes. Restrict to them. With these same prescribed starts and the same pairing to joints choose the disjoint approaches \(R_i\) of minimum total length in D, retaining the condition on T. Each approach is geodesic among paths avoiding every other approach and all T sites except its source. Every prefix has this property too, since a shortening can be concatenated with the suffix and loops removed.

Write \(\ell_i=|E(R_i)|\). Discard those with \(M_i>(1+\ell_i)^{4/3}\) by [the moving price argument](deepest_price.md). The remainder still has \(\Omega(m)\) records, with \(\ell_i\to\infty\) uniformly. In discussing geodesicity keep even the discarded approaches as obstacles. On the retained approaches a first-hit route to **any** label has length tending to infinity. If some actual label is outside A, the [off-path count with source reserves](source_reserves.md) gives \(o(m)\) such records. We likewise keep their paths as obstacles. Thus only the retained records require a marked point, and each has a label in \(C\cap A\).

Set
\[
       H_i=\ell_i+M_i,\qquad r_i=\lceil H_i^{7/10}\rceil .
\]
We have \(r_i=o(\ell_i)\), \(H_i\le r_i^{10/7}\) and
\[
                    (1+r_i)^{4/3}=o(H_i).
\]
Mark the site \(w_i\) at distance \(r_i\) on \(R_i\) from \(a_i\). It is outside T. Put \(S=\{w_i\}\).

## A large packing meeting S

Suppose \(\Omega(m)\) vertex-disjoint T paths in D meet S. Trim at T and select one mark on each, with different owners i. Regard **all** original approaches, including discarded ones, as rails, and every other site of T as a singleton rail. All rails are pairwise disjoint. Each rail meets T exactly once.

On a selected path through \(w_i\), walk both ways up to the first rail other than \(R_i\), or up to a path end if sooner. Denote the resulting segment by J. It has at most its ends on other rails, and at least one end there. Starting at \(a_i\) follow \(R_i\) to its first hit of J and then go along J through \(w_i\) to an end on another rail. This is always possible. If J ends at \(a_i\) the first hit is that very site. Otherwise both ends are on other rails, so take the direction through the mark, choosing either direction if already at the mark. The path obtained is simple, meets the destination rail just at its end and avoids all other rails except its own. Its part through the mark has at least \(r_i\) edges by the prefix minimality. This step does not require the selected path to have originally used its owner's source.

Keep a constant fraction by two-coloring rails so all owners are red and all destinations blue. Up to the first blue hits the paths are disjoint. Their J portions come from distinct disjoint paths, their initial portions are on different red rails and no J portion used meets another red rail. At a blue rail with just one hit, continue to its T site. At a blue rail with two or more hits, first keep any hit exactly at its T site as a completed ear on its own. Pair the remaining hits consecutively in rail order, joining along the intervening segments, discarding a possible final odd hit. Paired hits are strictly internal or at the far end of the rail so their joining segment misses T. A rail with three hits still gives one pair. In all cases this retains \(\Omega(m)\) disjoint T paths internally off T. Each has one designated red source and includes that owner's mark. In the paired case choose just one owner for this purpose. This pairing pays no multiplicity factor for congestion at a single long blue rail.

We now have private main ears of lengths \(B_i\ge r_i\). Give each its third tip by taking an actual label in \(C\cap A\) belonging to \(V_i\). Approach from this tip via the hanging component to \(x_i\), then backwards on its owner's rail up to the first hit of the main ear, which contains \(w_i\). The hit is internal. This approach costs at most \(H_i\) and avoids every other ear and approach off the common labels. This follows from the red rail privacy and the fact that every J was in D. Joining either side of the ear gives two passages with sum at least \(B_i\) and maximum at most
\[
                       B_i+H_i=O(B_i^{10/7}).
\]

Supply the main menu by [two source reserves](source_reserves.md), after the pairing. Here both main tips are private and outside C. Exclude the other main endpoints from the reserved neighborhoods by thinning. In detail each other endpoint lies near at most a bounded number of sources, so conflicts with *other* records cost bounded degeneracy. The endpoint of one's own ear cannot be within any fixed distance on the same path by optimality and the diverging ear length. The reserve selection uses the disjoint **new** supports, except at the third tips. For off-A parts of changes the same hit count applies.

Apply the [extended third-arm count](source_reserves.md) with the sparse third-tip version of [the counting consequence of r1](r2.md#a-counting-consequence-of-r1). For detail discard the \(o(m)\) main endpoints within a sufficiently slowly growing distance of \(C\cap A\) in formal order. For third tips outside both bins sum the extended bound over dyadic main scales. For a third tip in one main bin the original fine-bin overlay applies with both main tips globally private, and a common fine scale tending slowly to infinity below the retained separation and main prices. It uses only the lower bound on the sum of third prices, as checked in the extended count. Thus there are \(o(m)\) such ears, a contradiction.

## A small transversal

We are left with a packing number \(o(m)\) for T paths meeting S. Use Theorem 2.1 above in D to take a transversal Q of \(o(m)\) vertices. Put \(C'=C\cup Q\). The new return core \(D'\) in \(X-C'\) is contained in \(D-Q\), since its terminal paths are also old ones. It contains no surviving mark. All but \(o(m)\) of the approaches survive intact, and Q hits none of the hanging bodies.

For each retained intact approach take its **last** site \(x'_i\) in \(D'\) before \(w_i\). Its prefix through that site is an approach of length \(l'_i<r_i\). Beyond that site the suffix and \(V_i\) are in a single hanging component in \(X-C'\). To justify this, a simple path cannot leave the new core and return to it since every hanging component has just one attachment there. Thus once the path leaves, it stays out, and its earlier prefix is in the core. Its old body was outside D and hence is also outside \(D'\). Different retained approaches use different new joints, so their new hanging components are different. The old suffix followed by a maximum old route to C now gives a first-hit route to \(C'\) of price at least
\[
                   H_i-r_i>(1+l'_i)^{4/3}
\]
eventually. Apply [the moving price argument](deepest_price.md) at this new sparse cut, with the same nearby changes at the retained sources. This is the last contradiction.

This written implication concerns simultaneous linkage at bounded changes. It leaves the possibility of sources with no such changes. It uses the stated finite tests and prior asymptotic arguments, with no new Lean verification.
