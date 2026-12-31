# Independent activation on three matched short intervals in any tour

31 December 2026 UTC. Written finite argument. The connecting step is local and works through earlier changes in arbitrary order. The range of prices can begin far from the old cost, and the signs in the identity are used only to compute a divisor. Only a single passage of a tripod is ever used at once.

## 1. Data and claim

Use a genuine reference cycle of length \(D+r\) with D dyadic and \(r\to\infty\), in a finite simple graph avoiding dyadic cycles. Protect a path segment of that cycle as a reserve, with eight consecutive prices beginning at its chosen price. Every reserve realization is disjoint from the remainder except for its two ends. It is disjoint from all the following supports. As in [short switch rank §3](short_switch_rank.md#3-from-a-physical-mesh-to-the-placement), the [bounded reserve](exterior_reserve.md) and [physical mesh](physical_mesh.md) provide this arrangement at \(r\asymp n^{1-1/100000}\) in the given near-linear circumference setting. Use eight terms in that construction.

A support has three disjoint directed subintervals A,B,C on the cycle off the reserve. Orient these independently. Their lengths are at most \(B_0\), where \(B_0\to\infty,\ B_0^2=o(r)\). There are eleven marked columns. The tips in each interval are in the same increasing column order. In each column, for each of the letter choices AB, AC, BC, there is a true path joining the two specified tips, with no other cycle visit, of length \(p_j^L\) in column j and mode L. Different columns are disjoint, including tips. Every one of these prices is less than the minimum distance between successive column tips on any of the three intervals. Assume
\[
                         \gcd(2p_6^{AB},2p_6^{AC},2p_6^{BC})
                                           \ \mid\ 8 .          \tag{1}
\]
An ordinary tripod with at least one unit or two-edge arm at column 6 suffices, since the three doubled prices combine with signs to give four times the corresponding leg cost. The other columns may use arbitrary positive integral prices. Different supports are mutually vertex-disjoint including all three cycle intervals. The prescribed paths can be used in the stated replacements, even with all other unused edges ignored.

**Claim.** There are \(O(r)\) such disjoint supports. In particular no power of \(B_0\) is charged per support. The eight terms of the exterior are only for a bounded terminal correction. With unit instead of unit-or-two in the tripod example, four suffice by replacing 8 by 4 throughout.

## 2. Cap operations

A cap of letter L at columns \(i<j\) deletes the two L intervals between these columns, keeping the new connecting paths of letter L at i and at j. It leaves the third lane unchanged. We use a list of such operations, each occupying a strictly later column interval than the preceding one. The physical saving from an operation is
\[
         S^L_{ij}=x^{L_1}_j-x^{L_1}_i+x^{L_2}_j-x^{L_2}_i
                                -p^L_i-p^L_j ,
\]
where \(x^A,x^B,x^C\) are the oriented path coordinates. Each saving is positive by the separation assumption. No price is credited for a possible traversal of a third contact, which the paths explicitly avoid.

A nonempty word of these letters with successive letters different leaves **three disjoint passages** and no closed circuit internally. It pairs the two first ends named by the first letter, the two last ends of the last letter, and joins the two remaining ends to one another. Indeed this is true for the first cap. At the next cap one of the two new initial contacts was on the last-end pair and the other on the through passage of the old pattern. Joining these therefore gives a longer through passage using the old pair, with no closed component. The outgoing contacts are then paired by the new last cap. All three rails between operations are present, even when an operation occupies only a portion of one designated range of columns.

Consider the current simple cycle before this support is changed, allowing any earlier supports to have changed it. All three unused intervals remain intact. In the cycle orientation, at least two agree with their specified direction or at least two disagree. Use those two as the letter f. A single f cap preserves one cycle by reversing the intervening portion between the two cuts in cyclic order. Thus by the preceding pairing rule, **every** word with first and last letter f, consecutive letters distinct, gives the same connected outcome as regards its six external ports. This concerns the full pairing and the absence of internal circuits. It permits all such choices to stay live together, even as other supports are used.

## 3. The price choices at that same pairing

Keep an f cap at \((1,2)\) and at \((10,11)\). For each \(L\in\{AB,AC,BC\}\) let K and M be the two other letters, in either order.

* Use a K cap at \((3,4)\) unless \(K=f\); in that case omit it.
* Use an M cap at \((8,9)\) unless \(M=f\); in that case omit it.
* In the middle either do nothing, or use a cap L on any two of columns 5,6,7.

The two effective neighboring letters at the middle are K and M, different from one another and from L, also when a guard is omitted. The rule of §2 therefore applies to every one of these options. Let U be the list of available total savings on this support. It is contained in \([1,3B_0]\), as the skipped portions in any lane are disjoint. For each L the differences in U include \(S^L_{56},S^L_{67},S^L_{57}\), by comparison to the option with no middle operation using those same guards. The identity
\[
                   S^L_{57}-S^L_{56}-S^L_{67}=2p^L_6
\]
then shows that U is nonconstant and its difference gcd divides eight. These are separate positive path choices, not signed substitutions on a tour. At the other supports the selected f can be different, according to the orientations when first met.

## 4. An integer reserve on activated supports

Suppose there are at least \(2r\) supports. Activate them in any order, keeping all §3 alternatives on each, initially until the sum of the individual maxima first reaches \(r/2\). The overshoot is at most \(3B_0\). The number already activated is at least \(r/(6B_0)\). At least \(r/(24B_0)\) have one common difference gcd \(g\in\{1,2,4,8\}\). Keep the whole saving sums of that class live, fixing the other activated choices arbitrarily. If the summed diameter of the class is W and its summed excess cardinality is k, primitive interpolation after normalization costs at most \(36 B_0 W/k\) from either end by [uneven sumsets](uneven_sumsets.md#an-uneven-sumset-test). Here \(W\ge k\ge r/(24B_0)\gg B_0\) with diverging ratio, so the class supplies an arithmetic progression of step g and width at least \(W/2\gg B_0\) in the same external pairing. All costs so far are below r.

Now continue activating, fixing just one saving at each new support. Maintain the old progression translated by the new costs. Its last entry increases by at least one and at most \(3B_0\) per step, and eventually exceeds \(r+7\) because at least \(3r/2\) supports remained at the first stop. At its first such crossing the progression must meet \([r,r+7]\), since its step is at most eight and its width exceeds \(3B_0+8\). For a saving \(r+j\) there use the exterior reserve at cost \(\ell+j\), giving an actual cycle of length D. This contradiction proves §1.

All earlier alternatives retained their pairing at later activations. Thus determining f only when a support is reached introduces no compatibility assumption. [Finite checks](check_three_lane_reserve.py) and [receipt](check_three_lane_reserve.txt) verify the cap patterns and the arithmetic identities separately.

## 5. Tripods spread over three different bins

Here is an application to **arbitrary order**. Take \(B\to\infty\) with \(\log n= B^{o(1)}\), \(B^2=o(r)\), and \(r\le n/B^2\), where n bounds the order of the entire graph. Divide P into disjoint consecutive bins on B sites, with a possible shorter last bin. Take vertex-disjoint tripods meeting P only at their three tips, disjoint from the exterior reserve. At each tripod assume all pair lengths are at most \(q=B^{o(1)}\), some arm has length one or two, and the three tips are in **three distinct bins**. Then the total number is
\[
                                    O(n B^{-.00005}).            \tag{2}
\]
The three-bin condition is substantive. No claim about two close tips is made here. The bound holds also for \(q\le B^{.001}\) at sufficiently large B. The separate direction-dependent price controls in the checker concern an earlier auxiliary calculation, omitted from this proof.

Use [the two-thin-pairs estimate](TwoThinPairs.md#1-saving-with-one-unrestricted-pair) as follows. Count the multiplicity of any unordered pair of bins by the number of records containing it. Call a bin pair heavy at multiplicity above \(B^{.95}\). Records using at most one heavy pair meet that theorem's hypothesis with \(h=B^{.95},\ z=B^{.05}\), since their other two pairs are both thin. The signed expression at a short-arm tripod equals twice that arm, a nonzero power; all other contacts and interiors satisfy the required disjointness, and \(\log_2(2B)\le z^{.0001}\) eventually. Thus these records alone satisfy (2). The bin count is \(O(n/B)\) whenever any three-bin record exists. This calculation does not claim that any individual pair price must be a power.

For the other records there are at most \(O((n/B)B^{.1})\) possible triples of bins: choose a bin at which two heavy pairs meet and two of its at most \(2 B^{.05}\) heavy neighbors. Triples with fewer than \(B^{1/2}\) records cost \(O(n B^{-.4})\). On each surviving triple we can find eleven columns as in §§1–3. Indeed greedily keep a sublist with spacings above q on every rail, losing a factor at most \(6q+3\). Sort by the first rail and apply the elementary monotone subsequence theorem twice, reversing the other rails when necessary. Once a triple supplies a group of eleven, discard all records touching its three bins, a loss of at most \(3B\) records per group. These groups are disjoint including the three cycle subintervals. Apply §§1–4 with \(B_0=B\): at most \(O(rB)\) records are charged in this final step. This proves (2).
