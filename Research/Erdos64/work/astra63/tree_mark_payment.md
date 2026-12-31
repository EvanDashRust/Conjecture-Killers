# A negative bound through arbitrarily large trees of real edges

31 December 2026 UTC. This is a second use of [the marked network states](sp_mark_transfer.md) with a different integer certificate. The new estimate allows literal bare edges at **every** junction. A connected tree of such edges is handled in one calculation, and a connected graph with a single cycle of length at least fifteen is allowed too. The main restriction is on the incidence pattern of the intervening networks. We must count each discarded extra edge or repeated link. There is no unrestricted bound on those charges here.

## 1. A physical form of the result

Start with a marked graph F, as in [the ordinary arm construction](marked_block_payment.md#3-ordinary-arms-in-the-marked-graph). On the part used in this calculation assume no simple path of length \(2,6,14,30\) joins distinct marks. The comparison at thirty matters. A mark may for example represent one actual edge to one common deleted high site in a dyadic-free graph. The score is one at a marked bivalent, minus one at a marked leaf, minus two at an unmarked bivalent, and zero above degree two. More generally the symbol comparisons and scores of that construction suffice.

Use actual unmarked junctions of degree at least three with the following structure.

* Some single edges among the junctions, called the bare edges of the calculation, form components called cells. Include isolated vertices. Each cell is a tree or is unicyclic with cycle length at least fifteen.
* There are m retained links. Each is an ordinary two-pole network between junctions of **distinct** cells. Each unordered pair of cells carries at most one retained link. Use a state of [the ordinary two-terminal table](sp_mark_transfer.md#2-the-network-summaries) with \(1\notin P\), which always applies to a series-parallel network with no direct edge. A slot between two different junctions with a direct edge and a proper parallel alternative may use the latter alone if its internal scores are all covered. The junctions themselves carry no score. In particular removing just the direct parallel edge loses no internal site.
* There are a unilateral arms of either the rooted bridge or rooted block types of [the earlier tables](marked_block_payment.md#3-ordinary-arms-in-the-marked-graph), each based at one junction. Count one incidence per arm even for a block arm.
* The indicated links and arms have private interiors, also off all junctions. Each displayed price claim is for physical paths in that member. As in the earlier proof one may use symbolic arm prices in place of physical ones if the ordinary symbol comparisons hold and all separate symbols have private supporting arms.
* Allow s additional empty incidences anywhere, making the count of incident bare edges, links, arms and empty incidences at least three at every junction. They carry no prices. There is no score credited to their interiors.

Let W be the sum of the upper scores of the individual links and arms, **before** doing any summation across cells. If a link or arm uses an adjusted score, the adjustment still has to be paid separately. The computer-assisted bound is
\[
                  \boxed{\quad W\le 1.52s-0.05m-0.08a.\quad}             \tag{1}
\]
All decimals in this proof are exact. Neither the number nor the order of the cells appears. The bound depends on the simple pattern of retained links, not on planarity or a bound on junction degrees.

For example let F be connected, with minimum degree two, every mark on a bivalent, and at least one site of degree at least three. Take its high sites (degree at least three) as junctions, suppressing all bivalents into links. Assume the resulting graph has no loop, as holds when F is 2-connected. The induced graph on high sites gives the bare edges. Omit d of those edges so the cells satisfy the first condition. From the longer links discard j so the retained ones join distinct cells and give a simple graph on them. The retained links may be arbitrarily long, and every discarded longer link has score at most two by [the string bound](block_mark_strings.md#1-a-string-of-arbitrary-length), or the ordinary link check. Put two empty incidences at the ends of every discarded link or edge. If F has u directly marked and v unmarked bivalents, then
\[
                   u-2v\le 3.04 d+5.04 j-0.05m .                \tag{2}
\]
In the setting where F results from deleting just one high site x of B and the indicated assumptions hold, \(u=d_B(x)\), \(v=b(B)\). Indeed no neighbor of x is left as a leaf, and the low-neighbor hypothesis in the earlier high-incidence statement makes every neighbor a marked bivalent. Thus no such graph with \(d=j=0\) can have \(d_B(x)\ge 2b(B)\) when m is positive. In particular if B is cubic and \(F=B-x\) is 2-connected, (2) applies to its three marks without an order license. This conclusion is conditional on the incidences and charges just stated.

## 2. The table

Use masks \(a\subseteq[1,7]\), indexed in the [integer certificate](tree_mark_values.h) by \(\sum_{i\in a}2^i\). For any masks write \(a\sim b\) if their pair sums avoid \(2,6,14\). Restricting to masks through seven, there are 2,592 ordered pairs \(a\sim b\). In lexicographic order of the two integer indices the certificate supplies an integer \(T(a,b)\) on each such pair. These are in units of \(1/1000\). Use \(S_d a\) for a shifted by d and truncated through seven.

The following are finite inequalities verified in §6. The first two are for any three pairwise compatible masks a,b,c.
\[
\begin{aligned}
  T(a,b\cup c)+T(b,a\cup c)+T(c,a\cup b)&\le0,                       \tag{3}\\
  T(a,b\cup c)+T(b,a\cup c)&\le T(S_d(a\cup b),q) .                  \tag{4}
\end{aligned}
\]
In (4) require also \(d\in\{0,1\},\ c=S_d q,\ S_d(a\cup b)\sim q\). The empty mask always satisfies \(T(\varnothing,h)\ge-1460\).

Take an ordinary link state, using the notation \(P,l,r,L,U,Z,w\) from the network proof. Here Z is the disjoint-pair mask, not an exceptional set. Require \(1\notin P\). A link is designated high in this proof only when w is zero and **both** l and r contain \([7,14]\). The incidence masks are \(\bar l=l\cap[1,7]\), \(\bar r=r\cap[1,7]\). For compatible environments h and k through seven, suppose
\[
          (l\cup L)\sim h,\quad (r\cup U)\sim k,\quad
                       (h+P+k)\cap\{2,6,14\}=\varnothing.
\]
Then
\[
      T(\bar l,h)+T(\bar r,k)\ge 1000w+164-170[\text{high link}].       \tag{5}
\]
For an arm with table entry \((w,D)\) and \(D\sim h\) the verification gives
\[
                  T(D\cap[1,7],h)\ge 1000w+140 .                      \tag{6}
\]

## 3. Summing at a cell

If a junction has more than three incidences, represent it by an abstract trivalent tree of zero-length internal edges, distributing its incidences over that tree. These edges record a single site. Collapse them again for every actual passage. All edges originally in the cell have length one. The split tree or unicyclic graph still has no cycle of length below fifteen. Each split node now has exactly three directions including exterior incidences.

For each exterior incidence its signal is precisely its mask from (5) or (6), or the empty mask at an empty incidence. For a cell edge \(uv\), the signal received by u from v consists of all prices through seven obtained by starting along that edge, continuing without a reversal in the cell, then using the mask of one exterior incidence at the site reached. Add all traversed edge lengths. These signals are defined directly by paths, even around a cycle. There is no zero-length cycle. Thus if the signals at v from the other two directions are a,b, the signal at u from v is exactly \(S_d(a\cup b)\) at edge length d.

At a split node the masks from different directions are pairwise compatible. Indeed a walk of length through seven in a cell cannot wrap around its cycle. Two walks in different directions with those length bounds cannot meet again, since that would give a cycle of length at most fourteen. They cannot use the same exterior incidence. On collapsing the zero trees they remain disjoint away from the initial physical site: any extra meeting after contraction would either give a cycle with the same length bound by joining inside a zero tree, or be at that initial site. The exterior reduced witnesses on different incidences are private and miss all junctions except their own bases. Joining gives an actual prohibited path if compatibility failed. In particular both comparisons in (4) are legitimate, one at each endpoint. The definition of the signals needs only one witness at a time.

For each exterior incidence whose signal is a and whose other two incoming signals have union h, use cost \(T(a,h)\). Sum these costs over a cell. The sum is nonpositive:

* On a tree, orient every internal edge toward a fixed node. Use (4) at each nonroot split node, with a,b for its two inputs off the parent and c the price signal from its parent. The right side is the incidence cost for the same edge at the parent. Use (3) at the root. All internal-edge terms cancel.
* In a unicyclic cell, orient the cycle consistently and every off-cycle edge toward the cycle. Every node now has a parent. Use (4) everywhere, including the cycle nodes, and cancel the internal terms in precisely the same way. No traversal wrapping around the cycle is used in any individual comparison.

This works as well for a singleton junction, with no internal edge before splitting.

## 4. Checking a link and paying the high rows

At a link with endpoints in cells X and Y, take as h and k the other incoming masks at its two incidence nodes. No other price obtained inside X can use this link, since the initial direction was different, the walks are too short to wrap, and the other end is outside X. The same holds within Y. So the full price L from the X end is compatible with h even if the L witness itself visits the Y end. The adjacent arm providing h never visits that latter end. This proves \((l\cup L)\sim h\), and likewise the other endpoint comparison. For the through constraint use one witness for h, one through price in P, and one witness for k. The two ancillary witnesses lie in different cells until they use their respective exterior incidences. Those incidences cannot be ends of the same other link because the graph of retained links on cells is simple. Even if their far cells or far endpoints agree, the witnesses use reduced paths and miss the far endpoints. Thus all three pieces concatenate simply. This checks the hypotheses of (5). A unary arm is checked the same way at its one incidence.

Write e for the number of high links. We show
\[
                            e\le (2m+a+s)/3 .                         \tag{7}
\]
Work in the actual cell before splitting. An endpoint of a high link offers every price from seven through fourteen. No two such endpoints in this cell can coincide, by the pair \(7+7=14\). No two can have a two-edge cell path between them, by \(14+2+14=30\). These comparisons always use different links since none has both ends in one cell, and their reduced witnesses are private. Thus every cell vertex has at most one neighbor in the set H of such endpoints. For a cell of k vertices and p exterior incidences (including empty ones),
\[
          \sum_{v\in H}\deg_{\rm cell}(v)\le k,\qquad
                           p\ge3|H|-k .
\]
Also \(p\ge k\) since there are at most k cell edges and all incidence degrees are at least three. Hence \(p\ge3|H|/2\). Sum this and use \(\sum |H|=2e\) to give (7).

Combining (3)–(7) for the whole graph gives
\[
  1000W\le1460s-164m+170e-140a
           \le1520s-50m-80a,
\]
as claimed. The coefficient 170 needs the separate argument at thirty. A check missing that distance would not establish the strict negative term in (1).

## 5. Use inside an ordinary opening

For the **ordinary** single-root test the estimate may replace the rigid step of [rigid mark payment](rigid_mark_payment.md#5-accounting-at-the-openings). At a rigid node Q let real single-edge children supply the bare graph and use the surviving nontrivial children as the other links. A parallel child having a direct edge as well as another passage may be used without that direct edge, since its remaining branches retain every child interior and the two junctions are full by the skeleton itself. Dropping that direct child does not lose the signed charges already credited to any deeper rigid nodes. Apply this with no internal punctures.

Omit d single edges and j nontrivial children so the tree and simple-link conditions hold. Use two empty incidences for the missing parent and two for every omission. Each omitted nontrivial child has adjusted score at most two by the ordinary-state bound. With m retained nontrivial children the sum of all adjusted child scores is at most
\[
                           3.04(1+d)+5.04 j-0.05m .
\]
Thus at this opening one may subtract
\[
                     4+\lfloor 3.04(1+d)+5.04 j-0.05 m\rfloor         \tag{8}
\]
and pass up the empty state of score minus four. At a whole rigid top omit the 1 inside \(1+d\) instead, with the outer 4 paying for the possible inserted symbol and the ordinary threshold as in that note. The signed subtractions can again be summed, taking the smaller applicable expression at each node before the final positive part. There is no claim in (8) for nodes with exceptional interior roots.

## 6. Verification

The [checker](check_tree_marks.c) uses [the numerical table](tree_mark_values.h) and [the earlier C checker](check_sp_mark.c) including the explicit return at the end. For example:

~~~sh
cc -O3 check_tree_marks.c -o check_tree_marks
./check_tree_marks
~~~

A numerical linear program was used in finding the table. Verification uses only integers. It reruns the original antichain closure and checks all compatible triples, transmissions at zero and one, and all relevant pairs of environments of the ordinary network states, as well as the nineteen unilateral rows. The [recorded run](check_tree_marks.txt) checks 5,764 compatible triples up to permutation and 34,176 transmissions up to exchanging the two inputs. Of the 7,021 states without price one, twelve are designated high. Across 365,286 link comparisons the smallest margins over \(1000w\) are 166 for ordinary rows and minus four for high ones. The smallest one-arm margin is 149. The verified rounded constants in the proof above are weaker. This is computer-assisted local arithmetic with written geometric and induction arguments.
