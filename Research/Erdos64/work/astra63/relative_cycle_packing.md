# Long cycle coverage from relative circumference

31 December 2026 UTC. This combines the [fixed-scale cut](global_cycle_cut.md) and [relative circumference](relative_circumference.md). It reduces the necessary length scale at arbitrary degree and treats all lengths with a degree moment. All constants from the physical comparison are unevaluated.

## 1. Results

Take a finite simple dyadic-free graph of arbitrary order n with z sites below three, and keep N as the one-defect order cutoff. Take a threshold \(2\le L\le n\). Write P for the number of sites covered by any packing of vertex-disjoint cycles of length at least L. Put
\[
         Z=\min\{L,N,n/(1+z)\},\qquad D=1+\log n/\log L.
\]
For absolute constants \(C,\eta>0\) we have
\[
                 P \le C n\,\exp\big(C(1+\log D)^2\big)\, Z^{-\eta}.     \tag{1}
\]
This is a power saving in Z whenever \(Z\to\infty\) and \((1+\log D)^2=o(\log Z)\), for example at \(L=\exp((\log\log n)^3)\) with \(z\le n^{.99}\), \(n\le2N\). The constant factor in (1) is uniform in the threshold.

Under the additional degree-moment hypothesis \(\sum d(v)^{1+\sigma}=O(n)\) for fixed \(\sigma>0\), with constants allowed to depend on it, there is also
\[
             P\le C n\left( L^{-\eta}
                       +(1+\log D)\big((1+z)/n+1/N\big)^\eta\right).   \tag{2}
\]
Thus for a fixed positive power saving in the original low count and \(n\le2N\) we get \(P\ll n/L^{\eta'}\) **for every L**, with \(\eta'>0\) depending on that loss and moment. No change is made to the class of cycles packed. A simpler proof of (2) is given first.

## 2. The scale step

Write \(P(X,M)\) for the largest covered order in a graph X at threshold M. At any sufficiently large real M maximize the [fixed charge](global_cycle_cut.md#1-statement) at threshold M. The use of real M is harmless: keep lengths at least M and take the same real powers of M for the charge and cut windows, rounding w down. Write B for the summed length of the optimizing cycles below \(M^{9/8}\), called small. Then
\[
           (1-M^{-1/8})P(X,M)\le B+P(X,M^{9/8}).                 \tag{3}
\]
Indeed the optimizing score dominates the charge-adjusted score of any packing, and all its larger cycles qualify individually at the higher threshold. With \(u=|X|\), its small cycles \(C_i\) have a separator S of size \(O(u/M^{1/2})\) by [the last estimate there](global_cycle_cut.md#4-retaining-all-scales-of-incidence). Use that stronger displayed saving from the connector count. Write \(A_i\) for the union of components of \(X-S\) meeting \(C_i\). These sets are pairwise disjoint and every site of \(A_i\) has all its X neighbors in \(A_i\cup S\).

Here is a consequence of relative circumference used below. For a collection of real graphs of summed orders v and summed low counts b, with r graphs, the sum of their circumferences is at most
\[
                          C v^{1-\tau}(b+r+v/N)^\tau             \tag{4}
\]
for an absolute \(0<\tau<1\), by Hölder's inequality. It is not necessary that the graphs be jointly disjoint or that cycles maximizing their circumferences be simultaneously available in one graph.

## 3. Direct proof with a moment

Use (3) on G itself at \(M=L,L^{9/8},\ldots\) until \(M>n\). For the small cycles at one step take separate graphs induced by \(A_i\cup V(C_i)\). All sites on a small cycle are retained. They have summed order at most n. Every lost incidence at an interior \(A_i\) site goes to S, and other new low sites are in S. By the moment bound the summed low count is at most
\[
                 z+|S|+\sum_{s\in S}d(s)
                    \ll z+n/M^{\sigma/(2+2\sigma)} .
\]
Include at most \(n/M\) small cycles. Thus (4) gives
\[
                        B\le C n\big(M^{-\eta}
                                         +(z/n+1/N)^\tau\big)
\]
for some \(\eta>0\). There are \(O(1+\log D)\) thresholds. The sum of the powers \(M^{-\eta}\) is \(O(L^{-\eta})\), and the product of the inverse factors in (3) is bounded by an absolute constant for large L. This proves (2), reducing \(\eta\) if needed. Small bounded thresholds cost at most n and can be handled by increasing C.

## 4. Resampling with only the cut sites charged

Now allow arbitrary degrees. At a recursive node \(X,M\), let Zₓ count the sites below three in X and ignore empty child families. We use (3) at every node with \(M\le u\). Call the higher-threshold child an increase. It has the same X. Here is the accounting for B.

* If \(u\le M^{5/4}\), stop on this part, estimating B by the sum of the circumferences of the real graphs on \(A_i\cup S\), one per small cycle. Every cycle survives even when it meets S. No original X site in the retained open parts loses an edge. The number of copies of the entire set S is at most \(u/M\le M^{1/4}\), hence the summed orders are at most \(u+O(u M^{-1/4})\) and the summed low count is at most \(Z_x+O(u M^{-1/4})\). There are at most \(u/M\) graphs. We will apply (4) after summing.
* If \(u>M^{5/4}\), pay directly for the small cycles with \(|A_i|>u/M^{1/16}\). There are at most \(M^{1/16}\) of them, so they cost at most \(M^{9/8+1/16}\le u/M^{1/16}\) sites. For all other small cycles group the \(A_i\) greedily into batches of summed order at most \(2u/M^{1/16}\). Each closed batch except the last has summed order above \(u/M^{1/16}\). Empty \(A_i\) may be included in any batch. There are \(O(M^{1/16})\) batches. Make one child per batch, with the same threshold M, on the real subgraph induced by all \(A_i\) in the batch and S. Call these children decreases. Their \(P(\cdot,M)\) pay for all the remaining small cycles since their original vertices and edges are present. A small cycle is charged only in its own batch, even if it is contained in S.

In the second case the summed decrease orders are at most \(u+O(u/M^{7/16})\), the summed low counts are at most \(Z_x+O(u/M^{7/16})\), and each order is at most \(u/M^{1/20}\) for all sufficiently large M. Again only the repeated set S can incur new low sites. This uses no independence of incidences to S, and there is no factor for an individual high degree.

## 5. Summing by words of the recursion

It suffices to prove (1) for large Z and \(D\le Z^{1/100}\). Outside this range the right-hand side dominates n for a sufficiently large absolute C, as \(1+\log D\) then dominates \(\log Z\) up to a constant.

Encode a node by the word of increases and decreases on its route from the root, ignoring the batch names in a decrease. There are at most \(O(D)\) decreases in one word, since each divides the order by at least \(L^{1/20}\). There are \(O(1+\log D)\) increases, since each multiplies the logarithm of the threshold by \(9/8\). Include one final step if the new order drops below the threshold. Hence the number of possible words, **including all prefixes**, is at most
\[
                         \exp\big(O((1+\log D)^2)\big)
\]
by specifying the length and the positions of the increases. The factor charged in unfolding (3) along any one word is bounded by
\[
                         (1-L^{-1/8})^{-O(D)}=O(1).
\]

All nodes with one given word have total order \(O(n)\). Indeed each decrease multiplies the summed order by at most \(1+C L^{-7/16}\), whereas an increase preserves or reduces the total, and the product along the word is bounded. Their summed low count is therefore
\[
                            z+O(n D/L^{7/16})=O(n/Z^{1/4})
\]
as an upper bound, with z the original low count. This is for one word, so we do not double-count both children of (3) in this estimate.

At all nodes of that word paying directly in the second case of §4 we spend \(O(n/L^{1/16})\) in total. For those paying B by terminal graphs in the first case, aggregate their terminal orders, low counts and numbers of graphs using §4. These sums are respectively \(O(n)\), \(O(n/Z^{1/4})\) and \(O(n/L)\). Apply (4) to this family to pay \(O(n/Z^{\tau/4})\) in all. Every other charge has been passed to children; a threshold exceeding the order needs no payment. Summing over the words proves (1), with \(\eta\le\min(1/16,\tau/4)\).

The factor in (1) is the cost of switching the threshold and order reductions in different orders. This proof does not give the bound without that factor at arbitrary degree. The relative result still uses the actual one-defect order as a cutoff and makes no finite exclusion of a possible minimum.
