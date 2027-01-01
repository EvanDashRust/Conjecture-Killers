# Pass 755 — larger-period ancestor refinement, and a high-diversity exponential cap

1 January 2027 UTC. **OPEN.** Two further general radial statements. First, there is an elementary simultaneous refinement at any dyadic period: at least half the slots can be lowered one ancestor level on a controlled subinterval, with the exceptions forced to be isolated in a specific shift graph. When there are no such exceptions the refinement is particularly cheap; a line of order O(r²) is already impossible if full refinement can continue to the sphere. Second, a combinatorial representative theorem expands Pass 753's complete-gap method to every top periodic coloring with at least half as many distinct branches as its period. These are statements about actual paths, not enumeration of possible graph orders.

The entire argument below uses the physical tree of shortest parent arms, simple dyadic-cycle avoidance, and the elementary palette theorem of [Pass 753](Pass-753.md). No order comparison, degree cap, weighted expander theorem or density bound is required. The unrestricted radius-six residual and general radius growth problem remain open.

## 1. A general same-color shift refinement

As in [Pass 692](Pass-692.md), let P be a simple path in an exact distance-r sphere of a root, with consistent parent arms. At a common height h≥1 above the path, suppose its actual ancestor names are periodic modulo a power of two s on a consecutive interval of complete slots. We do not require these names to be distinct or their height to be the original lowest common ancestor. Let c_i, for \(0\le i<s\), be the height-h ancestor of residue i. Define D to be the least dyadic at least s and strictly greater than 2h. Put
$$
                       d=D-2h,\quad P_0=D/s,\quad
                   \pi(i)=i+d\pmod s .
$$
Then 0<d<D, P_0 is an integer power of two, and π is a permutation of the s residues. If s≤4r and h≤r, then also D≤4r.

For positions x and x+d in the actual same ancestor, the tree path would have length 2h if their **immediate lower names** differed. With the actual spine interval this gives the forbidden dyadic D. Thus the lower names agree. Similarly the shift d+D is a forbidden-cycle equality test since \(d+D+2h=2D\).

Call a residue participating if it has the same ancestor as either its π successor or its π predecessor (itself counts if π fixes it). Every participating residue's sequence of lower names is **D-periodic** after deleting at most d positions at each end of the current physical interval. To see this for a same-color outgoing edge, compare lower names at x and x+D using the common endpoint x+d+D and the two shift tests d,D+d. For an incoming same-color edge, use the common earlier endpoint x−d. Wherever x,x+D both lie in the trimmed interval, all actual indices used are available. Their same-color status at height h follows from s-periodicity and D divisible by s. This proves the exact periodic equality.

In particular if **every** residue participates, the entire next-level coloring is periodic modulo D, after trimming at most 2d physical positions. We did not use any branching density or degree information.

## 2. A three-block comparison for a mixed shift edge

Let \((i,j)\) be a directed edge j=π(i) with c_i≠c_j. These are distinct actual tree nodes at the same height h and hence incomparable. For each occurrence x of residue i consider its actual path segment from x to x+d, with endpoints in residues i,j. Give this segment the ordered pair of immediate lower names at its two ends. The price of every such segment is exactly d.

If two such records have disjoint actual spine intervals, their pairs must agree in at least one coordinate. Otherwise the two actual tree joins have lengths 2h each and disjoint interiors (their parents c_i,c_j are incomparable). The resulting simple real cycle has length
$$
                             2d+4h=2D.
$$
This is a forbidden dyadic, not a closed walk on the residue diagram.

We use the following elementary consequence. Consider three groups of L records each, where intervals of different groups are disjoint. Within a group the segments may overlap. If every group has both coordinate projections nonconstant, choose a pair of records differing in both coordinates in the first group (this exists by Pass 751's pair-family fact). The other two groups are then restricted to the two opposite crossed values. Since each has nonconstant projections, each contains both values. Taking opposite crossed values in the second and third groups contradicts the crossing condition. Hence in one group one coordinate is constant. This conclusion uses just three blocks and the same actual price d throughout, rather than a variable-price numerical circuit.

Let the current complete-slot interval have at least
$$
                            3L+3(P_0+1)                     \tag{1}
$$
slots. Select the three groups as consecutive runs of L starts at residue i, separated by gaps of \(P_0+1\) slots, keeping a final margin \(P_0+1\). Since d<D, an endpoint slot displacement is at most P_0, and the records of different groups have disjoint physical intervals. Both coordinates run through consecutive L slots of their respective residue (the endpoint range is a translate of the start range). The previous comparison gives a consecutive interval of L complete original slots on which either residue i or residue j has a single actual lower name.

Unlike the parity-sensitive half/quarter-period rules, this test applies to any dyadic period and any mixed edge of the specified shift. It does not promise a descent of both ancestor branches or of every residue carrying the descended color.

## 3. Simultaneous refinement: at most half the residue slots unresolved

Define
$$
 \mu=D+2P_0+2,\qquad
 F_0=L P_0+2\mu+2P_0,\qquad
 F_{\ell+1}=3F_\ell+3(P_0+1).
$$
If the original interval has at least \(F_s\) complete s-slots, we can make all of the comparisons below on a single common surviving interval.

Process every mixed directed edge of π, at most s edges. At stage t keep enough slots for the remaining stages' prescribed backward threshold. If one endpoint track is already constant at height h−1, no new comparison is needed. Otherwise apply §2 with the next smaller threshold and retain the resulting slot interval. Any previously established constancy is preserved during restriction. Every mixed directed edge therefore has at least one endpoint with a constant lower name, all on the same actual interval of at least \(F_0\) slots. No condition on the number of ancestor children or on uniqueness of a chosen constant endpoint is needed.

Propagate these constant lower names along each connected run of same-color π-edges in either direction, using the equality at displacement d from §1. Along such an edge the slot displacement has absolute value at most P_0, and along a simple chain of at most s edges the total slot displacement is at most sP_0=D. Trimming D slots from both ends therefore suffices to propagate through the whole run, with the same actual lower name. This argument also applies to an entire monochromatic permutation cycle.

On every remaining run of length at least two, even if no endpoint was constant, each residue participates in a same-color edge and has D-periodic lower names by §1. Trim the additional margin within μ and align the surviving interval to whole D-slots. The reserve \(L P_0+2\mu+2P_0\) guarantees at least L such complete slots. On them, every participating residue and every propagated constant residue has a fully specified actual lower ancestor for each refined residue modulo D. We need not assert that all of those lower names are different.

The only unresolved original residues are nonparticipating residues that never acquired a constant lower name. No two of them can be π-neighbors, since each mixed edge already had a constant endpoint. A permutation cycle has at most half of its vertices in such an independent set if its length is at least two, and a fixed point participates automatically. Thus
$$
                      \boxed{\#\text{unresolved residues}\le s/2.}       \tag{2}
$$
At least half the refined residue slots have been lowered to actual periodic ancestor names. Also every interval of d+1 consecutive physical positions contains a lowered position in the surviving interval: the two positions at separation d cannot both be unresolved. There is no assertion of an all-position periodic lower coloring unless the unresolved set is empty.

This is a **single-stage** finite ancestor-refinement theorem at any height. Starting with s≤4r, the output period D≤4r remains within the same linear band, and the number of slots needed for this partial refinement is at most e^{O(r)} times the target length, explicitly through the recurrence. It is not necessary to double the period repeatedly just to make this single refinement. We have not proved that the unresolved independent set will continue to shrink under successive heights; its lower names may be incompatible with the next shift, and the assigned heights would no longer all be equal. That is precisely the remaining mixed-height obstruction.

## 4. A quadratic path cap in the absence of isolated ancestor residues

One inexpensive branch of this refinement is worth isolating. Take D_*= first dyadic >2r, so D_*≤4r, and fix this period throughout. At height r the whole sphere path has one ancestor, and so its names are trivially periodic modulo D_*. At any height h>0 whose names are periodic with period D_*, let shift d_h=D_*−2h. If every residue participates in a same-color edge of this shift, §1 gives complete descent to periodic names at height h−1, trimming at most 2d_h<2D_* physical positions. The new period is still D_*; no alignment to a finer period is needed. The argument is applied to the retained consecutive physical interval, and residue means original coordinate modulo D_* throughout.

If this participation property holds at every step down to height zero, the path left at height zero is D_*-periodic in its actual vertices. A simple path cannot have two equal vertices D_* positions apart. Therefore
$$
       \boxed{|P|\le 2D_*r+D_*\le 8r^2+4r}                    \tag{3}
$$
for this full-participation branch. More generally a path longer than this must reach some positive height by the successive inexpensive descents at which a residue is **isolated**: both its predecessor and its successor under the actual dyadic shift have a different ancestor name. This is a concrete radial obstruction, not just a bound on the number of colors.

We cannot assume full participation in a minimum graph. In particular the unresolved independent set of §3 may be substantial. The resulting O(r²) bound is conditional on the described ancestry pattern, not a universal sphere-path bound or radius-volume estimate.

## 5. High-diversity colors automatically give a complete-gap palette

There is a separate way to apply the stronger [complete-gap palette theorem, Pass 753](Pass-753.md), even when s≥8 and the top period is not one of the two/four cases.

Let s≥8 be a power of two, and a periodic residue string have q≥s/2 distinct actual ancestor names, all at one height. Choose one representative residue for each name. The clockwise positive gaps g_1,...,g_q around this representative set sum to s. Recall that a gap list is complete if all integers in [0,s] are subset sums of its gaps. We claim one can choose the representatives with complete gaps.

First suppose q>s/2. Sort the gaps in increasing order. Incompleteness is equivalent to a gap exceeding one plus the sum of all preceding gaps (the usual elementary interval sum argument, starting with zero). If k preceding gaps have sum S≥k and the next gap is at least S+2, then
$$
       s\ge S+(q-k)(S+2)\ge2q+k(q-k-1)\ge2q.
$$
This is impossible for q>s/2. **Every** representative set then has a complete gap list.

For the equality case q=s/2≥4, the same inequality implies that an incomplete list must have k=0 or k=q−1 (the interior values give a strict positive term), with equality throughout. So it is either all gaps two, or one gap q+1 and all other gaps one. These two exceptional possibilities can be repaired by changing just one representative to another occurrence of its actual color.

* If the chosen residues have all gaps two, they are all of one parity. Take any unchosen residue and swap it for the chosen representative of its color. Removal merges two gaps of size two into a gap four. Insertion of the opposite-parity residue splits either that gap into one and three, or some other gap two into one and one. There remain nonunit gaps as well as a unit gap, and the nonunit gaps are not just a single gap q+1 (q≥4). The new list is neither exceptional list.
* Otherwise the chosen residues are one consecutive q-site block. If any unchosen residue has its representative strictly inside that block, replacing it creates a gap two within the block and splits the old long gap into two positive gaps whose sum is q+1. At least one of those is ≥3; a unit gap remains because q≥4. This is neither exceptional list. If all unchosen occurrences have their representatives at the block endpoints, choose an unchosen residue strictly inside the complementary block (possible as q≥4). Replace its endpoint representative. The remaining q−1 chosen residues form a consecutive block, and the added residue splits the exterior gap into two pieces both ≥2. Again there are unit gaps and at least two nonunit gaps.

The representative claim is proved with no restriction on the color multiplicities. Distinct selected names at a common positive height are automatically incomparable. Apply Pass 753 to the resulting complete palette of q≤s≤2r tracks. Its elementary explicit recurrence gives
$$
                   |P|\le \exp(O(r^2\log(2+r)))              \tag{4}
$$
when the initial ancestry period s≤2r visits at least s/2 distinct branches, up to discarding incomplete periods. For periods two and four, Passes 751–754 already give the stronger exp(O(r)) cap, and need no diversity guard. For a true top period provided by the ancestor-shift theorem, s is a power of two ≤2r, so (4) applies in particular to its high-diversity cases at larger periods.

The low-diversity case q<s/2 remains open to this improvement; the general written bound is Mabel's exp(O(r³)) from [radius_height](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_height.md). The argument does not silently assume more distinct ancestor branches can always be selected.

## 6. Next target and controls

The new isolated-residue obstruction, simultaneous lower-name refinement and complete transversal criterion together target the part of the earlier sphere proof that still required large tuple grouping counts. In the difficult low-diversity cases, repeated same-parent tracks take the inexpensive periodic step, while mixed edges force a constant endpoint on a long common interval. The next mathematical task is to exploit the unresolved independent residues across **mixed ancestor heights**, or to produce enough different lower names to trigger the complete palette bound. It is not legitimate to iterate §3 as a complete descent when unresolved residues remain, nor to treat positive-height joins between comparable ancestors as independent.

The deterministic [checker](check_pass_755.js) and [receipt](check_pass_755.txt) exercise 11,046 complete transversals (464 needing one swap), 277,974 same-color periodic equalities, 550,537 shift edges, 1,777 synthetic unresolved residues, and 30,000 three-block pair comparisons. These are synthetic partition/shift controls, not a graph-order census.

No universal volume growth or new numerical radius floor follows yet. The four unfinished five-position radius-six representatives and shorter rows remain open. No unrestricted proof, counterexample, or absolute ceiling is claimed.