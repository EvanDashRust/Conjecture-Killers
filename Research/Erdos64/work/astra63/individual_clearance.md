# Individual clearance of occupied receivers, without simultaneous bypasses

30 December 2026 UTC. This resolves the witness-conflict qualification in [Vivian 555 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f20029e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-555.md). One may choose **different, arbitrarily intersecting** exact bypasses. Neither a common cleared circuit nor a bound on individual bypass size in terms of an arm price is needed. The reason is a close-companion estimate for arbitrary logical lengths.

## 1. Setting and conclusion

Use the actual qualified top opening and maximum-score rim C of [the local switches](local_switch_arms.md#1-statement) with clipping at M. Each logical step has score \(b+\min(p_e,M)\) where \(p_e\) is the true maximum and b is the fixed positive score constant. The total score of C, and the score of any single simple logical path, are \(O(M)\). The true maxima on C apart from a bounded number of steps sum to \(O(M)\).

At distinct sites of C take the private arms to actual labels \(Y\subseteq V(C)\) of [the occupied bypass theorem §6](occupied_bypass.md#6-unrestricted-lengths-with-an-adjustable-option). Starts are outside Y and each arm goes to one specified y. It has two proper routes with physical prices differing by one or two and may also have a third route. Every route uses whole slots. Its open support is off C, and different arms are disjoint except at receiving sites. Let \(w_i\) be the largest logical score over these offered routes at arm i. It is legitimate to designate a maximizing route for the score comparison and different routes at the same tips for a projection.

An exact bypass at y is a proper C-ear Q of score equal to an old C interval I between its ends, with y strictly inside I. Call an arm clearable if **some** such I for its receiving y does not contain its start strictly inside. Then for \(2\le H\le M\),
\[
         \#\{i:w_i\ge H,\ i\text{ clearable}\}
                         \le |Y|+O(M H^{-10^{-9}}).             \tag{1}
\]

In particular on a linear bank of uniformly diverging prices at \(o(M)\) occupied labels, after \(o(M)\) losses, **every exact bypass enclosing a receiver must also enclose the corresponding start**. For each site with any such bypass it suffices to use its smallest one. If any family of exact spans covers some receiving labels strictly in its interiors and its union contains only \(o(M)\) rim sites, those labels receive only \(o(M)\) arms. This last conclusion requires neither disjoint witnesses nor any further restriction on their intersections. The [compulsory occupied bank](marked_rim_access.md#8-consequence-with-the-marked-ladder-forest) satisfies the growth assumption since score dominates actual price clipped at M.

## 2. Close companions at arbitrary logical length

Here is the more general bound. In **any subfamily** of these arms, for an integer \(k\ge1\) call an arm isolated at level k if it has fewer than k other members at its own label of score at least \(w_i\) with starts at cyclic score distance at most \(w_i/100\) from its start. Then
\[
           \#\{i:w_i\ge H,\ i\text{ isolated at level }k\}
                   \le k |Y|+O(k M H^{-10^{-9}}).              \tag{2}
\]
All tests are on the original rim. We assume neither a price-step density nor a bound on the number of bare edges on an arm.

A record using a slot of price above M on any offered route has score at least M. There are \(O(1)\) labels used by such records. Indeed choose one such route per label and use the [expensive-slot cut](clipped_routes.md#4-global-physical-consequences) on C opened at one step, at threshold M. The chosen routes are private, so the cut of size \(O((1+M/M)^2)\) loses only that many. Partitioning C into \(O(1)\) bins of score diameter at most \(M/128\), at most k such isolated records per bin per such label are possible, by taking the k greatest scores first. The loss is \(O(k)\). Now restrict to the other records. An originally isolated record is still isolated. All offered route prices are now bounded by their scores.

Drop the k highest records per label once over all scales, ties resolved arbitrarily. Work at one dyadic class \(D\le w_i<2D\) of the isolated survivors. Every receiver y in this class had a second record in the whole nonexceptional tail at score at least D and at score distance more than \(D/100\) from the selected start, since otherwise all k predecessors would have been companions. Thus the set \(Y_D\) of used labels satisfies
\[
                              |Y_D|=O(MD^{-.01}) .             \tag{3}
\]
Indeed apply [upper-tail spacing](occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping). Its \(100D^{.01}\) spacing threshold is met for all sufficiently large D. The proof uses the adjustable-ladder version on representatives and the bound \(O(M/D)\) on their number on one circuit. These representatives have all offered prices bounded by the designated scores and every individual slot at most M. Thus the same proof applies at cutoff M, as in [the cutoff check](local_switch_arms.md#1-statement). For bounded D the claimed result follows directly from distinct starts.

Use disjoint bins of score and physical diameter at most \(D/128\), with \(t=O(1+M/D)=O(M/D)\) bins. Realize the internal C slots at their true maxima. Cut first at the bounded exceptional slots and greedily skip edges causing overflow. No label can belong to its own start bin by score maximality. At one bin and one receiving site there are at most k isolated records by the same descending-order argument. Select one representative per occupied (bin, site) pair.

Call an ordered pair of different bins heavy when at least five distinct receiving sites of the second bin have representatives from the first. The [trimmed receiver hull argument](occupied_power_bins.md#2-occupied-incidences) uses only designated scores in the one-, two- and four-gap comparisons. In particular its heavy count is independent of the existence of powers. We include the geometry to emphasize that it does not remove any receiving site.

* For two arms between the same ordered bin pair and with distinct receivers the two endpoint orders are reversed about C. Otherwise interlacing permits the two-gap reversal, gaining score.
* Alternating heavy pairs of bins would have four private arms in cyclic order \(16,25,38,47\) on eight sites, two per bin pair. Omitting the short gaps \(12,34,56,78\) creates one circuit of greater score. Thus there are \(O(t)\) heavy pairs.
* Trim the two extreme receivers at each end of every heavy list in its receiving bin. Two such retained hulls in the same bin must be disjoint. For start bins X,V in cyclic order X,V,Y with destination bin Y, if an X-receiver preceded or equaled a V-receiver after trimming, take two strictly earlier X-receivers and two strictly later V-receivers before trimming. The four sites give the same eight-site improvement with two of the omitted gaps in Y.

This bounds the heavy representatives by \(|Y_D|+O(t)\). From each light pair keep one, losing at most a factor four. Color bins independently to retain a quarter of these with one color on all source bins and the other on destination bins. At the physically realized bins apply [repeated passive projection](repeated_passive_changes.md#1-uniform-saving) with size bound \(4D\). Multiple links reaching one actual receiving vertex are permitted in that estimate. Only the two change options of one retained arm per light pair are needed. Its hypotheses hold because every start is distinct, all used contacts are on actual physical bins and all open paths and slot interiors are private. This costs \(O(tD^{1-10^{-9}})\) records, independently of the logarithm of M.

Restoring the multiplicity k and summing the geometric errors from (3) and the light pairs over \(D\ge H/2\) proves (2). The small exponent is useful because the original growth in the occupied-arm conclusion can be arbitrarily slow.

## 3. A single exact bypass per receiver suffices

Recall the geometry from [Pass 555 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f20029e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-555.md). Any proper arm from a strict interior site y of I misses the open exact bypass Q. Otherwise follow the arm from y to its first intersection with Q's open part. Together with the two tails of Q it gives proper paths from y to the two ends. Their scores are at most the two corresponding old subinterval scores. The sum, however, exceeds the whole old score by twice the positive approach score. In particular **every designated route** for that y is disjoint from the open Q.

Two exact spans cannot have strictly alternating ends. The witnesses must be disjoint internally by the preceding interior-contact test. Removing the two nonoverlap gaps and taking the two exact bypasses with the old overlap reversed would then increase score by twice the overlap. Each exact span has score at most half the circumference in score, by the other single-gap test. Thus among spans strictly enclosing a given y any two leave an old point outside their union, since their intersection has positive score. In the resulting linear order they are nested, including if a boundary is shared. Take the smallest one \(I_y\) for each y admitting a witness. Every clearable arm ends there from a start outside its strict interior.

Now restrict to the subfamily of clearable records. Suppose two at y have starts closer than or equal to \(w_i/100\) with the second score at least \(w_i\). The short gap between the starts cannot pass through y, since both score distances of each start to y are at least its designated arm score. As both are outside the strict interior of \(I_y\), the open gap misses that interior as well. Replace only \(I_y\) by its exact bypass. Both starts survive, and the two arms through y give a proper ear at their actual start tips in that new circuit. Replacing their short gap now increases score, impossible. This works also when a start is an endpoint of \(I_y\).

Every clearable record is thus isolated at level one **in this subfamily**. Formula (2) gives (1). Witnesses used for two different labels can intersect arbitrarily. For a sparse union of covered intervals the remaining starts inside them cost at most the number of their sites. This proves the claimed consequence.

## 4. A version with slack

For a subfamily choose one interval and bypass per used label containing that label strictly, with all starts assigned there outside that strict interior and their designated routes missing the open bypass. If at label y the score deficit of the replacement is no more than the minimum designated score in that subfamily there, the same two-start improvement works. Indeed at the lower score w the two arms pay at least \(2w\) and the omitted gap plus deficit cost at most \(w/100+w\). The new circuit need not be maximizing. Thus (1) applies to that subfamily as well. In this variant the required disjointness at the same label is an actual hypothesis.

The statement does not show that the remaining receivers have exact bypasses. A large family could require every exact interval at a receiver to contain its whole local group of starts, or have no such interval there. Nor is any price transferred to a different logical projection. [Local ordering checks](check_individual_clearance.py) and [receipt](check_individual_clearance.txt) accompany the written result.
