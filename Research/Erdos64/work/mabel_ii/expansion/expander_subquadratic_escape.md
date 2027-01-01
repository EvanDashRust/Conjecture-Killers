# The low-site ratio at the strict exponent

1 January 2027 UTC. Use the hypotheses and exponent \(a_*=1/(2-\zeta)>1/2\) of [the shorter protected trials](expander_beyond_half.md), with **additionally** the fixed-modulus local input of [the block-ratio result](block_ratio.md#1-result) or its [prescribed-site alternative](shared_mark_groups.md#5-application-to-a-bounded-stable-modulus). We verify the transfer across the previous condition \(k/t\to\infty\).

## 1. Escape and the new scale

On any growing sequence of simple dyadic-free X of order \(u\le2N\) with a 2-connected block of order \(\Omega(u)\), let the original low count be \(d=o(u)\) and expansion be at least \(\alpha\ge c u^{-a_*}\) for fixed \(c>0\). Then
\[
                       d/(\alpha u)\longrightarrow\infty .
\]
Consequently the upper bound on expansion at a true order minimum is \(o(n^{-a_*})\) under the indicated inputs. Indeed if expansion were at least a fixed positive multiple on a subsequence, then the ratio would tend to zero and the one-joint argument below leaves a linearly large block. At a minimum with a cutvertex use the true lobes or the same one-joint argument.

Use the [ambient extremal bridge](block_ratio.md#5-a-smaller-search-scale-for-the-ambient-side) with \(a=a_*\). For each fixed \(0<\gamma<a_*\), at an ordinary minimum an inclusion-minimal nonempty set U with
\[
     u=|U|\le n/2,\qquad |\partial U|\le u^{1-\gamma}/\lambda
\]
satisfies \(u=o(\lambda^{1/(a_*-\gamma)})\) as \(\lambda\to\infty\), when such a set exists. In particular any \(1/2<b<a_*\) can now be used for existence in that bridge with \(\lambda=n^{b-\gamma}\), \(0<\gamma<b\). These statements still leave an interval of candidate orders.

## 2. Modifications to the block proof

By the [sole-joint transfer](expander_escape.md#4-removing-the-last-groups) a linearly large block inherits at least \(1/(2t)\) expansion, for \(t=\lceil1/\alpha\rceil\), and at most d low sites, by charging any new low site to an original low site in a private hanging part. Each hangs at one joint, is of order at most t and has a strict one-defect comparison after restoring the joint. Here \(t=o(u)\), which is sufficient. It thus suffices to handle the 2-connected case. Suppose on a subsequence \(d=O(k)\), with \(k=u/t\). Bounded t is already excluded, and when \(u>t^{2+\eta}\) use the original sub-half [block ratio](block_ratio.md) at any fixed exponent between \(1/(2+\eta)\) and \(1/2\).

In the remaining range \(t^{2-\zeta}\lesssim u\le t^{2+\eta}\), use [the strict proof](expander_beyond_half.md) at its stated r and budgets. As in [the original ratio argument](block_ratio.md#2-what-the-arithmetic-gives-when-the-mark-ratio-is-bounded), for \(H>h_0\) charge only links with at least \(\lambda_0 H\) low sites internally, using \(\lambda_0>0\) small fixed and \(h_0\) sufficiently large. Apply the same damaged service, obtaining the \(0.9p\) stations after the individual folds. The order bound per fold remains \(8t+3<N\), whereas the service arms are actual paths of length \(O(r)\) by private cleaning. The [optional stopping estimate](optional_batches.md#2-the-stopping-certificate) with this arm bound pays \(O(r)\) logical edges on the uncharged paths, after removing \(O(qL)\) anchors. Delete the endpoints of a maximal matching of the surviving charged links. The [mass-bag proof](expander_physical_bags.md#2-bags-with-physical-masses) now gives separator cost twice the matching size plus \(o(k)\), since \(qL+r=o(k)\). Thus the matching has order \(\Omega(k)\), and \(d\gtrsim\lambda_0 H k\). This bounds H along the chosen sequence.

For every fixed bounded H use the ordinary bounded comparison at the initial two held contacts as in the [strict proof §7](expander_beyond_half.md#7-activation-and-stop). The closing range has an unbounded ratio and the tested passages have length \(O(r)=o(M_0)\). Suppression at one link and one first group, or at two such groups, passes the giant test as soon as the two starts are distinct. Indeed after one more site loss the abstract skeleton minus at most one edge still has all surviving anchors connected, and [the physical argument](expander_physical_bags.md#1-use-the-whole-physical-order-in-the-second-round) puts them in the giant. At two links use the weighted four-choice result there. Hence the [anchor count and rich-group comparison](block_ratio.md#3-paying-for-the-anchors-without-a-path-exponent) apply. The only facts about actual lengths needed at this step are that both approaches fit the closing budget and that the simultaneous residue test retains one actual label. Private cleaning bounds **every** such approach including after a substitution within the group by \(O(r)\). The label must be outside E before installation by the same ordinary anchor-path residue test. A return need only avoid that actual closing passage off the two ends, as proved by [the shorter exits](expander_beyond_half.md#4-the-exits-without-a-long-network).

Thus there are \(o(u)\) anchors, and rich groups cost \(O(qt)=o(u)\). The last batch tests have order at most \(u/3+o(u)<N\), exactly as in [the fixed-modulus conclusion](block_ratio.md#4-actual-labels-at-the-remaining-groups). Either indicated local input gives the contradiction. The large physical order of a single group was never added to the separator cost or the active path budget.
