# Mixed single owners at half probability

This is the mixed-single lemma for the [density theorem](half_density.md). The proof is written mathematics with an exhaustive finite induction. There is no assumed bound on the order, rank or degrees of the original graph, or on the order of the component.

## Claim and prices

Use [the common accounts](charged_owners.md#the-four-accounts) in a single cubic component with at least one zero. Write \(a\) for the number of zeros, \(s\) for all other cubic sites, \(X\) for the number of X sites, \(X_2\) for those X sites originally in \(L_2\), \(d\) for the dual count capped at two, and \(\rho\) for the cycle rank here. Denote the owner by \(o\). Each foreign supplier is independently deleted from the four-edge terminal set with probability at most one half. All free highs stay. There is a choice \(p=0\) or \(1/2\) for deleting \(o\), made **before** these decisions, satisfying
\[
 F+24p+4g+6\rho\ \ge\ 5d-2,\qquad
 F=12\,\mathbb E W+8a-4s+5X.                                   \tag{1}
\]
Here \(W\) counts the realized four-edge weight. Separately \(g\) is an available eight-edge weight on the free terminals, charging two for the option of promoting \(o\). Take the largest integer certified by any of the eight-edge tests below. No transfer between physical lengths is used. We may always take zero.

Choose a spanning tree retaining all edges of the subgraph on the sites. Those edges form a forest since a cycle on sites in this subcubic graph could not attach to a zero. A vertex missing \(j\) incidences in the tree has its **original** degree in the cubic graph equal to its tree degree plus \(j\). The sum of these losses is \(2\rho\).

Take the following three modes. In mode 0 retain \(o\). In mode 1 ignore all its terminal incidences. In mode 2 also reserve two designated D leaves, available when \(d=2\). Any additional dual leaves may be treated as A, keeping only their free option. The twelfths of guaranteed availability for a site used as an outer vertex of a four-edge label are as follows.

|Site|Original cubic degree|Mode 0|Mode 1|Mode 2|
|---|---:|---:|---:|---:|
|Zero|3|0|0|0|
|A|1 or 2|12|12|12|
|X|1|9|9|9|
|X|2|6|6|6|
|V|1|12|6|6|
|V|2|12|0|0|
|D|1|12|12|0|

A V leaf has another high neighbor, a foreign supplier. An X leaf has two distinct foreign suppliers. Two sites neighboring a common tree vertex have disjoint sets of high neighbors by square exclusion. Conditional on the owner's status, their availability events are independent. All charges are valid also at lower probabilities.

Use vertex-disjoint packets, each a center with either two or three neighbors as outer sites. A pair with outer prices \(p,q\) earns \(\lfloor pq/12\rfloor\). For three outer sites use the sum of prices minus 12. These are lower bounds for twelve times the expected label weight by independence for the pair, and by retaining the available terminals in the triple. A nonpositive contribution can be omitted. No independence across packets is required.

Let \(T_i\) be the best total of these guarantees in mode \(i\), plus \(8a-4s+5X\). In mode 2 the designated leaves, having only one tree edge, cannot be needed as packet centers. Using their free contacts add a pair through \(o\) for 12 more. Its ends are distinct by square avoidance. This is legitimate even on retention by the [conditional internal vertex rule](charged_owners.md#projection-rule-with-a-conditional-internal-vertex), since no other local label in this mode touches \(o\). On deletion it is an ordinary private route. Thus lower scores for deletion and retention respectively, before the deletion bonus, are
\[
 L=\max(T_1,T_2+12),\qquad H=\max(T_0,L),
\]
omitting the second entry of the first maximum at \(d<2\). A failure of both choices of \(p\) requires
\[
 H<J,\quad H+L+24<2J,\qquad J=5d-2-4g-6\rho .                 \tag{2}
\]

## A small table for missing sides

First use only the linear packet price, sum of outer prices minus 12, with retention. For two outer sites the product bound dominates it. At a vertex let \(c\) be 8 on a zero, 1 on X and \(-4\) otherwise. In a rooted side with one edge to the parent outside, store three numbers \(t,A,B\). The first is the completed linear score including the \(c\)'s. One may instead offer this root as an outer site to its parent's packet, contributing up to \(t+A\), or make this root a center receiving the parent as an outer site, with contribution \(t+B\) before paying the parent price. The first allows not making the offer. In the second a value below \(t-12\) is immaterial, since even a full-price parent cannot yield a strict gain. With price \(p_x\) here and child records \(t_i,A_i,B_i\), the update is
\[
\begin{aligned}
 M&=\max(0,\sum A_i-12,\max_i(p_x+B_i)),\\
 t&=c+\sum t_i+M,\qquad A=(p_x-M)_+,\\
 B&=\max(-12,\sum A_i-12-M).
\end{aligned}
\]
These are exactly the options of not using this vertex, centering on it, or using it on a packet at a child. Each of \(t,t+A,t+B\) is a maximum of sums of absolute child coordinates of this form and constants. For example \(t+B=\max(t-12,c+\sum(t_i+A_i)-12)\). Hence lower records in these three coordinates give valid lower records after attachment.

[The account checker](check_owner_accounts.py) checks the thirteen records in its RECORDS table against the same triples in the C++ routine `open_ok`. The first eight are used as lower bounds when a zero is present, all thirteen otherwise. A representative may add a zero. The check considers every allowed vertex type with zero through its original degree minus one children, including arbitrary missing incidences. Each output is bounded below in all three absolute coordinates by one record with the required zero flag. This is induction on all finite rooted sides. Closing at an actual zero with up to three children gives
\[
                           T_0\ge-2.                            \tag{3}
\]
No lost-incidence credit was needed. The [receipt](check_owner_accounts.txt) includes 135 side tests and 560 whole-root tests. Every side separately has linear score at least \(-8\).

By (3), \(5d>4g\) is necessary in the failing case. The [three packings](charged_owners.md#three-packings-at-actual-half-prices) additionally give
\[
                  X+2X_2+4g+10\rho < 5d+6.
\]
Consequently the triples \(dg\rho\) to check are contained in
\[
            100,\ 101,\ 110,\ 200,\ 201,\ 210,\ 211,\ 220 .
\]
We keep two redundant rank-one tests. From now on D denotes a designated leaf, and we use exactly \(d\) such leaves, rooting the final tree at one of them.

## The exact packet recurrence on either side of an edge

For one of the three modes, write \(t_x\) for the completed score at root \(x\), \(m_x\) for the gain above its node charge and the completed child scores, and \(p_x\) for the price of \(x\). In the following expressions the argument \(q\) is one of \(0,6,9,12\).
\[
\begin{aligned}
 A_x(q)&=(\lfloor p_xq/12\rfloor-m_x)_+,\\
 U_x&=\sum_{i\ \mathrm{child}} A_i(12),\\
 B_x(q)&=\big(\max(0,\max_i A_i(q),U_x-12+q)-m_x\big)_+ .
\end{aligned}
\]
The first increment is the gain from taking \(x\) as an outer site opposite a site priced \(q\). The second is the gain from centering a packet at \(x\) with its parent offered at price \(q\), allowing no use, a pair with one child or the linear packet. For \(m_x\) take the maximum of zero, all \(B_i(p_x)\), and, with two children \(i,j\), \(\lfloor p_i p_j/12\rfloor-m_i-m_j\). There are at most two children since this is one side of an edge. The displayed sibling option dominates \(U_x-12\). In every case \(t_x=c_x+\sum t_i+m_x\). These equations give the exact maximum of the stated packet guarantees. When an unavailable leaf has price zero it need never be used.

Across a cut \(xy\) the score in this mode is
\[
   t_x+t_y+\max(0, B_x(p_y)-m_y,\ B_y(p_x)-m_x).                 \tag{4}
\]
Indeed at most one packet can cross the cut, and its center is \(x\) or \(y\).

Substitution will compare the absolute coordinates \(t_x,t_x+A_x(q),t_x+B_x(q)\) in every mode. The sibling-pair expression is symmetric. To see monotonicity in (4) when \(y\) is replaced, one orientation uses its absolute \(B_y\) coordinate directly. In the other use
\[
 (B_x(p_y)-m_y)_+=
 \max\{0,\max_{i\ \mathrm{child\ of}\ x}(A_y(p_i)-m_i-m_x),
                           A_y(12)+U_x-12-m_x\}.
\]
The positive part in \(A_y(12)\) is harmless since \(m_x\ge U_x-12\). The same expansions, canceling the subtraction of \(m_x\), show that each absolute parent coordinate is monotone in the children's absolute coordinates. This argument permits unequal root prices and gains. [Arithmetic checks](check_half_price.py) cover the two orientations for all child prices and gains ([receipt](check_half_price.txt)).

For the coarser open-side test, attach an opposite linear record \(t,A,B\) to a retained side \(x\). The combined lower bound is
\[
 t_x+t+\max(0,A_x(12)+B,\ B_x(12)+A-12).                      \tag{5}
\]
The first positive option uses the linear center on the opposite side. For the second, decreasing the offered price from 12 to an available price \(p\) costs at most \(12-p\) before rounding. Indeed a pair using a site of price at most 12 loses at most that many integer units, and the three-outer expression is linear. Supplying that price also costs the opposite root gain. If this exceeds the price, the term with \(A=0\) cannot improve on zero. Thus (5) holds, and it is monotone in the three linear coordinates.

For any actual failing side, some permitted opposite record must make (5) less than \(J\). The code weakens this test by adding three times the missing incidence count in the side on the left and \(6\rho\) on the right. It also screens \(t_x<J+8+4\rho\) since the opposite raw score is at least \(-8\). In particular at a binary zero the sum of child scores must be below \(J+4\rho\) before attempting the extension.

## Eight-edge tests and the stored flags

All paths in the following tests are real tree paths, optionally with the owner and high contacts added. An apparent pair of identical outside ends of an eight-edge path would already give a forbidden octagon.

* Two V or D marks at tree distance two or six are impossible by closing through \(o\). Store the mask of their distances from the root through five.
* With \(d\ge1\), a V to A tree path of length four gives an eight-edge pair from any designated D's free contact to the A contact. Use the two steps from that D through \(o\) to V and the four tree steps. No D is internal to the tree segment since it is a leaf. With \(d=2\), a V to D tree path of length four likewise joins the two D contacts. Either applicable event rules out \(g=0\). With both events in the two-D case there are all three choices on the indicated A and two D contacts, ruling out \(g=1\). For these tests store the presence of each event and distances through three for the V, A and D types separately.
* A direct path in the tree has six edges and free marks at both ends. A leg has two edges and endpoints with an owner and a free mark, respectively. For a packing of \(j\) direct paths and \(l\) legs, disjoint on all cubic sites, we have
\[
                         g\ge j+(\min(l,3)-1)_+ .
\]
The direct paths give individual pairs and two or three legs give a separate choice through \(o\).
* At \(g=2\) we also count packed six-edge paths with marked ends, with owner promotion allowed. Five paths are impossible since promotion costs only two. The greedy count \(q\) in the program packs a path at the current vertex whenever the exposed child paths permit it, then clears the mask of exposed ends. The mask stores distances through five. This gives a valid disjoint packing by induction. A lower \(q\) is weaker regardless of the mask, and at equal \(q\) a subset of the mask is weaker. Each new root can add at most one, and if it makes up for a count decrease then its mask clears.

To spell out the packing with legs, MaxLegs holds the greatest leg count, capped at three, for each exact direct count \(j=0,1,2\), with \(-1\) denoting absence. Addition combines counts for disjoint regions by trying all direct-count splits and maximizing. A count above the tested \(g\) by the preceding inequality immediately rejects the side. The `in` field of `Cut` stores the result for the whole side. The two arrays free and own store the same possibilities off a reserved root-to-end chain at each distance 0 through 5 and 0 through 1 respectively. The chain's end has the indicated type.

When adding a child over a joining edge, a new direct path uses two exposed free chains with distances summing to five. A new leg uses a free and an owner chain with distances summing to one. Otherwise use the disjoint union of the closed packings. These exhaust the options since at most one new path crosses that edge. For propagation of a reserved chain keep it on the old side and use the closed child, or use a child chain one step shorter and keep the old root unused. The temporary `skip` field is the closed packing with that root unused, computed entirely from closed child values. When an already built row is used as a child only its closed and chain coordinates are read. Thus omission of `skip` in the comparison of completed sides is valid. All these operations are monotone for componentwise order, since they only combine possibilities disjointly and impose upper bounds.

## Why the finite check covers every order

The [C++ program](check_half_mixed.cpp) first finds a finite lower cover of all sides that could participate in a failure. Leaves in a rooted side can be sites of original degree one. Sites of original degree two have one child, or none with one missing incidence. A zero has two children, or fewer with the indicated missing incidences. Dual leaves have degree one. These rules include every cut of the chosen tree. During this first stage **either side can have all designated duals**.

Keep a row if it is not covered by one already kept, removing any that it covers. The replacement predicate `weaker` fixes the number of designated duals and missing incidences. It may add presence of a zero. It decreases the absolute scores, shrinks the owner and event masks, decreases the closed and chain packing coordinates, and uses the greedy comparison just proved. This relation is transitive and preserves every necessary test of a failure in the weakening direction. In particular (4) cannot increase, and putting in a zero can only add permitted records in (5). The same relation propagates at a new root by the preceding recurrences. Discrete degree restrictions are local to that root.

Extend the table in rounds to stability. Every surviving row is tried with all unary extensions. Every unordered pair of surviving rows is tried for a binary zero when the newer of them is processed, subject to the necessary count and score screens. A rejected transition cannot be needed in a bad extension. A row removed after an insertion is covered by a final row by transitivity. Thus the terminal table covers every possible side of an actual failure by induction on its order. No assumption on the rate of convergence of the table is needed. The program must actually finish. Its two resource guards abort the check on overflow of the stated search limits.

Join the final tables on the two sides of every prospective cut in the routine `possible`. Check the counts, flags, crossing tests, (4) and (2). Keep as candidate opposite contexts only those table rows allowing at least one such join. Both covering rows for any actual failed edge survive since the replacements are monotone. Even if one side stays literal, its opposite covering row still permits the join.

**Testing only the representatives would be insufficient.** The second stage rebuilds literal sides from leaves. Keep each having a possible join to a surviving opposite context, with no dominance pruning. Use fewer than \(d\) designated leaves in each literal side. Indeed root the actual tree at one designated D leaf. All proper sides away from it meet that requirement. By induction each is rebuilt, up to exchanging the two children of a zero. The packet and path recurrences are symmetric in these children. Finally join each rebuilt side to the exact single D leaf. This prints every possible failing tree up to these symmetries. The queue exhausts itself for each of the eight cases.

## Closing the literal trees

The [full transcript](half_mixed_trees.txt) uses prefix letters with each child in its own brackets after the parent. The upper D leaf is implicit. A tilde denotes one missing incidence. In particular the second bracket after a vertex belongs to that same vertex. The [second checker](check_half_mixed.py) uses a recursive parser, checks the recovered degrees and counts, and then adds the known owner edges. It never supplies a discarded tree edge.

For every remaining tree enumerate simple six-edge paths with free ends in this graph, adjoining one outside high contact at each end. This includes paths crossing the owner. Each set of paths disjoint on their seven internal vertices, including \(o\) whenever used, gives a state supported on its free endpoints. Use a separate bit at each free site, even if two sites could have the same free high contact. A support determines the selected degrees and may use any one recorded packing on that support.

The desired order is \(g+1\). A packing of that many paths suffices. Otherwise take binary rows evaluating every squarefree monomial of degree below \(g+1\) on an attained support. Find a dependence including the empty support by elimination. The checker reconstructs the states and verifies the parity of every required monomial directly, together with lengths, incidence, simplicity and disjointness of all selected paths. This supplies the [endpoint projection](charged_owners.md#projection-rule-with-a-conditional-internal-vertex) of order \(g+1\), contradicting the choice of \(g\).

|Case|Literal trees|Disjoint paths suffice|Additional parity certificates|
|---|---:|---:|---:|
|110|4|4|0|
|210|52|32|20|
|220|126|12|114|
|Other five cases|0|0|0|

This completes (1). The [receipt](check_half_mixed.txt) reports the finite enumerations. A complete replay requires the C++ program as well as the Python verification of the recorded trees. See the [reproduction instructions](half_density.md#reproduction).
