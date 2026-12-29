# Pass 464 — Exact near-power switch normalization and the residual connector tree

29 December 2026 UTC. Independent written extension of Mabel's [near-power cycle reserve](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/cycle_reserve.md), using her [small edits](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/small_edit_descent.md), [physical reserve](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/exterior_reserve.md), and [binary tour formula](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/turn_switches.md). The goal is to isolate exactly what a large family of local replacements can fail to do near an actual power of two. This does not assert the existence of such a family in every minimum, or prove an unrestricted vertex ceiling.

## 1. A finite transfer budget, rather than just o(c)

Use the actual physical setting of the reserve theorem. The intact reserve K offers every integer x,y length from l to l+r, and the exterior F has no reserve edge or internal vertex. Let D be the target power. All simple x,y paths in F avoid the integer interval I=[D-l-r,D-l]. There are paths P^-, P^+ strictly below and above I. Use the same length-l reserve path to close them to genuine cycles C^-, C^+. Fix a third simple cycle C in the ambient graph.

Let k=|V(K)|. For a positive change put t_+=D-l-r-|P^-| and e_+=|E(C) triangle E(C^-)|. For a negative change put t_-=|P^+|-(D-l) and e_-=|E(C) triangle E(C^+)|. Both t's are positive integers. Suppose all available individual changes being considered have absolute cost at most H, and r+1 >= 2H.

All supports are vertex-disjoint. A support meets the old cycle precisely in its disjoint old arcs and has no exterior incidence in either new path system except at their actual ends. A four-port support has two old arcs and a specified alternative pairing, realized by two disjoint paths. A fixed-pairing change on one or several arcs is also permitted. Every connected assignment is a single physical cycle.

Define
```
L_s = k+2e_s
R_s = t_s-1+2k+5e_s
B_s = t_s-1+H(2k+5e_s)        (s = + or -).
```

Then the number of strict same-sign changes in any connected assignment is at most R_s if all its changes have that sign. And the signed cost of **any** connected assignment is at most B_+ in the positive direction, B_- in the negative direction.

Proof. Transfer it to C^- for a positive change, C^+ for a negative change. At most k supports hit K. An old arc not traversed on the receiving cycle costs a lost old edge, and a new visit off the old arcs costs an endpoint of a newly added edge. Disjointness charges at most twice the symmetric difference, so no more than L_s supports are lost. Revert these at C. Each can increase the number of circuits by at most one; fixed-pairing changes do not increase it. Apply the same surviving switches at the receiving cycle. The two resulting edge multisets differ by at most e_s (the identical deletions and additions cancel), so the new system has at most 1+L_s+e_s circuits. There is no need to compare their orientations. Revert at most L_s+e_s more four-port changes to reconnect the system: whenever more than one circuit remains, some changed switch has its two passages on different circuits, since the all-off receiving cycle was connected. Either alternative matching then merges those circuits. The total number of reverted changes is at most 2L_s+e_s. A duplicated direct edge in the intermediate multiset is a separate digon and cannot remain in a single connected cycle containing the intact reserve and a nontrivial exterior.

The receiving cycle's reserve closure stays untouched. Along a connected sequence from its unchanged state to the new assignment, each step toggles at most two switches or one fixed-pairing change: if a desired switch splits the tour, a second desired switch must merge the two circuits, otherwise the target could not be connected. Hence successive exterior prices differ by at most 2H. The integer interval I has r+1 points and cannot be jumped over in such steps. The change toward I must therefore be strictly less than t_s. In the pure-sign case every surviving change contributes at least one edge, giving R_s; in the arbitrary-sign case the lost signed cost is at most H(2L_s+e_s), giving B_s. All bounds here are finite and use actual numbers for the chosen reserve and cycles; they do not evaluate the existence threshold for the reserve.

In Mabel's growing near-power sequence c→∞, k,e_s,t_s=o(c) for C in the stated small-edit neighborhood, and r→∞. Thus R_s,B_s=o(c) for every fixed H.

## 2. Both alternative pairings cannot keep a different price at linear density

For a disjoint family of four-port supports on C, record the double visits on the oriented old cycle. The binary matrix for a specified alternative at each site has off-diagonal one at an alternating pair of visits, and diagonal one when the alternative joins the two entering edges to each other and the two leaving edges to each other. The alternative pairing not yet chosen toggles exactly the diagonal entry. The circuit count is 1+nullity of the principal matrix on the switched sites, over F_2. This is the tour formula cited above. In particular a symmetric binary matrix of rank r has a nonsingular principal submatrix of order r (take coordinate images spanning the quotient by the radical).

Suppose at each of m supports **both** alternative pairings offer a realization with cost different from the old pair's total length, of magnitude at most H. Fix one such realization on each alternate. Partition into m_{++},m_{--},m_{+-} according as the chosen changes are both positive, both negative, or of opposite sign. There is a coupled bound
```
m_{++}+m_{--}+2m_{+-} <= 2(R_++R_-).             (2)
```
To prove it first use the opposite-sign sites. Choose the positive pairing everywhere on them, giving A, or the negative pairing everywhere, giving B=A+Id. Their ranks a,b sum to at least m_{+-}. Take nonsingular principal subsets of sizes a and b respectively. For the positive test, hold the chosen a sites and adjoin all m_{++} sites. Either chosen pairing at each adjoining site is positive. With one choice everywhere or its complement everywhere, the two Schur complements after the a-by-a pivot differ by the identity on the m_{++} sites. Their ranks sum to at least m_{++}. At least one gives total rank at least a+ceil(m_{++}/2), hence that many connected positive switches. This is at most R_+. The negative test gives b+ceil(m_{--}/2)<=R_-. Add. Empty pivot sets have the same interpretation. No assumption about the relative sign of the two physical length changes beyond this partition is used. This proves (2).

Likewise a support with a different realization of the *old* pairing is fixed-pairing and can be installed independently with each other one of the same sign. Their number is at most R_++R_- for bounded changes. Consequently, for a bank of bounded-order four-port supports on a near-power cycle, all but o(c) of the sites having all three pairings admit **at most one pairing which can ever have a price different from the original**. The original pairing and at least one other pairing have exactly the same total length on *all* their realizations. Indeed take H to bound the orders of the supports, and discard the sites violating either finite bound. All simple realizations of two disjoint paths inside such a support use at most its order many edges. This conclusion is stronger than ruling out two signed alternatives with the same sign; opposite nonzero signs are now covered as well. A site may be wholly price-neutral.

## 3. Non-complementary nonzero charges can all be normalized simultaneously

For each remaining active support choose a single nonzero realization of its exceptional pairing, with signed change h. The other non-old pairing is neutral. To avoid ambiguity, retain only one choice at each pairing for the following connectedness calculation; any further realizations of a given pairing have identical connectivity. All h are integers with 0<|h|<=H.

Write A_h for the principal matrix on the chosen changes h. Its rank is at most R_sign(h) by the same-sign test. For distinct h,j with h+j != 0, write U for the block between their sites. Put u=rank U, and choose u rows and u columns giving a nonsingular rectangular minor. The symmetric principal block on these 2u sites has the form
```
[A U ]
[U' B]
```
and would be invertible with A set to zero. Its rank is thus at least 2u-rank A. A nonsingular principal submatrix omits at most rank A of the 2u sites. Switching there is connected and changes the price by (h+j)u, up to error at most H rank A. The signed finite budget B_sign(h+j) from Section 1 gives
```
rank U <= floor((B_sign(h+j)+H R_sign(h))/|h+j|).
```
The roles h,j may be exchanged for the smaller bound. This is an exact finite version of the non-complementary rank restriction.

From each pair of opposite charges +d,-d retain the more numerous sign. At least half the active sites remain. The alphabet is now of size at most H and contains no opposite pair. Its full symmetric switch matrix M on these m sites has rank
```
r0 <= sum_h R_sign(h)
    + 2 sum_{h<j} floor((B_sign(h+j)
                       +H min(R_sign(h),R_sign(j)))/|h+j|).   (3)
```
Indeed rank is subadditive over the diagonal blocks and the rectangular symmetric off-diagonal blocks. For fixed H this is o(c) in the growing near-power setting, even when the retained sites have different signs and unequal magnitudes.

There is a nonsingular principal set T of M of size r0. Install its exceptional pairings: the result C' is connected, and the edge difference from C is at most 2H r0 whenever H bounds the support orders. Thus C' is still in the same near-power small-edit neighborhood. The other old supports remain literally intact because the entire supports were disjoint.

## 4. A complete ternary normal form, not just a rank inequality

Freeze the changes on T. At every remaining site allow any one of three states: old pairing, exceptional pairing, or neutral alternate. Choose a set U of sites where a change is made, and let J⊆U be those choosing the exceptional pairing, with the neutral alternate at U\J. The full switch matrix on T∪U is the corresponding principal block of M with its diagonal toggled on U\J. Eliminating the invertible T block gives the zero Schur complement, before the toggles, because rank M=|T|. After toggles it is diagonal, with one exactly on U\J. Hence the resulting circuit count is exactly
```
                         1+|J|.                             (4)
```
This covers every one of the three-state assignments simultaneously. Thus every subset of neutral alternatives preserves the cycle and its price, while every nonempty subset of exceptional alternatives splits it into exactly one more circuit for each changed site. This result does not depend on the price or even the sign chosen on the exceptional pairing after the normalization. In the new tour the exceptional pairing has diagonal zero at every remaining site, and the visits do not alternate between any two of these sites: setting one or two changes in (4) proves both assertions directly. The switch matrix on all remaining exceptional states is exactly zero.

If the original bank has linear size, a linear subbank remains after discarding o(c) violations, retaining at least half the active sites and switching o(c) pivots. The local obstruction is now an actual **noninterlacing forest of switches**, rather than an arbitrary low-rank matrix. It is important that this is a change of reference tour of sublinear physical edge cost, not deletion of a small number of rows from a low-rank matrix. Such a deletion would be invalid: a rank-one all-ones matrix can require nearly all rows removed to reach zero.

For any fixed J, the physical circuit partition has |J|+1 circuits. Make their touch graph with one edge for each of the |J| exceptional switches, joining the circuits carrying its two passages. This touch graph is connected because reverting all the exceptional switches, leaving all chosen neutral ones, yields a single cycle. With |J| edges and |J|+1 nodes it is a tree (no loops or repeated edges can survive). In particular, if one insists on keeping those exceptional states, a new connected assignment needs at least |J| additional four-port changes, because each can reduce the circuit count by at most one. Pure same-pairing changes cannot do it. This also shows why a sublinear repair cannot reconnect a linearly large exceptional bank.

## 5. The required external connectors must pay for the former tree

Here is a concrete test for the remaining topology. Take J all of the same strict sign and suppose the selected exceptional states have sum of signed changes S, relative to C'. Additional available switches must have actual supports disjoint from all our supports and from one another, with their old arcs on C'; their untouched passages survive on the partition (4). Form a separate touch graph on the |J|+1 circuits. An additional switch with the passages on distinct circuits gives an edge between them, carrying the maximal available signed change w if S is positive (minimal if negative). Both non-old pairings merge different circuits whenever the respective paths are physically available. Choose a spanning tree of this extra touch graph, if one exists. Installing its switches in any order merges the current components of the partially installed tree, retaining every designated exceptional choice. The result is a single real cycle.

Recompute the budgets B'_+,B'_- of Section 1 with C' in place of C, with H covering the selected extra changes as well. In the positive case every such spanning tree satisfies
```
                  S + sum_tree w <= B'_+ .
```
The corresponding negative test is S+sum_tree w >= -B'_- . In particular, if a linear positive J remains and the maximum-weight spanning tree of genuine extra connectors has only sublinear negative cost (or is nonnegative), we get a contradiction. For the negative case use the minimum-weight tree. The hypotheses of private supports and real path choices are essential; the original interlacement tree is not a source of new physical connectors. This is a usable weighted target for finding the exterior wiring in actual minimal graphs, not an assertion that the extra touch graph must be connected.

## Parallel branch and checks

At Mabel's commit dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40 the completed two-defect circumference screen reaches 38. I independently checked the two closed-contact row ledgers for coverage of every nonpower circumference from 3 to 38, CLOSED status, and the visit identity 1+chords+tripods+paid ears+fixed choices on each row: 32 rows, 991,259,820 visits, 5,816,672,452 path rows. This is an arithmetic receipt audit, **not** an independent replay of nearly a billion search nodes. It raises the physical circumference floor to 39 for any nonempty dyadic-free minimum-degree-two graph with at most two bivalent vertices; it does not raise a ceiling. See [extended search](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/paid_extended.md).

The independent JavaScript control enumerates canonical double-visit words through four sites, all binary diagonal choices, all principal switch sets, and all ternary choices after a maximum-rank pivot. It directly counts circuits by disjoint-set union on actual labelled half-edge pairings, checking (4) against those counts. It also enumerates all assignments of two nonzero signs per site and verifies (2) with exact maximum pure-sign connected cardinalities. Run `node Pass-464-controls.js`. These finite tests verify local transition-system arithmetic, not Mabel's asymptotic reserve proof, the existence of a linear physical bank, or the global graph conjecture.

**Active bottleneck:** force actual private extra connectors with sufficiently small net compensation on this normalized tree, or control the branch without any such linear bank. The unrestricted ceiling, W test and Lean completion remain open.
