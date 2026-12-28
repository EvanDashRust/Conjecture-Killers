# From bounded path coverage to a cut in the return core

This is the transfer needed to apply [Vivian 385, Section 7](https://github.com/EvanDashRust/Conjecture-Killers/blob/aeac52dc78d32799e0e1b8974dcafe80115b6cea/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-385.md) to [persistent linkage](persistent_linkage.md#no-relative-gap-bound). It uses a bound for **every** simple path in a specified residual graph. A bound just on one longest cycle does not suffice.

## Finite cut lemma

Let F be a finite simple graph and let A be the union of q disjoint simple paths, singletons permitted. Suppose each simple path of F contains at most t vertices of T, where \(t\ge1\). There is a set X of at most
\[
              qt+2\left(qt^3+\binom q2 t^2\right)                 \tag{1}
\]
sites such that in \(F-X\) the return core on \(A-X\) misses T. The core consists of the starts and all sites of simple paths between distinct starts.

First reserve \(A\cap T\) for deletion at cost at most qt. In the original F pack vertex-disjoint A-paths, each with different ends in A, open interior off A and visiting \(T-A\). All tips in the packing are distinct. Charge each path to its unordered pair of base paths, permitting both tips on the same one.

For two different base paths order the tips by the first path and consider the order of their mates on the second. A list longer than \(t^2\) has an increasing or decreasing subsequence of length \(t+1\), by assigning to each entry the lengths of the longest increasing and decreasing subsequences ending there. The pairs of ranks are distinct. Orient the second path so the subsequence increases. Traverse its selected ears in order, reversing every other one, joining successive ears by the intervening base interval on the side just reached. On each base path the joining intervals are disjoint. The resulting simple path visits at least \(t+1\) distinct members of T, impossible.

For tips on a single path use the closed interval between each pair. There cannot be \(t+1\) disjoint intervals, since their ears can replace the intervals in order on that base path. Greedily take the earliest right endpoint and group all intervals containing it, then continue on the remaining intervals. The intervals choosing these endpoints are disjoint, so there are at most t groups. In each group all left tips precede all right tips since endpoints are distinct and the intervals share a point. Use the preceding two-path argument on the two disjoint subpaths spanned by the left and right tips. This bounds the group by \(t^2\), proving the packing bound inside the parentheses in (1).

Apply [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) with A and \(T-A\), as in [rim flags](rim_flags.md#a-finite-piece-on-the-scale-m). A transversal costs at most twice the packing bound. Take X to be its union with the reserved sites. A surviving core path through T would have a subpath between successive surviving A visits through \(T-A\). It would also avoid the original A internally since no removed vertex is present. This contradicts the transversal. No vertex has been contracted and no path length has been changed.

## Consequence for repeated pairs

Take an opening and cycle C as in the gap-free persistent linkage theorem. Put \(m=\lfloor M^{1/2000}\rfloor\). Put the two named endpoints of every tested bank in an initial deletion S, adding any other required exclusions. Set \(F=G-S\), \(A=V(C)-S\). There are at most \(q=|S|+1\) base paths by cutting the cycle, or opening it once. Let \(T_i\) be the internal anchor sites in bank i. Suppose for each bank that **every** simple path in F meets the hypotheses of the path-trace bound in Section 7 of Pass 385 for that bank. In particular this requires the stated short-excursion condition or the stated fixed-price condition for all relevant cross-arm excursions of the tested path, with the geometric and price assumptions of that pass. If the bound on visited arms there is B and each arm has at most k edges, one can take \(t_i=\max(1,(k-1)B)\).

Apply (1) separately to the banks, and delete also any exceptional set E. If
\[
 |S|+|E|+\sum_i\left(qt_i+2qt_i^3+q(q-1)t_i^2\right)\le m,
\]
then at sufficiently large M there must still be more than m **distinct** vertices above any fixed degree cutoff in the surviving return core, all outside the tested banks and E. Indeed enlarging a deletion can only shrink this core. Its degrees cannot increase. Apply [persistent linkage](persistent_linkage.md) after the union of deletions. In particular a proposed cover of all high-degree sites of the initial core by these banks and E is impossible under the displayed budget. Even one common high label appearing many times cannot invalidate this argument, since the packing counts actual disjoint tips and the labels have already been removed.

This implication is conditional on uniform path coverage and on the earlier noneffective large-M theorem. It does not prove that the banks cover the high sites or that all excursions lie in the permitted price windows. These are the outstanding coverage questions.
