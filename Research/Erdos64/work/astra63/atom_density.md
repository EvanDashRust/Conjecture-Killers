# A half-density estimate through bounded cubic atoms

Consider any physical simple dyadic-free 2-connected graph P with two bivalent ports, otherwise cubic, of order **strictly below** the [one-defect minimum](terminal_comparison.md) N. Add a virtual port edge, retaining a possible parallel label, and use the [cubic decomposition](cut_branching.md#decomposition-and-connectivity) rooted at that marker. Assume every simple 3-connected atom has at most B sites, \(B\ge4\) fixed. Dipoles, series class lengths and the entire branching rank are unrestricted.

For a pole write \(X=1+L\), where L is its actual simple terminal length set. For a series of poles joined by single edges its charged set is the sum of their charged sets. Write \(m=\max X,\ f=|X|-1,\ d=\max X-\min X\), using arguments for individual expressions. m in this note is a price. We prove for each \(0<\alpha<1/2\) that
\[
                            f\ge\alpha m-C_{\alpha,B} .             \tag{1}
\]
This holds for all the rooted atom subtrees and their arbitrary nonempty sums of charged sets. For actual series this gives half the price range up to sublinear error as the maximum grows. The proof does not assume the existence of growing global minima. It uses the smaller-order comparisons at each body and the earlier written and computer-assisted inputs specified below.

## Routes and layers

A rooted atom has incoming edge e and branch slots at all other edges. Each slot is bare with price one, or a string of children with prices \(1+\sum X_i\), counting both leads and all ordinary joins. The charged set at the atom is the union over cycles through e of the sums on the other edges plus one. This added one is only a charge. In the opened body every actual cycle test omits the virtual marker. Every slot belongs to a route, and the selected children on any one route are physically independent. Every child is again a physical 2-connected two-port body. We use the [terminal comparisons](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) and [detour margin](detour_margin.md) for difference gcd one, a step of one or two, and \(2d\ge m+1\). These properties persist under sums.

Choose a route maximizing m. Retain every child along it and continue recursively. At a node
\[
                   m=1+\ell+\sum m_i,\qquad 1\le\ell\le B,         \tag{2}
\]
where \(\ell\) is the number of traversed slots. When following a particular retained child, call its slot g and put \(\Delta=m-m_i\). All charge differences from now on refer to this actual maximizing choice.

### Facts about one step

Removing the continuing child and the exterior of its parent leaves a connected layer between the incoming and outgoing cuts. In the atom we removed just e and g. The remaining slots attach to the connected remainder, and the two possible serial flanks along g attach to their respective ends. Call U the menu of increments when traversing the layer from the incoming to the outgoing pair by two disjoint tracks, in either matching. Include the two ordinary edges to the child at the end. Trivial tracks are allowed. These are exactly the sums obtained from cycles using e,g, with g expanded through the child and the child's own charged contribution subtracted. In particular
\[
               \max U=\Delta,\qquad X_{\rm child}+U\subseteq X .
\]
The two tracks can be chosen independently in successive layers. Their permutations do not affect the existence of a cycle closed by a cap at each end. Each choice uses the corresponding layer just once.

Call a step **plain** if the atom is a dipole and the traversed slot g has the continuing child alone. Then \(U=\{2\}\) and \(f\ge f_i+1\). Indeed its opposite rung is a unit or offers an actual power. For a nonbare rung retain its string and join both internal ports to one fresh bivalent, of order less than N since the parent alone has two more sites than the internal string. A forced dyadic opens to the claimed power with the two leads counted. This price cannot also occur through the child, by physical cycle exclusion at the dipole.

At every other step U contains two values differing by one or two. Here are details of this use of [the two-mark argument](connected_two_cuts.md#two-marks-in-a-cubic-band).

* A nonempty serial flank gives the step by varying a child. Likewise any other nonbare slot compatible with e,g on one cycle suffices.
* Otherwise at a simple atom all traversable slots apart from g are bare. By the [three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports) any incompatible slot makes a three-edge cut with e,g, including the three edges at one site. There is at most one such slot, by symmetric difference and 3-edge-connectivity. For a nonbare incompatible slot, remove the three edges. Each shore is a singleton or a 2-connected cubic three-pole, by the three-edge cut bound. Between its e and g contacts use [the fixed pair step](fixed_two_spare_step.md) on a nonsingleton shore, which exists since the atom is simple. No path uses the incompatible slot.
* With no nonbare slot left, for disjoint e,g use [the two-mark step theorem](two_mark_step.md) in the simple atom. The physical deletion of e,g has neither squares nor octagons. If e,g share a site, the remaining graph after removal of that site is 2-connected with three bivalents. Apply the same fixed pair step to the other ends. These deletions use no virtual edge.

Thus in particular \(f\ge f_i+1\) whenever there is just one selected child. With several children \(f\ge\sum f_i\) by addition, and at a leaf \(f\ge1\). In the maximizing tree the number of branching vertices is at most the number of leaves. Summing (2) and these count bounds gives
\[
                           f\ge m/[2(B+1)] .                       \tag{3}
\]
The same inequality holds for arbitrary nonempty sums. Consequently bounded m bounds the physical order for fixed B. More directly every child can be traversed on some route, so m drops by at least two on descent, and the number of children at one atom is at most B times m by applying the formula on a route through each slot. This last argument includes unselected children.

### Bounded price increments

Fix \(T\ge2\) and consider steps with \(\Delta\le T\). All serial flanks and all other slots compatible with e,g have bounded order depending only on B,T. A passage using such a slot and the continuing child gives a lower bound on \(\Delta\) by the total m of its other children. Their number and individual orders are bounded by the preceding argument. The only possible exception is one slot h incompatible with e,g. At a dipole h is the opposite slot. At a simple atom it is the third edge of the indicated cut.

If there is no incompatible nonbare slot the whole layer has bounded order. Each cap joining the two incoming sites, or the two outgoing sites, can be chosen with bounded cost by connectedness. This includes a unit opposite rung at a dipole.

Otherwise restoring all other slots inside the two shores of the cut gives a singleton or a bounded physical 2-connected three-pole on each side. Indeed replacing edges by whole two-port strings preserves 2-connectivity of each nonsingleton shore, by taking the other way round an edge after an internal deletion and using the port completion inside the link. The three contact sites remain bivalent and all other vertices cubic. For the dipole use two singletons. Thus U has the form
\[
           2+L_1+L_2+\sum_{\rm flanks} X_j ,
\]
where the two L's are the e-to-g path sets in the two shores, zero at a singleton. The [three-port margin](cubic_three_margin.md) gives \(\max L_i\ge2\min L_i\). A nonsingleton also gives a unit difference by [the one-spare theorem](spare_unit.md). Together with the flank comparisons this gives
\[
             2d(U)\ge\Delta-2,\qquad
          \gcd(U-U)=1\quad\text{at every nonplain such step}.       \tag{4}
\]
For later use, the two caps can go through the incompatible slot. On any fixed through tracks, including a smaller step option, from the third contact in each shore take a path to its first hit of that shore's track. This also works for a trivial track. The two approaches have bounded total cost. Insert any passage in h between them. The cap at either end uses just the corresponding track segments as in [the physical cap identity](atom_rail.md#using-actual-caps). This is a genuine choice in the layer, independent of choices at other indices.

## A descent with an advance charge

Suppose \(F_\beta=f-\beta m\) is bounded below on all pieces and nonempty sums. Fix
\[
               \beta<\alpha<\min(1/2,2\beta).
\]
There are \(c>0,C<\infty\) depending only on the fixed parameters such that, from any sufficiently large atom-rooted body, one can choose a retained child with
\[
                  F_\alpha(P)\ge F_\alpha(P_i)+c\Delta-C ,       \tag{5}
\]
or \(F_\alpha(P)\ge -C\) directly.

Here are details. For a binary sum with \(d(X)\ge d(Y)\), [Lev and Smeliansky as used in the series proof](series_density.md#series-addition) gives
\[
 F_\alpha(X+Y)\ge
 \min\{F_\alpha(Y)+(1/2-\alpha)m(X),\
       F_\alpha(X)+(2\beta-\alpha)m(Y)-C_0\}.
\]
All minima are subtracted before applying the theorem and the gcd condition holds. For some fixed c smaller than both displayed positive coefficients, this pays at least \(c\) times the discarded maximum over one retained summand whenever \(m(Y)\) is sufficiently large. For bounded \(m(Y)\) and sufficiently large \(m(X)\), use the [full diameter increment](series_density.md#series-addition) to retain X and pay \((1/2-\alpha)m(Y)\). Here (3) suffices for its cardinality hypothesis. Thus there is a fixed total cutoff above which one can always retain one summand and pay c times the other, with no additive loss. Group the selected children in any binary order. Follow these comparisons until reaching one child or a bounded total sum. In the latter case the lower bound is automatic. In the former case the discarded maxima add. In passing to a parent route from this sum, (2) costs at most \((\alpha+c)(B+1)\) on the right of (5). This proves (5), also handling zero or one selected child.

### A stronger gain at small increments

Take a nonplain step with an incompatible nonbare slot and \(\Delta\le T\). We claim that when \(F_\alpha(P_i)\) is sufficiently negative,
\[
        f(P)\ge f(P_i)+d(U)+1,\qquad
        F_\alpha(P)\ge F_\alpha(P_i)+(1/2-\alpha)\Delta .         \tag{6}
\]
In fact for a bounded set U of positive diameter w and difference gcd one, adding U to a large integer set X gains at least w elements by (3) of [the addition proof](series_density.md#series-addition). If the gain is exactly w and X is sufficiently large, X has only boundedly many holes between its extremes. Translate U to contain 0,w. In the proof modulo w, if some class of X is missing, a class of size greater than w and a path to a missing class would force gain greater than w. Otherwise every class gains at least one from adding w. Hence each class is a consecutive progression of step w, and \(X+U=X+\{0,w\}\). Along any directed step by an element of U the minimum of the destination class is at most the source minimum plus w, and its maximum is at least the source maximum minus w. The residue graph is strongly connected with paths of at most w steps. Thus all minima are within \(w^2\) of the global minimum and all maxima within \(w^2\) of the global maximum, bounding the holes. These bounds are uniform for \(w\le T\).

For \(X=X_i\) the assumption of sufficiently negative \(F_\alpha\) ensures both many elements by (3) and many holes since \(d(X_i)\ge m_i/2\). The additional gain follows and (4) proves (6). Plain steps give (6)'s second inequality directly from the opposite power.

### There cannot be a long descent of negative values

Choose T large enough that \(c\Delta-C\ge1\) above T. Suppose \(F_\alpha\) is unbounded below. For sums the binary argument descends without loss to a single piece, so start at an atom with arbitrarily negative value. Follow (5) while the current value is below a fixed negative threshold. Choose the threshold so that the direct bound cannot apply and the next value, at most the present value plus C, is sufficiently negative for (6) when required. Stop when the value crosses the threshold. Such a crossing occurs since maxima strictly decrease and bounded maxima give bounded values.

The number n of steps diverges, since climbing back to the threshold costs at most C per step. Summing (5) shows that \(\sum\Delta=O(n)\). Above T all steps gain at least one in the comparison from child to parent. At or below T all except the bounded-order nonplain layers without an incompatible nonbare slot gain at least \(1-2\alpha>0\). Every exceptional step loses at most C. Thus a positive fraction must be those exceptional steps.

This is impossible by the clock argument, which we recall to fix the parity and the quantity being averaged. Order the layers down the chain. At each selected exceptional layer take as reference the lower of two through totals differing by one or two. At other layers use a maximum. Include the two joining edges in each advance and take F as cumulative cost before the layer. All F lie in \([0,O(n)]\) since we bounded the sum of \(\Delta\), with **no estimate on the physical orders of unselected layers**. In each selected layer join the reference tracks by a simple path missing them internally. Form the two caps by extending it along the tracks in either direction. If t is the reference total less the two joining edges and a,b are the entering and leaving cap lengths then \(a+b-t\) is even. All three costs are bounded. Keep a positive fraction of the selected positions with common a,b,t and common parity of F. At two such positions \(i<j\) the reference cycle has even price
\[
                         F_j-F_i+b-t+a .
\]
Use one cap at each end and the reference tracks in the middle. There are independent steps of one or two at all intervening selected positions. The [dyadic subdivision argument](series_area.md#long-chains-with-bounded-mean-weight) applies to this positive-density set of F's. It gives a pair with difference between \(D-5u\) and \(D-3u\) for a power D and \(u\to\infty\), with more than \(6u\) such positions strictly inside. The bounded additive term is absorbed. All even increases up to at least \(6u-1\) are available, a contradiction.

This proves the desired lower bound on \(F_\alpha\) from the one on \(F_\beta\). Starting at (3), finitely many increases suffice for each fixed \(\alpha<1/2\). The argument uses the three-port comparison only on bounded configurations once the two density parameters have been fixed. It does not claim (1) at equality.
