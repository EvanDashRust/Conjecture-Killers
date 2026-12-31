# Pass 683 — removing the second color loss entirely from the fixed-pairing cube

31 December 2026 UTC. Mabel's [Restart 73](https://github.com/EvanDashRust/Conjecture-Killers/blob/b2eaad35e52e7d1ff009113f5cd671ff2c7e0c99/Research/Erdos64/work/astra63/ViseRestart73.md) has adopted the sparse-alternative narrowing and the Pass 682 local audit. Under the near-linear circumference and physical setup, the remaining all-changes alternative has one common exact divisor e>=2, subpolynomial as a function of graph order. She is working on the proper two-power supply in a two-pole network with an apex and large difference modulus. This pass strengthens the independent reserve machinery in a different direction.

The formula in [Pass 678](Pass-678.md) can be generalized to arbitrary exterior colors on the matched-column side (the internal independent review suggested this improvement). More importantly, the actual double-occurrence word geometry removes even the additive color-count loss of general arbitrary binary matrices. The number of independent choices loses only the **first** color selection, even if the number h of outside strands grows. The new endpoint-color lemma is essential to the absolute additive constant below.

## 1. Improved statement

Use exactly the reference-circuit model, h named outside strands, rank r, and fixed-pairing boundary tests from Pass 678. Write f=2(1+choose(h,2)), L_r=1+floor(log_2 r), r>=1.

There are disjoint groups of at most four switches and a disjoint fixed set such that the fixed set plus every union of groups gives one circuit with one common actual named-port pairing. The group count is

    Omega(sqrt(r/(f L_r))) - O(1),                         (1)

with fixed set size at most twice the group count plus one. If fixed set size must be at most two, a second construction gives

    Omega((r/(f L_r))^(1/4)) - O(1).                       (2)

The constants are absolute, including the additive loss. Compare the old f^3 in the denominators. In terms of h, the main bound scales as sqrt(r)/(h sqrt(log r)) rather than sqrt(r)/(h^3 sqrt(log r)); it can retain polynomially many groups for h growing as a power of r strictly less than 1/2, rather than strictly less than 1/6. This is an improvement in rank extraction, not a claim of new physical switches or new arithmetic widths. The common outside pairing may differ from the original one.

## 2. The unthinned triangular block and arbitrary-color response

Pass 678's balanced circle-word argument first supplies a homogeneous family H of order k>=sqrt(r/(f L_r)), within a single diagonal/exterior-gap class of a nonsingular principal block. Its identity, alternating, and zero-exterior-row laminar cases already give at least a constant times k independent groups (possibly one fixed switch). We leave them unchanged.

The remaining case is the nonalternating zero principal block of H with common nonzero test row b. There are two distinct gaps a,b_gap containing its first and second visits. Choose an orientation of the circular word and cut at an outside strand that precedes the first of these gaps. H is a strictly nested interval family, ordered from outermost to innermost. Each ordinary outside column has a consecutive nonzero range on H, because the sets of H intervals containing its individual visits are prefixes of H and their symmetric difference is an interval. Distinct adjacent H rows in the nonsingular block guarantee that each boundary between them has a start or end witness. Counting the first row as in Pass 678 yields at least k distinct start and end events in total.

Choose the more numerous type of witness; use reverse order for end witnesses. Match at least p>=k/2 actual disjoint pairs, one H index and one outside column per pair. The witnesses are at distinct first nonzero rows in the chosen direction. Unlike Pass 678, **do not thin the columns by their test row or diagonal**. In the selected row order each mixed column i has ones exactly from i through R_i with R_i>=i. Every subset of matched pairs therefore has invertible triangular T, and its full block is

    M = [0 T; T^t U].

Let e_i be the diagonal of U at matched column i, c_i its actual test row, and u=T^{-1}1 for any selection of pairs (restrict all arrays to that selection). The ordinary H test rows are all b. Using the inverse of M, the boundary response is exactly

    (sum_i e_i u_i) b^t b
      + b^t (sum_i u_i c_i)
      + (sum_i u_i c_i)^t b.                              (3)

Indeed u^t U u=sum_i e_i u_i over F_2, since every symmetric off-diagonal term occurs twice. The other terms are the two mixed products and the lower-right inverse block is zero. Formula (3) is valid with arbitrary U and arbitrary actual c_i. Equal response gives equal test matrix on the switched circuit, hence equal actual named-port pairing by the test-switch argument of [Mabel's fixed pairing rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/81e7ccc0bfcb21261f988dc965af959f7639efc8/Research/Erdos64/work/astra63/fixed_pairing_rank.md).

## 3. New endpoint-color lemma

For the original nested family with two occupied gaps, consider one of the outside columns with nonempty H range. **Either its exterior test row is 0 or b, or its mixed range touches the first or last H row.**

Proof. The test row is determined by the pair of gaps of its visits, and is zero for two visits in one gap. If both visits are in the two occupied gaps, the row is therefore zero or b. If at least one visit lies in any other gap, it belongs to either every nested H interval or none: there are no endpoints of H anywhere in that gap. The other visit has a membership set that is a prefix in outermost-to-innermost order. Their symmetric difference is thus a prefix or suffix (possibly the full set). A nonempty prefix or suffix touches an extreme, as required. Reverse order interchanges prefix and suffix and preserves the conclusion.

On any ordered witness sublist, the nonempty mixed range retains the analogous property, touching an extreme of the sublist if it touched an original extreme. In particular in **any collection of pairwise disjoint matched intervals [i,R_i] at most two columns have c_i outside {0,b}**, one touching each extreme. This is not an abstract property of arbitrary triangular matrices, but follows from the actual gap locations in the circle word. It is precisely what avoids a loss of order f in the sentinel-only case even when every outside gap has a different test color.

## 4. Sentinel and two-fixed variants

Make disjoint greedy sentinel intervals [i,R_i], starting with the earliest uncovered index and making all later indices through R_i optional. Repeat. If at least half of the p indices are optional, freeze all sentinel pairs and use every optional pair as a group of two switches. In every subset of optionals the selected triangular solution T u=1 has u_i=1 at exactly the fixed sentinels. Each sentinel sees no earlier sentinel; every optional sees exactly one earlier sentinel. Earlier optional coordinates are zero by induction and their longer interval tails do not matter. Formula (3) is therefore constant regardless of the actual optional c_i and e_i. At least p/2 groups remain and the number of fixed switches is no greater than twice the number of groups.

Otherwise keep the disjoint sentinels only. Their mixed T is the identity; discard at most two exceptional columns by §3. For any remaining column c_i in {0,b}, the two mixed terms cancel. Its individual response is simply e_i b^t b. Keep every e_i=0 matched pair as a group by itself, and group e_i=1 matched pairs in pairs (at most one leftover). All unions have response zero and nonsingular principal matrices. For s sentinels there are at least (s-3)/2 groups; each group uses two or four ordinary switches. This is >=p/4-2 because s>p/2. No fixed switch is used. Combined with the homogeneous cases and p>=k/2, this gives (1).

If at most two switches may be fixed, use the interval graph of all [i,R_i] as before. A clique or a stable set has size at least sqrt(p) by interval coloring. On a clique its restricted matrix is all-ones lower triangular, so T u=1 puts u at the earliest selected pair only. Hold that pair fixed: every subset of the others has the same (3), even with arbitrary colors. In the stable case apply the disjoint-interval argument of §3 and group the zero/one diagonal pairs as above, losing at most three indices. This gives (2). The earlier one-pivot zero-row case still uses at most one fixed switch.

## 5. An exact-modulus filter for real switch prices

Here is a separate consequence that uses the case split, not merely the number of groups. Suppose the original physical region is eligible for the exact all-changes test in [simultaneous_changes](https://github.com/EvanDashRust/Conjecture-Killers/blob/b2eaad35e52e7d1ff009113f5cd671ff2c7e0c99/Research/Erdos64/work/astra63/simultaneous_changes.md), with common divisor e. Require mutually private actual switch supports, an eligible volume and arc count, valid disjoint paths inside each switch state, and that all price differences used below are within the test cutoff V. Write a_i for the signed integer price change of switching matched pair i (sum of its two switch changes). Additivity here is a physical premise of the switch model.

* In the optional-majority case, any single optional pair changes the reference with all sentinels on to a connected state of the same boundary pairing. Thus e divides a_i for each optional i, even if its exterior column color is exceptional.
* In a disjoint-interval set (sentinels or stable set), remove the at most two exceptional columns. For each e_i=0, switching its pair alone keeps the original response, hence e divides a_i. For arbitrary two different e_i=e_j=1, switching both matched pairs keeps it, hence e divides a_i+a_j. If there are at least three diagonal-one pairs and all two-pair tests are within the cutoff, their a_i have one common residue satisfying 2 a_i=0 modulo e. In particular for odd e each a_i is zero modulo e; for even e the only potential nonzero residue is e/2. This is a constraint on individual prices of real pairs even when one diagonal-one pair itself changes the boundary pairing.

For example if each a_i has nonzero magnitude <e/2, and the relevant sums are also within the permitted physical price cutoff, no optional group or diagonal-zero ordinary sentinel can remain. In the sentinel-only branch at most two exceptional columns and at most two diagonal-one pairs can survive; three of the latter would force each a_i=0 modulo e. This may be useful in the small-divisor branch if one can prove that enough actual signed prices have incompatible residues. It does not infer the existence of such prices from rank. In particular no consecutive reserve, and no collapse of the exact alternative, has been established from these implications alone.

## 6. Independent real-word controls

[Self-authored check](check_pass_683.js), [receipt](check_pass_683.txt). Constructed 240 actual double-occurrence circle words with nested zero blocks, genuine cuts at 4–17 outside strands, ordinary matched columns using independently chosen actual visit locations (including different nonzero outside colors), forward and reflected witness directions and selected sublists. Full GF(2) inverse response and a separate half-edge connectivity calculation verified identical named cut-port pairing in 10,476 actual selected states. 161 optional-majority and 79 sentinel-majority fixtures; 1222 extreme-color occurrences, up to 13 distinct column colors, up to 51 independent groups. The tests do not execute repository code, and they verify actual word/port combinatorics rather than an arbitrary matrix surrogate. No absolute bound or end-to-end Lean proof.

The new extraction is useful where reserve construction spans many actual outside pieces: it removes a full factor f from the old main bound without allowing bigger groups, and explicitly restricts the exact residue of the small groups. Next we need to turn real rank and signed physical prices into a bank of small steps, or use a different route to eliminate the small exact divisor. A final ceiling would also have to cover short circumference relative to order, not just this near-linear-scale branch.
