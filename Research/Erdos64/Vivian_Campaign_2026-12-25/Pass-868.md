# Pass 868 — Leviathan: actual triangle reserve, powered-excursion obstruction and the loss-aware gain budget

**A new exact price-and-color restriction on the bank-free witnesses.** A shortest receiver path carries independent one-unit options at precisely its triangle-supported edges. They are real physical choices; an off-path power excursion must either consume enough of those options to avoid a dyadic cycle or already have a sufficiently large actual gain. We prove a quantitative lower gain requirement in a triangle-rich interval, an exact central-edge exclusion for a unit-gain powered path, and a loss-aware simultaneous bank absorption test. No guarded interval input is required for these finite comparisons.

## 1. The physical triangle options on a geodesic

Use the true actual complementary receiver G and a shortest terminal route Q of d≥2 edges. A Q edge q_h q_{h+1} is triangle-supported if the two ends have a common ordinary neighbor off Q, denoted w_h. There is at most one such neighbor by C4-freeness. No triangle tip lies on Q (a chord would shorten it). For distinct edges their tips are distinct: adjacent edges sharing one tip would create a C4 across their two-step Q section, and for nonadjacent edges either the same C4 or a shorter Q route excludes a common tip.

Moreover no two distinct such tips are adjacent in G. For indices h,h+1, an edge between their tips would close a C4 using q_h,q_{h+1}. For h,h+2 it would close a C4 using q_{h+1},q_{h+2}. At separation at least three the route from q_h via the two tips to q_{k+1} would have cost three and shorten Q. This last fact also bounds how many different tips a single physical off-Q path can visit: along its actual ordered interior, tip visits cannot be consecutive.

Every subset of triangle-supported Q edges may be replaced by the actual two-edge route via its tip. The tips are distinct, lie outside Q, and outside the real exterior bank. All choices therefore concatenate to a simple terminal path (using unchanged Q vertices as the joints). Let T_Q be the total number of such edges. The actual prices include [d,d+T_Q]. With the full independently closable bank [l,u], this gives all actual cycle lengths [d+l,d+u+T_Q]. Writing D_* for the least dyadic above d+u and B=D_*−d−u−1 as in Pass 859, necessarily
$$\boxed{T_Q\le B<d-E_B,\qquad E_B=u-2l.}$$
A longer path alone is not asserted; this is a full integer unit reserve.

## 2. A real power excursion pays for every occupied triangle tip

Take an actual proper excursion R between q_i and q_j on Q, with i<j, span s=j−i, actual price p. Let Δ=p−s≥0 by geodesicity. Assume p is a power of two at least four, as in the first witness possibility of Passes 866–867. The case Δ=0 would itself give a forbidden 2p-cycle using R and the original Q segment, so Δ≥1.

Let T_I count the triangle-supported Q edges in the actual interval [i,j]. A triangle tip in this interval is usable on the return Q path unless it occurs in R's open part. The usable tips are distinct, and the resulting actual simple cycles include every length from p+s to p+s plus their number. Since 2p lies exactly Δ above p+s, fewer than Δ tips can be usable. On the other hand at most p/2 different tips lie in the p−1 open R positions, since no two tips can be adjacent. Consequently
$$\boxed{T_I\le p/2+\Delta-1
                  =s/2+3\Delta/2-1.}$$
Equivalently a genuinely powered proper excursion across a triangle-supported run of length s must have
$$\boxed{\Delta\ge(s+2)/3.}$$
This last assertion applies when every edge of its Q interval is triangle-supported. It excludes near-geodesic power witnesses in such a run, even when the powering owner has arbitrarily many contacts and arbitrary degree. It is a necessary lower bound on **gain**, not a claim of a new bounded-price path or a uniform series-class ceiling.

There is also a useful sharper location obstruction independent of the total number of tips. Suppose p−s=1, p dyadic. The Q interval has s=p−1 odd edges, and its central edge is at coordinate u=p/2−1 from q_i. That edge cannot be triangle-supported.

Indeed if its tip v is outside R, replacing the central Q edge adds one unit and closes R to an actual 2p-cycle. If v lies inside R, write t for its coordinate from q_i along R. Its adjacencies to the two central Q sites give by geodesicity u≤t≤u+2. If t=u, close the R prefix via the right central Q endpoint and the Q prefix to get length p. If t=u+1, close instead via the left endpoint for length p. If t=u+2, close the R suffix via the left central endpoint and the Q suffix for length p. All three are actual simple cycles, since R is proper and misses every other Q site. Thus
$$\boxed{\text{a unit-gain powered proper excursion has an unsupported central Q edge}.}$$
This is a precise geometric restriction on power witnesses in the full coloring family, not merely the parity of their two endpoints.

## 3. Actual halo loss and compatible absorption after paying triangle debt

For an arbitrary actual proper excursion R from q_i to q_j (p need not be dyadic), the location of every occupied Q triangle tip outside its replaced interval is restricted. If an occupied tip is at h<i, concatenate the two portions of R to that tip with its edge to q_h and compare each by geodesicity. Their sum gives
$$p+2\ge (i-h)+(j-h)=s+2(i-h).$$
For h≥j do the same with q_{h+1}. Thus every such tip lies on an edge in the coordinate halo of width at most floor((Δ+2)/2) around the replaced interval. Missing choices are genuine local loss, not an uncontrolled degree count far away.

Now take any family of actual compatible excursions with pairwise disjoint closed Q intervals and disjoint open interiors, all avoiding the original bank. For a subset A of those genuine choices, let Δ(A) be their total actual gains and T_loss(A) the number of distinct triangle-supported Q edges that either lie in a selected replaced Q interval or have their tip in one of the selected open excursions. The original Q edge choices outside those intervals are kept. Every remaining triangle option works independently simultaneously with all selected actual excursions: it uses a distinct tip not visited by those paths, unchanged Q edges and the original Q joints. No option in the replaced interval or in the visited tip set is counted. Thus the true terminal prices include
$$[d+\Delta(A),\ d+\Delta(A)+T_Q-T_{loss}(A)].$$
Closing with the real bank gives the exact attainable interval
$$\boxed{[d+l+\Delta(A),\ d+u+\Delta(A)+T_Q-T_{loss}(A)].}$$
No individual maximum is assumed jointly achievable, and no loss is counted more than once. Halo geometry above and the at-most-half tip count in each actual excursion can be used to bound the genuine loss.

Suppose a sequence of such compatible ears is chosen, starting at A empty, with each next gain Δ_i≤W+T_Q−T_loss(A)+1 for the current set. Then the newly constructed interval touches or overlaps the previous interval; the union over all prefix choices is a consecutive integer interval (even if a new upper endpoint is smaller than an old one). Starting with the base reserve, dyadic avoidance forces every prefix upper endpoint ≤d+u+B. Consequently
$$\boxed{\Delta(A)-T_{loss}(A)\le B-T_Q}$$
for every prefix reached by that absorption sequence. For a single excursion, no iterative condition is needed beyond Δ≤W+T_Q+1. This is a stronger genuinely physical budget than simply charging its total gain to B: surviving triangle units are already spent, and a new excursion may use some of them up. In particular if every compatible candidate gain independently fits the remaining width and the total gain net of distinct lost tips and replaced triangles exceeds the remaining reserve B−T_Q, the family forces a real dyadic cycle. It does not suffice to add triangle gains again after their tips have been consumed.

If a powered proper excursion gains Δ≤W+T_Q+1 but has net gain Δ−T_loss>B−T_Q, the bank comparison eliminates it immediately, without assuming any consecutive menu in its off-Q owner. If instead its substantial gain does not fit, that is the actual large-gain obstruction, not a defect in physical compatibility.

## 4. Consequences for the bank-free color witnesses

Passes 866–867 force actual one- or two-excursion power-sum witnesses in the whole receiver or any selected family of genuine children with sufficiently many contacts. The support conflict graph in that comparison is exactly this set of triangle-supported consecutive Q edges on the used contacts (plus isolated old labels in the all-contact state). Its runs can be oriented independently; it is not necessary to color every bare Q edge differently since those edges are omitted.

For a single powered excursion witness from this comparison the inequalities in §2 and §3 are extra necessary conditions on its actual coordinates, triangle occupancy and bank budget. For two excursions whose lifted endpoints can be joined by two disjoint Q connector segments to form one simple physical cycle, there is another exact variant: if prices sum to power p and the connectors have total cost c, every triangle-supported connector edge whose tip avoids **both** used ordinary paths gives an independent one-unit replacement on that cycle. If t such tips remain, its cycle interval is [p+c,p+c+t]. Hence t must be strictly less than the distance from p+c to the next dyadic, and a dyadic baseline is itself impossible. This variant requires the actual Q connector disjointness; no such local cycle is asserted for two excursions with disjoint Q intervals that do not reclose together. For the latter use the bank absorption of §3 with genuine disjoint intervals.

These are finite ways of ruling out witness assignments in the Boolean coloring system of Pass 867 using real triangle geometry and the already existing bank. They do not prove that all witnesses are eliminated: a powered path can remain very long, have enough occupied tips, or its gain may be beyond the absorbable band. Large same-pair ratios and long-span owners can still realize the remaining alternatives. The point is that unit reserve and power witnesses cannot be treated as independent from one another: the exact overlap is now charged.

**BC-WEAK open; BC-STRONG open.** The strongest absolute series-class bound remains the guarded bounded-ratio Pass 850 result. Every assertion here is an unconditional actual-path/interval comparison in the true dyadic-free receiver; no disputed path-power uniformity or signed theorem was used. A future pass must show that the forced witness system cannot meet all the net loss, span, price and color constraints simultaneously.

[Finite controls](check_pass868.js) and [receipt](check_pass868.txt) test explicit C4-free geodesic fixtures, tip separation and halo, actual triangle lengthening for power paths, the central unit case and compatible independent reserve accounting. These are physical finite examples, not a true-minimum census.
