# A computable prescribed-site bound without a weak path rate

1 January 2027 UTC. This replaces the cycle length step of [the rooted induction](shared_mark_depth.md#2-paths-starting-at-a-root-in-the-whole-graph). The chosen cycle can have **arbitrary length**. A bounded cut meeting certain ears takes its place. Subject to the written [boundary certificate](../../astra63/boundary_certificate.md) and [effective embedded-loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) procedures this makes the two coefficients \(A_k,B_k\) of that note computable. No numerical output of those procedures is used here.

## 1. A cut on one cycle

Retain the notation X,Z,M and the three-neighbor assumption (1) there, with \(|X|<N\). We are proving the rooted assertion for a 2-connected graph X with a root r, where every simple path starting at r visits at most k sites of M. Take \(k\ge1\) and assume the whole-graph rooted assertion at \(k-1\), with constant \(A_{k-1}\). If M is empty apply the embedded coefficient \(A_0\). Otherwise take \(m\in M\) and a simple cycle C through r and m.

Every simple path in X has at most \(2k\) M sites, by approaching it from r at first contact. Thus C has at most \(2k\) such sites as well. Consider simple paths with two distinct ends on C, missing C internally, and containing at least one M site in their interior. A packing disjoint including its ends has size at most
\[
                            2k(1+4k^2).
\]
Indeed cut the cyclic order at one edge and consider the closed intervals of the packed ends in this linear order. If \(2k+1\) intervals are pairwise disjoint, replace them along the cycle's opened path to collect at least that many marked sites. Otherwise \(2k\) points hit all intervals by the greedy earliest-right-endpoint rule. At any one point drop the at most one pair with an endpoint there. More than \(4k^2\) remaining pairs across that point give an increasing or decreasing sublist of \(2k+1\) by the elementary monotone subsequence bound. Following these paths in turn and joining successive ends alternately on the two disjoint sides of the point gives one simple path, since on each rail the joining intervals are disjoint. This is the [marked-ear argument](../any_k.md#1-disjoint-ears-without-a-fractional-loss) with the direct bound on marked path counts.

By [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3), with the two sets \(V(C),M-V(C)\), there exists a vertex set T meeting all these paths of size at most \(4k(1+4k^2)\). Put
\[
                    Y=Z\cup T\cup(M\cap V(C))\cup\{r\}.
\]
Then \(|Y|\le |Z|+4k(1+4k^2)+2k+1\).

## 2. A direct expansion estimate off Y

In \(F=X-Y\) let R be the set of surviving cycle sites and all sites on simple paths between two different surviving cycle sites. Then \(R\cap M=\varnothing\), since any such path splits at its successive cycle visits into paths tested by T. Each component W of \(F-R\) attaches to R at **at most one** site. This is the [return-core lemma](../transversal.md#2-connecting-a-set-of-sites-to-itself). For two distinct sites of R, two disjoint approaches in R to distinct surviving cycle sites exist by Menger. A single blocking site would leave a surviving start on its defining path with a direction avoiding the blocker, or a trivial path at a surviving cycle site. A connection through W between two distinct R sites would therefore put some vertices of W in R. Each W also touches Y in X, since otherwise it would have at most one outside neighbor and all its vertices would be full. Keeping that neighbor and pruning if necessary violates the comparison.

Let U be any nonempty set with \(U\cup\partial_X U\) off Y. Write \(d=|\partial_X U|\ge1\). Every W meeting U has a site in \(W\cap\partial_X U\), since W is connected and some site there sees Y. Consequently at most d different W meet U. At most d more W are needed to account for all different R sites of U with neighbors in W outside U. More precisely **each** W adjacent to \(U\cap R\) contains a site of \(\partial_X U\), either directly or by the preceding argument. Distinct neighbors in R require distinct components W, by the one-attachment property.

Let L be the set of sites of \(U\cap R\) adjacent to \(F-R\), so \(|L|\le d\). The rest \(U_0=(U\cap R)-L\) has exterior contained in \(L\cup\partial_X U\), with all these actual neighbors in R when adjacent to \(U_0\). The graph induced on \(U_0\) and its boundary is M-free. Apply embedded loss with its boundary marked and the initial three-neighbor condition, since \(U_0\) retains its entire star in this test. This gives
\[
                       |U\cap R|\le (3A_0+1)d .
\]

For each W meeting U, take in X the closed neighborhood of \(U\cap W\), marking its boundary. It is contained in W plus its one possible neighbor in R. Across all these tests the total boundary count is at most \(2d\), paying \(\partial_X U\cap W\) within each W and at most one additional site per test. Each connected component of each test can be rooted with at most \(k-1\) M visits on every rooted simple path.

* If the component misses C, use a prefix from r through m to the component ending at first contact. Reach it from \(C-\{r\}\) avoiding r, retaining the portion from the last cycle site x. Prepend the r-to-x arc through m, as in [the original induction](shared_mark_depth.md#2-paths-starting-at-a-root-in-the-whole-graph).
* Otherwise its only cycle site is the indicated R neighbor x. Here \(x\ne r\) and \(x\ne m\) since both are in Y. Take the arc from r to x through m and root the component at x. It uses a marked site before first entry. Arbitrary choices in this component therefore still cost at most \(k-1\) visits.

The original three-neighbor condition holds off the new boundary and M in each test. Summing the whole-graph bound at \(k-1\) gives \(|U-R|\le 3 A_{k-1} d\). We have proved
\[
                 |U|\le (3A_0+1+3A_{k-1})|\partial_X U| .        \tag{1}
\]
No star degree was charged, including at sites of the cycle repeatedly used as attachments.

## 3. Recurrence and growing count

Let \(C(\rho)\) be a computable coefficient for [the boundary theorem](../../astra63/physical_gap_boundary.md) under the numerical guard \(|X|<N\), using the [finite programs](../../astra63/boundary_certificate.md). Include the returned threshold in the coefficient. Every subgraph has at most twice its order in edges by strict comparison, and the same bound applies to the simple projections at a fixed power by physical lifting. The finite comparison tests hold above their fixed thresholds. Increasing a coefficient to cover orders below such a threshold is independent of N.

Start with a positive integer embedded coefficient \(A_0\). For \(k\ge1\) use
\[
 \begin{split}
 D_k&=3A_0+1+3A_{k-1},\\
 A_k&=1000(k+1)\{A_0+1+
                     (4k(1+4k^2)+2k+2)C(1/(2D_k))\},\\
 B_k&=C(1/(3A_k)).
 \end{split}
\]
Take ceilings and running maxima throughout. Indeed (1) gives the rooted 2-connected step by expansion off Y, paying \(|Y|\) at the rate \(C(1/(2D_k))\). The block count and passage to a bound for paths avoiding Z are exactly [the original argument](shared_mark_depth.md). At zero use \(B_0=C(1/(3A_0))\). The coefficient \(1000(k+1)\) includes all block and articulation charges.

In particular a graph with \(r=n/(1+|Z|)>B_0\) has a simple path off Z with at least
\[
                  1+\max\{k\le\lfloor r\rfloor:B_k<r\}
\]
prescribed sites. The right side is a computable function diverging with r, with no polynomial or logarithmic rate claimed. This uses no hypothetical fixed lower bound on the high-degree tail. It also separates the weak path dependence still present in [the component grouping proof](shared_mark_groups.md#4-paying-for-all-exceptional-paths-only-once).
