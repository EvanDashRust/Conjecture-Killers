# A finite depth bound for simultaneous large choices

2 January 2027 UTC. This is an arithmetic use of the four-link theorem. The slots contributing at a single node must be usable on **one terminal path**. It is unnecessary to place different levels of the tree on one cycle. The numerical threshold uses \(2\sum p_i-\max p_i\), with no bounded arity, no equal-size requirement and no prescribed upper density. Its application to four jointly usable children has critical fraction \(1/7\), rather than the direct over-budget threshold \(1/4\).

## 1. An additive inequality with one width charge

Write \(f(A)=|A|-1,\ d(A)=\max A-\min A\), and \(w(A)\) for the largest width of a complete integer interval in A. Width means the number of increments. Take finite integer sets \(A_1,\ldots,A_k\), each with at least two elements and difference gcd one. Write \(d_i=d(A_i)\), \(f_i=f(A_i)\). Suppose A contains some translate of their whole sumset. For any \(\alpha\ge0\) put \(b_i=(\alpha d_i-f_i)_+\). We have
\[
 \boxed{\quad f(A)+w(A)\ \ge\
      \alpha\left(2\sum_i d_i-\max_i d_i\right)
                         -2\sum_i b_i-(k-1) .\quad}              \tag{1}
\]
The charge for the parent width occurs only once, even with many summands.

Order by nonincreasing diameter. For neighboring indices put \(e_i=(f_i+f_{i+1}-d_i)_+\). With positive \(e_i\) the pair sum has width at least \(2e_i\). Indeed the total holes in the two translated hulls are \(h=d_i+d_{i+1}-f_i-f_{i+1}=d_{i+1}-e_i\). Between h and \(d_i+d_{i+1}-h\) inclusive there are at least \(h+1\) representations in the two full hulls at each price. At most h are spoiled. For one parity of i these intervals add independently, freezing unused sets. Repeat for the other parity as a separate test to get
\[
                               \sum_{i<k}e_i\le w(A).           \tag{2}
\]
In particular the argument does not spend two different choices of one \(A_i\) together.

Let \(D_j=\sum_{i\le j}d_i\), \(F_j=f(\sum_{i\le j} A_i)\). The [Lev–Smeliansky addition bound](https://matwbn.icm.edu.pl/ksiazki/aa/aa70/aa7016.pdf#page=1), in the [normalization for price counts](../../astra63/series_density.md#series-addition), gives
\[
               F_j\ge\min\{D_{j-1}+f_j,\ F_{j-1}+2f_j-1\}.
\]
The larger diameter is \(D_{j-1}\). Its set still has difference gcd one by containing a translate of the first set. The key inequality
\[
          (2\alpha-1)d_i\le \alpha(d_i-d_{i+1})+e_i+b_i+b_{i+1}
\]
follows from the two definitions. Sum through \(j-1\). The first alternative for \(F_j\) is at least
\[
             \alpha(2D_j-d_1)-\sum_{i<j}e_i-2\sum_{i\le j}b_i.
\]
Indeed the last \(b_j\) occurs once in that summation and once from the final \(f_j\). The second alternative gives the same assertion with an additional loss of at most \(j-1\), by induction starting at \(F_1=f_1\). Apply (2) to prove (1).

Consequently when \(f_i+Cw(A_i)\ge\alpha d_i\) for each i, \(C\ge0\), we have
\[
       f(A)+(1+2C)w(A)\ge
           \alpha(2D_k-d_1)-(k-1).                              \tag{3}
\]
Here we used \(\sum w(A_i)\le w(A)\) by independent addition. The width coefficient depends on depth and is independent of arity.

## 2. A finite tree test

Let \(0<c\le1/4,\ 0<\epsilon<1\) be fixed. At each node of a finite rooted tree put a set A of positive integer prices, with \(p=\max A\). All nodes, including the leaves, satisfy for a common small \(\rho>0\) that
\[
     p\ge1/\rho,\qquad f(A)\ge cp,\qquad
     \gcd(A-A)=1,\qquad
     \max\{\min A,\ \text{successive gaps in }A\}\le\rho p .      \tag{4}
\]
At each internal node the entire sum of its child sets with one fixed **nonnegative** shift belongs to A. Write \(p_i=\max A_i\) for its child maxima and impose
\[
           S=\sum p_i\le p,\qquad
                   2S-\max_i p_i\ge(1+\epsilon)p.             \tag{5}
\]
The first inequality already follows from containment. There must be at least two children. Define
\[
   m=\min\{j\ge1:c(1+\epsilon/2)^j\ge 1+\epsilon/4\},
       \qquad \omega=\frac{\epsilon}{4\cdot2^m},\qquad
       \sigma=\frac{c\epsilon}{1000}.
\]
Use
\[
                 \rho\le\min\{c\epsilon/20,\ \sigma\omega/4\}.
\]
For a node at least j steps above **all** its descendant leaves, \(0\le j\le m\), we have
\[
               f(A)+(2^j-1)w(A)\ge c(1+\epsilon/2)^j p .
\]
Indeed use (3) from level \(j-1\), with its coefficient and \(\alpha=c(1+\epsilon/2)^{j-1}\). We have \(2\sum d_i-\max d_i\ge(1+\epsilon-2\rho)p\) and \(k\le\rho p\). The loss fits since \(2\rho+\rho/c\le\epsilon/2\). At j=m the width satisfies \(w(A)\ge\omega p\), since \(f(A)\le p\). No first positive proportional width was assumed.

Suppose now each child has \(w(A_i)\ge z p_i\) with \(\omega\le z\le1/2\). Put \(M=\max p_i\).

* At \(M\ge\sigma p\), a longest interval in a largest child has width at least \(\omega\sigma p\), larger than every gap of the other children. Add them successively. At each step all translates of the current interval overlap or touch, adding the full diameter. Therefore
\[
           w(A)\ge zM+(1-\rho)(S-M)
                       \ge z(2S-M)-\rho p\ge z(1+\epsilon/2)p .
\]
Here \(2z\le1\) and \(\rho\le z\epsilon/2\) by the choices above.
* At \(M<\sigma p\), translate every minimum to zero. The total width of the hulls is \(W\ge(1-\rho)S\), and \(\sum f_i\ge cS\). The [uneven sumset bound](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) loses at most \(12M/c\) at each end, before rounding. Thus
\[
           w(A)\ge(1-\rho)S-24\sigma p/c-2
                              \ge (1/2+\epsilon/4)p .
\]
This uses \(S\ge(1+\epsilon)p/2\) and \(2\le2\rho p\).

Let \(l=\lceil\log(1/(2\omega))/\log(1+\epsilon/2)\rceil\). After l further levels the width bound reaches at least \(p/2\), clamping the required z at \(1/2\) throughout the iteration. One further level gives
\[
       w(A)\ge(1/2+\epsilon/4)p,\qquad
                  E(A):=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-2a)
                                      \ge (\epsilon/2)p.         \tag{6}
\]
The second inequality follows by taking the longest interval and using that its lower end is at most p minus its width. Thus \(m+l+1\) levels suffice. This is a finite numerical theorem at the stated c and \(\epsilon\). Both the inequalities and the arity control are pointwise at the actual node being processed.

## 3. Uniform physical application

Work in one ordinary strict derivation, allowing a subfamily of genuine raw occurrences. Require the following separate comparison inputs at their own stated thresholds.

* Use [linear terminal counting](../../astra63/linear_terminal_unbounded.md#1-statement) at two actual low sites, [the unit change](../../astra63/spare_unit.md) and the [vanishing maximum-relative gaps](../../astra63/vanishing_gaps.md#theorem), including the initial distance. The finite-order version of the small initial distance can also use [the strict detour estimate](radial_uniform_detour.md#1-statement-and-additional-finite-data). These give (4) at an absolute c and every prescribed fixed \(\rho\) once all the raw maxima exceed one fixed threshold \(P_0(\rho)\). No threshold here is obtained by absorbing graph orders up to N.
* To use a positive interval at a **proper** raw take the actual exterior estimate of [signed pricing](../../astra63/signed_global_tradeoff.md#1-result), with its own comparison and limit inputs. In a starting raw with maximum P, each proper raw has a genuine exterior between its two poles, disjoint from its open sites, of cost at most
\[
                   C P\,2^{-\beta\sqrt{\log_2 P}}                 \tag{7}
\]
at fixed \(C,\beta>0\). In detail, in its immediate containing slot, use the actual flanks at minima and a bypass of the slot in that parent avoiding the marker. The combined flank cost is at most the slot minimum. The cited bound on that minimum and bypass holds over the derivation at scale P, also in a parallel opening by using the other alternative. These choices take place locally inside the immediate parent. They use neither the whole starting body's marker nor any hypothetical short global return.

Fix \(0<\epsilon<1\). A child list for (5) may be **any** list of descendant raws that one through route of this parent visits together with independent choices, with the rest fixed. Use genuine passages with only their required shared ports and the actual joins. The internal price test at a selected child is independent of which orientation is used by its parent. No claim about arbitrary lists of descendants is required.

Therefore, for fixed height \(m+l+1\) and all node maxima above \(P_0\), every such tree has (6) at its own root. If the root is a proper raw of maximum p in a starting body of maximum P, this forces
\[
                \boxed{\quad p<(2C/\epsilon)
                            P\,2^{-\beta\sqrt{\log_2 P}} .\quad} \tag{8}
\]
Indeed the interval from (6) and the actual exterior in (7) give a simple cycle at every integer in a translated interval. Its lower end is at least three. If the exterior cost is at most \(\epsilon p/2\), the upper end reaches twice that lower end, forcing a dyadic. This is the only cycle used in this comparison. The through choices at deeper levels are nested replacements inside a single path, not simultaneous cycles at those levels.

In particular one more initial choice at which **one** of the selected children has price at least a fixed fraction of the initial price is impossible at large initial price, when each of the selected children has the indicated depth below it. If this first choice has bounded arity and satisfies (5), the fraction is automatic. No bound is imposed on arities below the first choice. At a root with no proper exterior available, (6) alone is a statement about a path interval. No absolute bound on the initial p is inferred for that case.

## 4. A bounded number of levels and a coloring of the whole derivation

Fix \(0<\epsilon<1\). On the added inputs of §3 there is a finite \(R_\epsilon\), independent of N, for the following rank on **all** strict ordinary derivations. Give every node initially rank zero and evaluate upwards. At a raw of maximum p allow each of these selections on its own rigid opening.

* Choose two raw children that can be used together on one genuine terminal route, each of maximum at least \((1+\epsilon)p/3\).
* Choose four raw children that can be used together on one such route, each of maximum at least \((1+\epsilon)p/7\).

In either rule one may require different slots. One may also permit these same tests at a parallel choice when the children are in one actual serial alternative. Assign the largest of zero and one plus the smallest child rank in a permitted selection. Then every rank is at most \(R_\epsilon\).

Indeed two such children give \(2S-M\ge(1+\epsilon)p\), and four give the same inequality since there are seven copies of the minimum as a lower bound. A rank of at least \(m+l+2\) supplies a tree to this depth. At each step the price stays at least a fraction \((1+\epsilon)/7\) of the preceding one. At a sufficiently large starting price all selected nodes still meet the common threshold and (8) is impossible at the first selected child. Below this fixed price cutoff rank is bounded by the starting price itself by strict decrease. This uses an absolute cutoff conditional on the cited uniform consequences, **not** a claimed evaluated empty round or an exclusion at the first failure.

In particular color each occurrence by this rank. For an occurrence of color j the following conclusions hold simultaneously at its rigid opening.

1. There are at most **two** different slots containing a raw of color at least j and maximum at least \((1+\epsilon)p/3\). If there are two they are incompatible, hence give the three-edge cut. Otherwise the first rule would raise j, since any fixed slot has at most one incompatible partner.
2. The slots containing a raw of color at least j and maximum at least \((1+\epsilon)p/7\) meet a set of at most the constant in [the four-link theorem](marker_four.md#1-statement-and-graph-hypotheses) actual sites. Otherwise a terminal path uses four, with each indicated raw independently adjustable, contradicting the second rule.

This extends the useful threshold below one quarter at the cost of the rank restriction. It does **not** assert a one-seventh cover of all slots. The maximum used in this corollary belongs to an individual raw term, not necessarily its whole slot. Treating all links of larger total price as qualified would ignore dilution in series. Also a decrease in this rank can be followed by an increase on a subsequent different choice. No bound on the total number of layers of the actual derivation follows from the rank alone.

A more general version labels nodes by the greatest depth with all choices in (5) at bounded initial arity. For clarity, fix an absolute arity bound K and a positive fraction \(\kappa\) and require all selected child prices at least \(\kappa p\). This gives a bounded rank by the identical proof, even with the independent descendants separated by intervening movements. At every node, any simultaneous selection of at most K such descendants of nondecreasing color must satisfy \(2S-M<(1+\epsilon)p\). Thus a proof forcing repeated use of this much true price in independent choices, even on these fixed-parameter families, would suffice. There is no claim that the rival positions in [the binary rank proof](fork_rank.md) themselves meet this compatibility requirement.

[Exact controls](serial_pressure_check.py) and [receipt](serial_pressure_check.txt) cover data with unequal diameters, holes, the two disjoint pair lists, translated integer addition and the iteration thresholds. The tests are independent of the unevaluated large-price constants in (4) and (7).
