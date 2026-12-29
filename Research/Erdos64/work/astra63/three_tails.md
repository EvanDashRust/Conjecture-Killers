# Three price concentrations are necessary in the small-diameter case

29 December 2026 UTC. This is a nonuniform replacement for [the shallow tree](shallow_tree.md). It gives a diameter theorem at **every fixed moment above one** without an individual price cap. In the remaining first-moment case the same calculation identifies three successive concentrations. A cheap terminal subpath is not assumed just because few sites are used.

## The concentration function

Use a connected even graph of n flexible sites as in the shallow-tree theorem, with local state prices at most \(b\ge1\) and the same actual realization and parity assumptions. Let D be hop diameter. Set
\[
     p(e)=w(e)+10b,\qquad
     U(k)=\max\left\{\sum_{e\in F} p(e): |F|\le k\right\}.
\]
For nonintegral arguments round **up**, and use the entire price if k exceeds the edge count. Thus U is simply the sum of the largest k charges, with no price bound. More sharply its outermost use below can be restricted to the price of connected even supports, and its inner uses to paths.

Suppose \(n\ge2\) and all physical tests avoid dyadics. Put
\[
                X_1=U(10(D+1)),\qquad
                X_2=U(10^6 b X_1),\qquad
                X_3=U(10^6 b^2 X_2).
\]
Then
\[
                             n\le 10 X_3 .                         \tag{1}
\]
The three uses of U concern different families and need not have a common maximizing set.

## Tree exits

Let S be a nonempty connected prefix of a breadth-first spanning tree, and Q any geodesic in one component after deleting just its edges, as in [the exit observation](shallow_tree.md#distance-in-the-complement-of-a-shallow-tree). We claim
\[
                            p(Q)\le100 b X_2 .                     \tag{2}
\]
Each position on Q can move at most D steps along Q to an exit, and any two exits can be joined in at most \(4D\) steps missing the edges of Q. These are hop bounds. Each subpath of at most \(10(D+1)\) steps has p-price at most \(X_1\). This includes every such connector after loop erasure.

Use the same increasing coordinates from the beginning of Q, adding gap prices and head charges of single visits. The last charge is zero. Each increment is at most \(X_1\) and the total \(x_{\rm end}\) satisfies
\[
                      x_{\rm end}\ge p(Q)/(11 b)
\]
because all gap prices are at least one. If (2) fails choose the largest power \(P\le x_{\rm end}\); then \(P>4X_2\). The first position j with \(x_j\ge P\) has \(j>10^6 b X_1\), since every shorter prefix costs at most \(X_2\) in p-price.

Move the first position and j to their exits and close on the short connector. The reference is within \(10X_1\) of P. Indeed overshoot, the two endpoint displacements and the price of the closing path cost at most \(X_1\) each. At most \(4D+2\) existing states can be changed by the closure, adding at most \((4D+2)(b+1)\) in absolute error, with the same estimate for new turns. In the relevant case the graph has at least \(10(D+1)\) edges by the lower bound on j and \(X_1\ge10bD\), hence \(X_1\ge100 b(D+1)\). There are at least \(j-2D\) visited sites, more than \(1000 b^2\) and more than \(32b\) times the error. [Minimum-centered realization](flexible_cost.md#references-decreasing-under-restriction) therefore forces P. This proves (2).

## Crossing the reference

Order the tree edges outward. As in [the bridge rule](shallow_tree.md#every-bridge-is-already-compulsory), each new edge either was compulsory or belongs to a circuit consisting of that edge and a geodesic after deleting the enlarged tree prefix. Its p-price is at most \(101bX_2\). Thus the minimum reference of a connected even support containing the growing prefix is finite and nondecreasing, with increments bounded by this last quantity, starting at zero.

If \(n>10X_3\), the largest power of two at most \(n-1\) is greater than \(4X_3\). The minimum finishes at least \(n-1\). At its first crossing of this power the reference overshoots by at most \(101bX_2\). This support has more than \(10^6 b^2 X_2\) edges since its reference is bounded by its p-price. It visits at least half as many sites. This again suffices for the minimum-centered realization, impossible. This proves (1). As asserted, in \(X_3\) we only need an upper bound for connected even supports, in \(X_1,X_2\) one for paths. For this refinement use the nondecreasing separate bounds for each use and keep \(X_3\) at least one.

## A moment above one

Fix \(s>1\), put \(\alpha=1-1/s\), and suppose for \(W\ge\max(2,b)\)
\[
                               \sum_e w(e)^s\le n W^s .
\]
Hölder gives \(U(k)\le C_s nW(k/n)^\alpha\) for integers \(k\ge1\), as there are at most \(2n\) edges. By (1)
\[
                     1\le C'_s W^{1+3\alpha+2\alpha^2}
                                   ((D+1)/n)^{\alpha^3}.
\]
Thus \(D+1\ge c_s n/W^{6/\alpha^3}\). The conclusion still holds at a weak s-moment, with adjusted constants, since \(w_j^*\le W(n/j)^{1/s}\) on the decreasing rearrangement gives the same prefix-sum bound.

More generally one can use the following three consecutive tests without a moment assumption: if \(U(n/Z^A)<n/Z^{B+3}\), \(U(n/Z^B)<n/Z^{C+4}\), and \(U(n/Z^C)<n/10\), where \(A>B>C>0\) are fixed and \(Z\to\infty\) dominates b, then \(10(D+1)>n/Z^A\) for sufficiently large Z. Indeed the inequalities force \(10^6 bX_1<n/Z^B\) and \(10^6b^2 X_2<n/Z^C\) if the diameter test fails. These are conditions on the actual prices before applying the argument.

In a [common-endpoint pair](bounded_flexible_pair.md) with the independent turn condition, gap minimum \(100b_0\), \(b=42b_0\), and \(\log n\gg(\log W)^{6.2}\) with ratio tending to infinity, the [total-bill geodesic exclusion](TotalGapDiameter.md) now gives a contradiction under either the moment hypothesis or these three tests with \(Z\le W\) and \(\sum w(e)\le nW\). Increase W by an absolute constant factor to cover the first-moment bound from Hölder if needed. It suffices to take two sites at the hop diameter. Their minimum independent-reference path has at least D steps and is tested with the independent turn charges of that theorem.

If retaining only a positive gap lower bound, apply the [simultaneous thinning](bounded_flexible_pair.md#thinning-in-both-orders) **before** the diameter argument. For the strong moment version, with k the rank-spacing bound there, a new gap sums at most \(2k\) old gaps or individual omitted turns. Every such old charge is used at most once, with the two passages counted separately. Thus the sum of the new s-th powers is at most \(O_s(k^{s-1} n W^s)\), with at least order \(n/k\) sites retained. Use \(W'=C_s kW\). We still have \((\log W')^{6.2}=o(\log n)\). A weak moment above one first gives a strong moment at any strictly intermediate exponent.

The order assumption in these applications is a growth condition on the compressed graph, not an absolute circumference estimate. In particular a total bill of \(nW\) alone need not satisfy any of the three upper bounds on the initial tails. Local tests on a graph with heavy gaps removed require accounting for all newly odd degrees.
