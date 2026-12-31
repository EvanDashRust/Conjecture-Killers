# Transferring a logical mesh bound to all raw minima and physical gaps

31 December 2026 UTC. A bounded-rank argument and a reflection on one genuinely branching descent. A bound on full binary height or actual graph order is **not** required. The rank below is numerical. Every use of a price to close a forbidden cycle is on two actual branches of one parallel split.

## 1. Statement

In a genuine ordinary derivation strictly below the one-defect minimum N, let M be the maximum opened marker-free logical circumference, raised to three, and let w be the width of the longest consecutive physical interval in the starting raw's terminal menu, raised to one. Define J to be the maximum internal gap between consecutive **logical** path lengths between marker ends in any of the rigid openings after omission of the marker, with zero for an empty list of gaps. Take fixed \(\eta>0\).

Uniformly over every raw occurrence and every whole slot in this derivation, its physical terminal minimum and largest internal gap between consecutive physical prices are at most
\[
                       O_\eta(w+M^{1/2+\eta}+J).               \tag{1}
\]
The same bound applies to the excess of the actual minimum of a single logical terminal template over its number of logical steps. This is a transfer, so any upper bound on J may be inserted. In particular a fixed power saving on J at \(w\le M^{1-\epsilon}\) gives a fixed power saving on physical gaps **and** minima, not just a stretched-logarithmic saving for the minima. All scales in the proof are those of the original derivation.

Set \(H=w+M^{1/2+\eta}+J\). We may take \(M\to\infty\), \(w\le M\), \(0<\eta<1/2\); the other regimes for minima and gaps follow from [linear minimum pricing and switching](cardinality_prices.md#1-statement). For the single-template assertion when w is large, the list estimate below bounds all but constantly many terms by \(O(w)\) in total, while the other minima are \(O(M)\) each.

At the opening of every raw there is a logical terminal template with \(O_\eta(H)\) steps, even when one specified slot is forbidden. For a parallel split take the other branch. At a rigid opening deletion of the marker and at most one other edge preserves connectivity by 3-edge-connectivity. The terminal test has at most four damaged stars, true width bounded by w and the [near-quadratic distance bound](nearly_quadratic_sparse_stars.md#1-statement) applies. The logical path and price bounds needed there are [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw) and [circuit pricing](nearly_linear_prices.md). Every actual raw maximum is polynomial in M, even at the root, since each individual logical terminal path uses at most \(O(M)\) slots of polynomially bounded maxima.


## 2. Numerical rank and the budget at an unresolved rank

Fix a sufficiently small absolute \(\beta>0\) from [ordinary term counting](cardinality_prices.md#2-uniform-data-including-at-a-turn). A term is an ordinary raw menu or the menu of a turn on a nonsingleton shore of a genuine incompatible three-edge split. Each has a unit difference and \(|A|-1\ge\beta\max A\), at bounded sizes as well. These conclusions concern physical menus. A sufficiently small constant works for both kinds of term.

Fix the common w. Call an integer set heavy for this calculation if it is finite, has positive minimum, a unit difference and \(|A|-1\ge\beta\max A\) and has \(\max A>w\). For any nonempty finite integer set U, let \(\rho(U)\) be the greatest number of these heavy sets whose sum after some translation is contained in U. Allow zero sets in the sense of an empty sum, and count repeated factors with multiplicity. This number is finite since diameters add. It is monotone under translated containment and superadditive for independent sums. It concerns only sets of integers.

Each raw menu has width at most w by translation into the starting menu. The [independent list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) therefore gives
\[
                        \rho(A)\le C_\beta                      \tag{2}
\]
for every raw menu A. Indeed the list estimate uses just translated containment, linear cardinality and a unit pair in each summand, and bounds the number of maxima greater than w by an absolute constant at fixed \(\beta\). It also bounds the summed maxima of all terms of maximum at most w on **any one** such list by \(O(w)\). We can use (2) on a raw and all its descendants even if there is no simultaneous occurrence of two descendants in different alternatives.

We prove by induction on \(r\le C_\beta\) that all raws of rank at most r have minimum \(O_{\eta,r}(H)\). At rank zero the raw's own maximum is at most w. In a contrary sequence for rank r let a be the greatest minimum of any raw of rank at most r in the derivation. Thus
\[
                H=o(a),\qquad
    \text{every raw of rank less than r has minimum }O(H).       \tag{3}
\]
A raw of rank at most r has only descendants of rank at most r. Among the immediate raw terms on any logical terminal template of that raw, at most **one** can have rank r. Indeed two such factors would give rank at least \(2r>r\) in the parent by the independence on that template. The other immediate terms have **summed minima \(O(H)\)**: at most boundedly many have maximum above w, and the rest cost \(O(w)\) together. Their number is \(O(w+1)\). In a template with j logical steps the fixed units cost at most j plus the number of immediate raw terms, by the actual series convention. Each step contributes a positive physical traversal. Consequently the minimum on any such template lies in
\[
             [j,\ j+a+O(H)],                                    \tag{4}
\]
and in \([j,j+O(H)]\) when no rank-r term occurs. The coefficient of a is one.


Already at this stage, every raw of rank at most r has all internal gaps at most
\[
                              a+O(H).                           \tag{5}
\]
Use (4) and one template per attained logical length in increasing order. The difference, in absolute value, between the minima of successive templates is at most \(J+a+O(H)\). Other templates of the same length fit this bound too. At a dipole use logical length one for both choices. This connects all template minima by jumps of this size, without requiring the minima to be in that order. Inside any template its prices connect to its minimum by changing each raw term through the sorted list of its prices. Apply induction over actual occurrences, starting at the leaves, with the **same** bound \(a+C H\) throughout, increasing the absolute constant once for (4) and J. No two jumps are added to estimate a gap. The initial gap from zero is at most a by definition.

## 3. A complete tree without spending a rank

Consider a raw Y of rank at most r with minimum at least \(a/5\). By §1 and (4), a short template uses a rank-r child. Even after deleting its slot, a second short template must use another rank-r child. The two children are in different slots. They cannot be used together on any terminal route, since that would exceed r. At a rigid node they occupy the two other edges of a three-edge cut through the marker, by [the three-edge criterion](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Every terminal route uses exactly one of them. At a dipole this is automatic.

Use the actual binary expansion at these two children, retaining independently the other raw terms of the chosen slot, the genuine unit costs and any nonsingleton shore turns. These are exactly [the binary movements](deterministic_parallel.md#1-data). All terms outside the chosen child on this move have maximum at most w. Otherwise that term is heavy, so its addition to the chosen child's rank already exceeds r. The same argument applies to either child. No restriction is placed on maximum prices inside an unchosen side beyond what this calculation tests.

Fix a single allowed move cost for each edge of the branching tree. It may for instance be the maximum. On any descending path, the sum of the maxima of **all** the other terms on these moves is \(O(w)\): their full independent sum translates into the price set of the starting raw on this descent, and each of these maxima is at most w. A movement with no such term is a plain parallel step of cost two. At any other step let V be the sum of these other maxima. The movement costs at most \(2+2V\). There are \(O(w)\) nonplain steps in all, and the total cost on them is \(O(w)\).

Begin at a raw of minimum a and let \(F_i\) be the cumulative chosen advance from this root to a vertex at depth i. On every path in the tree,
\[
                    F_i=2i+O(w).
\]
The raw at that site has minimum at least \(a-F_i\), since all its prices translated by \(F_i\) are available at the root. Thus construction is possible throughout
\[
                    k=\lfloor 3a/8\rfloor
\]
levels, with every vertex through that depth still of minimum at least \(a/5\), by (3). In particular this is a full binary tree on actual alternatives with one common scale, not a general upper bound on all binary heights.


## 4. One small reflection window suffices

Choose a fair child independently at each split. Translate the price set of each visited node by its own cumulative advance F to the root coordinate system. These sets are nested along a descent. With a fixed integer z count the steps where the chosen child still contains z in this system and its sibling does not. The probability of at least l such steps is at most \(2^{-l}\). At a step admitting only one successful child that choice has probability one half; failing it loses z forever. This is the [forced-direction test](binary_midpoints.md#2-two-entropy-estimates-on-the-same-ray). There are at most polynomially many z in the root range. Fix a ray on which no z is counted more than \(O(\log(2M))\) times.

Let Y be the full **untranslated** menu at depth k of this ray and \(p=\max Y\). Its minimum is between \(a/5\) and a. The [physical detour theorem](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) for two low sites yields
\[
                              p/a\longrightarrow\infty .         \tag{6}
\]
By [linear consecutive starts](linear_consecutive.md) there are \(\Omega(p)\) different integers y with \([y,y+39]\subset Y\). These are starts of bounded runs, not one run of unbounded width. Disregard the last \(4a\) positions, negligible by (6), and partition the remaining range into intervals of length at most \(a/50\). For one interval \([u,u+a/50]\), with \(u\le p-4a\), there are \(\Omega(a)\) such starts there.

Choose D the largest power of two at most \(u+p+4a/3\), and set \(b=D-u\). Then
\[
                 b>(p-u)/2+2a/3,\qquad b\le p+4a/3 .
\]
Take x the largest element of Y at most \(b-a/8\). It exists since \(p-u\ge4a\) and the minimum is at most a. We have
\[
                          a/8\le b-x\le4a/3 .
\]
Indeed if \(x=p\) this follows at once. Otherwise (5) gives the upper bound \(a/8+a+O(H)<4a/3\).

For each of the chosen starts y, use the interval
\[
                          [D-x-y-39,\ D-x-y].
\]
It lies in \([a/12,\,4a/3]\) eventually. The ordered values
\[
             t_j=2(F_k-F_j),\quad j=k,k-1,\ldots,0
\]
go from zero to \(3a/2+O(w+1)\), with each increment four on a plain step. The increments belonging to nonplain steps have total \(O(w)\), with \(O(w)\) such steps. At most \(O(w)\) starts have intervals meeting one of the closed nonplain increments, by their distinct integer origins and the fixed length 39. Each remaining interval contains some \(t_j\) for which the chosen edge at j is plain. A fixed j belongs to the tests of at most 40 starts. We thus have \(\Omega(a)\) distinct such j, with a price \(y'\in[y,y+39]\) at each satisfying
\[
                        x+y'+2(F_k-F_j)=D.                      \tag{7}
\]


At each such fork the chosen branch offers both \(x+F_k-F_j\) and \(y'+F_k-F_j\). If the sibling's translated menu contained \(z=F_k+x\), its branch too could realize \(x+F_k-F_j\) with its fixed movement. The two parallel alternatives would close a simple physical cycle of length D by (7). Hence the single integer z has been counted \(\Omega(a)\) times, contradicting the chosen ray and \(\log(2M)=o(a)\). There is never a test using two traversals inside the same alternative.

This contradicts (3), proving the induction on r. The absolute bound (2) completes the estimate for all raw minima. For a template expose its immediate terms once more: there are only boundedly many maxima above w, and the total maximum of all other terms is \(O(w)\). The joining unit count as in (4) gives \(j+O(H)\) for the minimum. The same argument on a single whole slot gives minimum \(O(H)\). The template comparison and the induction over actual occurrences giving (5) now use \(O(H)\) directly. Serial addition transfers the internal gap bound to each whole slot. This proves (1).

## 5. Quantitative consequence

Assuming the [finite strip partition](quantitative_strip_partition.md#1-result), take \(0<\epsilon<1/8\) fixed and \(w\le M^{1-\epsilon}\). The logical gap term is at most \(\lceil M^{1-\epsilon/10^6}\rceil\) by that result. Thus, uniformly over every individual raw occurrence and slot,
\[
             \text{minimum}+\text{largest internal gap}
                         = O_\epsilon(M^{1-\epsilon/10^6}).
\]
The logical-to-physical excess in the minimum of every terminal template obeys the same bound. This conclusion is conditional on the cited written proofs. It does not assert comparable width at each price scale or any absolute upper bound for M.


[Finite controls](check_rank_transfer_mesh.py) and [receipt](check_rank_transfer_mesh.txt) test 600 numerical reflection windows, yielding 24,528 distinct forcing positions across them, and 16,800 tail inequalities on small branching examples. They check rounding and the forced-choice count, not the analytic inputs, the actual graph constraints or the transfer theorem.
