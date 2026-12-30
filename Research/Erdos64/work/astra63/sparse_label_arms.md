# True costs on bounded approaches to sparse labels off a maximizing rim

30 December 2026 UTC. Written consequence of [the mixed score ladders](mixed_score_ladders.md), the [ordinary slot bounds](rigid_width_exit.md#2-a-bounded-number-of-real-splits), the [uneven sumset estimate](uneven_sumsets.md) and the [clipped path estimates](clipped_routes.md). No maximum-degree assumption.

## 1. A tripod cost independent of all label counts

Use the maximizing simple logical circuit C of length \(m=\Theta(M)\) and score
\[
                     w_e=b+\min(p_e,T),\qquad T=\lceil M^{.95}\rceil
\]
with the constants and qualifications of mixed score ladders. A tripod has three distinct tips on C and supplies for each pair a proper ear, which may use the same support as another of its three options. Different tripods are disjoint, including tips. Require each of these three ears to have score at least H and at least one nonbare slot. The number k of such tripods obeys
\[
                           k=O(MH^{-1/100}) .                   \tag{1}
\]
Here and below constants can depend on the fixed parameters for the opening. H may grow or be fixed, with the statement trivial at small H.

Use the three tip roles a,b,c and their individual circular orders along C. For the matching between a and b apply the ladder theorem. After \(O(MH^{-1/100})\) discards, corresponding pairs lie in \(O(MH^{-1/100})\) ladders. In each ladder the two orders **around C** are reversed. Indeed for two successive rungs with contacts in the same order, the two ears could replace the two short gaps with an intermediate reversal and increase the score of a single simple circuit. These gaps cost at most \(2H^{1/100}\) in total. Thus every paired rail interval has this reversal property. The intervals are mutually disjoint over the ladders.

Apply this to all three pairs of roles separately, removing all exceptional tripods from the comparison of orders. For each pair, all but \(O(MH^{-1/100})\) oriented adjacencies of the first role in its own cyclic order are transformed to adjacencies of the second role **in reverse**. To see this, cut the first order into lists by the rail intervals on which those first-role tips occur. Each such list matches in reverse to the list of the second role on the opposite rail. Indeed any intervening surviving second-role tip on that rail would have its matched first-role tip on the first one. This remains true when roles are mixed on a rail and after deleting the exceptional tripods for the other two tests. Count one discarded adjacency per nonempty list. Considering both orders gives the same conclusion in reverse.

The a-to-b and b-to-c maps therefore carry almost every forward a-adjacency to a forward c-adjacency, with at most \(O(MH^{-1/100})\) losses. The a-to-c test carries all but that many to reverse c-adjacencies. With at least three surviving tripods the two results are incompatible. This proves (1), with a bounded list harmless since every possible H is \(O(M)\). No cycle was asked to use two different options of the same tripod.

## 2. Sparse exterior labels

Let Y be a set of logical vertices **off C**. Use arms starting at distinct C sites, ending in Y, with open interiors off \(Y\cup C\). Distinct arms are disjoint except for possible coincidence of their Y ends. They are genuine simple logical paths of at most h logical edges each, for fixed h. Use their full maxima, with every slot counted including the last. For \(2\le H\le T\),
\[
         \#\{i:p(\text{arm }i)\ge H\}
             \le 2|Y|+O_h\big(MH^{-1/100}+(1+M/T)^3\big).      \tag{2}
\]
In particular when \(|Y|=o(M)\), a family of order \(\Omega(M)\) has a positive fraction of the whole family with **bounded true prices**. This is not automatic from any upper bound on the cost of a simple path, since a hub can be used only once on such a path.

Discard at each y at most its two highest-price arms. Every y with a surviving arm of price at least D, for \(h<D\le T\), had at least three arms that expensive. Any three such arms form a tripod of §1. Each price-D or larger arm includes a nonbare slot, and its score is at least D by clipping at \(T\ge D\). Hence the number of relevant labels satisfies
\[
                        |Y_D|\le C M D^{-1/100}.                \tag{3}
\]

First handle surviving arms containing a slot of maximum **above** T. At each y with any such survivor choose one and another original arm at y. The resulting ears are disjoint. By [the expensive return cut](clipped_routes.md#4-global-physical-consequences) there are \(O((1+M/T)^2)\) of these y, using C minus one edge as the starting path. Indeed an unhit whole ear would survive on the return core. For each fixed y the starts of any two such arms are separated by at least T in cyclic score distance, since these two arms give a proper ear through y. Their number per y is therefore \(O(1+M/T)\), proving the last term of (2). Among the remaining arms at one y the same separation bound applies to any two each costing at least T in full. By (3) at \(D=T\) this latter fact alone is weaker than needed. Instead the bin argument below covers all remaining arms up to \(hT\).

For \(h<D\le T\) consider all remaining surviving arms priced in \([D,2D)\), or at \(D=T\) all in \([T,hT]\). Partition C into disjoint bins whose internal edges have total true maximum at most \(\epsilon D\) with \(0<\epsilon<\gamma/8\). Here \(\gamma\) is the absolute margin in (2) of [extra contacts](extra_touch_crossings.md#1-a-finite-count). The clipped sum on C gives \(O(M/D)\) bins by splitting at its boundedly many exceptional slots and greedily subdividing. The score of one bin is at most \((b+1)\epsilon D\). Choose \(\epsilon\) smaller if necessary so this is below D. At any y, at most one arm of the tested class starts in one bin, since two would give a proper ear of score at least D between sites of this same bin.

The projection on bins and \(Y_D\) is simple. On a simple cycle of that projection take the arms in full, turn once at each visited y and join the two tips within each visited bin. This gives one simple logical circuit, because Y is off the rim and the arms have private interiors. For k visited bins the bare cost is at most \(k(\epsilon D+2h)\). The nonbare sum W of maxima is at least \(2k(D-h)\) and each maximum is at most \((h+2)D\). Thus the signed surplus from the full extrema after paying the bare cost is at least
\[
                         \gamma W-k(\epsilon D+2h)
                              \ \ge\ \gamma kD
\]
when D exceeds a constant depending on h and \(\gamma\). Every nonbare menu has a unit step and excess cardinality at least a fixed fraction of its maximum. By [the same uneven sumset calculation](extra_touch_crossings.md#a-simple-projection-suffices), if k is sufficiently large depending only on fixed constants the true cycle lengths include an interval of positive signed excess, impossible. Accordingly the projection has bounded circumference and so has only
\[
                         O_h(M/D+|Y_D|)
                             =O_h(MD^{-1/100})
\]
edges by (3). Summing over doubling thresholds beginning at H below T and including the last range at T proves (2). At bounded thresholds use just the distinct rim sites. This test uses the two arms at a visited label simultaneously, and never more than two there.

## 3. Private selection at a first high-degree contact

As an immediate application, suppose \(|Y|=o(M)\) off C and \(\Omega(M)\) different rim sites have logical paths of at most h edges to Y, otherwise missing C and Y, with every site except the final one of degree at most K. The paths need not be disjoint. Each interior site belongs to at most \(O_{K,h}(1)\) chosen paths, by counting possible starts using only vertices of degree at most K. Greedy thinning gives \(\Omega(M)\) arms disjoint except at Y. Thus a positive fraction have a **uniformly bounded entire true maximum**, including the final slot.

This conclusion does not apply to a destination on C. There the two-arm route through the repeated label is not a proper C-ear and the same separation test need not hold. Also it does not by itself bound the density of bounded-price arms to Y.

## 4. A bounded recurring change near these approaches

We record the further obstruction at bounded costs. Let \(|Y|=o(M)\), and first consider the arms of §2 having maximum bounded by a fixed constant. In the following test Y may also contain some rim sites. In that extension we assume the family of inexpensive arms directly, since §2 did not cover on-rim labels. A turn at an endpoint y uses y only once, even if two selected arm options share that label.

At a start x choose an oriented rim interval contained **within** some fixed logical radius r of x along the rim. Assume its passage can be varied by a nonzero integer a: in place of this interval use either of two actual simple physical paths of costs differing by a, missing the remaining rim and Y apart from their ends. Any entire slot on such an interval already works for \(a=1\) if nonbare. The two costs and a are bounded by fixed constants. Require the open supports off the rim to be private across the selected intervals and disjoint from the open arms used. For a slot variation on C this is automatic once intervals are disjoint and the arms meet C only at their ends. More generally allow paths which themselves use sites of their own interval but no other rim sites. There need be no disjointness between the two choices in one interval.

Suppose there are \(\Omega(M)\) such starts, with fixed common arm prices \(q_1,q_2\) available at each (possibly equal) and common change a, satisfying
\[
               q_1+q_2\equiv 2^j\pmod a
                   \quad\text{for infinitely many }j .          \tag{4}
\]
Then this is impossible. In particular changes one and two always qualify with \(q_1=q_2\).

Here are the details. Remove starts near rim sites of Y and near the J exceptional rim steps of (1), losing \(o(M)\). Open once more if needed. There are \(o(M)\) surviving disjoint rim paths of aggregate true maximum \(O(M)\), avoiding Y. Keep a positive fraction of starts spaced more than \(4r+4\) apart on each.

In each path keep every other selected start as a possible endpoint. At the intervening starts only, install the cheaper options in the baseline and reserve the dearer ones. These disjoint intervals add at most \(O(M)\) to the aggregate baseline cost. These intervals lie strictly between the adjacent kept endpoints even if within r on either side of the original start. Thus baseline coordinates \(F_i\) of kept endpoints are strictly increasing integer positions. Take a largest residue class modulo a in each path and use its subsequence. Between any two of these endpoints \(i<j\) the path can make at least \(j-i\) independent changes of a, using just the reserved intervals strictly between. The two arms together with these choices supply Y-to-Y passages of prices
\[
                  F_j-F_i+q_1+q_2+a u,\qquad 0\le u\le j-i .
\]
If the same label occurs at both ends the passage is a simple cycle, otherwise the passage has open interior off Y.

Partition these lists into successive disjoint blocks of a sufficiently large **fixed** K endpoints, omitting incomplete blocks. At least \(\Omega(M/K)\) blocks have coordinate diameter at most \(A K\) for some absolute A depending on the density and cost bounds, by the total baseline cost and \(o(M)\) lists. Their densities in their own coordinate windows are at least \(1/(A+1)\). By [the integer selection lemma](discrete_scales.md#integer-selection-lemma) each such block has a passage hitting a dyadic, once K is large enough. Indeed the admissible powers in (4) through \(K-1\), above the fixed lower cutoff, eventually outnumber the bounded allowance of missed scales. The corrections are the fixed sum \(q_1+q_2\), and all the coordinates in a block can be translated to start at zero. Each hit is at a power bounded in terms of K and the other fixed constants.

Take one common power for a positive fraction of the blocks. The corresponding passages have disjoint interiors off Y. Identical ends were already impossible. Parallel projected edges would yield a dyadic at twice the chosen power. A projected simple dyadic cycle on Y would also give a physical dyadic, since the common power multiplies its length. Hence by the [fixed-price projection](many_hub_fans.md#charging-witnesses-on-different-hubs) there are \(O(|Y|)\) passages, a contradiction.

Consequently for every fixed r, only \(o(M)\) inexpensive arm starts lie within r rim positions of a nonbare rim slot with true maximum bounded by any fixed constant. In fact the same holds next to **any** nonbare rim slot, since by (1) all but J of the rim edges have total maximum \(O(M)\). Given a contrary fixed density, a sufficiently high fixed cutoff already preserves half that density. In particular for the arbitrary-price off-rim arms of §2 all but \(o(M)\) starts have arbitrarily long bare neighborhoods along C, in the sense of each fixed radius. This last deduction uses (2) to take the price cutoff on the arms after the contrary density has been specified.

## 5. Remote adjustable returns at these same starts

We also exclude bounded-price adjustable ears near these starts, even when their tips are arbitrarily far apart along C. Use the inexpensive arms as in §4, so Y may include rim sites here. Suppose a matching of proper logical C-ears, including disjoint tips, has uniformly bounded true maxima, each ear offers two whole passages differing by one or two, and a specified tip of each lies within a fixed rim radius r of an arm start. Then
\[
                        \#\{\text{these ears}\}=o(M).           \tag{5}
\]
In §2 one can still allow all the bounded-logical-length arms, of arbitrary maximum, if Y misses C. Indeed by (2) all but an arbitrarily small fraction on scale M have bounded prices. Each arm start is needed by at most \(2r+1\) ears in this assertion.

For the proof suppose a fixed positive density on scale M remains. Keep one ear for each of its distinct nearby starts and one common difference a in \(\{1,2\}\). Discard ears touching Y at cost \(o(M)\). In a full physical lift, two different ear systems or two different arms are already private off their allowed contacts. An arm can intersect only boundedly many ears off the rim, and conversely, since all their logical lengths are bounded, the two lists separately have disjoint open logical supports, and an intersection in a slot requires both its ends in the same support. Thin by a further constant factor to avoid any such intersections between *different* indices. An arm and its own designated ear may overlap. In the test of §4 either its arm is used as an endpoint or its switch as an internal choice, never both.

If a fixed bound on cyclic rim span captures a positive fraction, apply §4 directly. To bound the cost of the old substituted rail portions in that test, first remove neighborhoods of the J exceptions in (1), and then all such intervals meeting a rim step of maximum above a sufficiently large fixed constant. The latter loss is at most a bounded multiple of the number of these steps by the distinct source positions. The shorter arc of each ear now fits a bounded-cost interval within fixed distance of its assigned arm start. The two new passages can each wholly replace the old arc, with difference a. The baseline and any selected changes still have bounded aggregate cost per M as used there. This gives the contradiction.

Thus the ear spans can be assumed uniformly divergent by taking a slow subsequence of thresholds and discarding \(o(M)\) ears. Cut C into bins of summed true maximum at most B, with B a large fixed integer above every tested ear cost, cutting at the exceptional steps first. There are \(O(1+M/B)\) bins. Every ear goes between distinct bins. Thin to an orientation of the bin pairs, retaining a majority for each unordered pair according to which bin contains the specified source. Use one representative per occupied pair. The [adjustable projection](adjustable_projection.md) gives at most
\[
                O\big((1+M/B)B^{7/9}\log^{14/3}(2B)\big)
\]
such pairs. Realize each bin at fixed whole-slot choices on C. The open options of the ears miss these bins and are disjoint, as required in that projection. Choose B large enough that the displayed loss is less than half the remaining ear count. By pairing within each occupied pair of bins there are now \(\Omega(M)\) systems of two ears, with both assigned ends on one bin. Select \(\Omega(M)\) systems with all bins pairwise disjoint, by the \(B+1\) bound on the number of used tips per bin. Constants here may depend on B.

Each system makes a simple substitution in its source bin between the two indicated tips, through the opposite bin and the two ears. Fix one choice on the second ear, using the first for a unit or two-unit change. Charge the first ear's arm position as the designated nearby start. No other open arm is met off C and there is no other original C visit except in the passive bin. Drop systems with either bin hitting a rim site of Y, at cost \(o(M)\).

To justify full privacy in §4, divide C into successive macrointervals of length tending to infinity sufficiently slowly, smaller than one fourth of the minimum remaining cyclic span, with one possible shorter last macrointerval. Discard the \(o(M)\) systems touching a macrointerval boundary or with an assigned start within \(2B+2r+4\) of a boundary. Activate macrointervals independently with probability one half. A positive fraction of the systems have active source and passive other bin. Work **only** on the active macrointervals in the coordinate argument of §4. They form \(o(M)\) paths, and after cutting at Y and the exceptional steps they still do. The passive bins stay entirely off those paths, are disjoint and meet no label. No relevant arm meets them on the rim. In any one of the resulting disjoint blocks of endpoint positions the two endpoint arms are used with only the switches strictly between them. Thus an arm and its own switch are never used together. All disjointness checks in §4 apply, including after switching through the passive bins. Its congruence test holds with equal arm costs by taking a common available price at the chosen starts. This proves (5).

In particular if all starts and intermediate sites of approaches of length at most h to an off-rim Y have fixed bounded degree except at Y, then even bounded-price adjustable departures near a positive fraction of those starts cannot be vertex-disjoint in linear number. This does not apply to unpriced external contacts without some simultaneous choice of their paths.

## 6. Bare chords of unbounded span and the power variant

Under the same bounded-price arm hypotheses, fix an available arm price q, and let p be a fixed positive power of two dividing q (allow \(p=1\)). Consider a matching of C-ears with actual price p available on each, with designated tips within a fixed rim radius r of starts as in §5. Suppose every cyclic logical span tends uniformly to infinity. Then there are only \(o(M)\) such ears. In particular this handles arbitrary **direct chords** of diverging span. For bounded spans §4 still applies when its residue condition holds.

Indeed repeat the pair-of-bins construction in §5, taking the fixed price p throughout. For disjoint bins of at most \(B+1\) physical sites the [signed power projection](SignedTripodSaving.md#statement), in its link case at multiplicity one, bounds the number of occupied pairs by
\[
                              O((1+M/B)B^{.999}).
\]
Fix B large enough to make the count less than one tenth of a contrary linear number of oriented records. On each occupied pair, group records five at a time, dropping at most four. In each group choose three whose tip orders are monotone from the first bin to the second. Keep a linear family with every used bin distinct as before, through the same fixed multiplicity bound per bin.

Realize each bin at fixed full prices and call the physical coordinates of the three tips \(x_1<x_2<x_3\) in the source bin and \(y_1<y_2<y_3\) in the other bin, orienting the second one suitably. On the interval from \(x_1\) to \(x_3\), any two of the three give a route via the second bin with signed change
\[
              h_{ij}=2p+(y_j-y_i)-(x_j-x_i)\qquad(i<j)
\]
relative to that interval. Indeed use the source bin unchanged up to \(x_i\) and after \(x_j\). The common difference divisor of the four options divides
\[
                           h_{12}+h_{23}-h_{13}=2p .
\]
No single route is claimed to give this signed combination.

Keep one profile of the three signed changes, and designate the nearby arm of the first tip. All changes are bounded, so a common profile costs a fixed factor. Use the same active and passive macrointervals as in §5. In the proof of §4 keep every **fourth** position for possible endpoints. In each gap use the three intervening switch intervals to obtain two actual totals differing by exactly \(2p\): use changes \(h_{12}\) and \(h_{23}\) together on the first two intervals, or use \(h_{13}\) alone on the third, all remaining portions fixed. The two choices are genuine paths. Distinct gaps have private changes, including the off-rim supports and passive bins. Take the cheaper total as baseline. Its cost, summed over all the paths, is still \(O(M)\) since each tested interval has bounded length and bounded alternative prices. Taking one residue class modulo \(2p\) and setting \(a=2p,\ q_1=q_2=q\) now satisfies (4). The identical projection contradicts the contrary density.

These statements are written proofs. They do not imply rarity of all hub contacts. In particular the case of long bare neighborhoods carrying many bounded-span returns with a surviving modulus, or no private short returns, still requires a separate analysis.

## 7. Neighborhoods of bounded genuine contacts need further exits

Here we require **slots** to sparse labels, not arbitrary one-path accesses. Fix a true cap K. A rim site is covered if it has an incident logical edge outside the rim, of true maximum at most K, leading to another rim site or to \(Y\), where \(|Y|=o(M)\). Y may include rim sites. Call a rim site distinguished if such a slot leads to Y. Suppose the distinguished set X has size \(\Omega(M)\).

Then for some fixed r, at least \(\Omega(M)\) distinguished sites have an **uncovered** site within r steps along C. In particular there are \(\Omega(M)\) different uncovered sites. More precisely, no subfamily \(X'\subset X\) of size \(\Omega(M)\) can have all but \(o(M)\) of its members at diverging rim distance from the uncovered sites, in the sense of testing each fixed radius.

Use the hypotheses, licenses and slot ordering of §1. The proof is by contradiction along a growing sequence. Pass to a subsequence with a positive lower density of \(X'\) and \(o(M)\) exceptions for each fixed radius, using a slow diagonal if necessary. Delete from \(X'\) its members in Y. Choose one bounded outgoing slot at each covered site outside Y, requiring a Y slot on \(X'\). A choice to a nonlabel rim site is a logical chord. If both ends choose the same chord it remains a single edge. The arms to Y at distinguished starts are private off Y, including when Y lies on C. At a fixed rim distance from \(X'\), only \(o(M)\) sites touch a nonbare rim step by §4. Thus in the stationary line event with a distinguished start, every rim step will be bare.

### Receiver multiplicity and span

At each rim label count the incoming chosen chords, counting each directed choice once. Their total is at most m. We can add \(o(M)\) rim sites to Y so that the remaining incoming multiplicities are uniformly integrable at scale M, in the sense that sums of these multiplicities above a fixed threshold have vanishing upper limiting fraction as the threshold grows. Indeed pass to a subsequence with limiting normalized masses at every fixed positive multiplicity. These masses sum to at most one when normalized by m. Put sites above a slowly increasing cutoff into Y, taking a cutoff slow enough for convergence of every partial sum through it. This gives the assertion just as in [the truncation of approach counts](line_tight.md#truncating-the-counts-of-approaches). Discard starts in the enlarged Y. Redirect a retained choice ending there to a Y slot, still using its actual full restoration. This new type is disjoint off Y across retained bases. The distinguished starts initially assigned in Y are still present except at \(o(M)\) positions.

For each fixed radius r from \(X'\), the remaining selected chord spans on this part of the rim are tight **by count of starts**. Otherwise a positive fraction there have cyclic span tending uniformly to infinity on a further subsequence, by slow choice of thresholds. Retain those between sites with bounded incoming multiplicities, losing an arbitrarily small fixed fraction. At origins this loss is small by the total count of high-multiplicity sites and one outgoing choice per origin. At destinations use uniform integrability. We now have a linear matching by greedy thinning. Nonbare matches of positive density contradict §5 by the genuine unit step within the cap. Bare matches of positive density contradict §6 with \(p=1\). In these applications the tested arms are the original bounded ones from \(X'\), one for each nearby assigned site, at a loss of at most \(2r+1\) and a fixed number of choices of their price. Where an arm's other end is a rim site in Y we do not use the tail assertion from §2.

### The marked line

Root at a uniform rim index and read the oriented rim as a stationary word. Retain the \(X'\) flags, coverage, bare rim indicators, choices to labels, and the signed index displacements of the other choices, compactifying the integers by escape to infinity. For each choice keep the full finite two-terminal graph oriented from the source. At fixed K there is a uniform order bound as in [conditional line transfer](finite_component_lines.md#1-statement). This gives a subsequential law by finite windows. Condition on the shift-invariant positive event that some index is in \(X'\).

Almost surely every index is covered, belongs to the retained rim outside Y, and has bare rim steps and a finite selected choice, a finite-span chord or a bounded-order slot to a deleted label. This follows first for indices within each fixed distance from \(X'\) by the preceding estimates and then simultaneously by stationarity and countable exhaustion. In particular we make **no** assumption that a uniform site of the original graph has bounded degree. Incoming edges in the new line law are obtained only from the selected finite displacements. The expected number of these arrivals is at most one by stationarity and the single outgoing choice. Lost arrivals from arbitrarily far sites were never needed to supply the degree at their destinations.

Build an infinite graph on this bare integer line and the complete chosen slots. For a chord keep one copy with its two actual ends. In a slot to Y remove the label vertex and mark its former neighbors in the slot. Interior vertices are private, and a base can be marked directly by at most its own outgoing choice. Thus there is at most one mark per physical vertex. Every remaining vertex has degree at least three counting each mark as one extra incidence. All the remaining vertices of a deleted-label slot are connected to its base, because the slot is a through graph. The graph is connected, locally finite and has at least one mark.

This law admits uniform physical rooting with finite expected degree. Allocate each chord interior to its selecting site, taking the earlier one on the oriented integer line for a double choice. Allocate each remaining slot interior at a deleted label to its base. Each line cell including its base has size at least one and at most a constant depending on K. Bias by its size and choose a uniform site in that cell. The resulting law is unimodular, by summing any transport over the sites in the sending and receiving cells, applying stationarity on the indices and dividing by mean cell size. Its mean degree is finite by the bounded size of each owned graph and the expected incoming count. It retains the distinguished directed line with positive root probability.

### The apex test and contradiction

The entire graph stays simple and avoids dyadics even upon joining every mark to a common fresh apex. Simplicity was checked by the single mark convention and by local transfer of the genuine slots. A cycle missing the apex transfers directly to the physical graph. For a dyadic through the apex, take a finite witness recording only its used line positions and slot data, all within a fixed interval of the integer line. A positive occurrence probability gives \(\Omega(M)\) disjoint index intervals with that witness by stationarity, countable exhaustion and finite transfer. One can require the whole interval to miss the enlarged Y on the original rim since the radius is fixed. In each such copy the two final incidences go to the actual labels. Equal labels give a genuine forbidden cycle. Otherwise the witnesses are equal-power paths between labels with pairwise disjoint interiors off Y, because every used slot has its base and every used chord has both ends in its own interval. The fixed-power projection gives \(O(|Y|)\), impossible. This also covers two incidences from the same slot, whose actual labels necessarily agree.

We can therefore apply the marked case of [the block dichotomy](unique_block.md#proof) and [the line-event exclusion](local_reservoir.md#the-line-event-cannot-have-marks). To be explicit about the scope, we use only the unimodular **marked** case with finite mean degree, the direct common-apex test, and the finite comparisons of [the marked construction](apex_limit.md). Those comparisons hold because the growing sequence of genuine derivations strictly below N implies \(N=\infty\). No assertion about unmarked components requiring additional finite approximations or two-defect tests is used. In that case the finite-block and multiple-infinite-block exclusions give a unique infinite block with only finite groups attached. The graph here has at most two ends already, since it consists of an integer line with finite chord interiors and finite attached groups. The [two-ended marked exclusion](two_ended_marks.md) leaves the one-ended case. In it the [power arm and change calculation](one_end_marks.md#other-possible-costs) and installation on the line give the contradiction in the line-event exclusion. Thus a marked component carrying this line is impossible. This proves §7.

An equivalent interpretation of the conclusion is that the remaining uncovered sites have to use either larger true prices or actual neighbors outside \(C\cup Y\). It does not replace a path of several logical slots by a direct slot, which could lose the degree hypothesis at an interior station.

The [finite controls](check_sparse_label_arms.py) and [receipt](check_sparse_label_arms.txt) test reversal losses through six roles in each cyclic order, the three-switch arithmetic and the bin margin inequality. They do not verify the limit or order-comparison arguments.

## 8. The cap at covered sites can be tight instead of fixed

There is a stronger reading of §7. At each index designate \(\Omega(M)\) rim sites with slots to Y whose true maxima are tight by number. For the distinguished sites choose these slots. At every other rim site choose a cheapest-maximum off-rim slot ending on \(C\cup Y\), setting the price to infinity if none exists. These choices **cannot be tight in each fixed rim neighborhood of the distinguished set**. Equivalently, for some fixed r there is a positive fraction on scale M at distance at most r whose chosen maxima diverge, after taking a subsequence. In particular, when Y lies off C, a linear number of sites with any direct slots to Y meets the initial tightness condition by §2.

Here the probability statement counts sites of C, not incoming choices. Suppose to the contrary there is tightness at every such fixed radius. The construction of the stationary marked line in §7 through the apex test is unchanged, except as follows.

* For any contrary positive density of disjoint selected chords near the distinguished starts we first take a fixed cutoff large enough to retain a positive density by tightness. This also works for the arm costs at the nearby starts since a bounded number of tips is charged to any one start. Thus §§4–6 still apply to show the chord spans tight and the line edges bare. In fact **every retained finite-displacement chord is bare**. Otherwise for fixed displacement, cost and distance to a distinguished start we obtain positive density of a nonbare choice. Equal displacements give a matching up to constant loss, contradicting §5.
* Record the slot decorations with compactification by escape at infinite maximum. Every chosen slot is finite in the limiting invariant event and bounded-order tests involve just a finite pattern. This still proves simplicity and the common apex test exactly as in §7. The changed hypothesis does not imply that the **mean order** of a private decoration is finite. Do not reroot on all the physical sites here.

Instead let B be the integer line with its bare finite-displacement chords only, keeping the finite genuine attachments to an apex as decorations. Every bivalent of B has such an attachment, each interior vertex of an attachment is full, and all attachments are private off the common apex. B itself is unimodular with finite mean degree by stationarity on the integer line and the expected incoming count. This is a Hamiltonian line on **all** sites of B. The following details allow the marked line exclusion with no volume moment on the attachments.

Every cutvertex of B separates its two infinite tails since deleting one line site leaves just those two path portions. A nonempty stationary set of cutvertices is unbounded in both directions, by stationarity or transport to an extremal member. Then all blocks are finite, arranged consecutively, with their two live corners the cutvertices, counting bridges separately. If there is no cutvertex B is 2-connected with one or two ends.

* In the one-ended case use [the marked one-end calculation](one_end_marks.md#other-possible-costs) and [the line installation](local_reservoir.md#the-line-event-cannot-have-marks). Their block law here is B itself with stationary finite decorations. In particular the change gcd cannot be zero. A chord would already change a finite line interval, and without chords there are two ends. The existence of the power arm in that argument uses the actual private groups in finite tests only. The changed and armed patches recur with bounded cost on each selected pattern, and the installation and clock use only line-root stationarity.
* In the two-ended 2-connected case the [marked two-end proof](two_ended_marks.md) from its guard construction applies to B. Its law on the block with all group data is stationarity here. The finite mean used there for strips and intervening gaps counts **vertices of B**, by allocation to guards. The arm and change options on a recurring bounded witness cost bounded amounts after fixing the witness. The exact-link reductions test the finite groups one configuration at a time. They require no bound on their average volume.
* In the finite-block case every vertex of a block lies on the longitudinal line interval of that block. Suppose there is a nonbridge block. It contains a chord, so at least one turn is variable. For the [stationary turn residue test](apex_recurrence.md) take the sequence of consecutive blocks and bridges rooted at their left cutvertices. The shift to the next cutvertex is stationary by transport. The lengths of their line intervals have finite mean under this rooting, by sending one unit from each site of the half-open interval to its left endpoint. Thus one can use the same turn test, with the core already a double ray and either direction available. Every finite-block passage costs at most its line interval length. The private groups are used only for a selected bounded arm witness and do not enter that clock. This gives the hypotheses of [the variable-turn contradiction](variable_core.md): every bivalent has a private power arm, since merging the two terminals of a genuine nonbare slot gives a duplicate of price two or a comparison with at most one bivalent, and a direct edge has power price one. All remaining finite group and branch tests are the original ones. If there are only bridges, every line site has a power arm. In n consecutive positions with p such arms below a fixed power L the [two-image test](power_columns.md#counting-with-both-ends-of-a-distance-interval) gives \(2p\le n+2L\). After expectations and \(n\to\infty\) the root probability of an arm below L is at most one half. Increasing L contradicts finiteness.

For clarity, in the variable-turn case the only recurrence needed can also be seen directly on this line. Any finite residue witness uses one oriented block traversal with a specified exit-arm price and a specified entry-arm price. Use the first arm on an earlier occurrence and the second on a later one. From the attainable turn differences anywhere choose a finite list with the overall gcd g. Each such option pair occurs with positive stationary frequency on the event it occurs, by countability. Pack the required disjoint changes in bounded groups, using Bézout coefficients to obtain a total step g. There is a recurring finite word containing the prescribed traversal followed by enough of these groups, by recurrence along the line. Use disjoint copies of the word. Take the cheaper baselines and measure coordinates at the starts of the prescribed traversals. A positive density on the line remains with one residue modulo g. Between any two retained traversals the total from the first arm to the second now has the residue of the arm-price sum plus the difference of their positions in the traversal, and at least one independent step g per intervening gap. The [integer selection lemma](discrete_scales.md#integer-selection-lemma) rules out every recurring dyadic residue. This gives the exact test used in the variable-turn proof, even for two options not simultaneously available in a single block.

Thus the absence of a decoration-volume moment causes no loss in this particular Hamiltonian situation. The conclusion forces either true prices diverging on all available direct chord and label choices at a positive density of sites, or genuinely different off-rim exits. It does not decide between them.

## 9. A dichotomy with no price restriction on new neighbors

Take a linear-size distinguished family as in §8. In particular it suffices that \(\Omega(M)\) rim sites have any single slot to an off-rim set of \(o(M)\) labels. Then on a subsequence and within some fixed rim radius of these sites, at least one of the following occurs.

1. There is a matching of \(\Omega(M)\) logical edges from those nearby sites to distinct vertices **outside C**, disjoint also from any prescribed \(o(M)\) destinations.
2. There are \(\Omega(M)\) nearby sites with **no neighbor off C**. At each, every logical edge other than its two rim edges is a chord whose individual true maximum tends uniformly to infinity. Outside the two original marker ends each such site has at least one such chord.

To check this, suppose the first possibility fails at each fixed radius. By slow diagonal choice take increasing radii for which the largest matching to outside C is \(o(M)\), also allowing the prescribed destinations since a matching uses at most their number of extra edges. Add its off-rim destinations to Y. Outside the \(o(M)\) matched starts, all off-rim neighbors in this neighborhood are now in Y, by maximality. We need not remove any on-rim labels that were already in Y.

At each nearby site with an off-rim neighbor choose one corresponding slot to an off-rim label. These choices are tight by §2, with h one and only the off-rim part of Y used as destinations. In particular except at the original negligible losses no positive fraction of nearby sites can simultaneously have an off-rim neighbor and have **all** available chord and label prices diverge. Apply §8 to the enlarged labels, keeping the original distinguished choices. The newly diverging family forced there has, up to \(o(M)\) losses, no off-rim neighbor. This proves the second assertion. The dichotomy concerns a matching of logical edges, without any assertion that a single cycle uses the matching simultaneously.

## 10. If the expensive chords give a matching

Suppose \(X\) consists of a linear number of distinct rim sites with a chosen slot from each to a label \(y\in Y\) **off C**, \(|Y|=o(M)\). At a fixed rim radius r of X assume a matching of \(\Omega(M)\) chords of uniformly diverging true maximum, each with one specified tip in that neighborhood. At most \(2r+1\) such tips require any one site of X, so keep a linear submatching assigned to different sites. These assigned labels must be spread across the cost ladders in the following strong sense.

Put H equal to the smaller of T and the least chord maximum, so \(H\to\infty\). Apply [mixed score ladders](mixed_score_ladders.md) to the submatching, with
\[
             p=O(MH^{-1/100})=o(M)
\]
ladders and \(O(MH^{-1/100})\) discarded chords. Give the two rails of each ladder common rank coordinates as in [the spaced-link argument](sharp_even_word.md#an-ordered-ladder-application). After \(O_r(p+MH^{-1/100})\) further losses every assigned site is on its tip's rail with at least six ranks of margin at both ends. Indeed it suffices to avoid a fixed \(r+8\) ranks of margin for the tip. The assigned sites have uniformly bounded multiplicity per unit rank interval, since each is within r ordinary rim steps of a distinct tip on that rail. Write \(n(y,L)\) for their number with label y in ladder L, taking zero when absent.

Then
\[
              \sum_{y\in Y} \max_L n(y,L)
                           \le O_r(|Y|+M/H)=o(M).              \tag{6}
\]
In particular a bounded number of ladders per label cannot carry a positive fraction. For any fixed K all but \(o(M)\) of these sites use labels occurring in **more** than K different ladders.

For each y choose just one maximizing ladder and its first and last assigned sites in rank order. If the rank separation d is below five, these contribute only \(O_r(1)\) to (6) per y. Otherwise the two label slots give a proper link through y, disjoint between different y. Its interior misses the rungs since they are direct logical chords and y is off C. In each ladder form the rank intervals joining the two sites enlarged by two ranks in both directions. Select disjoint intervals greedily by nonincreasing d. A selected interval of original length d accounts for all its rejected labels within an interval of length at most \(3d+8\). Their **sites in the chosen ladder** are distinct and have bounded multiplicity per unit rank, so it pays \(O_r(d)\) toward (6).

Use the [same-ladder rethreading](sharp_even_word.md#returns-to-the-same-ladder) on these disjoint intervals, requiring no source spacing beyond the margins and disjoint enlargements. It gives two different pairings in each, both using at least \(d-2\) of the original rungs. Install one after another preserving one simple circuit. By the score bound on every circuit this uses at most \(O(M/H)\) rungs in total, since each has score at least H. This proves (6) with no estimate on how often a label is used away from its chosen ladder. If a label occurs in at most K ladders its full contribution is bounded by K times the paid amount, giving the claim.

Repeated labels across many different ladders and the alternative of concentrated large chords to a sparse **on-rim** destination set are not excluded here.
