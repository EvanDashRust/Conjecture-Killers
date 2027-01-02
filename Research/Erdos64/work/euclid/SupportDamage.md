# Price diversity from the actual missing incidences of a two-terminal support

2 January 2027 UTC. This gives a quantitative alternative on the two sides of [CoreProduct](CoreProduct.md). It also gives a way to test arbitrary candidate sides of a compatible product before applying any full-degree lemma. In this note a site is charged for **any** omitted incidence, even when its remaining degree exceeds two.

## 1. The support estimate

Let H be the true 2-connected one-defect vertex minimum of order n. Assume two uniform bounds on H.

1. The total order of r disjoint paths is at most \(A n((1+r)/n)^\delta\).
2. At every nonempty deletion S the sum of the numbers of exterior names over the resulting components is at most \(B n((1+|S|)/n)^\theta\).

These are the guarded disjoint-path and all-boundary-name inputs in [CoreProduct §5](CoreProduct.md#5-a-small-2-connected-k-in-a-true-minimum) and [ComponentPrices §4](ComponentPrices.md#4-a-distinct-all-arity-estimate-for-marker-pairs). Decrease the exponents if necessary so \(0<\theta,\delta\le1\). No assumption on the number of edges at one exterior name is being made.

Let Y be any true subgraph of H with different endpoints p,q such that adjoining pq if necessary makes it 2-connected. Let \(v=|V(Y)|\), z the number of its sites missing any H incidence and k the number of prices of its simple p,q paths. We can omit the one-edge price from k. For \(v\ge3\), with \(\nu=\delta\theta\),
\[
          \boxed{\quad v\ \le\ C(40k^3+2)4^{160k^3+6}\,
                    n\left(\frac{1+z}{n}\right)^\nu .\quad}   \tag{1}
\]
C depends on the two input constants and exponents, independent of Y, k and the maximum degree.

**Proof.** Choose a p,q path through a third site, available by 2-connectivity of the completion. Together with the formal pq it makes a cycle. Starting there add one ear through each still absent damaged site of Y using a two-fan to the current vertex set in the completion. Each such open part is entirely new. Its edges are true because the formal edge already has both ends in the initial set. The original path and all nonempty open ear interiors are disjoint paths in **H**. Counting isolated vertices separately gives the same bound. Write S for their union and K for their edges in Y with the actual joins. Then K completed by pq is 2-connected and
\[
                   |S|\ll n((1+z)/n)^\delta.
\]
In particular no property of a dyadic-free graph containing the newly added formal edge is used.

Every component of \(Y-S\) has all original stars at its ordinary sites, so it is a whole component of \(H-S\), with all labels in S and with every edge to those labels still present in Y. For each such component apply [ComponentPrices §§5–6](ComponentPrices.md#5-cancellation-in-a-single-family-of-ordered-extensions) in K. The fixed-tail menu is among the actual Y prices, so (7) there bounds its order by \(100(40k^3+2)4^{160k^3+6}\) times the number of its true exterior labels. Sum that result using input 2 once on S and add \(|S|\). This proves (1).

In particular, for \(v\ge c n\), \(c>0\) fixed, this implies
\[
                k\gtrsim_c \left(\ln\left(2+\frac n{1+z}\right)\right)^{1/3}.
\]
If \(z\le n^{1-\epsilon}\) at any fixed \(\epsilon>0\), there are \(\Omega_{c,\epsilon}((\ln n)^{1/3})\) prices. Conversely if \(k=o((\ln n)^{1/3})\) the support is missing incidences at \(n^{1-o(1)}\) sites. This is a growing lower bound on price cardinality. It is not a statement that those prices are consecutive.

## 2. Trimming a chosen side without inheriting all its losses twice

Given any connected physical subgraph F and two poles p,q with some path through a third site, use the block Y of \(F+pq\) containing the closing edge, removing the edge again if formal. Its sites are exactly those occurring on actual p,q paths. The exterior attachments of F at this block consist of components each seeing just one Y site, or they would be in the same block. For the next charge we do not need a bound on their sizes.

Mark every F site missing an H incidence, **including sites in the parts not used**. Each site in Y with no missing F incidence but with a lost edge on restriction to Y has a component of \(F-Y\) attached to it. Such a component must contain a marked site, since otherwise its only exterior vertex in H would be its one attachment, impossible by 2-connectivity of H. Different attachment sites have different hanging components. Thus \(z_Y\le z_F\), using any consistent convention to keep a true pq edge if it was present. A p,q path of F never enters one of those hanging components. This is why one can use (1) even when initial access to the marker lists is specified by individual paths rather than a preexisting single block.

## 3. A high-load branch forces degree concentration or many prices

Take the K of CoreProduct §5 with
\[
                           |K|\le n^{1-\sigma}
\]
for a fixed \(\sigma>0\), reducing the exponent to absorb the coefficient. Apply that theorem to a linear list of distinct sites off K, giving one record through each. The two sides serve linear lists at p,q. On each side take the **whole** selected components, along with the K portion used on that side and p,q. Keep the induced graph there. We can discard any unused disconnected pieces. This only enlarges the price possibilities and the two induced graphs still meet only at p and q. If the edge pq is present, test only their paths of length at least two. All such choices across the two sides are compatible.

Write \(E_K\) for the number of H edges leaving K. For the connected component of either induced side containing the two poles the number of missing sites is at most
\[
                                    |K|+E_K.
\]
Indeed every lost edge at an open selected site goes to K. A selected component is connected and has a path request anchored in the chosen K portion. Thus there are no uncharged losses at its other sites. Use §2 and (1) on both sides.

* If \(E_K\le n^{1-\epsilon}\) for some fixed \(\epsilon>0\), **both** compatible menus at this one pair have size \(\Omega((\ln n)^{1/3})\). This applies for example if \(\Delta(H)\le n^{\sigma-\epsilon}\). The original Cartesian product of marker requests is retained. Prices may now use other markers or several whole components in succession.
* If either menu has size \(o((\ln n)^{1/3})\), at least \(n^{1-o(1)}\) distinct open sites on that side have an omitted incidence into K. There must be a K site seeing \(n^{\sigma-o(1)}\) of these. More generally all K sites seeing fewer than \(n^{\sigma/2}\) of them account together for only \(n^{1-\sigma/2}\) occurrences. This is an incidence obstruction on a definite, previously chosen set.

In the whole-label case of CoreProduct §3 the loss count on each side is at most \(|K|\), irrespective of \(E_K\). The price conclusion already follows from the single-component argument in ComponentPrices, and also follows from (1). The argument here has a different strength in the other case. It tests the full induced side while allowing omitted labels of very high degree.

## 4. What remains

The two uniform inputs have to be checked separately before using a numerical threshold. There is no inference from \(n^{1-o(1)}\) sites to a fixed positive fraction. The heavy contacts forced in §3 can all lie on the boundary of the opposite routing tree. Replacing each lost neighbor with a new label at no order cost, or counting each lost edge as a new adjustment, would not follow from (1).

## 4. Stronger form with the separate linear terminal comparison

On the additional input in [ComponentPrices §7](ComponentPrices.md#7-the-linear-count-input-improves-the-exponent), use \(J=\lceil6 C_* k^2\rceil\) there at every component. The proof of (1) now yields
\[
              v \ll (J+2)4^{4J+6} n((1+z)/n)^\nu.
\]
Every occurrence of the exponent \(1/3\) on the logarithm in §§1 and 3 can be replaced by \(1/2\) **under that premise**. The vertices whose incidences are lost in the trim and the applications of the two uniform inputs have not changed.
