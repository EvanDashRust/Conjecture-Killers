# An arbitrary interval ratio on long physical distances in a block

1 January 2027 UTC. A long geodesic can be divided into protected **2-connected** subgraphs at small total damage. First fix the 2-connected pieces well inside distance bands using one binary coordinate. Cut away the rest **after** protecting these pieces. This avoids marking every site on a sphere. The arbitrary ratio below is useful for substitutions even when the required donor ratio is large.

## 1. Statement

Write N for a numerical one-defect cutoff, with the tests strict below it, and infinity allowed. Use a path exponent \(0<\delta\le1/4\) from [guarded all-scale paths](radial_uniform_all.md). Set
\[
           p=\frac1{1-\delta},\qquad q=1+p>2,\quad
           b=p/q,\qquad L=\lceil\log_2(2w)\rceil .
\]
Assume the [finite signed displacement](shared_margin_damage.md), [connected representative](expander_quotient_support.md) and [uniform fixed-ratio detour theorem](radial_uniform_detour.md), with their respective written dependencies. In particular the last input is used at arbitrary terminals of a 2-connected graph of strict order with sparse damage. One may read it as the additional hypothesis that on these actual subgraphs, at each fixed F the minimum and maximum satisfy
\[
                     d\le P/F+C_F(1+z)                            \tag{1}
\]
with z the number of low sites in that subgraph. Constants here are unevaluated.

Let X be 2-connected, finite, simple and dyadic-free, of order \(w\le2N\), with z sites below degree three. For any fixed \(R>1\) and distinct sites x,y, write d for their distance in X. There is a finite coefficient \(C_R\) such that
\[
       \boxed{d\le C_R\big(z+w^{1/q}L^{2b}\big)
           \quad\text{or}\quad
        [a,B]_{\mathbb Z}\subseteq{\cal L}_X(x,y),\quad B\ge R a.}      \tag{2}
\]
Here the second alternative uses actual simple paths with the same two ends. One can make the first and last edges identical throughout the interval. A prescribed arbitrarily large ratio is important. The pair can have one unused bivalent elsewhere, many bivalents, or unbounded degrees. No diverging ratio is chosen after the comparison orders.

Two restrictions are important. This is **not** stated for an arbitrary connected graph assembled in series. Repeating one bounded two-terminal block in series need not improve its detour ratio. Nor does (2) constrain every large gap high in a spectrum just because an interval occurs somewhere below it.

## 2. A short generator protects a point even after restricting the graph

In X choose a minimum-total-length binary basis of simple cycles. Every member has length at most
\[
                      D=C\big(z+w^{1/q} L^b\big).                 \tag{3}
\]
Indeed at one coordinate of the basis the shortest simple cycle with that coordinate nonzero has the basis member's length, by exchange. In the [quotient estimate](expander_quotient_support.md#1-the-support-bound) at rank one the minimizing subgraph is just such a cycle. This gives (3). The use here permits arbitrary z.

Take an induced subgraph and a vertex whose entire radius-D ball lies in that subgraph. Its incident edges lie in one 2-connected block there. Otherwise the partition according to components after deleting the vertex has a nontrivial part. Parity on this part of the star is zero on all short basis members, since any one through the vertex lies inside the ball. It is nonzero on a real simple cycle of X by connectivity after deleting the vertex. This is a contradiction. The star has at least two edges. Along any path of such sites all those blocks coincide by the common edges. This is the [local block test](radial_uniform_turn.md#7-consequences-without-a-thinness-premise). Using this pointwise would cost an extra logarithm on z and \(L^{1+b}\) in place of \(L^{2b}\) on the other term. We use a simultaneous test instead.

## 3. Keeping the frame while moving the cuts

Suppose (2) fails for one fixed R. Work on failures with \(d/(z+w^{1/q} L^{2b})\to\infty\), so \(w\to\infty\). Fix a large integer K, to be chosen only in terms of R and the uniform one-block estimates below. Take
\[
              m=K L,\qquad H=\left\lfloor d/m\right\rfloor .
\]
Thus \(H\to\infty\). Use a shortest x,y path P and levels given by distance from x. In each of the m disjoint bands of H consecutive levels starting at \(0,H,2H,\ldots,(m-1)H\), take the middle half of the levels with rounding inward. Seek a 2-connected block of the graph induced by that middle half containing the central quarter of the P segment.

Only \(o(m)\) bands can fail. At a failure, some internal site of the central quarter has its two path edges in different blocks of the middle half, allowing bridge blocks. Otherwise the entire path there of length at least two would be in one nonbridge block. Take parity on the incidences at this site into one of the two different components of its deletion in the middle half. As in §2, this is nonzero in X. Every witnessing simple cycle must leave the middle half on which the test vanishes, spending at least \(H/10\) edges in this very band since edge endpoints differ by at most one level. For f failing bands the [minimum representative of the joint quotient](expander_quotient_support.md#1-the-support-bound) has some simple cycle witnessing each test by surjectivity. Their required portions in different bands are edge-disjoint even if some witnesses coincide or overlap elsewhere. Since the joint rank is at most m, for \(f>0\)
\[
                   fH\ll z+w^{1/q}\{m\ln(2+w)\}^{b}=o(d).
\]
This proves the assertion. There is no independence assumption on the tests themselves. Leave the failed bands fixed. In every other band call the chosen block \(B_i^0\) the frame. Its **entire vertex set**, not just the indicated P segment, is at distance at least \(H/5\) from the outermost two levels of the band, meaning the first and last levels.

In the full induced band take a maximum family of disjoint paths from the union of the frame and **all P sites of the band** to either outermost level, counting endpoints toward disjointness. Take a minimum separating set \(S_i\) of the same size by vertex Menger, allowing losses on both end sets. Write \(k=\sum_i|S_i|\). The k paths in all these families are disjoint in **one** 2-connected graph X. A site belonging to both source and target uses a one-site path. For any fixed \(0<\eta<1/6\), all paths shorter than \(\eta H\) in order must start on P within \(\eta H\) of a band end. There are at most \(2m(\eta H+1)\) such paths by disjointness. On the other \(k'\) paths the all-scale estimate in X gives
\[
        k'\eta H\le C w\left((1+z+k')/w+1/N\right)^\delta .
\]
It follows that \(k'=O_\eta(1+z+w/H^p)=o(d)\). Indeed in the case \(k'>1+z\) divide through by \((k')^\delta\), using \(w/N\le2\). Also \(H\gg w^{1/q}L^{2b-1}\) with diverging ratio and \(q=1+p\), so \(w/H^p=o(d)\) by \(d^q\gg wL^{2p}\) with diverging ratio. Hence \(\limsup k/d\le2\eta\) for every such \(\eta\), giving \(k=o(d)\).

Within the band remove \(S_i\), retain all components meeting the surviving source set, and **restore all of \(S_i\)**. Take the induced graph on this set. Every retained vertex off \(S_i\) sees its whole X star, since none can be on an outermost level. Every edge of the frame and of the P segment in the band is present, including those with one or both ends in the separating set. This works even if the separator removed the whole frame. Keep the component containing the frame and the P segment, and take its unique 2-connected block \(B_i\) containing the frame. As the bands are disjoint, at most two of these components have order at least N. Leave those bands fixed on P.

On all other bands the number \(z_i\) of bivalents of \(B_i\) satisfies
\[
                     \sum z_i\le z+k=o(d).
\]
Indeed any new bivalent of this block not already low in the component has an exterior attachment in the component at its unique joint. The part off the joint contains a low site of the component by the strict one-defect comparison, pruning the joint if necessary. Different joints receive different sites. The component's low sites are among the old low sites and \(S_i\). No term proportional to the number of incidences at \(S_i\) has been included.

## 4. Prices in entirely separate bands

Take the first and last P sites of \(B_i\) as terminals, and let \(d_i\) be their P distance. The entire intervening P segment lies in this block. Indeed P was retained everywhere in the band, so an excursion leaving the block and returning at a different site would enlarge it. We have \(H/5\le d_i\le H\) eventually, and \(d_i\) is the actual minimum in \(B_i\) by global shortestness. A substitution in the block cannot revisit an unchanged P site of the band by the **first and last** choice. Different bands are vertex-disjoint. Keep the first and last band unchanged to protect the initial and final edges.

All but \(o(m)\) of the bands have \(z_i=o(H)\) at uniform tolerance since \(\sum z_i=o(mH)\). For each remaining band let \(p_i\) be the maximum terminal price of this block and \(A_i\) its menu. From (1) with any fixed F, then increasing F,
\[
                    \min_i p_i/H\longrightarrow\infty.
\]
All such \(A_i\) contain a unit pair by [the through-core unit test](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), because the terminal core of a 2-connected graph is the whole graph. Their cardinalities minus one are at least \(c_0 p_i\) for fixed positive \(c_0\) by [the ordinary count](../../astra63/linear_terminal_unbounded.md#1-statement), absorbing the negligible \(z_i+1\). These estimates use only individual strict-order blocks. They hold along any subsequence with the indicated tolerances, so the constants can be chosen uniformly.

Translate each menu by its minimum. For any sublist with summed maxima P' the summed diameters are at most P' and the summed excess cardinality is at least \(c_0 P'\). Thus [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) loses at most \(C_0\max p_i\) at each end of this sublist, using \(C_0=1+12/c_0\). Choose \(K>100 C_0(R+1)\) at the start. Group the \(p_i\)'s by dyadic floor. There are at most L groups. Drop groups having fewer than \(K/3\) members. There remain at least \(m/2\) members. On this list
\[
              P'\gg d \text{ with diverging ratio},\qquad
                       \max p_i\le6 P'/K .
\]
The latter follows just from the highest retained group. Keep all dropped portions at their original shortest prices. The joint true terminal lengths include an interval with
\[
                      a\le d+6C_0P'/K,\qquad
                      B\ge P'-6C_0P'/K .
\]
There is no product of the losses by the number of groups. At large order this gives \(B>Ra\), a contradiction. Thus (2) holds. Every denial in this proof would have to violate one of the indicated uniform bounds, and no constant has been chosen by absorbing orders through a given N.

## 5. Actual substitutions at an order minimum

Take a private 2-connected block X with full nonports and distinct ports, and allow one possible interior bivalent. Assume its order \(w\le2N\). It is the entire block being substituted. A cycle of the ambient graph using it and an exterior edge traverses it between its two ports on one path. Suppose the host is a true ordinary or one-defect order minimum. Let P be any fixed ordinary donor of order v, simple and dyadic-free with two bivalent ports and all other sites full. Then
\[
                \boxed{d\ll_v w^{1/q}\log^{2b}(2w)}               \tag{4}
\]
between the ports, **even for a block containing the original defect**, provided that after giving each port two internal incidences the two ports have the required ambient degrees. In a genuine serial ring with at least one exterior incidence at each port this holds automatically. Replacing a body containing the original defect by a full-interior pole removes that defect, which is allowed in the one-defect test.

Indeed use (2) at \(R=4v\). If \(d\) is bounded, absorb it in (4). Otherwise the alternative gives \(a\ge d\ge2\) and \(4va\le B<w\). Put a fresh copies of P in series with one edge at each internal join, keeping the two external ports unchanged. They supply two incidences there, do not introduce a direct edge between the contacts, have full interior stars and contain no internal dyadic. Their total order \(av<w\) is strictly smaller. All true transit prices lie between a and \(av\), hence in \([a,B]\). Every crossing cycle lifts to the old graph at its exact price with the identical exterior. Minimality rules this out. Thus (4) follows since z is at most three. A uniformly bounded v is available whenever an ordinary body below N exists by [the bare leaf comparison](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold).

The ratio in (2) is obtained on disjoint portions of one geodesic. It would not be justified by asserting that a closest pair of exits on a ball controls the expansion of every subset. The proof of (4) is a comparison at the smaller **physical** order. As an immediate inversion, a block of terminal distance at least r in this setting requires order \(\gtrsim_v r^q/\log^{2p}(2r)\). If its order already exceeds \(r^q\) there is nothing to show, otherwise replace the logarithm by \(O(\log(2r))\).
