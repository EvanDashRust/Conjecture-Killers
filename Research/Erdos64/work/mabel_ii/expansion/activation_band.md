# A fixed number of independent unit changes at every polynomial price

2 January 2027 UTC. A change of path can itself turn a repeated exterior vertex into a short approach on one of the old rails. We exploit the old contacts on the newly selected path. In particular we can use an ordinary link for the final departure even when the link has no choices of its own.

## 1. Result and dependencies

Let X be 2-connected, simple and dyadic-free of order \(n\le2N\), using the strict numerical one-defect comparison below N. Use the [localized input](shared_anchor_local.md) at each required fixed k, in particular [the private result](finite_private.md) on full occurrences and the bounded-slot marked theorem used there. Take a genuine simple m-edge path P, in any of the following tests.

1. Arbitrary fixed different endpoints.
2. Fixed ends of a specified edge, avoiding that edge.
3. A proper passage between the two different exterior sites of a full two-contact opening, with nonempty open part inside it.

Assume the [scale estimates](activation_screen.md#1-hypotheses-throughout-the-argument), in particular \(1+z+\tau_s=o(m)\) and wave and ambient bisection costs \(R,T=m^{o(1)}\). Then for every fixed \(k\ge1,\ 0<\eta<1/4\), for sufficiently large m there is a simple path in this same test with k independent unit changes in a single private two-contact network of bounded order, all priced inside
\[
                            \boxed{[m-\eta m,m+\eta m].}        \tag{1}
\]
The changes retain the two actual ends and the remainder of the path. For case 2 one may restore the original edge to obtain one simple cycle with all options. Case 3 allows any fixed external return missing the opening internally. No bound on degrees or on the ratio of the longest terminal price to m is assumed.

At bounded original low count z and \(m\ge n^a\), any fixed \(a>0\), these scale estimates follow from [all fixed powers](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) and [ambient bisection](metric_damage.md#4-application-to-damage) on their stated inputs. The [alternative crossing](restart_unweighted.md) is also sufficient. Take successively smaller fixed powers and diagonalize, including the logarithm in R. More generally the same works at subpower z. The quantitative route can use [forward spacing](expander_forward_spacing.md) with its additional hypotheses. The choice of k is fixed **before** the order threshold. We make no quantitative assertion on the cost of taking k large.

Suppose (1) fails on a sequence. Apply [the screen selection](activation_screen.md) and [the weight and reserve construction](activation_bins.md) under this denial. We give the rest of the argument in full to distinguish moving a pole from actually visiting it, and to check the opposite rail.

## 2. A departure with a reserve

In a selected fine bin use one of the [requests with a reserve](activation_bins.md#5-the-reserve-on-one-side-of-the-departure), with a primary link from a to h and the backup from b to h. Call their common rail A. Assume that a permitted path \(P'\) has price within \(\eta m/2\) of m and uses the primary link and continues from h through a along the original P to b, in one of its two path directions. The away direction from a is the kept direction specified at selection. Assume all the reserved open supports other than the primary miss \(P'\). The matched B tips are on the original opposite rail and can be missing from \(P'\). Suppose \(P'\) uses P edges in at most \(O_K(m^{2\delta})\) intervals and otherwise meets P only at \(O_K(m^{2\delta})\) additional sites.

Partition the original B portion into subintervals wholly unused by \(P'\) and subintervals followed consecutively, in either direction, by \(P'\). Single sites may be isolated. This takes only \(O_K(1+m^{2\delta})\) pieces, by cutting at ends of the used intervals and isolating additional visits. Two of the \(j=\lceil m^{6\delta}\rceil\) matched tips lie in a single such piece.

* If that piece is used, the old primary link followed by the A part from a to b has cost at most \(D+d\le2d\). This piece and the B interval are disjoint since the primary is otherwise off P and h is outside both rails. Use [the same-side landing test](shared_anchor_landing.md#1-two-pieces-on-the-new-path) with the backup and the two actual ears. This gives (1) regardless of the order and directions of the two pieces on \(P'\).
* If it is unused, replace the A portion **between the two tips** by their two active ears and the intervening unused B subinterval. This is a simple path with a loss at most d and an addition at most \(2R+d\). All the independent changes on the first ear survive. Again this gives (1).

Thus no such \(P'\) exists. In particular a terminal departure from a selected bin cannot lead to a position h within \(\eta m/3\) along P of that whole bin. Otherwise choose the primary and backup for the kept direction away from h. Use just the primary instead of the interval from a to h, keeping the rest of P. This gives exactly the path just excluded. This last test is made alone before any formal assignment of names. We do not use h twice on a simple path.

## 3. One set of collars

The following choice of constants suffices in [the multiset division](activation_bins.md#1-uniform-counts-and-order-of-choices). Increase K to \(K'=K+1\) for the possible appended step. Define
\[
 P_*=(K'+2)^2+1,\qquad F_*=100(K'+4)^3,\qquad
 C=10^5 F_*^{P_*},\qquad \gamma=2\delta,\qquad
          \alpha_i=100\gamma F_*^i\quad (0\le i\le P_*).
\]
In particular \(\alpha_{P_*}<\beta/10\). Use the weight coordinate \(\xi\) of [the construction](activation_bins.md#2-a-sparse-set-of-destinations-and-a-measure-on-positions), and
\[
                            B_0=m^{1-10\gamma}.
\]

Treat each end portion W of I as one root interval, even if it is a singleton. Use also a singleton root for every point of H in V. Thus the number q of directions into gaps between consecutive roots is \(O_\eta(1+m^\delta)\). A gap between two consecutive roots has a direction at either side. On the simplex \(\sum_i u_i=\rho m,\ u_i\ge0\), lay off a collar of that **physical coordinate length** from each root in its indicated direction, stopping at the other root if necessary. Let F consist of all root intervals and closed collars. Say the gap is saturated if its uncovered length in **\(\xi\)** is strictly less than \(100B_0\), counting zero for overlap. This is open by continuity.

Declare direction i available when \(u_i>0\) and either its gap is saturated or the following list exists. Require at least \(\lceil m^{1-2\gamma}\rceil\) tuples of a common length (at most \(K'\) steps), with the following data.

* The first coordinate lies within this collar, at \(\xi\)-distance greater than \(200B_0\) from both ends of the collar. Every later coordinate has \(\xi\)-distance greater than \(200B_0\) from F.
* Each step is a J edge or an appended step of [the fine-bin rule](activation_bins.md#3-many-nearby-ranks-in-both-coordinates). At the last coordinate we have a direct active request to a root or a reserved departure to an actual h in a root. Specify the destination root and the corresponding robust witness list for each tuple separately. Allow tuples with no steps.
* For each ordinal coordinate the number of tuples with that coordinate in an arbitrary \(\xi\)-interval of length l is at most \(10(K'+1)(l+2\max v+1)\), with v from the weight construction. Tuples may be indexed with repetitions. Count their multiplicities throughout.

This too is an open availability condition by strict margins. There is some available direction at every vector. If no positive direction faces a saturated gap, the positive collars have disjoint interiors and total physical length \(\rho m\). Their union contains at least \(\rho m/2\) integer sites of V. Use the [disjoint J paths](activation_bins.md#1-uniform-counts-and-order-of-choices) from those positions, at the final Z. Of at least cm paths, discard those visiting W or H or a true P end, at cost \(o(m)\). No remaining path can leave V by (1) of [the selection](activation_screen.md#4-the-shortest-interval-with-small-end-portions). Drop paths **ending** in an intermediate rank or at a discarded pointer, costing at most \(cm/20+o(m)\) by disjointness. At the last coordinate apply the pointer rule, appending a step if necessary. With no pointer use the surviving active offer of M, which ends in H or W. This supplies all the required types of terminal requests.

Before trimming, the total number of original coordinate visits to any interval of \(\xi\)-length l is at most \(l+2\max v+1\), by disjointness. The appended visits too have this bound by the definition of v. Drop paths with any visit within \(201B_0\) of an original root endpoint or collar endpoint. This loses only \(O_K(q(B_0+\max v+1))=o(m)\). There are no new visits inside W, as the appended coordinate always belongs to V. Trim every tuple to its **last** occurrence in F, retaining that position as the first coordinate of its suffix. This is a point inside a positive collar. The margins and the stated marginal bounds hold by the preceding total count. Pigeonhole the direction and the length of the suffix to prove availability.

The [open simplex covering lemma](activation_parity.md#4-simultaneous-choice-of-collars) now supplies one vector with every direction available. Merge roots across saturated gaps, taking the whole intervening interval. Their total physical length, including W, is at most
\[
                    |W|+\rho m+100qB_0=\rho m+o(m).
\]
At least one gap survives since \(|I|\ge\eta m\) and \(\rho=\eta/1000\). Enlarge merged roots on each exposed side by \(2w\) in \(\xi\) within I, keeping integer sites. This accommodates the allowed arrival shifts. Surviving collars still have lists with their original margins. Indeed a merged gap leaves at most \(100B_0\) uncovered in \(\xi\), so could contain no later coordinate of the original list. Every retained first coordinate is in its own unsaturated gap. Only these gap directions still require offers.

## 4. Making the choices in the weighted coordinate

We detail the adaptation of [the polynomial checkpoint calculation](activation_matching.md#4-scales-and-tuples). All distances in this section are in \(\xi\). For each tuple choose a scale pair
\[
                  S=m^{1-\alpha_i},\qquad E=m^{1-\alpha_{i+1}}
\]
with no coordinate separation in \((E,S]\). There are more pairs of scales than pairs of positions. We have
\[
                        \max v\ll w\ll E\ll S\ll B_0
\]
with each ratio tending to zero. Erase loops of the classes of positions within E, using the last occurrence of the current class and then advancing one original step to the next class until the end. The relation is transitive since \(2E<S\). The first position stays fixed by clearance and the last position is retained. Coordinates are now mutually more than S apart. Each retained step has an actual available offer from the current coordinate to within E of the next one, with both endpoints movable in their original fine bins as in [the robust requests](activation_bins.md#4-ordinary-steps-and-direct-active-requests). A P step could not have made this jump since its \(\xi\)-length is at most \(\max v\). All steps other than terminal requests can be treated as ordinary.

Pass to a most frequent scale pair and retained index pattern in each direction, keeping \(\gtrsim_K m^{1-2\gamma}\) tuples. Process directions one at a time. Avoid all earlier coordinate boxes enlarged by \(2m^{1-\alpha_0}\) on either side, losing only \(O_K(qm^{1-\alpha_0})=o(m^{1-2\gamma})\) tuples using the marginal bounds. For each retained index in succession keep a most frequent box of length at most \(S/100\) in an equal subdivision. There are \(O(m^{\alpha_i})\) choices at each index since the total \(\xi\)-length is \(O(m)\). At least \(m^{1-\lambda}\) tuples remain where \(\lambda=(K'+4)\alpha_i\). The boxes of distinct indices are at least \(0.98S\) apart by any retained tuple. They and earlier boxes can be enlarged by \(S/10\) at their own scales without meeting. Noninitial boxes with this allowance are outside F and the merged roots.

Write the retained indices as \(0,\ldots,t\) and put \(d_1=S/100,\ d_{j+1}=m^{-2\lambda}d_j\) through j=t. Then \(E=o(d_{t+1})\). Form nested lists backwards starting with the remaining list at \(t+1\). To enter list j, \(j=t,\ldots,1\), require on either side of the jth coordinate at least
\[
                     10^5(K'+1)2^{K'}d_{j+1}
\]
tuples of list \(j+1\) with that coordinate at distance in \([10E,d_j]\). In cells of length \(d_j\) only the first or last \(O_K(d_{j+1})\) ranks by that coordinate can fail. Indeed at distance less than \(10E\) the marginal bound costs \(O_K(E+\max v+1)=o(d_{j+1})\), even with ties. Each pruning loses at most \(O_K((m/d_j)d_{j+1})=O_K(m^{1-2\lambda})\). So list 1 is nonempty, including the case \(t=0\) when no pruning is needed.

Take a tuple of list 1 for the initial departure. Unless it is terminal, send it to a new checkpoint at its next coordinate. At each depth j use the two sides just supplied by list \(j+1\), continuing to the next coordinate of the chosen tuples or making the final request at \(j=t\). Choose the new checkpoints at depth \(j+1\) mutually more than \(10d_{j+1}\) apart. In fact each of at most \(2^{K'}\) previous choices forbids at most \(10(K'+1)(20d_{j+1}+2\max v+1)\) candidates by the next marginal. All departures have their full fine bins available since \(w=o(E)\). Give every nonroot a joining interval of radius \(2E\), large enough for its incoming error \(E+w\), with departures on its two sides at distances from \(10E-w\) to \(d_j+w\). At roots use their previously enlarged joining intervals.

This constructs \(O_K(q)\) names. Every alternative has a different name from its origin. A terminal alternative from a nonroot points to a root, and an ordinary offer increases depth by one. For a terminal alternative from a root back to that same root the whole departure bin would be within \(2\rho m+o(m)\) of the proposed arrival. The direct active case contradicts its original span. The reserved case was excluded in §2. Thus the alternative names are valid. Each root collar fits between its root and every new name by the clearance and box construction. The middle of every segment between consecutive names remains available, with the entire two departure bins in order and separated. At a root pair this uses the unsaturated remaining length at least \(100B_0\) in \(\xi\).

## 5. Lift once, then use the reserve

Apply [the endpoint parity lemma](../../astra63/gap_parity.md#1-permuting-endpoint-assignments) to these names in order, with each segment end allowed its own name or its alternative. Some nonidentity assignment gives a single spanning path with the same extreme names. The changes of name are balanced since all degrees are preserved. Some terminal request must be selected, since otherwise every change strictly increases depth.

Realize all selected requests with disjoint open supports by [the reserve calculation](activation_bins.md#5-the-reserve-on-one-side-of-the-departure), including the backup and unused matched ears at each selected reserved departure. Use just the primary in the initial path. Retain the middle of every segment, altering its ends according to the assignment. At an unchanged incidence keep P up to the boundary of the joining interval of its name. Join the two actual arrivals within each interval, or join to the true extreme of I at an extreme name. This includes a trivial join when they coincide. Restore P outside I. All links are otherwise off P. All departure bins are free, and from a primary departure the entire part of its bin on the kept side is followed, since no other site requested for the lift occurs there. Thus the result \(P'\) is a single simple path, with the original endpoints and allowed edges, using P in \(O_K(1+q)\) intervals and additional contacts. Neither a closing marker nor an extra contact with the exterior of a proper test was introduced.

The summed physical loss inside joining intervals at roots is at most \(\rho m+o(m)\). The root departures cost at most \(\rho m+o(m)\) in length omitted on P. All other movement and joining allowances together have cost \(O_K(qm^{1-\alpha_0})=o(m)\), since physical lengths are bounded by their \(\xi\)-lengths. The total added off-P cost is \(O_K(qD)=o(m)\). These estimates hold on every variation of any selected direct active request. In that event we already have (1). Otherwise a selected terminal request has a reserve. The initial path has \(|\,|E(P')|-m\,|\le\eta m/2\), and all its required unused open supports miss \(P'\). Section 2 supplies (1). This contradiction proves the claim.

The proof uses separate power margins and an arbitrary but **fixed** K. An assertion for growing k would require further work. In particular, (1) gives no absolute distance bound to a prescribed power and no upper bound on n. [Finite controls](activation_band_check.py) and their [receipt](activation_band_check.txt) test the interfaces including the missing opposite rail, the rank and multiplicity counts and the two types of endpoint realization.
