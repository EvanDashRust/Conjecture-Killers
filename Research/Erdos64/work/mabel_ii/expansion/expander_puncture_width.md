# From terminal diameter to circumference and back

2 January 2027 UTC. In the [regime with short distances under small deletions](puncture_local.md#2-two-regimes) there is a **strict** improvement on the square degree bound. First we recover a diameter bill for every long physical cycle. It includes the maximum degree multiplicatively. Iterating on new sets of terminals then uses the power improvement of the [long return lemma](width_ladder.md). No almost-linear diameter estimate on the whole graph is required.

## 1. Result

Let X be simple, 2-connected and dyadic-free of order \(n\le2N\) under strict numerical comparison below N, with at most one original low site. Suppose after any subpower vertex deletion every surviving pair originally at subpower distance in X has new distance either infinite or subpower. Keep the physical and arithmetic inputs of [the activated flow](expander_root_forest.md#1-result), the [tree extension of the cycle-tip calculation](expander_shared_trees.md), [priced linkage](timed_prices.md), the [one-bag test](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag), [balanced matching support](expander_balanced_paths.md), [width ladder](width_ladder.md#1-result) and [two moving ends](expander_double_renewal.md). In particular these use the specified short span, bisection and bounded private tests. Write \(\Delta=\Delta(X)\).

Every genuine simple cycle C of polynomial length has
\[
                  \boxed{\quad |C|\le
             (1+\Delta)\operatorname{diam}_X V(C)\,n^{o(1)}.\quad}       \tag{1}
\]
We deduce
\[
                  \boxed{\quad 1+\operatorname{tw}(X)
                                  \le(1+\Delta)^{39/20} n^{o(1)}.\quad} \tag{2}
\]
By the [finite puncture reduction](puncture_local.md#1-a-finite-metric-statement), failure of the subpower deletion hypothesis instead supplies a long geodesic after removing a connected subpower set on a subsequence. Thus (2) is a **conditional** improvement in one branch.
## 2. True degree at the roots

Write \(m=|C|\) and \(d=\operatorname{diam}_X V(C)\). Suppose \(m\ge(1+\Delta)d\,n^\epsilon\) at some fixed \(\epsilon>0\). The [linear family of actual approaches](expander_root_forest.md) is available. Its first outcome is excluded by [the short-span density calculation](expander_shared_trees.md#5-short-spans-when-the-trees-are-rooted-on-c). In the second outcome there are \(\Omega(m)\) disjoint starts and private activated stems, followed by a common suffix forest at cycle sites.

In every rooted tree of this forest count the arrivals at each site, before going on to the cycle root. Each receives at most \(\Delta\) since the last edges of different stems are distinct. Let \(u=\lceil n^{\epsilon/4}\rceil\). While some site **other than the root** has at least u remaining arrivals in the subtree below it, counting its own, take a deepest such site and remove that whole subtree. The removed subtree carries at most \((1+u)\Delta\) starts, since at most \(\Delta\) child subtrees have fewer than u each. The residual tree at the actual cycle root also carries at most this many. The removed subtrees are disjoint and miss C.

If at least a fixed positive fraction of m starts were removed, treat the root of each removed subtree as a **singleton donor**. Keep its incoming private stems and actual remaining tree as in [the shared suffix convention](expander_shared_trees.md#1-the-convention-and-results). At most \(m/u\) singleton donors and at most \((1+u)\Delta\) arrivals per site satisfy the two caps of [the cycle density test](expander_donor_density.md#1-result) for a sufficiently small fixed \(\sigma>0\). The donor order constraint is immediate. This is impossible.

Hence the residual trees still have \(\Omega(m)\) starts. Their root multiplicities are through \((1+u)\Delta\), so [the tree version of the cycle-tip proof](expander_shared_trees.md#5-short-spans-when-the-trees-are-rooted-on-c) gives
\[
                           m\le(1+u)\Delta d\, n^{o(1)},
\]
contradicting the choice of \(\epsilon\). This proves (1). The two tests separately handled branches at a genuine off-cycle vertex and branches at a site **on the cycle**. We did not bound the unpruned number of stems at a cycle root by its degree.

## 3. Producing and renewing the small-diameter support

Let \(w=1+\operatorname{tw}(X)\ge n^\beta\) for fixed \(\beta>0\), and suppose \(\Delta\le w^\delta\) with fixed \(0<\delta<20/39\). For the proof of (2) it suffices to exclude this assumption. By [the square test](timed_square.md#1-the-two-concentrations) it suffices to take \(\delta>1/2\), increasing it slightly within the allowed range if needed.

Take \(h\asymp w\) robust terminals in one small-diameter bag of X. Fix \(\lambda_0\) slightly above \(\delta\), with
\[
                 \delta+\lambda_0<40/39,\qquad
                        2\delta+\lambda_0<20/13 .                \tag{3}
\]
For every balanced pair of subsets of these terminals there are \(\gtrsim h\) disjoint paths of individual price at most \(w^{\lambda_0}\). Otherwise [the priced test at the original width](timed_square.md#1-the-two-concentrations), **using only its failing-demand argument**, gives a site of degree at least \(w^\tau\) for \(\delta<\tau<\lambda_0\). The priced argument itself takes arbitrary \(\lambda_0<1\). It is the other, compact-support branch of that theorem which needed the half exponent.

Use [the partial matching construction](expander_balanced_paths.md#1-statement) and [retain the endpoint expander](expander_wired_support.md#1-a-connected-physical-graph-with-specified-paths). Its physical realization has diameter \(O(w^{\lambda_0}\ln^3(2w))\) by the short paths lifting the logical diameter estimate. The terminal retention of [the path support](expander_wired_support.md#2-losses-in-a-history) gives width \(\gtrsim h/\ln^2(2h)\) by a centroid bag test. Thus we have a physical graph of bag size \(w^{1-o(1)}\) and X-diameter through \(w^{\lambda_0+o(1)}\).

Suppose at a later step such a graph exists with exponent \(\lambda_i\in[1/2,\lambda_0]\). Take one block attaining its bag size, and take \(h_i=w^{1-o(1)}\) terminals inside the block by [the elementary selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). Hence the retention constant is fixed anew. All cycles of the block have length at most
\[
                       p\le w^{\rho+o(1)},\qquad
                             \rho=\delta+\lambda_i              \tag{4}
\]
where p denotes the circumference. This follows from (1) for the largest one, with a trivial bound on any subpower subsequence. In fact p is polynomial by the [one-cycle choice](width_cycle.md#1-the-terminal-and-path-assertions). We only use the diameter in X. Passing to the block need not preserve distances in the preceding support.

Since \(1<\rho<40/39\), take
\[
          1-1/\rho < b < 1/40,\qquad 0<a<(1/2-20b)/13 .
\]
Then \(p^{1-b}=o(h_i)\). Apply [the long-return lemma](width_ladder.md#1-result) in this block to get \(\Omega(h_i)\) robust terminals, possibly different ones. They have the stated constant retention there, and every disjoint family between them has fewer than \(p^{1-b}\) paths of order at least \(p^{1/2-a}\).

Every balanced demand on the new terminals can therefore use a fixed positive fraction of \(h_i\) disjoint routes through that cap, by Menger and dropping the few costly paths. The exponent allowed for their lengths can approach
\[
             \rho\left(\frac12-\frac{1/2-20(1-1/\rho)}{13}\right)
                             =2\rho-20/13
\]
from above, by first choosing b, then a, with strict slack.

Fix \(\zeta>0\) so small that \(2\delta+\lambda_0+\zeta<20/13\), taking
\[
                   \lambda_{i+1}=2(\delta+\lambda_i)-20/13+\zeta .
\]
We can thus use the individual cap \(w^{\lambda_{i+1}}\) by (4) at large enough order. If \(\lambda_{i+1}\ge1/2\), renew the support as at the beginning of this section. It has diameter at most \(w^{\lambda_{i+1}+o(1)}\) and bag size \(w^{1-o(1)}\). No anchored positions or active adjustments have to agree across different steps. Each step passes just an actual block, new terminals and their matching price bound.

## 4. End of the iteration

For every preceding index
\[
         \lambda_{i+1}-\lambda_i
                    \le 2\delta+\lambda_0-20/13+\zeta<0 .
\]
After a bounded number of steps, fixed independently of n, we therefore get a balanced price exponent strictly below \(1/2\). There were only fixed powers of logarithms and fixed constant factors lost in the terminal counts. The last count \(h_*=w^{1-o(1)}\) is still polynomial in n. Take a fixed exponent strictly between \(\lambda_{i+1}\) and \(1/2\) when measuring the price in \(h_*\). The actual [two-ended fan](expander_double_renewal.md#1-the-short-support-and-the-changed-inequalities) now gives a site of degree at least \(w^{1-o(1)}\). This contradicts \(\Delta\le w^\delta\).

If (2) fails by a fixed power then \(w\ge(1+\Delta)^{39/20}n^\sigma\) for some \(\sigma>0\) on a subsequence. This entails polynomial w and \(\Delta\le w^{20(1-\sigma)/39}\) by \(w\le n\), excluded above. The result makes no claim of forcing a polynomial width or excluding the opposite puncture branch.
[Finite checks](expander_root_check.py) and [receipt](expander_root_check.txt) test the two kinds of prefix extensions, shared-tail grouping, clock and strict exponent recurrences. These are finite checks of components of the proof.
