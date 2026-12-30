# Repeated large slots require an insulated occupied label

30 December 2026 UTC. A degree-free geometric test at the maximum mixed-score rim of [mixed rim access](mixed_rim_access.md). Use the same qualified rigid opening, \(m=|C|=\Theta(M)\), score \(w_e=b+\min(p_e,T)\), \(T=\lceil M^{.95}\rceil\), and \(p_e\) the true slot maximum. Write \(w(P)\) and \(p(P)\) for the sums on a logical path. This is a written consequence of [mixed score ladders](mixed_score_ladders.md), [ordered links](sharp_even_word.md), the [clipped path bill](clipped_routes.md) and [the label projection](donor_forest.md).

## 1. Direct conclusion

Take distinct rim sites x with one proper C-ear \(P_x\) each ending at a label \(y\in Y\subseteq V(C)\), with no start in Y. Their logical paths are disjoint except for possible repetition of their Y ends. Chords qualify. We are not placing an interior visit to y on a passage while also using its original two rim incidences. Assume each arm has at most h logical steps, h fixed.

For \(y\in Y\) let \(\ell_y\) be the least score of a C subarc containing y strictly inside and having a proper C-ear between its ends. Use infinity if no such bypass exists. This cost is that of the **old** subarc, with no charge for reaching its endpoints through the exterior.

For \(2\le H\le T\), we have
\[
 \#\{x:p(P_x)\ge H,\quad
           \ell_y\le \min(p(P_x),T)/(100h)\}
       =O_h\big(|Y|+M H^{-1/100}\big).                         \tag{1}
\]
Consequently for a linear bank of arms of uniformly diverging true price to \(o(M)\) occupied labels, after \(o(M)\) losses every used label y admits **no** straddling bypass with old score at most \(\min(p(P_x),T)/(100h)\) for its retained arm x. The statement applies to any high designated logical projection of a supplied menu of bounded-length arms. It does not require a cap on the sizes of physical slot interiors or on the prices used by the bypass.

## 2. Two starts and one bypass

Let P and \(P'\) be arms to y, each of score at least D, with starts \(x,x'\) at cyclic score distance at most \(D/10\). Each start has cyclic score distance at least D from y by maximality of C. Suppose an arc \([u,y,v]\) in order has score L with \(L\le D/(10h)\) and there is a proper C-ear Q joining u,v. Neither arm start can occur on this arc. Label the cyclic order
\[
                             u,y,v,\ldots,x,x',\ldots .
\]
Exchange \(x,x'\) as necessary. Their short intervening gap misses the arc at y. The two arms have no common vertex off y.

When P meets Q its first hit z coming from x is internal to both. Its portion from z to y has score at most \(hL\). Indeed the first meeting with Q from y is within score L along P, by combining the initial portion from y with a tail of Q to u. This is a proper C-ear and its endpoints are on the arc of score L. Between any successive Q hits along P, the P segment has score at most L since one can substitute it on Q in either direction. The substituted Q is a proper ear, and any edge already common to both paths is covered by the original Q bound. This uses at most h such charges including the initial portion. The same holds for \(P'\). More generally the number of charges is also at most \(|Q|-1\le L\), where \(|Q|\) counts edges.

* If neither arm meets Q, replace the y arc by Q and the x gap by both arms through y. The changes are disjoint and give one simple circuit. Its score increases.
* If both meet Q, take their first hits from x and \(x'\) respectively. Join the two initial arm portions by the portion of Q between these hits. It is a proper ear between \(x,x'\) and its score exceeds the short gap.
* If just P meets Q, join u to x along Q to the first hit from x and P back to x. Join v to \(x'\) along the old short arc from v to y and then \(P'\). These are disjoint. Together with the exterior gaps from v to x and from \(x'\) to u they make a simple circuit. The added arm portions have score at least \(2D-hL\), and the removed portions cost at most \(L+D/10\). If just \(P'\) meets Q instead, use v to \(x'\) by Q and \(P'\), and u to x via y and P.

All alternatives contradict score maximality. Thus under the stated bypass condition starts of different such arms have cyclic score spacing greater than \(D/10\). For arms of arbitrary logical length the same proof works with \(L^2\le D/10\), by the alternative bound on the number of hits. This test never needs two label bypasses to be simultaneous.

## 3. Labels with widely separated starts

Here is a separate upper-tail bound without a bypass hypothesis. For any large \(D\le T\), restrict the records to **all** prices \(p(P_x)\ge D\), not one shell. At all but \(O(MD^{-1/100})\) of their labels, all starts for that label in the tail are within cyclic score distance
\[
                                  50D^{1/100}                     \tag{2}
\]
of one selected representative start for that label. In particular the bound holds for any fixed choice of representatives. For each label choose its highest-price record to keep the representatives consistent across all D.

Choose one record at each used label y, with start \(x_y\). These are a matching of proper C-ears, with score at least D since \(D\le T\), and with a nonbare slot for \(D>h\). Apply [mixed score ladders](mixed_score_ladders.md) to this matching. Besides \(O(MD^{-1/100})\) discards there are \(O(MD^{-1/100})\) ladders of disjoint rail intervals, with successive score gaps at most \(D^{1/100}\). Charge also the records within 30 positions of the ends of each list. Use the original rank positions, interpolated as in [ordered links](sharp_even_word.md#an-ordered-ladder-application).

If (2) fails at a surviving label y, take one witnessing start \(x'\) and use its arm **as a link with source y**. This link meets the representative rungs only at its own source. The other end is either exterior to its source ladder or at rank distance at least ten. Indeed a rank distance less than ten on the opposite rail would put it within \(11D^{1/100}\) of \(x_y\). On its own rail it would be within that amount of y, contrary to the score lower bound D on its arm.

Keep such sources at rank spacing at least 30 on each ladder, at constant loss because they are distinct rung positions. Delete the corresponding source rungs temporarily. The old sources are now in the gaps they leave. The 30-step margins and spacing leave at least six ranks at both ends and between selected sources. Each destination still on the same ladder has distance at least five from the source after renumbering because the first ten ranks lose just the source rung. The links are disjoint, including all their tips, and miss every remaining rung interior and edge. Apply the [ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) with \(O(M/D)\) rungs usable on any one circuit by the score bound. This pays only \(O(M/D+MD^{-1/100})\) failures and proves (2).

In particular the number of labels with at least two records of price at least D and a bypass of old score at most \(D/(10h)\) is \(O(MD^{-1/100})\), by §2. This is an estimate of the number of **labels**, including labels that have only one arm in each of many different dyadic shells.

## 4. Summing the arm counts

First consider the records counted in (1) which use a slot of true maximum above T. Take one at each such label. They form a matching, so the [return-core cut](clipped_routes.md#4-global-physical-consequences) gives \(O((1+M/T)^2)\) such labels. The arms all have score at least T and the label bypass cost is at most \(T/(100h)\). By §2 their multiplicity per label is \(O(1+M/T)\), giving \(O((1+M/T)^3)\) arms. This fits (1).

At each label discard once the highest-price remaining arm, costing at most \(|Y|\). In a dyadic range \(D\le p(P_x)<2D\) with \(D<T\), every contributing label of (1) had at least two arms in the price tail above D and has bypass cost at most \(2D/(100h)\). Thus §3 bounds the label count by \(O(MD^{-1/100})\). Take a final range \([T,hT]\) in the same calculation, using \(D=T\) and the minimum in (1). Truncate the preceding range at T. These tests use arms from the **original** list when determining the two-record condition.

For a given range partition C into \(O_h(M/D)\) disjoint bins of true maximum bill and score diameter at most \(\epsilon D\), choosing \(0<\epsilon<1/100\) sufficiently small in terms of the ordinary margin. Cut at the J exceptions of [clipping](clipped_routes.md) first and subdivide greedily at the joint bill of maxima and scores. This is possible at the stated cost since the total joint bill off those exceptions is \(O(M)\). Any arm in the range reaches a **different** bin from its start, by score maximality. There is at most one arm in a given start bin for a given label by §2. To keep the actual label sites outside used bins, color bins independently with fair bits and retain records starting in color zero with labels in color one. This costs at most a factor four for a suitable choice.

Now project to the simple bipartite incidence graph of start bins and the actual labels. Each simple projection circuit lifts genuinely. The bin turns lie in the visited start bins and the labels in disjoint destination bins, and all changes on the arms use private slots. A circuit with k visited bins uses at least \(2k(D-h)\) total nonbare maximum on the arms and pays at most \(k(\epsilon D+2h)\) bare edges. The individual slot maxima in the lift are at most \((h+2)D\). Thus the [same margin and interval calculation](sparse_label_arms.md#2-sparse-exterior-labels) as for exterior labels gives bounded circumference of the projection. Explicitly the sum of the true maxima minus twice the minima over the nonbare slots is at least the absolute margin times their summed maxima, and each slot has a unit step and ordinary count minus one proportional to its maximum. The [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) therefore costs \(O_h(D)\) in endpoint loss once k is sufficiently large. It would give a dyadic on that physical circuit. Bounded circumference gives a bounded degeneracy by looking at longest-path ends.

The number of arms in this range is consequently \(O_h(M/D+MD^{-1/100})\). Sum over the doubling ranges from H to T to prove (1), absorbing any bounded small H by the distinct starting sites.

## 5. Nearby companions even without a bypass

There is a stronger price-order restriction on the repeated labels. Use the bounded length h of §1 but make **no** bypass assumption. For each start put \(P_x^*=\min(p(P_x),T)\). Let \(2\le H\le T\). Let \(f:[H,\infty)\to[1,\infty)\) be nondecreasing with \(f(D)\le D^{1/100}\) for D large. For a fixed positive integer k, call x poor if \(P_x^*\ge H\) but fewer than k **other** starts assigned to its y have both
\[
           P_{x'}^*\ge P_x^*,\qquad
           d_C^w(x,x')\le 100 f(P_x^*).
\]
For the dyadic term below take doubling floors beginning at H up to but below T, and also T. There is an upper bound
\[
   \#\{\text{poor starts}\}
       \le C_h k\left\{|Y|+M\frac{\log_2(2M)}{f(T)}+
                M\sum_D\frac1{f(D)}\right\}.         \tag{3}
\]
One may change constants for bounded thresholds. For example take \(f(D)=\log_2^{1+\delta}(2D)\) for fixed \(\delta>0\), modifying only its bounded initial part. The last sum is \(O_\delta(1/\log^\delta(2H))\). In particular on a linear bank of uniformly diverging prices to \(o(M)\) labels, almost every start has an unbounded number of at-least-as-expensive companions at its **own** label in a polylogarithmic score interval. The comparison here is at the true maxima below T and truncated above it.

To prove (3), use the representative argument of §3 with prescribed gap threshold \(f(D)\) whenever \(f(D)\le D^{1/100}\). The same ladder lists at \(D^{1/100}\) may simply be split once more, cutting at any gap in either rail exceeding \(f(D)\). This adds \(O(M/f(D))\) lists and short-list or end charges, and leaves mutually disjoint rail intervals for every link test. Consequently outside
\[
                            O(M/f(D))                            \tag{4}
\]
exceptional **labels**, every price-tail start at a label is within \(50 f(D)\) in score of its representative. Here the reserved-arm link only needs the score lower bound D on the additional arm. All contacts in retained ladder neighborhoods are read with their true ordering on C.

Drop once the k highest clipped-price starts per label, breaking ties consistently. A poor survivor in class \(P_x^*\in[D,2D)\), or at \(P_x^*=D=T\), must be assigned to one of the exceptional labels in (4). Indeed otherwise its k predecessors in that order are within \(100 f(D)\) of it, with at least its own clipped price.

In one class partition the rim as in §4, but with joint bill per bin at most \(f(D)\), giving \(O(M/f(D))\) bins. At a given exceptional label at most k poor starts are in any one bin, by ordering the clipped prices there. Select one representative per occupied pair of bin and label. The same random coloring and projection as in §4 bound the number of these pairs by (4). This calculation applies directly for \(D<T\), stopping the last such interval strictly below T.

For the top class \(P_x^*=T\) still select just one poor representative per occupied bin-label pair before estimating it. Sort those representatives further by **unclipped** dyadic maximum, beginning at T. There are \(O_h(\log(2M))\) ranges by [the true price bound](nearly_linear_prices.md), since each logical edge of a rigid opening lies on a logical circuit. For a true range \([U,2U)\) the very same bins work at width \(f(T)\ll U\), and the labels still number \(O(M/f(T))\). Each record has only h logical edges, so the margin and interval test of §4 now applies at U instead of T. It is not necessary that the scores cover prices above T. This costs \(O_h(M\log(2M)/f(T))\) pairs in total. Sum the pair counts and restore the factor k to obtain (3).

## 6. Unrestricted lengths, with an adjustable option

We now allow the full private supports in [occupied logical access](occupied_logical_access.md#1-statement), including different projections for the price choices. Fix one proper C-ear to an occupied label y for each offered option at its assigned start x. The required options are two actual physical prices differing by one or two and any one further price, all between the same ends and all via whole slots. Options of one record may overlap. Different records have disjoint total supports except for repeated receiver sites, the starts are all distinct and no start is a receiver. Denote the largest of the three **logical scores** by \(w_i\), taking one achieving route as the designated route. Let \(T=\lceil M^{.95}\rceil\) as before.

For \(\sigma=1/1000\) and \(2\le H\le T\), the number of records with
\[
                 w_i\ge H,\qquad \ell_y\le\min(w_i,T)^\sigma        \tag{5}
\]
is at most
\[
                             |Y|+O(M H^{-.008}).                  \tag{6}
\]
Thus in the expensive occupied-label alternative, after a negligible loss **every** surviving record requires absence of even one bypass with old score at most \(\min(w_i,T)^\sigma\). To apply this to a physical price tending to infinity, the score of its own logical route is at least the smaller of that price and T. We have imposed no bound on the length of the logical routes.

Call a record exceptional when any of its three choices uses an edge of true maximum above T. Each such record in (5) has \(w_i\ge T\), and its label has \(\ell_y\le T^\sigma\). At each of these labels the designated routes have score spacing greater than \(T/10\) at their starts by the \(L^2\) version of §2. There are only \(O((1+M/T)^2)\) such labels by taking one **actual exceptional projection** per label and applying [the return cut](clipped_routes.md#4-global-physical-consequences). This costs \(O((1+M/T)^3)\) exceptional records. For every remaining record its two adjustable prices are at most \(w_i\), since all its offered edges have true maximum at most T.

Drop one remaining highest-scoring record per label at total cost at most \(|Y|\). For a dyadic score class \([D,2D)\) of survivors in (5), every label in use had at least two nonexceptional records of score at least D and \(\ell_y\le L=\lceil(2D)^\sigma\rceil\). The spacing of such starts exceeds \(D/10\). Now apply §3 to representatives at these labels chosen from the **whole upper tail**, using [the adjustable ladder variant](off_rim_price_tail.md#2-ladder-version-for-private-changes). This works also for \(D>T\): it uses prescribed adjustable prices bounded by the designated score, the lower bound D on that score, and \(D=O(M)\) by (1) of [mixed scores](mixed_score_ladders.md#1-mixed-score-and-statement). No bound on the logical length entered its ordered-link proof. Therefore the used labels in the class form a set \(Y_D\) with
\[
                             |Y_D|=O(MD^{-.01}).                 \tag{7}
\]
This application does not require disjointness between a bypass and a designated arm.

### Clearing and coloring the bypasses

At each label in \(Y_D\) fix a witnessing old arc and its proper bypass. Both have at most L edges, the latter by maximality. Discard starts on any of the old closed arcs and records whose designated open route hits any bypass interior. This costs \(O(L|Y_D|)\), by (7) and the disjointness of starts and of open designated supports. Intersection of a bypass with a different label **at one of its C ends** is not charged this way. Instead, color the labels in \(O(L)\) classes within each of which the old closed arcs are pairwise vertex-disjoint. This is possible since intersecting arcs have labels within \(2L\) rim steps. We work in one color at a time.

Use disjoint C bins of joint score and physical maximum diameter at most \(D/128\), splitting at the J exceptions and subdividing greedily as in §4. Write \(N'=O(M/D)\) for their number. Two starts at a single label must be in different bins. A label is not in the same bin as any of its starts. For the price tests we want **every used label** outside every used start bin. Color the bins with two independent fair colors and retain starts in the first color with labels in the second. Some choice retains at least a quarter. Bound this remaining collection in each old-arc color separately.

### A shared bypass cannot occur at a common start bin

Take two labels y,z in the same old-arc color, each with a start in the same bin I. Call these two starts \(x_1,x_2\). Up to naming and cyclic shift the old rim order is
\[
                      y_-,y,y_+,z_-,z,z_+,x_1,x_2 ,
\]
where the outer subscripts are the two ends of each old bypass arc. Indeed I has tiny diameter, avoids both labels and has a site at score distance at least D from each, so I misses both old arcs entirely. Suppose the two bypasses have an internal vertex in common. Between **any** chosen pair of one y-end and one z-end we may then take a simple path through the two bypasses, off C internally, by trimming at an intersection. It avoids the two arm interiors by the initial discards.

In the following replacements, keep the exterior arcs \(y_+\) to \(z_-\), \(z_+\) to \(x_1\), and \(x_2\) to \(y_-\). Remove only the two short old bypass arcs and the short gap from \(x_1\) to \(x_2\), restoring portions as specified.

* If \(x_1\) goes to z and \(x_2\) to y, join \(x_1\) to \(z_-\) via z and \(x_2\) to \(y_+\) via y. Use the bypass intersection to join \(y_-\) to \(z_+\).
* If \(x_1\) goes to y and \(x_2\) to z, join \(x_1\) to \(y_-\) via y and \(x_2\) to \(z_-\) via z. Use the bypass intersection to join \(y_+\) to \(z_+\).

These are disjoint joins in either case. Each pairs the six sites so that with the three retained arcs there is one simple circuit, and each gains at least \(2D-2L-D/128>0\) in score. This contradicts maximality. It follows that any labels sharing a start bin have disjoint bypasses, **including their open interiors**.

### Order in the bins

Two labels cannot share three start bins. For two shared bins, take the two arms at each label to form an ear between the bins through the label. First replace both short old arcs by their disjoint bypasses. The old labels are now absent. If the two ears have corresponding orders around C, the usual two-gap reversal applies, using all four arms. The bypasses preserve all four tips and miss the open arms. Each removed gap is of score at most \(D/128\) before the bypasses, and their replacements only reduce score along the gaps. The additional loss on the two old arcs is at most \(2L\). Thus the score of the new simple circuit is larger. Consequently the orders must reverse on any two shared bins, which is impossible on all three pairs of three bins.

Call an unordered bin pair heavy if at least \(2L+8\) labels have a start in each of its bins. Two such pairs cannot alternate on four distinct bins. Indeed take two witnessing labels of one pair. Each of their bypasses can meet at most \(L+1\) of the witnesses' bypasses of the other pair, since the latter are pairwise disjoint by their common bin. Thus choose two labels of the second pair distinct from the first two and avoiding both chosen bypasses. All four short old arcs can be bypassed together. The preceding order rule gives the \(16,25,38,47\) pattern on the eight tips. Drop the four short gaps and use the eight designated arms through the four now free labels, following [the four-ear rethreading](mixed_score_ladders.md#2-the-one-scale-input). The result is one simple circuit of strictly higher score, paying at most \(4L\) for first removing the four labels. This proves that the heavy graph is noncrossing. Any induced graph on t bins has at most \(2t\) heavy pairs.

### Projection and summation

Within this color write \(t_y\) for the number of remaining starts of y. Labels with \(t_y<16\) are charged at most 16 times per label, in total \(O(MD^{-.01})\) over all colors. For \(16\le t\le t_y<2t\) in a dyadic class below \(D^8\), select start bins independently with probability \(1/(2t)\). As in [the many-arm calculation](off_rim_price_tail.md#4-the-many-arm-class), the probability of exactly two selected bins at a label, forming a light pair, is bounded below by a positive constant. Indeed at most \(2t_y\) of its pairs are heavy and each light pair occurs with probability \((2t)^{-2}(1-1/(2t))^{t_y-2}\). Keep one label at each resulting pair, losing at most \(2L+8\) in multiplicity.

On the surviving simple projection each edge uses the two arms through its label. Vary one of the two at its supplied prices, fixing one offered price of the other. Both totals are at most \(4D\). Bypasses are **not** used in this projection. The actual labels are outside all start bins by coloring, and all the arm options are private there. The [adjustable projection](adjustable_projection.md) and expectation give
\[
       O\!\left((L+1)(N'/t)D^{7/9}\log_2^{14/3}(2D)\right)
\]
labels in the t range. Summing the arm counts over t gives \(O(M(L+1)D^{-2/9}\log_2^{17/3}(2D))\).

The remaining dyadic ranges have \(t_y\ge D^8\), up to harmless rounding of the threshold. Use [the point projection](ui_scales.md#point-projection) just as in [the exterior proof](off_rim_price_tail.md#4-the-many-arm-class). There are \(O(M/D^8)\) such labels. At each start bin seeing two of them take one pair, using the two full arms with an actual bin turn. Both prices are at most \(5D\) and differ by one or two. Each label pair occurs at most twice by the order test. Keep one representative per pair and then a majority common step. These paths are private except at their label endpoints. The number of such bins is \(O(MD^{-4})\) by the point projection. With \(O(D)\) sites per bin and at most one remaining arm in every other bin this costs \(O(M/D)\).

Sum the estimates over \(O(L)\) colors, adding the initial \(O(L|Y_D|)\) losses. With \(\sigma=1/1000\) the result is \(O(MD^{-.008})\). Small D can be absorbed by distinct starts. Sum over the doubling classes beginning at H and restore the exceptional and highest-record discards to prove (6).

This statement does not presume any available bypass. In a 3-connected completion a path around y may first have to reach the opposite side of C. Such a path gives no automatic upper bound for \(\ell_y\).

The [finite controls](check_occupied_bypass.py) and [receipt](check_occupied_bypass.txt) check the one-label and overlapping-bypass pairings as connected circuits, both endpoint orders in the reversal test, and the sampling lower bound in selected ranges. They do not check the asymptotic projection inputs.
