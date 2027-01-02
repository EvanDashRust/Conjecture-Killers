# A square-root bound on different independent decrements

2 January 2027 UTC. Use the simultaneous [reflected-offset selection](shared_reflected.md#1-a-simultaneous-packing-in-one-dimension) at fixed positive station density. A direct application of [Bringmann and Wellnitz, Theorems 4.1 and 4.2](https://arxiv.org/pdf/2010.09096#page=9), with both factors of the divisor retained before rescaling, improves the prefix bound and also handles repeated decrements. The subset sums here are positive changes of actual prices at **one** chosen station.

## 1. The multiset estimate

At any retained station let X be a nonempty list of n positive integers at most T, with maximum multiplicity \(\mu\), such that every positive subset sum belongs to its forbidden-offset set. In particular one can use arbitrary independent decrements from the actual common price P. Write \(L=\ln(2T)\). Then
\[
 \boxed{\begin{split}
      n &\ll_c \sqrt{\mu T}\,
           \left(\sqrt L\ln(2\mu)+L\sqrt{\ln(2\mu)}\right),\\
      n &\ll_c T L^{5/2},\qquad
                  \sum_{x\in X}x\ll_c T^2 L^{5/2}.
 \end{split}}                                                   \tag{1}
\]
In particular the number of **different** values is \(O_c(\sqrt T L)\) by keeping one of each. Here c is the station density from the reflected test. No new hypothesis on the sizes of the arms is imposed.

Indeed one value x repeated r times gives the first r positive multiples of x. Thus by the [reflected test](shared_reflected.md) \(\mu\ll_c T L^2\), so \(n\le\mu T\) gives \(\ln(2n)\ll_c L\). If \(n^2\) is at most a sufficiently large absolute constant times \(\mu T\ln(2n)\ln^2(2\mu)\), the first line follows.

Otherwise use the two theorems above as in their proof of Theorem 4.3. With \(\Sigma\) the sum of X, they give an integer \(1\le d\le4\mu\Sigma/n^2\) and the multiset \(X'=X(d)/d\) of entries divisible by d, scaled down by d. Write \(n',\mu',T',\Sigma'\) for its size, maximum multiplicity, true maximum and sum. We have
\[
               n'\ge3n/4,\qquad 3\Sigma/(4d)\le\Sigma'\le\Sigma/d,
             \qquad T'\le T/d,\qquad\mu'\le\mu.
\]
The interval of integers from \(\lambda\) to \(\Sigma'-\lambda\) is attained as subset sums of \(X'\), where
\[
                  \lambda=C\ln(2\mu')\,\mu' T'\Sigma'/(n')^2
\]
with the coefficient of Theorem 4.2 adjusted for the logarithm base. This applies to the scaled multiset by the density and almost-divisor guarantees of Theorem 4.1. The parameter choices from the larger input dominate the required ones on the scaled list.

In our use the residue is **zero**, so no preliminary subset needs to be removed to repair a residue. We keep the exact \(T'\) in this interval bound. In particular
\[
             \frac{\Sigma'}{\lambda}\gtrsim
                         \frac{d n^2}{\mu T\ln(2\mu)}.
\]
Also \(\lambda\ge1\) since \(\mu'T'\ge n'\) and \(\Sigma'\ge n'\). Taking \(a=\lceil\lambda\rceil,\ b=\lfloor\Sigma'/2\rfloor\) gives \(b/a\gtrsim\Sigma'/\lambda\) under the large density assumption. Thus X supplies the positive forbidden offsets \(da,\ldots,db\) in steps of d. By (1) of the reflected test, \(b/a\ll_c d\ln^2(2d)\). The displayed d **cancels**. Since \(d\le4\mu T/n\) and \(\ln(2d)\ll_c L\), this yields \(n^2\ll_c\mu T\ln(2\mu)L^2\). This proves the first line of (1) and substituting the multiplicity estimate proves the rest. Using the threshold for an arbitrary target residue in Theorem 4.3 instead would lose the cancellation.

## 2. A three-quarter prefix exponent

Each pair of consecutive actual reversals in [the price-P arm](shared_same_power.md#4-undoing-reversals-on-the-path-of-price-p) supplies a different independent decrement at most \(2l\). By (1) the reversal count is \(O_\epsilon(\sqrt l\ln(2l))\), hence the prefix length is \(O_\epsilon(l^{3/2}\ln(2l))\). On the linear list at \(l=O_\epsilon(\sqrt m)\) this yields
\[
                            u_i\ll_\epsilon m^{3/4}\ln(2m).
\]
The same real label q and all previous pricing conclusions stay in force.

## 3. Many locally shortest portions of every chosen power path

Fix one retained arm and any realization of its price P through the independent source, preserving the actual label q and missing the station rail away from its first site. Consider a family of alternative portions within this source, each internally disjoint from the chosen path, replacing contiguous subpaths of at most T edges by strictly shorter paths. Require disjoint closed spans and disjoint replacement interiors on the list. Their positive savings are genuine independent decrements. By (1) their number is \(O_\epsilon(T\ln^{5/2}(2T))\).

Take a maximal such list and set aside all the sites in its replaced closed spans and all the replacement interiors. This costs \(O_\epsilon(T^2\ln^{5/2}(2T))\) actual sites. For each
\[
                      T\to\infty,\qquad T^2\ln^{5/2}(2T)=o(m),
\]
one can retain disjoint T-site portions of this original price-P path covering all but \(o(m)\) of its sites. Indeed the remaining consecutive runs lose fewer than T sites each by division into T-site portions, and there are at most one plus the number of discarded spans. In the source with the set-aside sites omitted and the old path outside **that one portion** forbidden, the portion is geodesic. A shorter path would split at its successive old-path hits, yielding a positive shortcut on a span at most T, disjoint from the entire maximal list. A route going to other old-path sites is not licensed in this assertion.

One direct consequence for a fixed realization is a test with no choices of interlacing. All off-path components whose contact hull has at most T edges and which supply a positive shortening anywhere have their contact positions in the union of \(O_\epsilon(T\ln^{5/2}(2T))\) intervals of length \(O(T)\). Indeed use a maximal disjoint list of the entire hulls, with one positive shortcut from each such component. Its count obeys (1) and each remaining hull touches a selected one. This does not bound long detours with small savings through other components.

[Finite checks](shared_density_check.py) and [receipt](shared_density_check.txt) cover 33,464 simultaneous shortcut substitutions, 939 station exclusions and 616 restorations of scaled subset sums. They test the indicated finite calculations only.
