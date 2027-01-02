# Charging the omitted labels once over all descendant tests

2 January 2027 UTC. This sharpens [the proper price count](shared_cell_count.md). A square or octagon at an ordinary branch of the exact tree bounds its depth absolutely. We can therefore pay for all failed folds on the original omitted labels **once per depth**, even for a polynomial number of such labels. There is no factor for their incidence counts.

## 1. Strengthened count and transverse version

Use \(X,U,S,Z,n,z,b\) of [the rooted count](shared_cell_count.md#1-rooted-statement), and all its combinatorial inputs. Here \(b=|Z|\). We allow its original menu from any specified site of S. We may also prescribe a bipartition of the active labels S and use the menu of **all** prices crossing it, taking both classes nonempty among the active neighbors. As in the original result every U site must be on some proper passage between different active labels. This suffices even if these two labels were in the same class.

For \(p=\max A,\ k=|A|\), one has
\[
              \boxed{\quad p\le C(z+\Lambda)
                   +k\exp(C\sqrt{\ln(2n)\ln\ln(4n)}) .\quad}   \tag{1}
\]
Here \(\Lambda=(1+b)^2\ln(2n)\) in any simple dyadic-free graph. With the numerical one-defect comparison below N and \(n\le2N\) one can take
\[
                               \Lambda=(1+b)\ln(2n).
\]
In particular when \(z+b\ln(2n)=o(p)\) on this second input and p is polynomial in n, the number of proper prices is \(p n^{-o(1)}\) or more even if b is polynomial. At two permitted labels this is a statement about their **fixed** physical pair.

For the color version take P longest among transverse options. The only change to [the component assignment](shared_cell_count.md#2-components-at-a-longest-passage) is for an exit from an internal position i to a label off P. Use the flank to the opposite color, giving the price \(i+t\) or \(p-i+t\) for an exit of cost t. At one t this gives multiplicity at most two from distinct i. The same applies to single edges. The descendants still use the rooted version with the chosen foot as source.

## 2. Absolute depth of the exact tree

Recall the [surviving component test](shared_cell_count.md#4-the-exact-alternative-and-short-arms) when no assigned price is useful. Use its oriented tree with one initial contact and one or two terminal targets. The orientation is by increasing distance from the initial contact at level zero. Every ordinary vertex has just one incoming edge and at least one outgoing edge, and every terminal incidence is directed to the target. Any run of ordinary sites having just one successor each has at most two sites. Indeed each has a Z incidence, so three in a row give a square in the successful **individual** fold on the ordinary interior and the one merged label. The initial contact has only one child by connectedness of the open part.

Every ordinary branch has both terminals among its descendants. Otherwise a deepest branch in its subtree has only one possible target. It would have at least two ordinary children, since the targets are at a fixed level and there is just one reachable target. These children are both bivalent and give the same folded square with that branch. In particular there is no branch in the single-target case.

Suppose the two terminals have levels \(d_1\le d_2\). There cannot be an ordinary branch at any level \(l\le d_1-4\). Indeed all its children are ordinary. Each child has a path to the first terminal. A child lacking it would lead along a single path to the second, with at least three consecutive ordinary bivalents from the child on, impossible. If \(l=d_1-4\), two children therefore give disjoint open paths of length four from that branch to the **same first terminal**. Their interiors are disjoint by the tree structure. The resulting octagon exists in the original X without any fold. For smaller l argue backwards. At a branch at least one ordinary child must itself be a branch, since two bivalent children make a square after the fold. This would force a branch at the already excluded level.

It follows that \(d_1\le6\), since the run from level one through \(d_1-4\) on a first-terminal path consists only of ordinary bivalents. If \(d_2>d_1\), the sites at levels \(d_1,\ldots,d_2-1\) on a second-terminal path cannot be branches, as only the second terminal remains accessible. Hence \(d_2\le d_1+2\le8\).

Thus all non-useful three-contact records in any one assignment cost \(O(k)\) by the bounded-radius argument of [the original count §4](shared_cell_count.md#4-the-exact-alternative-and-short-arms), using radius eight and the fixed prices through sixteen. The two-contact alternative remains the real length-two offer to Z.

## 3. One simultaneous generation

At any depth keep a family of tests with disjoint **open** sets \(U_i\), the identical omitted list Z and possibly different active contact sets. No active contact is in Z. Write \(p_i,k_i\) for their maxima and counts, and \(P=\sum_i p_i\). The interiors at any later depth are contained in the earlier ones. We will use only children with no original X-low site.

The number of all surviving useful child components with one assigned station apiece across these tests is at least
\[
                 P/20-C_0\left(z+\Lambda+\sum_i k_i\right).     \tag{2}
\]
Here the z term is needed just at the original root. To verify this, run [the assignments and serving calculation](shared_cell_count.md#5-there-are-many-useful-components) on each parent, with §2 above. The charges involving Z enter in just two places.

* Each W failing its individual fold gives a power opening between two different Z sites, otherwise in W.
* Each fully served block of five positions gives a power opening between distinct Z sites, using only internal P positions and true arm interiors in the same parent.

Count separately for these two charges. Within either list all open parts are disjoint over the whole generation. For the block charge the initial and final active labels of the parent do not occur, since all five positions are internal. There is at most one opening at a power on a given unordered Z pair, by doubling. Moreover the graph of these pairs at that power is simple and dyadic-free, since a dyadic cycle lifts with a power multiplier using the disjoint open interiors. Thus at most \(O(b^2)\) occur at each power, and at most \(O(b)\) on the numerical input. Indeed below N the graph is 2-degenerate. At larger order at most \(2N\), sample a quarter of the vertices and take expectations to obtain the same linear bound with a larger absolute constant.
 Bounded orders can use the quadratic bound. The powers are at most n after opening to a physical path. This proves (2). It is not necessary for the two different lists of witnesses to avoid each other.

As in [the one-price test](shared_cell_count.md#3-at-most-two-exact-prices-from-a-selected-foot), summing over independent parent calculations gives
\[
                \sum_{\rm useful\ children}\frac{k'_i}{p'_i}
                               \le C_0\ln(2n)\sum_i k_i,       \tag{3}
\]
where primes refer to the individual child with its own designated source. These counts include all the child's prices, since at most two are not useful and at least one is useful.

## 4. Simultaneous descent

Put \(B=C_1\ln(2n)\ge2\) for a sufficiently large absolute \(C_1\) and \(u=\lceil\sqrt{\ln(2n)/\ln B}\rceil+2\). Suppose that at the root
\[
              p\ge C_1(z+\Lambda),\qquad p/k>B^{2u+4}.
\]
At depth j through u require that the summed price P be at least p and each individual turn have \(k_i/p_i\le B^j k/p\). This holds initially. At any \(j<u\), (2) gives at least \(P/40\) useful children. By (3) at most \(P/80\) violate the next ratio bound when \(C_1\) is sufficiently large. Keep all others. Each kept maximum is at least \(B^{u+4}\), since its count is at least one. Hence the next P is at least \(P B^u\). They are valid further tests by the original component rule. At every level P is at most \(2n\), because \(p_i\le|U_i|+1\) and the open sets are disjoint and nonempty. This contradicts \(B^{u^2}>2n\), proving (1).

The [fixed-pair overlap consequence](shared_cell_count.md#7-an-overlap-charge-without-any-metric-hypothesis) now works whenever \(z+b\ln(2n)=o(p)\) uniformly on the large turns, with the original unit and through hypotheses.
 The numerical \(b\)-charge in (1) comes from projections on true Z names. It does not authorize traversing a shared name twice.

[Finite controls](shared_cell_count_global_check.py) and [receipt](shared_cell_count_global_check.txt) test the two target levels, the simultaneous budget and a path with both orientations of exit.
