# Realizations of a price isolated modulo four

29 December 2026 UTC. Written physical estimate and a separate entropy count for [plain binary trees](plain_palette.md). The physical estimate uses the same genuine derivation below the one-defect minimum N as [the binary frontier](binary_minimum_frontier.md), with its cited dependencies. No interval predicate at any occurrence is assumed.

## 1. A single prescribed physical price

Let \(B\ge3\) be the largest true circuit minimum or three if larger, let \(L=\lceil\log_2(2B)\rceil\), and let \(M\ge3\) bound the opened logical circumferences. Take a **proper** raw occurrence Y with true menu A. Suppose for an actual price \(x\in A\) and integer \(H\ge C M^2\),
\[
                  A\cap[x-H,x+H]\ \subseteq\ x+4\mathbb Z.      \tag{1}
\]
The threshold C is a sufficiently large absolute constant. Expand any chosen realization of x all the way to the actual units. At each visited raw node use the logical route of that realization, counting its immediate raw occurrences as children of this traversal. A plain step uses one child alone in one parallel branch, with two unit leads. Its unused parallel alternative can be arbitrary.

**Claim.** The number n of visited nodes other than plain steps, **including** all branching and terminal nodes, satisfies
\[
                          n=O\big((B+x)/H+L^2\big).             \tag{2}
\]
In particular if b is the number of plain steps in that traversal, then
\[
                          0\le x-2b=O(M^2 n).                  \tag{3}
\]
There is no charge by the maximum through price of Y. The central value in (1) need not be that maximum or a shortest price.

### Why a nonplain event has large alternatives

At a terminal node the entire true menu can be used with the rest of the realization fixed. Its maximum is greater than H, or its [unit pair](spare_unit.md) contradicts (1). The same argument applies at any single-child node that is not plain. In that case retain the designated child with the originally chosen interior price. The [advance menu](no_raw_prices.md#1-actual-menus-and-maximizing-steps) is the set of all external costs on routes using that child. It has two prices differing by one or two, so its maximum is greater than H. This local movement fact does not require the originally selected route to be maximizing. Indeed another raw body in the slot or a compatible nonbare slot offers a unit pair. In their absence the three-edge and two-mark tests quoted there give the change. For a parallel branch with only the chosen child this would be a plain step, which we excluded.

Call the terminal and nonplain single-child nodes events. Their number is at least \(n/2\), since branching nodes number fewer than terminal nodes in a finite rooted tree. At every event choose a route realizing the indicated maximum, keeping the designated child at single-child nodes and exposing **all other raw terms** of the new route. At a terminal event expose all its terms. At branching and plain nodes keep the original logical choices. This gives one genuine simultaneous substitution, since an event with a child keeps that exact child and had no other originally chosen child. Inside a retained child its own new choices work in either orientation.

### Bounding the number of events

Take a circuit of the immediate parent through Y's slot. In this circuit expose all raw terms, substituting the preceding choices through Y only. The resulting layout consists of actual unit edges and independent raw terms. Write u for the units and k for the raw terms, including the rest of this parent circuit. We have
\[
                 u-k\le W:=M+x+2(M^2+1)n .                      \tag{4}
\]
Indeed a logical terminal route in a rigid opening has length at most \(M^2\) by the [elementary path bound](exceptional_price_bound.md#a-low-realization-on-every-slot), and the parallel case is immediate. Each nonplain node expanded pays at most \(M^2+1\) to this difference. Plain nodes add two and their original total is at most x. Equation (3) holds separately on the original route, since the number of children of all nonplain nodes totals at most n after subtracting the one child at each plain node.

The number of exposed terms of maximum above H is
\[
                             O(W/H+L^2).                        \tag{5}
\]
Apply [the shell argument](binary_minimum_frontier.md#3-a-bound-on-all-large-terms-of-the-frontier) to this final layout directly, with no turn replacements. For clarity the donor comparison on \(J<p_i\le2J\) pays at most \(W\) plus the number of selected terms in excess unit charge. The selected raw maxima absorb their own count and yield \(O(W/J+L)\) terms. The price bound \(p_i=O(B^{13})\) from [polynomial pricing](polynomial_minimum_prices.md) gives \(O(L)\) shells.

Write \(P_0,D_0\) for the sums of maxima and minima of all exposed raw terms of maximum at most H. Then
\[
                       P_0=O(B+W+E(H)),\qquad
              E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil).          \tag{6}
\]
Indeed the [endpoint loss](route_trim.md#an-explicit-interval-loss) on these terms supplies the interval with endpoints \(D_0+E(H),P_0-E(H)\), if ordered. If its width is below B, use \(P_0\ge2D_0\) directly. Otherwise the whole remaining raw menus are absorbed by [minimum switching](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima), since all gaps are at most B. The resulting cycle interval has negative excess, whereas its excess is at least \(\gamma P_0-W-3E(H)\) by the charged margin. This proves (6).

Each event either exposes a term above H or pays at least \(H/4\) in summed maxima of its exposed smaller terms. To see the latter, its chosen cost above H is at most \(M^2+1\) plus twice the sum of the exposed maxima by the true join count. The price of the continuing child is not part of this cost. Terms charged at different events are disjoint. Thus (5),(6) give
\[
                  n=O\big((B+x+M^2 n)/H+L^2\big).
\]
Here \(\log(2H)=O(L)\) since \(H<\max A=O(B^{13})\) by (1) and the unit pair. Absorbing the n term proves (2).

## 2. Offset concentration on a plain tree

The following estimate is purely arithmetic. In a complete [plain binary tree](plain_palette.md) of height h write \(A_z\) for the raw price set at a uniformly random leaf z. At a node v of height t, each branch lifts every price in the leaves under that branch by \(2t\). No sum of prices lifted along opposite branches is dyadic.

For any fixed power \(D\ge4\), count the offsets
\[
                    S_z(D)=\{r\in[1,2h]: D-r\in A_z\}.
\]
Let \(e_z\) count those offsets that are even, and \(o_{1,z},o_{3,z}\) count those congruent to 1 and 3 modulo 4. Then
\[
              \mathbb E e_z^2\le8h,\qquad
              \mathbb E(o_{1,z}o_{3,z})\le2h .                 \tag{8}
\]
For a node v take \(S_v\) to be the union of these **leaf** offset sets over its descendants. At a split of height t, no two offsets on opposite sides can sum to \(4t\), since the actual cycle would have length \(2D\). Hence every \(r\in S_v\) with \(4t-r\in S_v\) occurs in only one child set, including when \(r=2t\). The expected loss of cardinality on moving to a fair child is at least half the number of these r. Telescope over a fair root-to-leaf path, starting with at most \(2h\) offsets. Every ordered pair of offsets of the sampled leaf whose sum is divisible by four contributes at the one ancestor where its sum is \(4t\). The expected number of such ordered pairs is therefore at most \(4h\). The even offsets contribute at least \(e_z^2/2\) by the two even residue classes, and the odd offsets contribute \(2o_{1,z}o_{3,z}\). This proves (8).

The proof also gives a shifted form. Take any two integer centers \(c_1,c_2\) summing to a dyadic and tag each offset by its center. With \(S_{z,i}=\{r\in[1,2h]: c_i-r\in A_z\}\), the expected number of pairs in \(S_{z,1}\times S_{z,2}\) with sum divisible by four is at most \(4h\). Indeed one now starts with at most \(4h\) tagged offsets and each pair contributes in both orders.

## 3. The physical effect on a leaf

Suppose these are actual proper occurrences of a derivation as in Section 1. At each power D mark as exceptional all even offsets and the smaller of the two odd classes, choosing one such class in a tie. The other offsets in the window occupy a single odd residue. By (8) and Cauchy–Schwarz the expected exceptional count per power is \(O(\sqrt h)\). Only \(O(L)\) powers can occur since \(D\le O(B^{13})+2h\), and \(2h\le B\) by the forced through leads. In particular for at least half of all leaves the combined exceptional count is \(O(L\sqrt h)\).

At each such leaf discard also the offsets within H positions of an exception in their own window, and the first and last H sites in each window. This costs \(O(HL\sqrt h)\) offset occurrences. Every remaining realized offset r gives a price \(x=D-r\) satisfying (1). Thus **each** of its realizations obeys (2) and (3).

For instance when \(h\gtrsim B/L^2\) and \(M=B^{o(1)}\), take \(H=\lfloor h^{1/3}\rfloor\). The discarded count is \(o(h)\). For each remaining price \(x\ge h\) the total exposed unit cost away from plain steps is \(o(x)\) and the number of nonplain nodes is at most \(O(xL^2/H)\). In particular some consecutive plain chain along that realization has length \(\Omega(H/L^2)\). Indeed removing the nonplain nodes leaves at most \(O(n+1)\) chains, by the summed child count at nonplain nodes.

This inference does not give a positive lower bound on the number of remaining offsets. Large windows having only sparse even entries and one dense odd residue are permitted by the [integer controls](graft_control.md). The conclusion in Section 1 concerns actual realizations, not such integer sets.

## 4. A uniform restriction on every prefix from a typical node

The offsets need not already be dense. The one-defect comparison forces an offset in an interior range after paying any cheap prefix, which also lets us count small variable movements even if the offset itself is exceptional.

Suppose there is a sequence of full plain trees to depth at least \(4h\), \(h\to\infty\). Take the first h levels in Section 2 and select a node Y on that row having at most
\[
                              Q=C_1 L\sqrt h
\]
exceptional offsets in total, before enlargement by H. The conclusion applies to at least half the row by increasing \(C_1\). We have \(d_Y\ge6h\) from the forced plain moves still below that row. Assume \(L=o(\sqrt h)\). The fresh comparisons below use \(N=\infty\) in this denial sequence, since the original graph orders grow at least as fast as h below N. This does not authorize an unrestricted number of copies for a fixed finite N.

### A fresh comparison at a specified partial expansion

Expand any terminal route through Y partially, with u units and k remaining full raw terms, using only true independent passages. The extra unit cost is \(w=(u-k)_+\). Take one fixed ordinary donor of order v, minimum a and maximum p, of bounded order as in [donor trimming](donor_trim.md#setup). Set \(m=\lfloor h/(2v)\rfloor\). For all sufficiently large h we have
\[
                m\ge3,\qquad h/(3v)\le m(a+1)\le m(p+1)\le h/2.
\]
Keep k ordinary bodies with their genuine menus and m fresh copies of the donor. Close a ring with a unit join at exactly \(m+\min(u,k)\) interfaces, identifying poles at the rest. The [same ring test](donor_trim.md#a-bound-for-every-subfamily) gives a dyadic D using all the bodies. Thus in the original partial expansion there are choices whose terminal price is \(D-r\), where
\[
                               h/(3v)-w\le r\le h/2-w .         \tag{9}
\]
This is a statement about the chosen expansion. It uses the separate comparison only for existence of the price on the k genuine menus. In fact \(D-r\) uses the same k body prices and all u original units. We will use this also with arbitrary fixed, independently realized passages added to u. If no term remains and \(u\ll h\), the minimum of Y already precludes the proposed expansion.

Put \(\rho=1/(100v)\). In any partial expansion with \(w\le\rho h\), let S be an arbitrary sublist of raw terms whose summed maxima P obey \(P\le\rho h\). Their summed minimum is denoted by b. Fix each of these terms at its minimum. The new overpayment is at most \(w+b+|S|\le3\rho h\). By (9) the terminal price can be placed within the interior of the offset range at some D, with \(30\rho h\le r\le h/2\). Now hold all other choices fixed and vary just S. All resulting prices stay inside that same window. Since every member of S contains a consecutive pair, \(|S|+1\) consecutive prices occur. Also if the individual maxima are at most J the [explicit loss estimate](route_trim.md#an-explicit-interval-loss) gives an interval of width at least \(P/2-2E(J)\) whenever this is positive. Every interval in the window has all but at most a quarter of its sites, up to one boundary site, outside the one retained residue class. Thus
\[
               |S|=O(Q+1),\qquad P=O(Q+1+E(J)).                \tag{10}
\]
In particular if \(Q=o(h)\), a choice \(J\le c h/L\) with sufficiently small fixed c allows (10) on **all** the raw terms of maximum at most J in that expansion. Otherwise, at a first partial sum crossing \(\rho h/2\), the sum is at most \(\rho h\) but violates (10). Here \(E(J)=O(c h)\) and the implied constants in (10) are independent of c. This argument does not pay for the minima of omitted expensive terms individually.

### Nested prefixes

Consider any sequence of nested moves from Y to a raw occurrence W. At a move one specified child continues; every other portion of the selected passage contributes to its external price. Let the sum F of the actual external prices be at most \(\rho h\). A move is plain precisely for a single-child parallel branch with its two leads. We claim that if
\[
                          J=\lfloor c_2 h/Q\rfloor\ge C M^2,
\]
for a sufficiently small \(c_2>0\), the total number n of nonplain moves is
\[
                               O(Q+B/J+L^2).                   \tag{11}
\]
Here again neither the true maxima of any of the nodes nor the logical lengths of the chosen moves are charged to F. Estimate (11) holds **simultaneously as a restriction on every individual prefix**. The individual witnesses for different prefixes need not coincide.

At a nonplain move with maximum advance at most J there is a pair of choices differing by one or two. Suppose there are \(\lceil10Q+10\rceil\) such moves. Fix those moves at the smaller members of their pairs; keep all others at their given choices. With \(c_2\) small enough the new sum is at most \(2\rho h\). Apply (9) with just W remaining, obtaining a price whose offset is between \(30\rho h\) and \(h/2\). Vary the designated moves one at a time to their larger choices. The total increase is at most \(2\lceil10Q+10\rceil=o(h)\). Successive values differ by one or two, so consecutive values on this list cannot both be in the one permitted residue. They would use more than Q exceptions. Thus at most \(O(Q+1)\) moves are of this type.

At the other nonplain moves, expose maximum advances as in Section 1, retaining the next child. This works just as well when the original move used several raw siblings. They were not needed as continuing children. At the bounded moves keep the given routes, with all noncontinuing raw terms exposed. Keep W itself as a raw term at the end. The resulting circuit after adding the parent exterior has overpayment at most \(M+F+(M^2+1)n\). Each move now tested at maximum above J exposes a term above J or at least \(J/4\) in summed smaller maxima. Estimates (5),(6) thus give
\[
           n\le O(Q+1)+O\big((M+F+M^2 n+B)/J+L^2\big),
\]
which proves (11).

For example take \(h\gtrsim B/L^2,\ M=B^{o(1)}\). Then (11) is \(O(\sqrt h\,L^3)\). On a selected descent of such a typical Y, every segment whose cumulative advances from Y cost at most \(\rho h\) has only \(o(h)\) nonplain moves. This conclusion includes high-maximum moves selected at low actual prices.

### Existence of a long plain chain in a genuine realization

A related argument avoids any requirement that a prefix of length comparable to h be reachable with a prescribed cost. Apply (9) to Y itself, getting \(x=D-r\) with \(h/(3v)\le r\le h/2\) and \(x\ge6h\). In **any** realization of this x use the terminal and nonplain single-child events of Section 1. If \(\lceil10Q+10\rceil\) of them have maximum at most J, change these independently to their chosen pairs. Relative to x the sum changes by at most \(J\lceil10Q+10\rceil\le\rho h\). Varying from lower to upper choices contradicts Q as before. Thus at most \(O(Q+1)\) events have small maximum. Use the maximum replacements for the rest and apply (5),(6) as in Section 1. The nonplain node count, including branching nodes, is at most
\[
                       O\big(Q+(B+x)/J+L^2\big).                \tag{12}
\]
When \(h\gtrsim B/L^2,\ M=B^{o(1)}\), this is \(O(x L^3/\sqrt h)\). Equation (3) in its direct route-counting form shows that all but \(o(x)\) units on the realization belong to plain steps. Thus a consecutive plain chain of length \(\Omega(\sqrt h/L^3)\) occurs on it. This is a chain with arbitrary opposite branches. One cannot infer another full binary tree of that height from this last conclusion.

[Finite controls](check_isolated_prices.py) include a full depth-two offset audit and the independent-change and donor-endpoint arithmetic. The [receipt](check_isolated_prices.txt) is separate from the physical statements.

## 5. A logarithmic bound in the prefix and realization tests

In the same \(4h\)-level setting a stronger version of Sections 3 and 4 uses only a run test on the first h independent fair choices. In (10), (11) and (12) one may use
\[
                            Q'=C_3 L
\]
in place of Q, for an absolute constant \(C_3\), and \(J=\lfloor c_2 h/Q'\rfloor\) where that choice is specified. The same hypotheses on J still apply in (11),(12).

At a split and fixed power D there is at most one child with \(D-2\) in its menu. There is likewise at most one child offering **both** \(D-1,D-3\). In either comparison two qualifying children would close to \(2D\), by the two leads at each branch. These are two separate tests, without a common choice of child required across them.

In a sampled row-h menu, suppose the offsets \(r\in[1,2h]\) from D include \(m\) consecutive terms of step two. If the offsets are even, each \(r=2j\) forces the first of the two tests on the edge j levels above the row. Indeed lift to its child by \(2(j-1)\) units. If they are odd each adjacent pair \(2j-1,2j+1\) forces the second test on that same edge. Thus a block of at least \(m-1\) specified levels must follow a unique choice each time. For any fixed block, power and test the probability is at most \(2^{1-m}\). Only \(O(L)\) powers are possible by polynomial pricing, and \(h=O(B)\). Thus with probability tending to one **no** such progression has more than \(Q'\) terms for a sufficiently large absolute \(C_3\). This property may be imposed together with the preceding typical-row bound, decreasing the final positive proportion if necessary.

For (10) the two available intervals directly give the strengthened bound, since every interval yields a progression of step two with at least half its cardinality. In (11),(12) change \(\lceil10Q'+10\rceil\) cheap independent events. A pair of changes by one can be used together as a change by two, and all individual changes by two are already usable. Thus the resulting window has a progression of step two with more than \(Q'\) terms. These moves are simultaneous and the same endpoint budgets hold with \(Q'\). The large-event payments were independent of the original Q. This proves the improvements. For example when \(h\gtrsim B/L^2\) and \(M^2 L=o(h)\), every prefix of cost at most \(\rho h\) has only \(O(L^3)\) nonplain moves, and in the witness for (12) one obtains a consecutive plain chain of length \(\Omega(h/L^3)\).

An additional form, sometimes useful for cheap packets, is that even offsets have **no** arithmetic progression of more than \(Q'\) terms at any positive spacing. The indicated levels for the first test can be any fixed arithmetic progression, with at most \(O(h^2)\) possible starts and spacings. The same union bound works after increasing \(C_3\). For odd offsets the argument above requires paired costs, such as the adjacent terms of a step-two progression. It does not exclude one single odd residue class modulo four.
