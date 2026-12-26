# Polylogarithmic loss for single physical terminal spectra

Use the finite dyadic-free order hypotheses of [the signed count](linear_signed_count.md). For two fixed distinct connected vertices let m be the maximum simple path length, k the number of distinct simple path lengths and z the number of vertices of degree below three. Put \(L=1+\lceil\log_2(m+1)\rceil\). There is an absolute C such that
\[
                       m\le C L^{33}(k+z).                    \tag{1}
\]
In particular at bounded z this gives \(\Omega(m/\log^{33}(2m))\) lengths. For every specified edge of a least one-defect counterexample it gives the analogous bound in terms of the length of the longest cycle through **that** edge. This is a count of ordinary individual physical lengths. No assertion of uniform modular distribution or of the presence of any particular length follows solely from the count. The argument uses the method of [Chen, Hao and Shan](https://arxiv.org/abs/2612.39949) extended in [priced two rails](priced_two_rails.md), including its cited inputs. No Lean verification.

## Any one price with private interiors

Use the setup of [linear ear signatures](linear_ear_signatures.md) with e strictly improving ears, common price p, distinct left tips and private interiors. Write K for the ordinary savings and \(u=|K|-1\). Then
\[
                            u\ge\theta e,\qquad
                 \theta=10^{-3}\rho,\quad \rho=10^{-30}.     \tag{2}
\]
This replaces the threefold sumset by single paths. In fact for a cut between consecutive P sites, apply the uniform model of [priced two rails](priced_two_rails.md) to the two sides. The required ends are the original ends of P. Ignore the P edge at the cut. This gives at most \((u+1)/\rho\) crossing ears.

Suppose a smallest failure by e, so \(u\ge1,\ e>1/\theta\). Split at the median left tip as in [the two halves](linear_ear_signatures.md#3-Two-halves). At most \((u+1)/\rho<.002e\) ears cross, so each part retains at least \(.49e\). The two internal savings sets add inside K. Their diameters after division by their respective gcds are at least \(.49e/512\) by [the same width bound](linear_ear_signatures.md#2-Width-after-dividing-out-a-common-divisor). In particular neither has just two elements, since normalized diameter for two elements would be one.

Subtract minima and divide the two savings sets by the common gcd, then write A for the set of smaller resulting diameter and B for the other, with \(u_A=|A|-1,\ u_B=|B|-1\). If the gcd of B exceeds one, addition in two or more classes of A gives \(u\ge u_A+2u_B\). Otherwise [Lev's estimate](https://arxiv.org/pdf/0806.4580#page=4) gives
\[
                   u\ge u_A+\min(\ell(B),u_A+u_B-1).
\]
Both give \(u\ge\theta e\). Indeed \(u_A,u_B\ge .49\theta e\) by minimality and each is at least two, hence \(u_A+u_B-1\ge(3/4)(u_A+u_B)\). This proves (2).

## Grouped contacts on the two sides

Now take a longest terminal path P. In [the power projection argument](linear_signed_count.md#Aggregating-the-cuts) use (2) at each of the L prices, once for each possible orientation, with one ear for each distinct first tip. This bounds the number M of chords and full components by \(O(L k)\). All remaining components number at most z.

Make the same assignment of sites and the same bisection into intervals as in the signed count. At a node I, for each component first split there take all its assigned X sites in the left child and a single assigned y in the right child. A tree with these leaves exists by keeping one contact edge per assigned site, taking a tree inside the component joining their neighbors and pruning. Each tree distance between X leaves is at most their separation along P by longestness. The grouped inequality (3) of [priced two rails](priced_two_rails.md) applies with \(b_I\) the number of such components. Use the whole two children, and the two outer ends of I as prescribed ends. No other site on P is used by the resulting traversals. Every one extends by P outside I.

Let \(K_I\) comprise zero and all savings at that node including also the reflected experiment with the roles of the children exchanged. Both experiments use only that node's assigned components. Then the number of assignments charged here is
\[
                     O\big(|K_I|+L^{32} b_I\big).
\]
When a nonempty node has \(|K_I|=1\) the constant can be charged to \(b_I\). Empty nodes cost nothing. The excess cardinalities sum to at most \(k-1\) at each level by simultaneous insertion on disjoint intervals with distinct component supports. The b counts sum over **all** levels to at most \(M+z\). Sites assigned to chords or to a component with just one assignment cost \(O(M+z)\), and at most z interior sites have no third incidence. This proves (1).

When an edge is removed from a least one-defect graph it costs at most two further low sites. The ends are still connected by [terminal comparison](terminal_comparison.md). Their simple paths in the deletion close bijectively to cycles using the edge, with exactly one extra edge. This gives the specified-edge conclusion, including the one-unit shift in the maximum.
