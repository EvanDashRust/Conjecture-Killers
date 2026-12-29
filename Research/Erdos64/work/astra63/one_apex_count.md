# Near-linear signed length growth after deleting an apex

29 December 2026 UTC. Written argument with interval and graph-theoretic dependencies. The loss is subpolynomial in the ambient path bound and does not depend on the apex degree. This is a terminal statement. It does not by itself force a cycle in every graph of minimum degree three.

## Statement and comparison

Work in the [one-apex setting](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core). More precisely, \(U^+\) is a simple finite physical unit-edge graph with no simple cycle of length \(4,8,16,\ldots\), of order less than the one-defect minimum N. Every ordinary body of order at most \(|U^+|\), below N, must satisfy [(W)](bounded_gap_singleton.md). Thus we can use fresh comparisons of that order as well as embedded ones. Let \(U=U^+-v\). Allow d exceptions in U including both specified connected vertices x,y. Every other site of U has degree at least three in \(U^+\). Write m for the maximum number of edges in a simple x,y path of U and K for the set of savings from m, including zero. Put \(q=|3K-K|-1\).

Let L be any sufficiently large integer with \(2^L\ge8(2+\mu)\), where \(\mu\) bounds the length of every simple path of U. Define
\[
       k(t)=\left\lceil\log_{1000/999}\log_2(\max(2,t))\right\rceil,\qquad
       \Phi(t)=L^{300(1+k(t))}.
\]
Then
\[
                    \boxed{\quad m\le \Phi(m)(q+d+1).\quad}            \tag{1}
\]
In particular \(\Phi(m)=2^{O((\log L)^2)}\). With L comparable to the logarithm of M, this loss is smaller than \(2^{(\log_2 L)^3}\) eventually. All logarithmic factors use this same ambient L. No coloring of simultaneously visited labels is implicit.

## Collecting the contacts

Suppose (1) fails. Fix L sufficiently large independently of the graph, and take a counterexample of least augmented order for that L. In particular \(m>\Phi(m)\), so m tends to infinity as L grows. Let P be a longest x,y path in U. A foot of a component off P is a site of P adjacent to it. A proper passage of the component has two distinct feet and open interior there. It costs at most the separation of its feet by longestness.

The following two counts from [the signed terminal argument](linear_signed_count.md#aggregating-the-cuts) apply even in the presence of the apex.
* Chords and off-P components full **in U** have number \(O(Lq)\). In the proof, merge all the feet of one such component. The one-defect comparison forces a power passage (including two for duplicates), and equality to its span would give a dyadic. The single-price ear theorem and the fixed-power projection on the tips then apply. Neither needs the other components to be full.
* For any b off-path components, the union of their feet has size at most \(4b+4Lq\). Assign each site once, choosing inside each component a tree through its assigned sites as leaves. At the smallest bisection node containing each group the running-minimum calculation applies. At a fixed depth the different local savings menus add by disjoint substitution into P, so the sum of their signed excess sizes costs at most q.

Put in S the endpoints, all P exceptions, chord ends and feet of full components or components containing an exception. While possible, take a remaining component with five fresh feet outside S, adding five of them to S. If b components have been chosen we have \(5b\le4b+4Lq\). Add their other feet by the same count. Finally \(|S|=O(L(q+d+1))\). Every residual component has at most four fresh feet, touches v, and has no exceptional internal vertex. Components with no fresh foot are irrelevant.

For any enlarged S take labels \(H=S\cup\{v\}\). At one residual component E and its nonempty fresh set T, keep all E incidences, including to H, but no other edges. Merge the H ends at a new vertex. Duplicates give a price-two opening. A new dyadic opens to a real power passage between distinct H labels, since closing at the same label was already impossible. With pairwise disjoint fresh sets there are only \(2L|H|\) failures: at each price the projection is simple (two parallel openings close twice the power) and has no dyadic (lift with the same multiplier). Hence it has at most \(2|H|\) edges by the one-defect order comparison. Only L powers are possible since the interior is in U. Successful folds have full augmented degrees at E. Their nonapex graphs are actual subgraphs of U.

We use the [positive matching extraction](positive_matching.md) at this point. In the notation here it gives, after enlarging S to size \(O(L(q+d+1))\), a common dyadic D with
\[
                        D\ge m/(L^{10}(q+d+1))
\]
and at least \(m/L^{15}\) rungs, in \(O(m/D)\) ladders. We need only these conclusions of the extraction.

1. Each rung is a separate successful component with two through four fresh feet. The largest proper passage between its fresh feet lies in \([D,2D)\).
2. The two rail intervals of every ladder are subpaths of P of length at most \(D/128\), disjoint over the whole family. Each rung has a nonempty cluster of fresh feet on each rail, with no other fresh feet. The closed cluster hulls on each rail are disjoint in matching order after orientation.
3. No assertion about the absence of H between rungs is needed at this stage.

In particular \(D>\Phi(m)/L^{10}\). We specify below exactly how many cuts can be afforded, so the weaker formulation before any H cuts is deliberate.

## One induction cost

For an oriented rung keep the full menu R between the specified entrance and exit of [the packet calculation](apex_packet.md#supplying-the-orientations-in-a-refolded-component), after deleting the merged vertex. The augmented fold has strictly smaller order than \(U^+\) because all but at most four sites of P were omitted, and the path bound for the new nonapex graph is inherited. It obeys all comparison conditions, with at most four exceptions including the specified pair. Thus with \(F'= \Phi(6D)\),
\[
  D/2\le m'=\max R\le6D,\qquad
              |3R-R|\ge m'/F'-4.
\]
Here translation and reflection preserve the signed set size. The difference gcd is one or two by the difference rule. The same conclusions hold for the other orientation, independently.

**At \(D\le m^{.998}\)** we have \(6D\le m^{.999}\) for large m and hence \(F'\le\Phi(m)/L^{300}\). In particular \(F'<D/L^{290}\). The menus satisfy the hypotheses of [the weave](apex_packet.md#forcing-a-power-between-two-end-arms) with \(F=2F'\). Use end arms from successful folded components, of signed cost at most \(4D+1\). These open at actual labels in H.

Discard the records whose hull touches H and divide the ladders at all sites of H in either rail. This loses at most h records and makes \(O(m/D+h)\) lists, \(h=|H|\). Use disjoint consecutive packets of \(r=\lceil F'L^5\rceil\) records in each, ignoring leftovers. Formula (1) in the weave applies within each packet since \(\log(2D)=O(L)\). At most \(O((m/D+h)r+h)\) records have been lost. By \(m/D\le L^{10}(q+d+1)\), \(h=O(L(q+d+1))\) and \(q+d+1<m/\Phi(m)\), this is \(o(m/L^{15})\). Moreover \(hLr=o(m/L^{15})\). There are thus more than \(2hL\) whole packets. Their rail intervals are mutually disjoint, avoid H and meet no interiors of the original off-path components. Only fresh feet inside its own two hulls can be used by each passage. Every packet therefore forces a power opening with private interior, or a dyadic already. This contradicts the projection bound.

**At \(D>m^{.998}\)** use one ladder *before* the H cuts with \(n\ge D/L^{16}\) records, by the ladder count. At the chosen ends use original-apex arms of signed cost at most \(2m+1\). The path between them does not have to miss S. All intermediate through choices are nonapex choices with only the named fresh feet allowed as internal P sites. Since \(m>\Phi(m)\), the ratio \(\log m/\log L\) tends to infinity with L, so \(L=D^{o(1)}\) in this case.

If \(F'\le D/L^{30}\), apply the weave with \(F=2F'\) once more. The packet requirement is met since \(F'\log^2(2D)=O(D/L^{28})\) and \(m/D\le D^{.01}\). It gives a true dyadic at v.

Otherwise \(F'>D/L^{30}\). We cannot infer a large individual signed count from the recursion here. Instead \(k(6D)\le k(m)+1\) for m large, so \(F'\le L^{300}\Phi(m)\). Consequently
\[
               |2K|\le q+1 < m/\Phi(m)
                      < L^{330}m/D \le D^{.01}
\]
eventually, using \(D>m^{.998}\) and \(L=D^{o(1)}\). Our ladder has \(n\ge D^{.98}\) and the rails are oppositely ordered on P. At each orientation the proper choices of price at least \(D/2\) exist by the change-of-foot calculation of the extraction. The larger menus have gcd of differences one or two, even at this scale. [The distinct-gain calculation](sparse_apex_gains.md) now gives a true dyadic at v. This completes the proof of (1).

The argument uses the small-price cut, the interval amplification and the paired strand result as written inputs. The test of the one-apex induction concerns a physical subgraph after deleting a vertex that was genuinely present in the augmented comparison. It does not authorize an arbitrary fold that introduces a new dyadic. The numerical cost of the threshold on L has not been optimized or evaluated.
## Checks

The [finite test](check_one_apex.py) and [receipt](check_one_apex.txt) check the three-site terminal offers, running-minimum signatures with overlapping choices, oriented use of extra contacts, modular growth through step twelve, and gain and progression calculations. Run python -B check_one_apex.py. These check the specified finite identities and support rules only. No formal verification or finite ceiling is asserted.
