# Simultaneous area at each scale of a robust terminal set

1 January 2027 UTC. Use [width carriers](expander_width_carrier.md) and their hypotheses. The conclusion here concerns **every subset** of one robust terminal list. We obtain simultaneous private allocations of actual sites. They are not disjoint paths to the allocated sites, and a common hub may lie on many shortest approaches.

## 1. The Hall bound

Let G be a simple dyadic-free 2-connected graph of order \(n\le2N\) with at most one low site. Let Y contain h terminals satisfying [terminal retention](expander_terminal_majority.md#1-the-concentration-alternative) at a fixed constant C. In particular one can take the actual exterior of a [concave extremal side](expander_extremal_contacts.md#1-retention-after-deletions) at a fixed positive slope. The weaker condition that every sublist J has a component carrying over half its sites after deleting at most \(c|J|\) ambient vertices suffices.

With \(\eta,\delta,p,q\) as in [the carrier proof](expander_width_carrier.md#3-a-lower-alternative-in-the-full-graph-when-the-short-closure-is-damaged), take sufficiently large integer H, \(R\ge H^{1-\delta/16}\), and \(1\le k\le H^{1+\eta}\). Then there is a set \(D\subseteq Y\) satisfying
\[
       |D|\ll_C k^{1/(1+\eta)}
                         + n\ln^p(2R)/R^q                         \tag{1}
\]
such that **every** terminal of \(Y-D\) can be assigned k different physical sites at distance at most \(5R\), all these assigned sets pairwise disjoint. Use integral k. They can also avoid the entire \(5R\)-neighborhood of D. In particular, if \(n=o(hR^q/\ln^p(2R))\), at \(H\le h\) one may assign at least \(c_\epsilon H^{1+\eta}\) sites at this radius to at least \((1-\epsilon)h\) terminals for every fixed \(0<\epsilon<1\) and all sufficiently large instances. If \(H=o(h)\), one may use \(\lfloor H^{1+\eta}\rfloor\) at all but \(o(h)\) terminals under that same order condition.

## 2. A uniform charge above the local demand

For every subset J of Y of size j, write \(M(J)=B_{5R}^G(J)\). We claim
\[
        j\ge k^{1/(1+\eta)},\quad |M(J)|\le kj
             \quad\Longrightarrow\quad
               j\ll_C 1+n\ln^p(2R)/R^q .                       \tag{2}
\]
The point is that j can greatly **exceed** H. Then the radius condition \(R\ge j^{1-\delta/16}\) from the one-scale result need not hold. Here are the changes to the [outward-path proof](expander_width_ball.md). Assume \(j\to\infty\), as otherwise the additive constant suffices. Terminal retention at h implies the required smaller retention at j: the component with at least \(h-C|D'|\) original terminals misses at most \(C|D'|\) of the j selected terminals for any tested deletion \(D'\).

Ask for \(c_0 j\) disjoint paths from J to level \(3R\), rounding down, with \(c_0>0\) fixed sufficiently small. Failure gives a reachable side and its true exterior of order at most \(k j\le j^{2+\eta}\), with at most \(1+c_0 j\) low sites and bag size at least \(c_1 j\), by [the centroid test at the cut](expander_width_ball.md#2-a-cheap-cut-would-give-the-induced-region). The constant \(c_1\) can be fixed independently of sufficiently small \(c_0\). This is impossible by [the fixed-coefficient concentration argument](expander_width_carrier.md#4-a-consequence-without-damaged-closure), since its condition on the order holds at j.

Otherwise the outward paths use at least \(c_2 jR\) sites, so \(R=O_C(k)\). In the averaging step choose the outer radius in \([4R,5R]\) with at most \(O(kj/R)\) sites on the last layer. The measured graph has order at most \(kj\) and low count \(O(1+kj/R)\). The original good-path count of §3 there becomes
\[
                         O_C(j k/R^{1+\delta})=o(j),
\]
using \(k\le H^{1+\eta}=o(R^{1+\delta/2})\). No term from the number of tested paths exceeds the constant multiple of \(k j/R\).

For the disconnected-start case, if there are at least \(c_0 j/200\) separated centers of J at distances above \(R/10\), then at least a fixed fraction of their disjoint radius-\(\lfloor R/30\rfloor\) balls have order \(O_C(k)=o(R^{1+\delta/2})\). The [disjoint thin-ball result](radial_uniform_turn.md#1-parameters-and-statement) gives (2). Otherwise use the [block-cut forest on the clustered roots](expander_width_ball.md#6-the-starting-set-may-be-disconnected). There are fewer than \(c_0j/200\) roots and at most six times as many discarded branches. The remaining \(\Omega_C(j)\) branches in disjoint physical parts each pay R edges in one joint quotient representative. Inverting its length bound gives (2).

## 3. One allocation, including for the small subsets

Choose D maximizing \(k|D|-|M(D)|\) over all subsets of Y, including the empty set. If \(|D|< k^{1/(1+\eta)}\) the first term in (1) suffices. Otherwise maximality gives \(|M(D)|\le k|D|\) and (2) bounds it by the second term up to the added one. For each \(J\subseteq Y-D\), compare D with \(D\cup J\). We obtain
\[
                       |M(J)-M(D)|\ge k|J|.
\]
The ordinary Hall condition for k copies of every surviving terminal follows, even for lists containing fewer than k copies at some vertices. This gives the stated simultaneous sets. For the \((1-\epsilon)h\) consequence choose \(k=\lfloor(\epsilon H/4)^{1+\eta}\rfloor\); a deficient D with \(|D|\ge k^{1/(1+\eta)}\) has size \(o(h)\) by the second branch above.

The useful distinction is between h and k. At \(R=h\), if \(n=o(h^{1+q}/\ln^p(2h))\) then for every fixed \(\epsilon>0\) at least \((1-\epsilon)h\) terminals can be supported at the superquadratic total scale by this allocation with H chosen equal to h. In the latter situation the available sites can all be in a large terminal-free component, and the argument does not transfer disjoint supports or full stars to their approaches.
