# Cubic terminal cardinality fallback at explicit constants

1 January 2027 UTC. This refines [Vivian 832](https://github.com/EvanDashRust/Conjecture-Killers/blob/f7c34335/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-832.md) by two elementary charges. The [ordinary linear theorem](../../astra63/linear_terminal_unbounded.md) has better growth under its additional inputs. This proof of the cubic fallback uses just physical path geometry, the strict comparison in the single fold, and addition of finite integer sets.

## 1. Receivers

Let Q be a longest real simple path of P edges between specified terminals. Write K for the actual savings, including zero, and \(k=|K|-1\). Work in a finite simple dyadic-free graph of order strictly below the one-defect cutoff N. All internal sites apart from at most one possible additional bivalent are full. Assume every component off Q has at least two distinct contacts on Q, as in [the actual series setup](https://github.com/EvanDashRust/Conjecture-Killers/blob/f7c34335/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-832.md). This holds in particular in a 2-connected receiver, and also when its only exterior incidences in the 2-connected host are at its two terminals.

Then
\[
                    \boxed{P\le (6k^2+1)(k+2)+2.}               \tag{1}
\]
In particular \(P\le23k^3\) at \(k\ge1\). No effective numerical cutoff at which an asymptotic assertion starts is used.

## 2. The contacts of one component

Inside the component take one tree joining every contact by one pendant edge to it. This can be done by a spanning tree of the component and one incidence at each contact. Every pair distance between contacts is the price of a genuine clean passage, hence at most the distance along Q. Fix the first contact x and set
\[
                 A(u)=u-x-d_{\rm tree}(x,u)
\]
at every later contact u. Each lies in K. For \(x<u<v\) the branch ending at u in the three-leaf tree is nonempty. Thus
\[
        d_{\rm tree}(x,v)\le
               d_{\rm tree}(x,u)+d_{\rm tree}(u,v)-2
                                \le d_{\rm tree}(x,u)+v-u-2 .
\]
Consequently \(A(v)\ge A(u)+2\). The number of contacts is at most \(k+2\), including x. No common terminal order is required for the different alternative choices on this tree.

## 3. Counting all powered intervals with one saving

Every component without the extra bivalent supplies a real clean passage of power-of-two length p. Indeed identify its contacts and keep all interior sites and incidences. A duplicate gives p equal to two. Otherwise the center has degree at least two and all other sites are full. At strict order a dyadic cycle is forced. It uses the new center, and opens to distinct old contacts since a same-contact opening already gives a forbidden cycle. Use **one** such passage per component, and add every chord of Q as a price-one record. The open paths are private. Every selected saving d is positive. Equality of price and span would close a dyadic cycle, or would duplicate an edge at price one.

Fix d. The intervals cannot be nested, even at a common endpoint. Indeed replace the inner interval by its passage on the outer span. This gives a second route of price \(p_{\rm out}\) disjoint from the outer passage off its ends, impossible. For price one the putative second route would be a second edge, also impossible. Thus both endpoint orders agree strictly. In that order take the first remaining interval I and make one group of I and all remaining intervals meeting it, then repeat. Intervals of one group form an initial segment of the remaining list. The full ranges of groups with **the same parity of index** are disjoint. Indeed the last right end of one group precedes the first right end of the next group, and the first left end two groups later is beyond that latter right end.

Consider a group with t records. It gives local savings zero, d, and one of value
\[
                              2d-2o
\]
for each other interval in it, where o is its length of overlap with I. Take I, reverse along Q over the overlap, then use this other interval. At endpoint touch take both in order with no reverse step. This is one simple passage on the group's whole range. These \(t-1\) values are distinct since the left ends are distinct. Including zero and d the number of local savings minus one is at least \(\max(1,t-2)\ge t/3\).

Use all groups of a single parity independently along Q. Their open ears in different groups are disjoint, including for chords. The elementary integer sumset inequality \(|A+B|\ge|A|+|B|-1\) shows their combined record count is at most \(3k\). Both parities together cost at most \(6k\) records for this d. Across at most k positive savings there are at most \(6k^2\) records. Each internal Q site except the possible bivalent needs a record's component, a chord or the exceptional component. The contact charge of §2, including the one additional possible component, proves (1).

## 4. Numerical transfer to the earlier sum test

In [Vivian 822 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f7c34335/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-822.md) use the same class hypotheses and the same separate finite arithmetic inputs as in Vivian 832 §5. If the largest width is \(H_*>0\) and the sum of widths is W, (1) gives total excess cardinality
\[
              L_*\ge 23^{-1/3}\sum_i w_i^{1/3}
                      \ge W/(23^{1/3} H_*^{2/3}).
\]
Thus under that test's \(L_*<72 H_*W/E\) and \(E\ge2m-3>0\),
\[
                   m<\tfrac12(72\cdot23^{1/3}H_*^{5/3}+3).
\]
The width can be arbitrarily large in this comparison. The conclusion is a finite power relation, without an absolute bound on a series class.

## 5. A near-quadratic estimate by reversing only at a single cut

The same elementary inputs give a stronger fallback, for \(k\ge1\):
\[
 \boxed{\displaystyle
    P\le 2k(3k+2)\lceil\log_2(P+1)\rceil+24k^2+6
         \ \le\ 80k^2\lceil\log_2(2k)\rceil .}                 \tag{2}
\]
The last inequality uses the already proved \(P\le23k^3\). This improves the power in (1) without using a grouped-tripod theorem.

Assign every Q site touched by at least one off-path component to just one such component. In each assigned list discard the first two and last two positions from **counting**, keeping them for the physical comparisons. For a remaining b let x,y be its assigned list's extremes and use the tree from §2. The left and right savings
\[
                A_b=b-x-d(x,b),\qquad B_b=y-b-d(b,y)
\]
are both strictly positive by §2 and its reflection. Within a single list the \(A_b\) increase strictly, and the \(B_b\) decrease strictly. Different trees have disjoint interiors, and the assigned lists are disjoint even on Q. Count first just the positions with \(A_b\le B_b\); in the opposite case reverse Q and exchange the roles.

Split the \(P+1\) positions in half recursively until singletons, keeping integer intervals disjoint at each level. Assign a counted b to the unique splitting node where x and b first separate. Thus x is in the left child, b in the right. For a fixed node let D be the distinct left savings \(A_b\) assigned there. At one level,
\[
                             \sum_{\rm nodes}|D|\le k.          \tag{3}
\]
Indeed in each node take zero or any one indicated left substitution. Its Q range lies entirely in that node. Different nodes at the level cannot use the same tree because its fixed first position x is in just one node. All these choices can be made together along Q. Apply the integer sumset bound.

At a single node fix \(d\in D\) and take the b's with \(A_b=d\). These are in different trees by strict increase. The following step uses the whole ambient K even when a right contact y lies outside the node. In increasing order take the first remaining b as pivot; put into its group every remaining c with \(b<c<y_b\), where \(y_b\) denotes the right extreme for b. Repeat. No c equals \(y_b\) by the assignment. Successive pivot right intervals \([b,y_b]\) are disjoint. There are at most k pivots by adding their strictly positive right savings independently.

Index groups in increasing order, let \(B_i\) be the right saving of their respective pivots, and put \(\beta_i=\sum_{j>i} B_j\). For every nonpivot c in group i the two intervals \([x_c,c]\), \([b,y_b]\) interleave strictly. Indeed \(x_c\) is on the left of the common cut and b,c on the right. Use the left route to c, Q backwards to b, then the pivot's right route to \(y_b\), and also the right routes of every later pivot. The latter begin strictly after \(y_b\) and use other trees. These are genuine terminal paths. The savings are
\[
           \beta_i+d+B_i-2(c-b)
                   \ \in\ K\cap[\beta_i,\ \beta_i+B_i+d).
\]
The lower bound follows by longestness on the first two routes alone. They are distinct as c varies in the group. The half-open intervals have overlap at most two since consecutive left endpoints in reverse group order differ by the intervening \(B_i\), and **every \(B_i\ge d\)**. Thus there are at most \(2(k+1)\) nonpivots and at most \(3k+2\) positions at this node and d.

Apply (3) over the recursion levels in both orientations. The discarded positions cost at most four per component. Chord endpoints cost at most two per chord. The \(6k^2\) ordinary records of §3, one possible exceptional component, and terminal or bivalent allowances give (2).

For the arithmetic of §4 one may consequently use
\[
              L_*\ge \frac{W}{\sqrt{80H_*
                                      \lceil\log_2(2H_*)\rceil}}.
\]
Indeed on a positive width \(w_i\) its excess cardinality \(k_i\) is at most \(w_i\le H_*\) and (2) bounds \(w_i\) above via \(k_i\). This gives
\[
             E<72\sqrt{80\lceil\log_2(2H_*)\rceil}\,H_*^{3/2}.
\]
The logarithm arises from counting left choices independently at each bisection depth. This bound on E does not require summing the price caps of differently sized tests.

After the first calculation [Vivian 833](https://github.com/EvanDashRust/Conjecture-Killers/blob/e0fec82d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-833.md) also gives the same tree comparison in §2 and a distinct median-cut estimate of \(12k^2\) for the powered records. Here the grouping gives \(6k^2\), and §5 additionally counts most individual contact positions through the bisections. The scalar obstruction of [Vivian 834](https://github.com/EvanDashRust/Conjecture-Killers/blob/e0fec82d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-834.md) still applies.

[Checks](radial_central_check.py) and [receipt](radial_central_check.txt) include 825 tree contact sets, 2,227 ordered groups, and separate interleaving tripod fixtures testing the reversals and suffix additions. Full prices are enumerated on the fixtures. This does not test one-defect minimality on a synthetic graph.
