# The short-ring reductions for mixed H7A/H15 networks

Assume the H7A poles have been gauged to trivial labels or one twisted edge and the H15 poles to trivial labels or their central edge 56. The sheet group is finite abelian. An active pole means a twisted H7A. The ports are 0,1,2. Use the exact two input edge lists at the beginning of verify_mixed_local_rings.py.

At an ordinary H7A, the charged path lengths, including the outgoing connector, are [3,7] when the turn uses port 0 and [4,7] otherwise. At H15, the 0–1 turn is special and admits the full balanced interval [6,14]. Its other turns admit [4,8]. Balanced means that within the chosen path family the voltage at any vertex, starting from the entering sheet, is fixed independently of the path. The vertex potential for the special turn is the indicator of the bits of 21842, with edge 56 oriented 5→6, and the other turns use the zero potential. A joining path in a barbell can use any one simple route, yielding the larger H15 upper bound 15 for all three turn types.

## Simple quotient rings containing exactly one active pole

For ring length h and number k of special turns at the remaining h−1 neutral poles, the outer path between the ring ports of the active H7A has a fixed voltage w and an integer length chosen throughout [4(h−1)+2k+1,7(h−1)+7k+1]. This conservative interval uses only the common [4,7] interval at nonspecial poles. Its initial connector is charged separately. The tested pairs are h=3,7 and k≠1; h=4 and k>0; and all k at h=5,6.

For every local twist edge and port pair, except the cases specified below, a single theta with two arms inside H7A and one arm using the outside path has the three length windows and the two distinct local voltages from h7_local_rings.md. The three standard abelian theta cases yield a simple dyadic. In two local instances at (h,k)=(6,3) the alternate proof uses the total extremal-length score. Each special pole contributes at least 2, each other neutral pole at least −1, and the single active pole at least −2 by the H7A path-family certificate. Thus the sum is nonnegative. A neutral pole's interval of width at least three fills the balanced active family's gaps of size at most four.

### The remaining (7,2) case

The outside length ranges throughout [29,57]. Let t be the nonidentity voltage on the directed active H7A edge after grounding all other H7A edges. A simple internal path traverses this edge at most once, so its coefficient of t is −1,0 or 1. In the three-arm tests exactly one arm contains the outside path. Any comparison between that arm and a local one can therefore succeed only when w=ct for c in {−2,−1,0,1,2}. Two local arms coincide in transport precisely when their coefficient difference times t vanishes. All relevant coefficient differences in these tests have absolute value at most four after substituting w=ct. Check separately exact orders 2,3,4 and all orders at least five, using literal integer comparisons for the last class. Also check the branch where w equals none of these five multiples. This partitions, with harmless overlap, all finite abelian voltages. No rank or exponent bound is imposed.

For every one of the 27 local cases and the 24 symbolic branches the verifier finds one of the following four witnesses.

1. The outer path and a local simple path have equal transport and form a simple dyadic.
2. The three transports in a selected theta are pairwise distinct and the six-arm tour is a simple dyadic.
3. When w=ct, an explicit path in the cyclic local H7A cover connects the outer endpoints with displacement c. The verifier requires distinct physical (vertex,sheet) pairs. For orders at least five it confines every used integer sheet to [−2,2], so unequal sheet integers stay distinct at every such order. Its length plus a suitable outer length is a power.
4. When w=ct, a literal potential and one edge f change the labels on the H7A-plus-outer core to ±t supported just on f. Circuits through f have available lengths including 6 and every integer from 32 through 60. The verifier deletes f and enumerates simple paths between its endpoints, charging [29,57] for a use of the outer path. For m=ord(t)≥2, take one such path in each of the m successive sheets, joining them by the twisted edges. This is simple, including if f is the virtual edge: the internally balanced outer paths at distinct entry sheets are disjoint. Using j high laps and m−j short laps gives all lengths in [6m+26j,6m+54j]. For j=1,...,m consecutive intervals overlap. Their union contains [6m+26,60m], an interval with upper end at least twice its lower end.

The recorded branch counts are 198, 332, 40 and 78 in the above order. The remaining local instances use 565 uniform thetas and two score inequalities.

## A neutral ring near an active H7A

Consider a simple ring of h neutral poles, joined through a path of d quotient edges to an active H7A. The path has neutral internal poles and meets the ring only at its chosen attachment vertex. The result holds for all type and port assignments at (h,d) equal to (3,1),(3,2),(4,1),(5,1).

First check whether the balanced path families around the ring already have per-lap spectrum [l,u] with u≥2l. If so a permutation cycle of any positive number of laps admits a simple dyadic. Otherwise try a fixed transport class at the attachment pole. At H7A its label is zero. At H15 prescribe the signed crossing number of edge 56 to be −1,0 or 1, as available. For each such class enumerate (i) ring routes between the two used ports and (ii) stems from the third port meeting the chosen ring route only at their end. The selected ring voltage remains the same throughout this class. For zero ring voltage, the certified one-lap ring lengths contain a dyadic. For nonzero voltage choose an active circuit and stem and form the barbell with this ring. Writing T for its active circuit length plus twice the stem length, and R for the charged local ring route plus twice its attachment stem length, the base barbell lengths are T+R+2+2I+S, where I is the intermediate connector-pole contribution and S the sum of all other ring-pole contributions. The two additional edges account for crossing the remaining connector both ways. The barbell transfer gives this length or twice it. The attachment paths do not need consistent prefix voltages across different candidate paths in this step: each final construction uses a single path, reused identically if the commutator traverses the ring twice.

### The only residual neutral-ring configuration

Exactly six assignments at (h,d)=(3,2) remain after these tests. The unique intermediate H15 uses the special 0–1 turn. All three ring poles are H7A using bad turns; the attachment route is between 1 and 2, and its stem begins at 0. The active edge is one of 05,06,34 and the entry port is 1 or 2. A two-lap barbell covers all six.

Let v denote the fixed voltage around the neutral triangle, whose single-lap lengths are [12,21]. If ord(v)=1 or 2 this ring lifts directly to a simple dyadic. Assume m=ord(v)≥3 and let t be the nonzero voltage of the active local circuit, measured in the sheet coordinates of the joining path. Choose the active circuit and stem with T=6. In the triangle take all three charged pole routes to have length 4. In its attachment pole take the ring route [1,3,4,2] and the stem [0,5,1], of length two. Give the intermediate H15 route charged length 14. The doubled triangle then gives base length

    6 + 2 + 2·14 + 2·2 + 2·12 = 64.

If t=±2v and t differs from ±v, orient the two-lap triangle path to cancel t, obtaining a simple 64-cycle. The two ring laps occupy different sheets because m≥3, including their three distinct junction visits. If t lies outside {0,±v,±2v}, use the commutator with two triangle laps in each triangle traversal. The junction sheets of its two triangle tracks lie in {0,v,2v} and its translate by t. These two sets are disjoint. The other joining-path and active-circuit checks are the same as for VoltageBarbell with second displacement 2v. Thus the cycle is simple and has length 128.

Finally, if t=±v, their orders coincide. Going around the active local central cut through m distinct sheets realizes all of [5m,7m], since each of 05,06,34 is in circuits of lengths 5,6,7. Going around the neutral triangle gives [12m,21m]. The intervals [10m,14m] and [12m,21m] overlap and cover [10m,21m], which contains a power of two. In the first interval take half that power, obtained in the active circuit, and in the second use the triangle directly.

## Reproduction

Run the standard-library verifier with

    python verify_mixed_local_rings.py

It independently regenerates all simple paths from the displayed edge lists, checks actual balanced and unbalanced lengths, validates the local cases, and saves the exceptional torsion witnesses in mixed_local_short_rings.json. The earlier bundle h7_local_rings_kernel.zip contains the generic kernel-checked Mathlib simple-cycle transfers for the barbell and theta. The complete mixed finite case analysis is independently kernel-checked in H7MixedLocalRings.lean after compiling H7LocalRings.lean from that earlier bundle. It checks every symbolic voltage branch, all raw paths, the coedge gauge and winding sets, and all 105×162 neutral path configurations. Run check_h7_ring_lean.py PATH_TO_PINNED_MATHLIB H7LocalRings H7MixedLocalRings after unpacking both archives.
