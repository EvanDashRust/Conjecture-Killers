# Summed maxima at sparse labels for arms of unbounded logical length

31 December 2026 UTC. This carries the [direct station bound](sparse_label_budget.md) and [local diversity estimate](station_neighborhoods.md) to true passages of unbounded logical length. The first part is a projection estimate with **diameter** of independent price menus instead of a margin of upper over twice lower. The upper and lower costs may be in any fixed ratio above one.

## 1. A projection with bounded-turn parts

Take a simple graph on disjoint physical parts in a dyadic-free host. Each part is a physical path of length at most D or a singleton. Each edge has specified contacts, one at each of its endpoint parts, and a nonempty menu of integer lengths of simple paths between them, missing the parts internally. The menus are private across edges outside the parts, and contacts may coincide on a part. For every pair of contacts used by a simple projected cycle take the subpath between the contacts, allowing cost zero at a repeated contact. Thus the indicated lifts are genuine simple cycles. Assume
\[
    1\le a_e=\min A_e\le p_e=\max A_e\le C D,\qquad
        |A_e|-1\ge cD,\qquad \gcd(A_e-A_e)=1                  \tag{1}
\]
for some fixed \(c>0,\ C\ge1\), where \(D\ge1\). We may decrease c to at most one.

Then the number of edges is \(O_{c,C}\) times the number of parts. To see this first subdivide each path part into \(O_c(1)\) shorter parts of length at most \(cD/16\). Choose disjoint consecutive sets of vertices so that each piece has the stated diameter, including singleton pieces when necessary. The projection is still simple and a simple cycle of the new parts lifts because the new pieces are mutually disjoint. Equivalently one can work from the start with length at most \(cD/16\) and no subdivision.

Split the edge minima into a bounded number of intervals of width \(cD/16\), and fix a largest class, with lower endpoint u. A simple cycle of r edges of this class has fixed joining cost at most \(rcD/16\). Its attainable integer lengths contain the integers in
\[
                    [r(u+cD/4),\ r(u+3cD/4)]                  \tag{2}
\]
whenever \(r\ge r_0(c,C)\). Indeed the lower endpoint of its full price hull is at most \(r(u+cD/8)\), and the upper endpoint at least \(r(u+cD)\), since the diameter of each edge menu is at least \(cD\). The [uneven sumset theorem](uneven_sumsets.md) loses at most \(12 C^2D/c\) at each end. This proves (2) with a fixed threshold.

By [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2), sufficiently large average degree forces a subdivision of a clique of any prescribed fixed size, with the same positive number z of edges per branch. For every \(j=3,\dots,J\) in a clique of size J we obtain a simple cycle with \(r=jz\). Choose a fixed \(j_0\ge\max(3,r_0)\) so large that
\[
                       j_0 cD/2\ge u+cD/4
\]
uniformly, using \(u\le CD\), and also \(j_0 cD/4\ge4\). Use \(J=3j_0\). The real intervals (2) for consecutive j from \(j_0\) to J overlap and the upper end of their union is more than twice its lower. It contains a dyadic, so some one cycle realizes that dyadic. This is impossible, proving the claim. No route recombines separate projected cycles.

## 2. Application to station arms

In an ordinary derivation below N with starting width \(w=o(M)\), take a logical terminal path P in any one rigid opening. Use private simple logical arms from distinct P sites to at most \(h=o(M)\) actual labels off the list of starts. The label may itself be on P. Each arm avoids other labels and P internally, uses no edge of P, and meets any other arm only at a common receiving label. It uses all the true slot options along its fixed logical route. Write \(p_i=b_i+\lambda_i\) for the sum of the nonbare maxima and bare units. Require \(b_i>0\) and
\[
                               \lambda_i\le A b_i             \tag{3}
\]
for fixed \(A\ge0\). Thus ordinary nonbare slots are included even if combined with many actual bare steps.

Under (3), [the statements (1) and (2) of the direct budget](sparse_label_budget.md#1-setting) hold without change, with constants allowed to depend on A. In particular after deleting \(o(M)\) arms,
\[
                  \sum_y\min(w,\max_{i:y_i=y}p_i)=o(M).        \tag{4}
\]
When the \(p_i=o(M)\) uniformly the same conclusion holds with the true maxima in place of the clipped ones. At the [lowest macroscopic opening](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure), the true-max version always holds if \(A<1/2\), by [the three-spacer cancellation](weighted_long_prefix.md#1-terminal-path-scope) and one slowly decreasing sequence of cutoffs. This last strengthening has a narrower spacer hypothesis than (4).

Here are the modifications in the proof of the direct budget.

* Each arm has a unit step and its price menu has excess cardinality at least \(c_A p_i\). Indeed excess cardinalities add as lower bounds on independent integer sums, and the nonbare slots satisfy [the ordinary linear count](rigid_width_exit.md#2-a-bounded-number-of-real-splits). This verifies the [shared-tail input](sparse_label_budget.md#2-a-shared-tail-form-of-the-local-count) even with the compulsory bare cost.
* Any simple path using an entire arm i pays at least \(\min(p_i,w)/(1+A)\) in the clipped nonbare bill. For a terminal bin or section avoiding all arms above w in a chosen activation, the total cost of the arms used on a single path is \(O_A(w)\), since each constituent nonbare slot is then at most w. This gives the same [localization](sparse_label_budget.md#3-localization-in-the-source-path), including the exclusion of only boundedly many bins that could include larger arms.
* In the [large-label count](sparse_label_budget.md#4-counting-large-labels-before-counting-their-tips), each ear of price in \([D,2D)\), whether a single arm or the concatenation of two, has a unit step and excess cardinality at least \(c_A D\). The two-interval transversal argument uses at most \(O_A(w/D)\) cut sites when \(D\le w\). After cutting to at most one ear per pair, subdivide to \(O_A(M/D)\) bins of physical lengths at most \(c_A D/16\). Apply §1 with \(C=2\). Thus the estimate actually improves to \(O_{\epsilon,A}(M/D)\) labels of maximum at least D for \(D\le w\) with fixed macroscopic separation \(\epsilon M\). Above w use the same bounded zigzag argument.
* For [one price class in one section](sparse_label_budget.md#5-charging-a-cluster-at-just-one-scale), cut the physical rail bins to length at most \(c_A D/16\). The required \(O(M/D+h_D)\) bound on occupied bin-label pairs follows by §1 instead of a positive margin. All retained labels of the section lie outside it, and each projected cycle visits each of its label vertices just once. Distinct incidences may use that same label. For the greedy candidates of two arms at the same label in the same bin, each retained pair has clipped nonbare bill at least \(2D/(1+A)\). Replacements in a section are simultaneous since different candidates have disjoint base intervals and different labels. This gives the identical bound after rescaling constants. Summation and passage to slowly vanishing separations are unchanged.

The [off-path diversity argument](station_neighborhoods.md#3-assign-a-receiver-exclusively-to-one-bin) likewise applies to the arms satisfying (3). The first two bullets restore the weighted cardinality and diameter estimates used there, and (4) pays the anchors. This does not give such a diversity assertion at occupied labels unless a real new terminal route first makes them available.
