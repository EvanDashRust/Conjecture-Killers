# Linearly many genuine terminal lengths of each parity in ordinary bodies

30 December 2026 UTC. This strengthens [the parity count](parity_global.md) for ordinary two-terminal bodies. The new inputs are [ordinary two-track counts](ordinary_two_tracks.md) and [linear omission](linear_omission.md). The key is to spend the **same one terminal parity** along the entire maximizing descent. No upper bound on its depth or on the individual opposing prices is needed.

## 1. Theorem

Let X be finite, simple, dyadic-free and 2-connected, of order **strictly below** the [one-defect minimum N](terminal_comparison.md), with two bivalent terminals and all other degrees at least three. Write p for its maximum through length. For either prescribed parity the number k of different simple through lengths of that parity satisfies
\[
                              p\le C k                            \tag{1}
\]
with an absolute unevaluated C.

Both parities occur by the [unit theorem](spare_unit.md). This counts lengths within a fixed parity, without claiming that they form a progression. Use [ordinary decomposition](general_pole_geometry.md) throughout. Lengths count actual edges and include the true bridges between raw bodies.

## 2. A terminal route using no child

We first prove (1) if some maximizing terminal route of the current body uses only bare logical edges. A parallel opening of this kind cannot be large. In a rigid opening with only bare edges the [three-neighbor order test](embedded_loss.md) with the two ports marked bounds the order absolutely, so the unit theorem suffices.

Otherwise let e be the incoming marker and choose any nonbare slot g. Every other nonbare slot is individually compatible with g on a terminal route. Indeed an incompatible slot f would form a three-edge cut with e and g by the [three-edge test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Every terminal route then takes exactly one of f,g, contrary to the assumed all-bare maximizer.

Remove e and the entire g slot and let F be the remaining physical graph, with the ends retained. For the disjoint linkages between the two marks in either pairing write V for their ordinary total prices and \(t=\max V\). Use a trivial path at a common end. Every linkage extends by any g price. Since g has two consecutive prices, selecting one of them to give the prescribed parity at each movement yields
\[
                           |V|\le2k,\qquad t=O(k).
\]
The multiplicity is at most two since the two prices are fixed. The second inequality is [ordinary two tracks §1](ordinary_two_tracks.md#1-statement).

For disjoint marks every cycle of F has length at most \(7t\) by [the physical open circumference theorem](two_track_circumference.md#physical-consequence), with the compatibility just checked. For marks meeting at u, the marker port u has degree three in the completed skeleton and its one remaining incident slot is bare by incompatibility. Thus u is a leaf of F. Removing it leaves the 2-connected expansion of the skeleton minus u, with longest length t between the other two mark ends. Its circumference is at most \(2t\). In either case F is connected, of order below N, and only the at most four ends can have lost incidences. Its longest path between the original ports has length p by the all-bare maximizer. [Linear omission §1](linear_omission.md#1-statement) supplies an interval of excess at least \(cp-C'(t+1)\). Its width is at least that excess and it contributes at most k members of the chosen parity, hence width at most \(2k\). This proves (1) in this case.

## 3. All nonplain advances together cost O(k)

At a body with no all-bare maximizing route take a maximizing route and descend to one raw child on it. Continue until the situation of §2 holds. The descent is finite by physical order. At step i let \(A_{i+1}\) be the next raw child's price set and let \(U_i\) be the advance menu outside that child, as in [actual movements](no_raw_prices.md#1-actual-menus-and-maximizing-steps). Its maximum \(\Delta_i\) is the drop in maximum price. Every sum of one advance per step and an end-body price is a genuine terminal price of X. These are nested substitutions on a single route. A plain step is a parallel opening with one raw child on the chosen branch and two exterior leads, with \(U_i=\{2\}\). Every other step satisfies
\[
                             \Delta_i\le C_1(|U_i|-1)
\]
by [ordinary movements §5](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). This includes movements with only a two-step change.

Let V be the entire sum of advance sets, using \(\{0\}\) if there were none. Fix a unit pair in the final body. As in §2, **each** member of V gives a price of the prescribed root parity, with at most two members per resulting length. Hence
\[
               1+\sum_i(|U_i|-1)\le |V|\le2k .
\]
Consequently all nonplain drops together, and the number of nonplain steps, are \(O(k)\). The terminal body at the end also has maximum \(O(k)\) by §2, since fixing all advances transports one of its two parities to the prescribed one.

Write n for the number of plain steps in this descent. We have proved
\[
                         2n\le p\le2n+C_2 k .                    \tag{2}
\]
No assumption on whether a nonplain advance is odd entered this estimate.

## 4. The surviving plain positions force saturation in the other parity

Suppose (1) fails along a sequence, so \(p\to\infty,\ k=o(p)\). At a plain step i let
\[
                         x_i=\sum_{j<i}\Delta_j .
\]
The current maximum is \(p-x_i\). Take the whole opposing cap menu \(B_i\), consisting of either a direct edge (type U) or two real leads around a full serial pole (type E). In type E fix an even power \(Q_i\ge4\) there by [closing the pole at one new bivalent](general_pole_geometry.md#a-maximizing-descent). This is a strict comparison since the two old fork vertices were omitted. In type U take \(Q_i=1\).

For \(i<j\), the two caps with the intervening maximizing advances give the genuine simple cycle prices
\[
                       B_i+B_j+x_j-x_i.                          \tag{3}
\]
Indeed at i use its other branch with the nested route continuing to the cap at j. Also \(x_i+B_i\) consists of root through prices. In particular the \(x_i+Q_i\) at type E are all different. Equality at \(i<j\) would give \(2Q_i\) in (3).

Let the prescribed parity be r. Only \(k\) type E sites can have \(x_i\equiv r\bmod 2\). Only \(k\) type U sites can have \(x_i\not\equiv r\bmod2\), since their \(x_i+1\) are distinct. Within a run of uninterrupted plain steps, the x parity is constant, and successive type U steps are impossible by the square in (3). The runs with \(x_i\equiv r\bmod2\) have at most one more U than E each. There are \(O(1+k)\) runs. Thus all but \(O(1+k)\) of the n plain sites belong to
\[
                  I=\{i:\ i\text{ of type E},\
                                    x_i\not\equiv r\bmod2\}.
\]
By (2), \(|I|=p/2-o(p)\). The distinct \(x_i+Q_i\) from I therefore fill all but \(o(p)\) integers of the other parity in \([1,p]\).

## 5. No macroscopic opposing cap can survive that saturation

At **each** \(i\in I\), put \(b_i=p-x_i\). All but \(o(p)\) of the even integers in \([2,b_i]\) occur on the continuing branch there, uniformly over i. To see this, every \(j>i\) in I gives the distinct even price \(x_j-x_i+Q_j\) on that branch. There are at most \(x_i/2\) earlier plain steps, since each cost two. Thus at least
\[
                          |I|-x_i/2-1\ge b_i/2-o(p)
\]
different such prices occur. The error is absolute on the original scale p, not a statement relative to small \(b_i\).

Now \(\max B_i=o(p)\) uniformly on I. Otherwise for some fixed \(\eta>0\) some such cap has maximum \(\ge\eta p\). It has at least \(c_\eta p\) different prices by [ordinary terminal counting](linear_terminal_unbounded.md#1-statement), applied to the cap alone with at most two low sites and both leads in place. It has at most k odd prices since \(x_i\) has parity opposite r. Hence for some fixed \(\alpha>0\) it has \(\Omega_\eta(p)\) even prices a with \(a\ge\alpha p\). For each take the first power D **strictly above** a. Then
\[
                             2\le D-a\le a\le b_i .
\]
This is an even price forbidden on the continuing branch, since otherwise we obtain D at the fork. There are only \(O_\alpha(1)\) possible powers between \(\alpha p\) and \(2p\). Thus \(\Omega_\eta(p)\) different even prices are missing on the continuing branch, a contradiction.

## 6. Closing the count

Take the smallest power S strictly greater than \(2\max_{i\in I}Q_i\), so \(S=o(p)\). At each site i in I put the two images
\[
                           x_i+Q_i,\qquad x_i-Q_i+S.
\]
All are distinct. Equal signs between two sites force twice the larger power in (3). Equality of a minus image at i and a plus image at j requires \(i<j\), because \(S>Q_i+Q_j\), and then gives S in (3). Two images of one site cannot coincide. Yet they all have the same parity and lie in \([1,p+S]\). There is room for at most \(p/2+o(p)\) images and there are \(2|I|=p-o(p)\). This proves (1).

For a connected ordinary chain of genuine blocks take the parity counting result on each block. Choose any parity prescription on the blocks giving a desired final parity after the true unit leads and joins. Adding the chosen parity lists gives at least \(1+\sum(k_i-1)\) prices. When there are many small terms with one price of a given parity, use also one unit pair on **every** block, giving at least \(\lfloor(r+1)/2\rfloor\) prices in either parity with r blocks. Together these bounds give a linear count in the maximum of the chain, since at most \(r+1\) units are present. A single bare edge by itself is excluded from this corollary.

The result does not use the maximum of one parity as a substitute for the maximum of the other. It does not force the odd prices to occur at all smaller scales within a single opposing cap. [Finite controls](check_linear_raw_parity.py) and [receipt](check_linear_raw_parity.txt) check the counting and reflection steps independently of the physical movement theorem. The analytic dependencies and earlier computer-assisted estimates are not formally verified here.
