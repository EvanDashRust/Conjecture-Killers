# Small protected trees from disjoint paths and averaging

1 January 2027 UTC. This is a mechanism for improving the exponent in the [expansion bound](expander_finite.md). The host need not have expansion on its own. All disjoint path bills here refer to the *original host*, including for a graph with many newly damaged vertices.

## 1. Hypotheses

Let X have order u, \(L=\lceil\log_2(2u)\rceil\), \(0<\gamma\le1/80\) fixed, \(t\to\infty\), \(L=O(\log t)\), \(u\gtrsim t^{3-\gamma/4}\). Suppose that for any fixed C, every collection of at most \(Cu/t^{1/2}\) vertex-disjoint simple paths in X satisfies
\[
                    \sum_P |V(P)|=O_C(u t^{-4\gamma}).             \tag{1}
\]
Use \(r=\lceil t^{1-\gamma}\rceil\). Take H any subgraph on \(v\ge0.9u\) sites with vertex expansion at least \(c/t\) up to half its order for fixed \(0<c\le1\). The estimates are uniform over such graphs. An application of (1) is to a **2-connected** X of order at most \(2N\) with \(O(u/t^{1/2})\) original low sites. Take \(\gamma=\delta/8\) for the exponent in [the all-scale path theorem](../../astra63/all_scale_paths.md#1-the-result) decreased to at most \(1/10\). Indeed every tested path is in the original block X, regardless of connectivity *inside H*. The term \(1/N\) is at most \(2/u\).

## 2. A near-uniform endpoint from most individual starts

There is a set of all but \(o(u/t^{2\gamma})\) good sites of H. At each good site x there is a distribution \(\mu_x\) of simple paths in H starting at x, with
\[
        \text{length}\le r,\qquad
        \Pr_{\mu_x}(\text{end}=y)\le 3/u,\qquad
             \sum_{x\ {\rm good}}\Pr_{\mu_x}(y\text{ visited})
                                             \le C_c t L^3         \tag{2}
\]
for every y. Also some radius-r ball in H contains all but \(o(u/t^{2\gamma})\) of H. The site for this last statement may differ from the good starts used later.

We give a direct averaging argument. Start with one particle per site, retaining the vector \(p_i\in\mathbb R^v\) of incoming masses by origin at each site i, initially the corresponding unit vector. At one step select disjoint paths between pairs of sites. At each end of each path send half of every mass to the other end, using that entire path. The other sites keep their old masses, including the sites internal to the paths. This operation defines walks in H; they will be simplified **separately** at the end. Both row and column sums of the mass matrix stay equal to one. Put \(a_i=p_i-\mathbf1/v\) and \(\Phi=\sum_i\|a_i\|_2^2\).

When \(\Phi>0\) there is a sign vector e such that \(x_i=\langle a_i,e\rangle\) satisfy
\[
       \sum_i x_i^2\ge\Phi/2,\qquad
           (x_i-x_j)^2\le 16 L\|a_i-a_j\|_2^2\quad\text{for all i,j}.
\]
Indeed independent fair signs give expectation \(\Phi\) in the first test and a deterministic bound \(v\Phi\) by Cauchy. The probability of any failure in the second is at most \(2v^2\exp(-8L)\) by the exponential moment bound \(\cosh z\le \exp(z^2/2)\) and optimization of the exponent. Thus the expectation on failed sign vectors is less than \(\Phi/2\).

The projected coordinates sum to zero. Subtract a median. This leaves squared sum at least \(\Phi/2\). On one strict side the sum is at least \(\Phi/4\), so there are j sites on that side at distance at least \(\theta>0\) from the median, with \(1\le j\le v/2\) and
\[
                        j\theta^2\ge\Phi/(4(1+\ln v)).
\]
To see this, bound the ith largest squared deviation on that side by the largest such product divided by i, and sum. Match from those j sites to the opposite **closed** half. There are \(k=\lceil c j/(16t)\rceil\) disjoint paths, counting both ends in the disjointness. After fewer than k deletions the giant misses at most \((1+t/c)(k-1)<j/2\) vertices, by expansion. It still meets both sets. Apply vertex Menger. Use exactly k paths. Each averaging reduces \(\Phi\) by \(\|a_i-a_j\|^2/2\) on its pair, so in total the decrease is at least \(c'\Phi/(tL^2)\) for a fixed \(c'>0\). After at most \(O_c(tL^3)\) steps, \(\Phi\le u^{-4}\). Every individual endpoint probability for each initial particle is now within \(u^{-2}\) of \(1/v\).

At any one step the represented paths are disjoint. The total expected length **summed over all initial sites** is at most the sum of their lengths, since each pair carries mass one in total in the two directions. By (1) this costs \(O(u t^{-4\gamma})\) per step. At any one site y the total expected number of visits on that step is at most two, including stays, by the unit row sums and path disjointness. Erasing loops of the individual walks can only decrease these two bills and preserves endpoints.

The mean of the expected lengths over the v starts is \(O_c(t^{1-4\gamma} L^3)\). A minimizing start gives the ball conclusion, since the probability of length above r there is \(O_c(t^{-3\gamma}L^3)\), and its endpoints were nearly uniform. Call a start good when its expected length is at most \(r/4\). The number of exceptions is \(O_c(u t^{-3\gamma}L^3)=o(u/t^{2\gamma})\). At good starts condition on length at most r. At most a factor \(4/3\) is lost, proving (2).

## 3. Compressing the supports without losing the endpoint law

For any nonnegative weights w on H with \(\sum w\le10(r+1)\), there is a connected set B of at most \(t^{2-\gamma}\) sites, internal diameter \(O_c(tL)\), with
\[
   w(B)=o(1),\qquad
   \text{a path distribution starting in B with length at most }r,\quad
   \Pr(y\text{ visited})\le1/(tL^2),\quad
                      \Pr(\text{end}=y)\le3/u .                   \tag{3}
\]
Only the connected set is later paid on deletion. Individual paths of its distribution may leave it.

To choose B, delete the \(\lfloor c u/(2^{12}t)\rfloor\) heaviest sites and [prune afresh](../long_padding.md#3-a-larger-pruning-range). This leaves order above \(0.8u\), expansion at least \(c/(4t)\), maximum remaining weight \(O_c(t\sum w/u)\). This auxiliary graph is used only to obtain a breadth-first spanning tree of height \(O_c(tL)\). Use the laws of (2) in the **original H**. Divide the tree preorder into full windows of \(b=\lceil t^2 L^6\rceil\) sites and discard a possible final remainder. Here \(b=o(u)\). There are \(\Omega(u/b)\) windows with both
\[
                \#\{\text{good sites}\}\ge b/2,\qquad
                        w(\text{window})\le 10 b\sum w/u .
\]
This follows by counting bad sites and summing weights of the disjoint windows. For each such window sample \(k_0=\lceil tL^4\rceil\) good starts independently with replacement. Use the equal mixture of their *entire laws*, not one path per sample. Its visit probability at y has expectation at most \(2C_c tL^3/b=O_c(1/(tL^3))\). One can fix the samples to give visit probability at most \(1/(tL^2)\) for all y. Indeed for any independent variables in \([0,1]\) of total mean \(\mu\), the probability their sum exceeds h is at most \(\exp((\exp(1)-1)\mu-h)\), by the chord bound for the exponential and Markov. Here \(h=k_0/(tL^2)\ge L^2\), \(\mu=O_c(h/L)\); sum over at most u sites. The endpoint and length bounds hold for every sample because they hold for each individual law.

Consider the union of tree paths from the chosen starts to the root in every eligible window. Inside one window the union is a rooted forest with at most \(k_0\) leaves. Indeed each portion of a start's route in its own window is an initial upward path. Every added site outside the window is an ancestor of its first member, by the interval property of a preorder. Inside each window partition the forest into disjoint paths by keeping one child edge at each nonleaf. The number of paths is the number of leaves. Over all windows the inside paths are **vertex-disjoint**, and their count is \(O((u/b)k_0)=O(u/(tL^2))\). The overlapping ancestor portions have been excluded from this application of (1). Thus the summed inside order is \(O(u t^{-4\gamma})\). Some window uses \(O_c(b t^{-4\gamma})=o(t^{2-\gamma})\) sites inside. Include the ancestor portion, at most \(O_c(tL)\) sites, and call this one connected union B. Its weight is
\[
          O_c((b+t^2 L)\sum w/u)=O_c(t^{-3\gamma/4}L^6)=o(1).
\]
Its mixed distribution has (3). This proves the claim without charging b sites to the selected buffer, without a static terminal sample standing in for a diffuse law, and without any assumption on the degree mass adjacent to B.

For up to four successive choices in an expanding graph on \(u-o(u)\) sites, or on at least \(0.98u\) sites, apply the construction after fresh quarter-rate pruning off previous new buffers. The cost in sites including pruning is \(O(t^{3-\gamma})=o(u)\). Use as w the sum of visit probabilities of the earlier distributions, including at most two older held ones. Then each earlier law meets a new buffer with probability \(o(1)\), and each later law misses all earlier new buffers by construction. An arbitrary additional batch of \(O(tL)\) forbidden sites costs another \(o(1)\) in visit probability. This is the moving-buffer condition used in [the exponent gain](expander_power.md).
