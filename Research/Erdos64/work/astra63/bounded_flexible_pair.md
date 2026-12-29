# Resolution of the bounded-gap flexible pair case

29 December 2026 UTC. Written conditional theorem on actual four-port systems. This is about **gaps between sites on the two rails**, a different quantity from the relative gaps within a true slot's menu. No condition is imposed on the order of the intermediate sites.

## The theorem

Use the [independent turns](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site) of the flexible-site test with bound b, allowing all six single turns and all three matchings of two turns. For each turn there are basic color-compatible choices A and C, and choices B and D with \(B-A+D-C=2\); at each simultaneous double visit the two corresponding families are independent. The choices at one visit cost at most \(21b\). They are all physical. Colors on the ports make every external gap bit zero. For the minimum-charge procedure include the single restrictions of color-compatible double visits. All open sites and gaps are private, with every connected even support lifting to one real simple cycle at every indicated price on the chosen tour. Assume dyadic exclusion.

Suppose the compressed graph is given by two edge-disjoint spanning paths through the same n sites, with the **same two end sites**, retaining parallel edge identities. Assume that each consecutive gap has fixed positive price at most W. Put \(W_0=\max(2,b,W)\). Then
\[
                         \log n=O((\log W_0)^{3.1}).              \tag{1}
\]
The local hypotheses can be imposed just on these shared-endpoint rails in a larger matching, using any interior transits through other regions at their specified gap prices. In particular a dyadic-free permutation with a much larger such pair must have at least one larger gap in it or fail one of the site or independence tests.

## Thinning in both orders

Assume a contrary sequence with \(\log n/(\log W_0)^{3.1}\to\infty\). The independent price lemma is convenient with a gap lower bound. We impose it without losing control of the upper one. Let \(q=\lceil100 b\rceil\) and put a conflict between two sites at rank separation at most q in **either** path. Each site has at most \(4q\) conflicts. Keep the two common ends, which are not in conflict for n large, and exclude their at most \(8q\) neighbors from consideration.

On the remaining sites choose independent uniform real priorities and keep all strict local minima in the induced conflict graph. For
\[
              k=\lceil10^5(q+1)^3\log(2n)\rceil
\]
every interval of k sites in either order meets the selection for some single priority choice. Indeed at least \(k-8q\) candidates remain in the interval, and a greedy distance-three selection keeps at least \((k-8q)/(4q+1)^2\) of these. Their closed conflict neighborhoods are disjoint. Each is retained with probability at least \(1/(4q+1)\), so a union bound over the fewer than \(2n\) intervals suffices. The kept sites are separated on both paths by the same priority choice.

At omitted sites use two fixed straight basic passages. The new gaps thereby obtained are mutually edge-disjoint with disjoint open physical supports. Their bits still vanish by addition along each passage. At retained sites the original choices remain available. The two spanning paths on the retained sites have common ends, with order \(n'\gtrsim n/k\). Every new gap has price at least \(100b\) and at most
\[
                        W'=2k(W_0+21b).
\]
Thus \(\log n'\sim\log n\), \(W'\to\infty\) and \((\log W')^{3.1}=o(\log n')\).

## The two diameters

The compressed graph is even, of maximum degree four. Use [the shallow tree](shallow_tree.md) with state price bound \(42b\) and edge bound \(W'\). For a double visit one may hold the second turn fixed at one basic price, so the state has the required two-role identity. The basic colors and restrictions are available. Its hop diameter D therefore satisfies
\[
                     D+1\gtrsim n'/((W')^4 b^2).
\]
In particular \(D\ge n'/(W')^8\) eventually.

Now choose two sites at hop distance D. For this next comparison change to the **independent per-turn** charges of [the geodesic test](GeodesicContacts.md), with the positive lower bound \(100b\) on gap lengths. A minimum-reference walk between the chosen sites is a simple path of at least D edges. The [large diameter theorem](LargeDiameter.md) excludes it with \(a=8\), since \(\log n'/(\log W')^{3.1}\to\infty\). The four-edge cut condition is available because each spanning path enters and exits every nonempty set missing both endpoints. This proves (1). The two kinds of reference are not set equal in this argument. They are applied separately to the same available physical alternatives.

## What must be controlled for arbitrary gaps

Suppose one has N flexible sites between two rails with no restriction on their orders. The rectangle selection in [the shallow-tree argument](shallow_tree.md#selecting-an-even-rectangle) gives common endpoints around a constant fraction of them. However, after selecting a rectangle, two successive sites can be separated by many whole omitted sites in the other order. Estimate (1) uses actual prices between **consecutive retained sites** on each rail, not the average of those prices. An upper bound on their sum alone does not establish this case. All orders and coefficients here are asymptotic, with the independent site hypothesis and the written inputs of the two diameter results. This is not a bound on the circumference of an arbitrary least failure.
