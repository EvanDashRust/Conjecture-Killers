# Even cycle intervals at power-scale expansion

1 January 2027 UTC. This combines [the cubic condition for returns](third_power.md) and [congruent size](congruent_size.md). It strengthens the interval in [the earlier expanding-graph result](../astra63/even_expander.md) under different degree bounds. It does not need an order minimum or a lower bound on girth. For context [Ma's large-girth preprint](https://arxiv.org/abs/2612.42014) addresses the separate sufficient hypothesis of large girth at minimum degree three, without an expansion lower bound.

## 1. Statements

Take a finite simple 2-connected graph G of order n, maximum degree \(\Delta\), with d bivalent sites. Assume vertex expansion at least \(1/t\) up to half, \(t\ge1,\ L=\ln(2n)\), with
\[
                            \Delta t^3L^3=o(n).                    \tag{1}
\]
All conclusions concern sufficiently large n along such a sequence. There are absolute positive constants \(c_0,C,c\) with the following properties, using the integer lengths in
\[
                           [\,Ct^2 L^2,\ cn/t\,].                 \tag{2}
\]

* If \(d\le c_0 n/t\), G has **every even** length in (2).
* Fix \(\epsilon>0\). If \(d\le(1/15-\epsilon)n\), G contains every multiple of one fixed member of \(\{2,3,4\}\) in (2). Thus it has every multiple of twelve there.
* If G is square-free and \(d\le(1/11-\epsilon)n\), G has **every even** length in (2).

In particular a 2-connected graph avoiding all dyadics under (1) satisfies \(d\ge (1/11-o(1))n\). For bounded degrees one can use expansion \(n^{-1/3}\ln^{1+\epsilon}(2n)\). For ordinary minimum degree three there is no degree loss d at all. The [two nested examples](congruent_size.md#3-an-obstruction-at-the-expansion-scale) show that the order \(n/t\) in the first test cannot in general be increased to a fixed positive fraction of n, even with bounded degrees. Those examples also explain the separate multiples of three and four.

There is a version with unbounded degrees. In place of (1) require \(t^3 L^3=o(n)\) and that **every** set of at most \(C_0t^2 L^3\) sites has \(o(n/t)\) distinct outside neighbors, uniformly, with \(C_0\) a sufficiently large absolute constant. It is enough to have that outside-neighbor bound on the actual explicitly omitted set in the proof.

## 2. Paying for lost incidences

Use [the return theorem](third_power.md#1-statement) with unit prices. The order of J is \(n-O(t^3 L^3)\). By (3) there, the number l of sites of J losing any incidence of G is at most \(O((1+\Delta)t^2 L^3)=o(n/t)\), using the alternative distinct-neighbor test when appropriate. This uses the cumulative **exterior** count, even when many more sites were lost during pruning.

Let T denote the central skeleton of J, with r anchors and e links. Write R for the large 2-connected block of J. All one-contact hanging components off R contain a lost site, since otherwise the component would still have just one outside neighbor in the original 2-connected G. There are at most l such components and they cost \(O(tl)\) sites by the central geometry. In R at most \(d+2l\) sites are bivalent. Each either was bivalent in G, lost an incidence in J or is a joint of one of the omitted components.

Suppose the stable integer \(H>2\). A direct edge between anchors would give \(H\mid2\), so each link has a nonempty open through part. Its through graph in R satisfies the hypotheses of [congruent size §1](congruent_size.md#1-a-linear-bound) since the simple paths between its two poles agree modulo H. All bivalent internal sites there are bivalent in R. These charges are private over the links. Thus
\[
                d+2l\ \ge\ e\ \ge\ 3r/2\ \gtrsim\ n/t .
\]
This excludes \(H>2\) under the first hypothesis.

For \(H\ge5\), count the anchors and apply (1) of that argument on every link. This gives
\[
  n\le O(t^3 L^3 + tl)+r+15(d+2l)-10e
          \le 15d+o(n).
\]
For square-free G the same calculation for every \(H>2\) gives \(n\le11d+o(n)\). These exclude the indicated moduli in the two fixed-fraction cases. The [single-link closure](third_power.md#6-prices-and-sizes) now supplies every length of the required multiples, with one simple path and its complementary link per length. Take the lower constant in (2) large enough for that closure. If \(H=1\) it supplies every length there.

A small one-contact set in G carrying a full star at every site would invalidate the particular count of hanging components above. This explains the 2-connectivity hypothesis. For the first test one may replace it by an exclusion of one-contact sets of order at most \(C_1t\) for an absolute \(C_1\), or charge each one-contact component without a lost star to one additional original deficient site if that local hypothesis is available.

## 3. A third instead of an eleventh with two local exclusions

By [the sharp bivalent bound](third_bivalents.md), under (1) and 2-connectivity, if squares and octagons are both absent and
\[
                         d\le(1/3-\epsilon)n
\]
for fixed \(\epsilon>0\), the graph has **every even length** in (2). This holds with the same distinct-neighbor alternative to (1). In particular under dyadic avoidance \(d\ge (1/3-o(1))n\). These are independent of any order comparison.

Indeed if \(H>2\) all the through links are nontrivial and have \(D\ge2\) in the notation of that proof. With r anchors and e links the large block contains at most \(r+3(d+2l)-2e\) vertices. Since \(2e\ge3r\), restoring the \(O(tl)\) hanging sites and \(O(t^3 L^3)\) initial losses gives \(n\le3d+o(n)\), impossible at the stated bound. Thus \(H\le2\) as desired.

The fraction \(1/3\) cannot be improved in this conclusion about **every even length**. Use the 2-connected bounded-degree original graphs of [the expansion examples](congruent_size.md#3-an-obstruction-at-the-expansion-scale). Replace each edge by the [sharp network](third_bivalents.md#6-sharp-family) with three additional leads in total, say one at one end and two at the other. Through lengths are multiples of four. The only internal cycles are two modulo four and have length \(O(j)\) where the chosen height is \(2j\). Every cycle visiting different links is divisible by four, hence there is no square or octagon since the original graph is simple and each link costs at least four. Bivalents have density \(1/3+o(1)\). The bag argument there gives expansion \(\Omega(2^{-j})\) and bounded maximum degree. Take \(j\to\infty\) with \(2^j\le\ln m\) for original order m. Then (1) holds with \(t=C_2\,2^j\), and all lengths equal to two modulo four in (2) are missed. This example can contain larger dyadics.
