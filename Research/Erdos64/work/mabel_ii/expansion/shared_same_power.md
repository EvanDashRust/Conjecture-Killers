# The large common power and a linear menu at the same real hub

2 January 2027 UTC. In [the least-power selection](shared_min_power.md) the real label supplying most prices can be required to be the one supplying the large power. The new arithmetic uses the **chosen** power path. A long initial reversal would make every multiple of a bounded integer in a macroscopic band available as a decrement, starting near zero. A second station at the same power then gives the forbidden cycle immediately.

## 1. Statement

Keep the hypotheses of [the growing-tail assertion](shared_fat_growth.md#1-conclusions), with \(1+W=o(\sqrt m/\log(2m))\), and the [least-power construction](shared_min_power.md). Use its ordinary terminal count and unit inputs. On one linear-length rail of a real longest route, \(\Omega_\epsilon(m)\) different stations i have independent arms to a **single actual hub** q off that rail. The hub can be on the original route outside the rail. Put P for a common power of size \(\Theta_\epsilon(m)\). These arms admit menus
\[
                 A_i=u_i+\mathcal L(E_i),\qquad
             u_i=o(m),\quad P\in A_i,\quad \max A_i\le m.       \tag{1}
\]
Here \(u_i\ge0\) is one fixed physical prefix length. The graph \(E_i\) is a real connected graph of order strictly below N with two specified terminals, positive degrees at the ends, all other degrees at least three except possibly one bivalent. Its second terminal is q. Its menu is the set of simple paths between those ends. Every choice retains the same exterior. In particular
\[
 \begin{gathered}
          |A_i|\gtrsim_\epsilon m,\qquad
     A_i\text{ has a unit change},\qquad
       \min(A_i\cap\{1,2,4,8,\ldots\})=P,\\
     \#\{a\in A_i:\ a+b\text{ dyadic for some }b\in A_i\}
                                              =O_\epsilon(1). \tag{2}
 \end{gathered}
\]
For different i and j no dyadic lies in \(A_i+A_j+|i-j|\). Also no power sum in \(A_i+A_i\) lies below \(c_\epsilon m\). Under the additional [signed input](label_detour.md#1-statement-and-price-input),
\[
                               \min A_i=o(m)                    \tag{3}
\]
uniformly. These conclusions do not allow removing the prefix from a price test, even though it is short on the scale m.

## 2. A zero-residue subset-sum band

Given fixed \(c,C>0\), take at least \(cN_0\) different positive integers through \(CN_0\), \(N_0\to\infty\). For some integer \(k\in[1,K(c,C)]\) their subset sums contain **every multiple of k** in
\[
                      [\,C_1 N_0^{5/3},\ c_1 N_0^2\,],         \tag{4}
\]
at constants depending only on the two parameters. The fact that the initial term is small and the residue is zero will both be used.

Order the integers and form disjoint consecutive pairs. Since their gaps sum to at most \(CN_0\), a fixed positive fraction of \(N_0\) pairs have one common difference k bounded in terms of \(c,C\). Within this list retain a common residue modulo k of their lower entries. Take a multiple of k between \(N_0^{2/3}\) and \(N_0^{2/3}+k\) pairs, choosing one number per pair. This starts an interval on the k-grid, at a multiple of k of size \(O(N_0^{5/3})\), with width at least \(kN_0^{2/3}\).

On the unused integers divide the range into consecutive bins of length \(\lfloor N_0^{2/3}\rfloor\). A linear number of integers lie in bins of density bounded below in terms of \(c,C\), discarding the last short bin if needed. In each such bin choose a most frequent residue modulo k and pair the first quarter of that class with its final quarter. These are \(\Omega_{c,C}(N_0)\) disjoint pairs in all, each of difference between \(c_2N_0^{2/3}\) and \(N_0^{2/3}\), divisible by k. Again keep one common lower residue over all chosen pairs. Choose a multiple of k of order \(O_{c,C}(N_0^{1/3})\) of these pairs, enough to increase the width beyond \(kCN_0\). Each independent difference extends the k-interval by overlap. The extra lower payment is a multiple of k and \(O_{c,C}(N_0^{4/3})\). Group all still-unused numbers into k-tuples by residue, dropping fewer than \(k^2\) numbers. Each tuple is optional and has sum divisible by k and at most \(kCN_0\). The summed gains are \(\Omega_c(N_0^2)\) by distinctness. This proves (4).

## 3. The physical prefixes and the large split count

Take the independent list of [the least-power proof §4](shared_min_power.md#4-the-least-powers) and at each i fix one path of price P to q. Use the complete supports before removing all other prices. In a direct decoration the prefix is empty. In a parallel-branch offer it is the initial path in the unused alternative, before taking its **one final decoration** to q. This alternative belongs to a clean network of exact through length. Its own length l, meaning through length of the alternative, is fixed. The opposite pole was removed when the power was assigned. In either case keep the terminal decoration alone after that prefix, restoring only the incidences at q. In the successful fold a full decoration has at most two incidences at the added end, by the strict terminal degree test. Thus at most one internal loss is made by restoring q and omitting the other possible label edge. The restored decoration is connected, since its open part was a single attached component, or it is a direct edge. It meets its fixed prefix only at the decoration base. This gives \(E_i\) with the degrees stated in §1.

We recall the exact geometry of [the reversal calculation](../../astra63/exact_chamber_ladders.md#4-reversals-inside-a-constant-length-network). In a clean exact network each nonpath subnetwork needs at least three internal bivalents by the two-spare theorem. With their decorations restored each pole then has degree at most two. The reduced decomposition is series and parallel only: a rigid decision would have a positive internal band price with doubled price divisible by every integer, by the [internal-edge identity](../../astra63/large_gcd_service.md#through-expansions-and-their-pole-incidences). Parallel decisions have two alternatives, each with one incidence at each pole. A deeper decision in an alternative has both poles strictly inside the outer one. On a chosen through path the split intervals are laminar, allowing shared ends of consecutive intervals. The through lengths give their exact coordinate widths.

All but \(o(m)\) positions of the new rail are skeleton sites of the rigid occurrence used in [the hub proof §4](shared_fat_hubs.md#4-the-deepest-occurrence). This is worth checking since a replacement may visit a slot not used initially. All replacement segments are internal to a bin of length below H. An original slot meeting a modified portion has skeleton sites at its ends. An unchanged part meeting the boundary of that bin can remain in a previously used nonbare slot only through one of its original contacts. More directly, the rail differs from the old one only in proper ears between **original skeleton sites**, since all retained components and chords in this rigid occurrence have only those contacts. Thus every new slot traversed in such an ear has width zero by exactness of the ear and substitution. Every other visited slot was already on the old route. The [narrow-price bound](shared_fat_hubs.md#3-a-bounded-width-menu-has-a-short-maximum-even-above-n) and the same charge to private low sites or exceptional large slots show that the new ones contribute only \(o(m)\) positions off the skeleton. Restrict to requesting poles at skeleton sites.

The number of remaining parallel requests at splits with \(l>C_0\sqrt m\) is \(O_\epsilon(m/C_0^2)\) for any fixed large \(C_0\). To verify this use length bands \([D,2D)\). There are \(O(m/D)\) maximal selected intervals per band. Inside each, the selected intervals are a single chain, since two disjoint interiors of width at least D would not fit. Separate the two orientations of requesting poles, taking the left one after reflection if necessary. Consecutive **selected** pairs of splits in such a chain give a path from the first requesting pole to the final requesting pole. In each pair cross the unused outer branch to its right end, go backwards on the chosen route to the inner right end and take the unused inner branch back to its left end. Continue on the left toward the next pair. This path is simple by nesting, with the right portions of different pairs disjoint. Each pair spends at least \(2D\) edges. Both ends are skeleton sites, so the weighted \(5P_{\rm rigid}\le5m\) bound from [the rigid occurrence](shared_fat_hubs.md#5-the-price-and-degree-bill-in-the-rigid-occurrence) applies. Thus each chain has \(O(1+m/D)\) selected splits. Sum \(O(m^2/D^2)\) over doubling bands. Even if an unused branch is not simple as a whole, each use above takes a single genuine traversal. This estimate sees only terminal paths of the underlying unfolded networks, never an apex edge.

## 4. Undoing reversals on the path of price P

Suppose a linear number of the fixed P arms have bare prefix length at least \(\alpha m\) for some \(\alpha>0\). Choose \(C_0\) sufficiently large and keep a linear list with \(l\le C_0\sqrt m\). In each such unused alternative take the last decoration base r and orient the alternative from its requesting pole. The nested parallel blocks containing r strictly inside them have through coordinates \([a_j,b_j]\). A series junction earlier than r has no choice of approach direction. At a parallel block containing r strictly inside one alternative, a route to r can enter directly, or cross the other alternative to its far pole and enter from there. Call the latter an actual reversal. For a block ending at r the approach cost is just its through length. The path ends at r on first arrival.

There must be \(\Omega_{\alpha,C_0}(\sqrt m)\) **actual** reversals. Indeed between changes of direction the through coordinates advance monotonically, and each reversal uses at most l additional edges for its crossing. More explicitly, through coordinates concatenate across series factors and agree at the two poles of a parallel choice because the two branch lengths are equal. Put the same coordinates on each traversal in its own orientation. Until the direction changes every edge of the route advances one step in that current direction, and the reversal crossing advances in the direction of arrival before the entering direction changes. With j reversals the total cost is at most \((j+1)l\).

Pair the actual reversals in order. One pair with indices \(i<j\) gives a **removable** increment
\[
                                2(b_i-a_j).
\]
In fact the original path enters the outer block at \(a_i\), reaches \(b_i\) by its other branch, moves down the right side to \(b_j\), and takes the other inner branch back to \(a_j\). It then enters the r-containing side from \(a_j\). Omit both reversals by moving directly from \(a_i\) to \(a_j\) along the left side of the r-containing choices. This costs \(a_j-a_i\) instead of
\((b_i-a_i)+(b_i-b_j)+(b_j-a_j)\). The change does not disturb the suffix or the final decoration. All intervening parallel decisions either use a whole traversal in a series portion or go straight toward r, since these are consecutive actual reversals. Different pairs give independent omissions. Their alternative left paths lie outside the subsequent inner intervals except for the joining endpoints. The new routes stay inside the very same unused alternative, so they avoid the earlier selected rail and all the other independent arms. This use deletes pairs from a **given** price-P path. It does not assume that P was the price of a shortest or a straight approach.

By strict nesting the indicated positive increments are distinct. They are at most \(2C_0\sqrt m\). Apply (4) at \(N_0=\sqrt m\). Each such station i can decrease its P price by every multiple of some bounded \(k_i\) from \(O_{\alpha,C_0}(m^{5/6})\) through \(c_{\alpha,C_0}m\). Keep a linear sublist with common k and one station residue modulo k. Partition the rail into a fixed number of intervals shorter than \(c_{\alpha,C_0}m\). Some interval has linearly many stations in the sublist. Two of these have distance d above the lower threshold and divisible by k. Use the shortened price \(P-d\) at one, P at the other and the d intervening rail edges. This gives a simple cycle of length \(2P\), impossible.

It follows that the fixed bare prefixes have length \(o(m)\) uniformly after a loss of \(o(m)\) stations on a subsequence. This last thinning uses a slowly decreasing \(\alpha\). All selected final decorations now have price \(P-u_i=\Omega_\epsilon(m)\) at q. By ordinary cardinality and the one-spare unit proof they have a linear menu and a unit change at that actual label. All other restrictions in (2) are inherited from [the least-power list](shared_min_power.md). Finally if a true menu \(A_i\) had minimum at least \(\alpha m\) for fixed \(\alpha>0\), the signed test on \(E_i\), at small fixed tolerance, gives an interval of linear excess at this one label. Its translate still has linear excess since \(u_i=o(m)\). This contradicts the bounded count of certified prices by the [reflection calculation](shared_min_power.md#6-the-ordinary-minimum-can-still-be-sublinear). This proves (3).

[The quantitative refinement](shared_reflected.md) gives prefix order at most a constant times the 19/20 power of m on a positive proportion.

[Finite controls](shared_power_check.py) and [receipt](shared_power_check.txt) check 9,497 simultaneous reversal omissions in actual nested graphs, 17,844 signed collisions and 9,198 residue covers. The asymptotic subset-sum and service estimates are separate written arguments.
