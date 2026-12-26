# A region left geodesic by a large gap in the physical prices

Let X be finite, simple, connected, inside a finite simple 3-connected host H, marking z sites including every site losing an H incidence. Let P be a simple s,t path with p edges and let b be an upper bound on **all** simple s,t path lengths in X. For an integer g assume
\[
     1000\le g\le p,\qquad
     (p-g,p)\text{ contains no simple s,t price in X}.       \tag{1}
\]
One can take two consecutive attainable prices with larger one p and difference g. No restriction to one parity. No maximality of P. The geometric statement needs no cycle exclusion.

Use integers \(4\le L\le g/10^4\), and write
\[
                    R=L+(1+b/L)^4 .
\]
There is an interval I of P of length \(\Theta(g)\), and a connected physical graph F in X with

* \(F\cap P=I\), including the path edges, and I a geodesic between its ends in F. Every simple path between these ends in F has length at most \(b-p+|E(I)|\).
* At most \(O(z+(b/g)R)\) marked sites of F, and a set \(Y\subseteq V(P)-V(I)\) of at most \(O((b/g)R)\) actual exterior sites. Every other site in F keeps all H incidences, counting its edges to Y in X.

Thus we can expose a geodesic interval without paying for all vertices in the two fixed tails. The possible losses to Y must **not** be counted as though bounded by the number of Y sites. For instance \(L=\lfloor b^{4/5}\rfloor\) gives \(R=O(b^{4/5})\) when the gap is sufficiently large.

## An extraction on two rails

Clean off P by [the fan argument](distant_rails.md#cleaning-off-the-geodesic). It needs P protected, not shortest. Use \(X_0\) for the cleaned graph. It retains P, has at most \(2z\) marks and each surviving off-P site has three internally separate first-hit paths to distinct P sites in X. A P ear meets P just at two distinct ends, allowing a chord. Call a pair of disjoint intervals A,B of P rich if there are at least
\[
                           10^7 R
\]
vertex-disjoint P ears between A,B in \(X_0\), including disjoint ends. We claim that for a rich pair one can choose **two** disjoint P ears in X of lengths at most L, with A tips separated by more than \(4L\). Further, one can avoid the vertices of two previously chosen such short ears with ends outside both intervals.

Remove candidate ears meeting any of the prior paths, losing at most \(2L+2\). If more than \(4L+1\) candidate ears have length at most L, take the extremes on A. Otherwise order the long ears by A tip, and take separated initial and final quarters of that list. Between the two groups the A gaps exceed \(4L\). We can restrict each group to at least a third of its size with **the two B ranges disjoint**. For example cut at a median B tip of the first group and keep a larger side of the second group and the other side of the first. It suffices to produce one short ear in each group with tips in the group's ranges. We will do so in a component of \(X-P\) having contacts only in those ranges, proving disjointness even from the prior ears.

Here is the long-rung argument, spelling out where distance between A,B can be dropped. Choose a monotone subsequence of h rungs by Erdős–Szekeres in one restricted group, reversing one rail for indexing as necessary. Put \(J=\lceil 2b/L\rceil+4\). We have \(h>20J^2\) by the chosen constant. Indeed each retained quarter before the median selection has at least \(10^6 R\) ears, and \(J\le 3(1+b/L)\). Use the full rails A,B. Every cycle in X meeting P at least twice has length at most \(2b\), by taking the longer arc between its extreme P contacts in place of the P interval. By [the ladder index argument](distant_rails.md#ordered-rungs), any path in X between ladder sites, otherwise off the ladder, has index span at most J. The proof crosses the intermediate rungs, all but at most one, to form such a cycle, and uses only the actual rung lengths \(>L\).

At indices farther than \(J+1\) from both ends, if the interior of this rung connects off both rails to another rung interior, take a first such link. Two same-rail returns using the link and parts of both rungs have total length greater than \(2L\). Thus one has length at least L. It meets the ladder only at indices within J of the chosen index. Otherwise the component W off both rails containing the rung interior is private to that rung. Omit at most three such indices whose W meets \(P-(A\cup B)\), a union of at most three connected pieces. All W contacts on the rails are within J indices of that rung, by a first approach to it within W. They lie between the extreme rung tips on their respective rails.

If there is an A,B passage through W of length at most L, we have the desired short P ear. Otherwise use distances **within W and its incident edges to the rails**. There is a site of the rung at distance at least \(\lfloor L/2\rfloor\) from both rails, by taking the first such distance from A. Its original fan to P stays in W up to the rail ends. At least two ends on the same rail give a local return of length at least \(2\lfloor L/2\rfloor\). This is the only place the original distant-rails argument required a metric lower bound, and here it is needed just in W.

If no short ear has been obtained, take indices spaced more than \(3J\) apart among these interior indices. At least \((h-2J-8)/(3J+1)\) can be used by greedy selection. Their returns are disjoint. Their ladder sites lie in separate index ranges and a shared component off the ladder would violate the additional-path span bound by joining its contacts. The returns replace disjoint rail intervals of the cycle made from both outer rungs and the two rails between them. This gives a simple cycle meeting P twice of length at least \((L/2)(h-2J-8)/(3J+1)>2b\), impossible. Thus the short ear exists within the prescribed ranges. The two groups have disjoint ranges on both rails, and any prior ear with its tips outside A,B cannot enter such a W. This proves the claim.

## A leaf of a noncrossing dissection

Use bins of between \(g/100\) and \(g/40\) consecutive sites, partitioning P. For example split as evenly as possible into \(\lceil 50(p+1)/g\rceil\) bins. Make a graph on these bins using the rich pairs as edges. No edge joins bins with just one intervening bin. Indeed their P gaps are greater than L but less than g. A short ear would save a positive amount less than g, forbidden by (1).

Two disjoint short ears from the extraction on a pair of bins must have **opposite** tip orders. Otherwise the two P gaps at the ends have total length greater than \(4L\) and at most \(2g/40\). Replacing them by the two ears and reversing the intervening segment produces a simple s,t path with positive saving less than g. Further, two rich pairs cannot interlace in the bin order. Use the extraction twice, the second time avoiding the first pair of ears. Number all eight tips from 1 to 8 in P order. The ears are \(16,25,38,47\). Travel
\[
                       1,6,7,4,5,2,3,8
\]
between the original prefix and suffix, using the four ears and the three intervening P segments. The omitted gaps \(12,34,56,78\) cost altogether more than \(8L\) and less than g. The saving contradicts (1). In particular a long intermediate part of P has not been counted as a loss.

There is a bin J with no rich pair except possibly its immediate neighbors in the **linear** order. Indeed take a rich pair at smallest index difference greater than one, if any. For a bin strictly between them a nonconsecutive rich edge leaving that range would interlace the pair, and one staying inside the closed range would contradict minimality.

Take a central half I of J. For each bin not J or an immediate neighbor the P ears out of I to that bin have disjoint packing number \(<10^7R\) in \(X_0\). For each immediate neighbor the same bound follows from the extraction for I and that neighbor, since every gap exceeds L but is less than g. For the remaining parts of J to either side first set aside the nearest L sites in each part as possible exterior labels. All gaps to what remains exceed L, so the same bound holds.

## Retain only the required damage

For each listed exterior interval take a transversal of the indicated ears in \(X_0\) of order \(O(R)\). Use vertex Menger on the graph induced by I, the exterior interval and the sites off P, trimming a path at its last and next rail visits. Include the set-aside sites and write S for the union of these cuts. Thus \(|S|=O((b/g)R)\). Set
\[
                  Y=S\cap(P-I),\qquad S_0=S-Y.
\]
In \(X_0-Y-S_0\) no component meeting \(I-S_0\) meets \(P-I\), since a transition would supply a missed ear. Take the union of those components, restore \(S_0\) with all induced edges in \(X_0\), and keep the component of I. This is F. Only sites of \(S_0\) and old marks can lose incidences besides those at Y. Replacing I on P by any terminal path in F is a legal simple substitution. A shortening would save less than g, so I is geodesic there. The upper bound is the same substitution at maximum price. This proves the statement.

## Consequences and limitation

If \(g\ge\eta b\) for fixed \(\eta>0\), \(b\to\infty\), \(z=O(b^{1-\delta})\), \(X\) is dyadic-free and \(|X|\le N\), then one cannot have \(\sum_{y\in Y}\deg_F^*(y)=O(b^{1-\tau})\) along a subsequence for **any** \(\tau>0\), where \(\deg_F^*(y)\) counts neighbors in F and \(L=\lfloor b^{4/5}\rfloor\). Otherwise [recursive saturation](recursive_saturation.md) in F forces a terminal maximum growing faster than b. In particular a gap of positive relative size requires at least one external P site with at least \(b^{1/5-o(1)}\) contacts back into this region. These consequences use the written and computational inputs of saturation. The extraction itself is elementary.

Merely restoring Y in F need not preserve geodesicity. A shortcut passing through a site of a fixed tail can repeat that very site on P. The open step is controlling these particular external stars, not establishing a path residue in the full graph. No new Lean verification.
