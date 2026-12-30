# No-rate exclusion for a switch path through occupied labels

30 December 2026 UTC. This proof uses [variable-price return entropy](macroscopic_switch_arms.md#2-the-incidence-bound-with-different-arm-prices), [the contact spread bound](occupied_tail_spacing.md), [small minima](short_relative_arms.md#2-true-minima-are-small-on-the-clipped-scale), and [uneven sumsets](uneven_sumsets.md). It does not require a fixed power saving in the arm's own maximum. The key is to use **one earlier arm to close an installation on a local interval**. If no such closure sees many later arms, a short two-rail cycle comparison suffices. A separate packing recursion sums the local estimates without a rate.

## 1. A physical switched line and the geometric precondition

Use [the same qualified opening](mixed_rim_access.md#1-the-escape) and a maximum mixed-score rim C, with \(T=M\) as in [the local switch calculation](local_switch_arms.md#1-statement). Let \(M\to\infty\). Use private proper C-ears with assigned distinct starts on C, ending at a set of \(o(M)\) sites on C disjoint from the starts. Final sites may repeat. Each ear is a fixed logical path with all its independent whole-slot options, disjoint from the others except possibly at the final sites. Write \(p_i,a_i\) for its true maximum and minimum and \(\ell_i\) for the number of logical steps. Require
\[
                  \min_i p_i\to\infty,\qquad
                  \max_i\frac{\ell_i}{P_i}\to0,\qquad
                                P_i=\min(p_i,M).                 \tag{1}
\]
Only the particular chosen arm paths need satisfy this condition.

Take an arc of C, possibly opened at a single break. Suppose both ends of every arm under consideration have fixed positions on a common physical path of switches over this arc. Use these data:

* The switches are consecutive path sections whose internal sites are private between sections. Each section has either one fixed path of length d, or two simple paths of lengths \(d,d+2\), with the same endpoints. An arm endpoint is a fixed section boundary, and all section options miss the arm supports except at their indicated boundary attachments. If the changes are originally all one unit, subdivide every physical edge once, including in the arms, for the switch tests. A dyadic from this calculation of length at least eight gives a dyadic before subdivision.
* Give each site at a section boundary its integer coordinate, summing d per fixed section and \(d+1\) per switch section. These are the **midpoint coordinates**. Retain also the bit given by the lower-price prefix modulo two. An interval on this axis realizes every price in the parity determined by its two bits within radius equal to its number of switches. Disjoint intervals have simultaneous choices.
* The whole midpoint length is \(O(M)\). Positions of the arm ends are in their true rim order, allowing ties at common receivers. Between any two **starts** in the arc the midpoint difference is at most a fixed multiple of their forward rim score distance. For each individual arm assume its score is at most the forward arc segment's score between its ends, in whichever order those ends occur. The latter condition holds by score maximality. At each selected start require that every interval on the midpoint axis with this start at an end has at least
\[
                              c d'-C_0                            \tag{2}
\]
switches, where \(d'\) denotes that interval's midpoint length and \(c>0,C_0<\infty\) are fixed. Only intervals bounded by section boundaries need be tested. One can equivalently require this after retaining a positive fraction in a proposed linear family.

For clarity about angle scales, require also that for each designated arm the midpoint separation of its two ends is at least \(c_1 P_i\) for fixed \(c_1>0\). We verify this and the other hypotheses from **ordinary local switches** in §7. Fixed sections cause no problem for the incidence bound used below, since we retain regular starts separated by a switch.

**Theorem.** There are \(o(M)\) such arms. In particular in the local application of §7 no separate quantitative rate is needed in (1), regardless of how often the arm-price scales change. In this theorem one truly retains each receiving contact on the switch path. The proof does not treat an interior site missed by one variant as a permanent contact.

We use \(x_i,y_i\) for the midpoint positions of the start and label. Vertex membership at an endpoint always means the actual site there. Let \(\lambda=1\) for the original price convention and \(\lambda=2\) in the subdivision version. Write \(m_i=\lambda a_i\) for a minimum arm cost in midpoint units. The oriented arc can be reversed to retain at least half the arms with \(x_i<y_i\).

## 2. Regularization and close companions

Suppose there are at least \(\delta M\) arms. Keep a linear fraction with the orientation above. As in [the shorter-relative-arm argument](short_relative_arms.md#2-true-minima-are-small-on-the-clipped-scale) we can discard \(o(M)\) so that
\[
                                  a_i=o(P_i)                    \tag{3}
\]
uniformly. We recall the accounting. On the logical multigraph of C with the arms regarded as edges, every simple circuit lifts. Each arm has full independent prices on every such test, since no other C site occurs in its open interior. A pair with the same ends as a C edge is included as a two-edge circuit when necessary. Keep just arms having positive interval excess and use them at their best intervals, with C steps at true minima. Every simple circuit charges the sum of the arm excesses there to the sum of the used C costs by dyadic exclusion. A uniform even edge subset decomposed into simple circuits charges the total positive excess to \(O(M)\), since every edge is a nonbridge and has probability one half, and the true C minimum sum is \(O(M)\).

At each slot with minimum d and maximum p the [signed bound](short_route_agreement.md#1-the-cost-of-a-circuit-union) gives an interval of excess at least \(c_0d-\xi p-C_\xi\), for arbitrary fixed \(\xi>0\) and absolute \(c_0>0\), covering bare steps by the constant. Sum along each arm. The preceding charge, \(\min p_i\to\infty\), and \(\ell_i/p_i\to0\) give \(a_i=o(p_i)\) outside \(o(M)\) records, by slow choice of cutoffs. Also \(\ell_i=o(M)\), so [short-path prices](shadow_prices.md#6-short-physical-minima) give \(a_i=o(M)\), proving (3).

Thin again at constant loss so between every two retained starts the number of switches is at least a fixed fraction of their midpoint distance. Indeed (2) suffices once their integer positions are separated by a fixed sufficiently large constant. All switching sections between consecutive starts can be grouped as in [occupied return entropy](occupied_switch_hubs.md), adjoining any fixed sections to the nearest switch. This keeps all starts as boundaries and each label may be a site inside a grouped step. In a test between x sites alone every intervening switch still gives an independent two-unit change. Also take one majority phase
\[
            \pi(x_i)+\pi(y_i)+m_i\pmod2 ,
\]
where \(\pi\) denotes the boundary bit. The proof will allow either phase. Keep the starts in one of a bounded number of source pieces of score less than half the total score of C, at a constant loss, using the same whole switch path. This is possible by greedy subdivision. It is needed only for cyclic separation of starts in a later test.

We use two precise consequences of [the variable-price incidence argument](macroscopic_switch_arms.md#2-the-incidence-bound-with-different-arm-prices). All constants can depend on the retained density and regularity. For the incidence tests take the arm costs at \(m_i\). The doubled version takes place in the graph with every edge subdivided once, which is dyadic-free since the original graph was simple and dyadic-free. Lose less than half the current contacts so every survivor has at most K cheap dyadic distance scales, for K a fixed sufficiently large integer. A cheap scale at a position counts a mate at the same label in the same phase and side class, for which the sum of their minimum costs is at most a fixed small fraction of the midpoint separation. The proof leading to this conclusion uses only the switch path and its attached arms, not the final installation in the macroscopic theorem.

For every \(D\to\infty\) with \(D\le M\), at any one label the number of surviving starts with \(P_i\le D\) is \(o(D)\), uniformly. In fact the largest \(m_i\) among them is \(o(D)\). In each of the boundedly many side and phase classes split the coordinate hull into eight equal intervals as long as its diameter exceeds a sufficiently large constant times this largest minimum. In a split each position has a cheap mate by taking the farther extreme. Its dyadic scale cannot recur strictly below it, since the next diameter is at most one eighth as large. Thus the depth is at most K. The remaining sites lie in boundedly many intervals of length \(o(D)\), proving the count. Denote the current regular family by R.

The labels of the \(P_i=M\) group number only \(O(1)\). More generally, for each fixed \(\theta>0\), only \(O_\theta(1)\) labels have a record with \(P_i\ge\theta M\). Indeed take one representative per such label. These form a matching of score at least \(\theta M\) apiece. Cut C into boundedly many bins of score diameter less than \(\theta M/2\). Each representative joins different bins. On two fixed bins an increasing or decreasing subsequence of size at least the square root of the pair count gives a single simple zigzag path through those arms, by following the two bins alternately. Its score is \(O(M)\) by clipping on arbitrary paths. This proves the assertion. The preceding per-label count at D equal to M lets us discard \(o(M)\) records and require \(p_i=P_i=o(M)\) uniformly on R. In particular each arm's score is at least its maximum.

We record the isolation argument since its constants will be used **before** considering smaller windows. For every fixed \(K_1\ge1\), a remaining start is isolated if no different j in R at the same label satisfies
\[
                       p_j\le p_i,\qquad
                   |x_i-x_j|\le p_i/K_1 .
\]
There are \(o(M)\) isolated contacts if the number of labels is \(o(M)\). Without that last assumption the same conclusion follows by the distinct-label count below, and the theorem needs no label-count hypothesis.

Set aside at most one highest-priced isolated record per label. Any other isolated i in a dyadic class \([D,2D)\) has another isolated record of at least this price at the same label. By isolation the midpoint distance exceeds \(D/K_1\). The forward score comparison at the starts and their half-score source piece give cyclic score separation at least a fixed multiple of \(D/K_1\). Hence by [the upper-tail label count](occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping) only \(O(MD^{-1/100})\) such labels occur. Its hypotheses hold: scores dominate the true maxima, and (1) ensures the presence of a nonbare slot giving an actual unit step, irrespective of the number of logical steps.

Cut the selected source piece at these scale labels, then cut into bins of internal rim minimum cost at most \(\eta D\), and midpoint extent at most \(D/(2K_1)\) on the listed starts. This costs \(O_{\eta,K_1}(M/D+MD^{-1/100})\) bins using the whole \(O(M)\) minimum and midpoint budgets. Each bin-label pair has at most one isolated start by isolation. The simple bipartite graph of occupied pairs has bounded circumference by [the actual slot incidence test](donor_forest.md#3-a-direct-access-bound-at-each-price-scale). Indeed each projected circuit of s edges has whole disjoint arm choices, distinct label turns and genuine disjoint bin turns. The omitted bare bill on the arms is \(o(sD)\) by (1). The nonbare total maximum is at least \(sD-o(sD)\), with maximum per term at most \(2D\). Each such slot has a unit pair, linear excess cardinality and a positive linear margin at extrema. Thus [uneven sums](uneven_sumsets.md#an-uneven-sumset-test) for s sufficiently large give endpoint losses \(O(D)\), forcing a dyadic when \(\eta\) is sufficiently small. Bounded circumference bounds degeneracy. The resulting class count \(O_{\eta,K_1}(MD^{-1/100})\) is summable over doubling D, proving the isolation assertion.

By letting \(K_1\) grow sufficiently slowly we keep a linear subfamily W. Every member has a fixed distinct mate in R satisfying the same-label, lower-price and gap conditions with \(K_1\to\infty\). Mates need not lie in W or be different for different proposals. The following two estimates now hold uniformly at the price of any retained i:
\[
 \begin{split}
   |x_i-x_{j(i)}|&=o(p_i),\\
    \#\{j\in R:y_j=y_i,\ p_j\le p_i\}&=o(p_i).
 \end{split}                                                       \tag{4}
\]
They concern the regular family chosen once at the original scale, not a new entropy estimate in each local interval.

## 3. One earlier closing arm

Consider an interval J of the midpoint line of length S, and families of W records with both endpoints inside J. We always have \(p_i\le S/c_1\) there by the lower bound on their separation. Let a record 0 inside J have endpoints \(x_0<y_0\). Take records i satisfying
\[
       x_0+\xi S\le x_i\le y_0-\xi S,\qquad y_i>y_0,             \tag{5}
\]
for some fixed \(\xi>0\). Their number is \(o(S)\) uniformly whenever \(S\to\infty\).

At i propose replacing the closed interval between its start and its mate's start by the two arms through their actual shared label. The interval lies strictly inside \((x_0,y_0)\) by (4) and the bound on \(p_i\). Its label lies beyond \(y_0\). Process proposals in nonincreasing order of \(p_i\), retaining disjoint closed intervals with distinct labels. A retained proposal of price D can block only \(o(D)\) starts. Intersections cost \(o(D)\) sites since both the retained and any later intervals have length \(o(D)\) and coordinates are distinct integers. Its label blocks \(o(D)\) more by (4). This also pays for the retained proposal.

Make all these replacements on the section from \(x_0\) to \(y_0\), closing by the minimum of arm 0. We have a **single simple cycle**. The substituted labels all lie outside the retained section, are distinct and are not its ends. No open arm meets a horizontal support and different retained proposals cannot share a start or a mate. All choices of all installed arms are independent, even though the new path between two successive retained contacts may now contain more than one arm.

The sum Q of the **undoubled** prices \(p_i\) of the retained proposals is \(O(S)\). Indeed in actual physical units the unaltered horizontal cost is at most \(2S\), choosing one realization, and the closing price is at most \(S/c_1\). The two arms per proposal have total maxima between Q and \(2Q\), summed over the proposals, since each mate has no larger maximum. Their bare cost is \(o(Q)\) by (1). Use all choices on their nonbare slots, each costing at most \(S/c_1\). If \(Q/S\) were above a sufficiently large constant, the same linear cardinality, margin and [uneven sumset calculation](uneven_sumsets.md#an-uneven-sumset-test) would give a consecutive interval with positive excess in the **actual cycle lengths**, impossible. For the subdivision convention first undo the uniform doubling on this one chosen horizontal realization and on the closing arm. The nonbare menu test is in the original units. This proves the bound, without applying an \(O(M)\) path bound as though it were an \(O(S)\) bound.

Summing \(o(p_i)\) blocked starts over the selected indices now gives \(o(S)\) as asserted. In particular it costs nothing that the earlier closing arm may have a price projection entirely different from the proposals. It is used only as one fixed minimum option.

## 4. A relative-scale sparsity assertion

For each fixed \(\zeta>0\), uniformly for intervals J of length S tending to infinity,
\[
             \#\{i\in W:x_i,y_i\in J,\quad y_i-x_i\ge\zeta S\}
                                     =o(S).                      \tag{6}
\]
Suppose otherwise. By cutting J into a fixed number of subintervals of length below \(\zeta S/10\), keep \(n\ge\delta' S\) records whose starts lie in an earlier subinterval X and labels in a later subinterval Y. These two subintervals are separated by at least \(\zeta S/2\). Keep any one phase if needed. We will approximate an order-reversing relation to arbitrary fixed precision. A fully monotone subsequence of linear size is **not** being assumed.

Fix a small \(\eta>0\), to be chosen after all constants below. Partition Y in ascending order into finitely many bins of width at most \(\eta S\). For any one bin beginning at b, find the earliest contact of the n whose label is strictly below b, if it exists. Call this contact 0. For every subsequent contact i in that bin, \(y_i>y_0\). Apart from contacts at source distance below \(\xi S\) of \(x_0\), these are counted by (5) when \(\xi<\zeta/2\), using also the separation of X and Y. There are at most \(\xi S+1\) contacts at those shorter distances. Choose \(\xi\) small enough for the fixed number of bins, and omit all the indicated subsequent contacts. If a bin consists of sites with a shared endpoint on a partition boundary use disjoint half-open bins, putting the last endpoint in the last bin. For each fixed \(\eta\) at least \(3n/4\) contacts remain eventually.

Read these remaining contacts in increasing x order and put \(f_i=\min_{j\le i}y_j\) in this order. Then
\[
                     f_i\le y_i\le f_i+\eta S .
\]
Indeed a larger rise above the minimum would place an earlier label strictly below the bin beginning at \(y_i\)'s bin. Choose U a sufficiently large constant depending on \(\delta'\). Discard all contacts in any interval \([x_i,x_j]\) for which \(f_i-f_j>U(x_j-x_i)\). Greedy selection of disjoint intervals in decreasing length charges at most \(4S/U\) integer sites. Each selected interval pays for all shorter intersecting intervals by threefold enlargement, and the f decreases on disjoint intervals sum to at most S. Hence at least \(n/2\) contacts remain. Keep the old values of f.

Set \(z_i=x_i-f_i\). They are distinct increasing integer sites in a range at most \(2S\), with
\[
             x_j-x_i\ \ge\ (z_j-z_i)/(1+U).
\]
The actual cycle formed from the two arms at minima, the X segment and the Y segment has midpoint
\[
             B_{ij}=x_j-x_i+|y_j-y_i|+m_i+m_j .
\]
The Y segment can be trivial. It is disjoint from the X segment, and both are available simultaneously. By the common phase the cycle is even. It offers every even price within the total switch count of its midpoint. By (2) this count is at least \(c(x_j-x_i)-C_0\). Furthermore
\[
                          |B_{ij}-(z_j-z_i)|\le2\eta S+o(S),      \tag{7}
\]
using (3) and \(P_i\le S/c_1\).

Enclose the z sites in a translated half-open dyadic cell of integer length between \(4S\) and \(8S\), increasing the upper allowance by a fixed rounding factor if needed. Choose a fixed power of two F larger than \(100(1+U)/c\), increasing it also above 100. In each parent of length \(2R\) split into F equal children. Occupied opposite children would give a pair with \(|z_j-z_i-R|\le2R/F\). By (7) such a pair attains the dyadic R for large S, provided \(\eta S\le R/F\). Indeed the total midpoint error is at most \(5R/F\) eventually for any fixed number of rounds, whereas the available radius exceeds that error.

Choose a fixed number of rounds so halving the total occupied length at each round leaves fewer than \(\delta' S/2\) integer positions. Take \(\eta\) small enough for all these rounds, then \(\xi\) sufficiently small, then S large. Every R used tends to infinity with S and all child lengths are integers. This contradicts the surviving site count and proves (6). This argument only used the angular test for a **fixed number** of scales, which is why no rate of convergence in (3) was needed.

## 5. A parent cannot be covered by small children

Every \(i\in W\) gives a closed interval \(I_i=[x_i,y_i]\) of length \(w_i\ge c_1 P_i\to\infty\) uniformly. Its direct minimum arm has price \(m_i=o(w_i)\) in midpoint units. Choose \(0<\varepsilon<\min(1/100,c/100)\), fixed. For each parent interval I in this family, of length w, any system of pairwise disjoint closed child intervals strictly inside I, each of length at most \(\varepsilon w\), has
\[
                              \sum_{\rm child} w_i < .95w .       \tag{8}
\]
The assertion also holds when a child shares the parent's left or right endpoint **after omitting** the at most two children touching those endpoints. We shall only use strict interiors.

Suppose otherwise using strict children. Close the whole I section with its minimum parent arm. Replacing a child interval by its own minimum arm preserves simplicity, since its ends are at the exact positions removed, both strictly inside I, and the closed child intervals are disjoint. In particular a shared receiving site cannot occur among these selected arms or coincide with the parent receiver. The original order of the sites is the only order used here.

Let \(\nu\) be the common phase. The initial cycle has parity \(\nu\), and each replacement toggles parity by \(\nu\). If \(\nu=0\), make the replacements one at a time. If \(\nu=1\), make the rightmost one first and thereafter use pairs from right to left, leaving the leftmost unused if necessary. In both cases use right-to-left order. All tested stages are even, starting at the unaltered interval in the first case and just after the first replacement in the second.

Take a power of two R in \((w/3,2w/3]\). The initial tested midpoint is above R, and the final one is below R since it is at most \((.05+\varepsilon)w+o(w)\). It falls by at most \(2\varepsilon w\) per stage. At its first crossing of R the still unaltered horizontal intervals have total length at least \(w/3-2\varepsilon w-o(w)\). The error term includes all chosen arm costs by their uniform relative smallness. All the intervening unaltered gaps have **a start at one end** except the last. Indeed they go from the parent start to the first used child start or from a child's label to the next child's start. The last gap, between the rightmost used child label and the parent label, has length at most \(.05w\) since the rightmost child was used first. This is the reason for that order. The number of children is \(o(w)\) uniformly by the diverging minimum length. Apply (2) to the other gaps. They supply at least \(cw/5\) independent switches for large w, enough to bridge the crossing in even increments. This gives an actual dyadic and proves (8).

## 6. Summing without any uniform asymptotic rate

In the entire midpoint axis choose disjoint closed intervals of W greedily by nonincreasing length. For each selected parent I, of length w, consider all still unassigned intervals meeting it at the time of selection. Their lengths are at most w and they lie in the threefold enlargement of I. Pay immediately for those of length greater than \(\varepsilon w\), including the parent, by (6) with \(\zeta=\varepsilon/3\). These cost \(o(w)\) uniformly. Among the other intervals meeting I, those not strictly inside it have starts within \(\varepsilon w\) of a boundary, at cost at most \(4\varepsilon w+4\) by integer coordinates. Keep **only** the remaining intervals for recursion within I, assigning each to this first selected parent that meets it.

At the next level select disjoint closed intervals greedily within each parent's assigned set. Their lengths sum to at most \(.95w\) by (8). All intervals intersecting them are treated by the same rules. The process is finite on a fixed input, and the total of the lengths selected over all levels is at most twenty times the whole midpoint length. The latter is \(O(M)\). Consequently the total count in W is at most
\[
                           C\varepsilon M+o(M)
\]
for an absolute C allowing dependence on the original axis length bound. Here \(\varepsilon\) was fixed after W had positive lower density and does not affect that density. The error in (6) can depend on it. Take \(\varepsilon\) sufficiently small, obtaining a contradiction.

The use of (6) was always with a denominator at least the minimum interval length, so the uniform little-oh terms remain valid even at the very last level. No arbitrary summation over \(O(\log M)\) classes is involved.

## 7. Initial data from local switches on a rim

Here is a direct application. Suppose an arm family of size \(\Omega(M)\) satisfies (1) with \(o(M)\) labels. At each of its starts assume a fixed-radius rim section has two actual physical substitutions of bounded cost and difference one or two, as in [local extraction](local_switch_arms.md#9-switches-available-near-contacts-without-an-initial-regular-clock), with supports private or of bounded overlap off their own rim intervals. The conclusion is that this is impossible.

Thin by spacing starts and bounded-cost conflicts exactly as there, keeping one common difference. This works with unbounded arm lengths: direct every conflict with the interior or an edge of another arm **from the bounded-cost substitution**. Outgoing degree is bounded because different arms have disjoint interiors and edges. No bound is taken on the number of other switches meeting a single arm. Remove records with their test intervals touching any receiving label. There are only \(o(M)\) such records by the spacing and bounded radius. Cut the rim at one fixed place and remove tests meeting that place at bounded cost.

Reserve every other record as an arm start and keep the switches at the intervening records only. Their intervals are strictly between the adjacent reserved starts. Use the rim at true minima elsewhere and take cheaper options for a physical baseline. All starts and **all retained labels** now occur at fixed positions in the original order, and all retained arms miss every switch interior. No retained arm meets any unchanged physical rim slot internally since the logical arms are proper. Use the optional doubling of §1 if the changes are one. Each interval between consecutive reserved starts contains a switch. The total midpoint length is \(O(M)\) by the sum of true minima on C and bounded cost per substitution.

We verify the remaining regularity explicitly. Each midpoint difference between reserved starts is at most a fixed multiple of the forward score distance. Indeed each original slot's minimum is at most its score for all sufficiently large M. For the individually clipped edges this follows by [short-path pricing](shadow_prices.md#6-short-physical-minima), and elsewhere directly. Each bounded substitution occupies at least one old step. The optional factor two is harmless.

Among intervals with endpoints at any of the retained contacts or receivers, eliminate starts contained in intervals with forward score distance more than K times their midpoint length. Greedily take disjoint such intervals in decreasing midpoint length. Their total midpoint length is \(O(M/K)\) by disjointness of the corresponding score arcs. Integer counting on their threefold enlargements costs \(O(M/K)\) starts. Take fixed K sufficiently large. Then for each remaining arm the shorter score distance between its tips is at least its own score by maximality. The latter is at least \(P_i\) since \(T=M\). Hence \(|x_i-y_i|\ge P_i/K\) as required.

For (2), consider all positive-length intervals of section boundaries with fewer than \(c d'-C_0\) switches, taking \(C_0=4\). Each such interval contains at most its number of switches plus one of the original reserved starts. Use a subfamily covering their union with multiplicity at most two. For a finite family of closed real intervals one can take an inclusion-minimal subcover, since a middle interval among three overlapping ones would be redundant after ordering by their left endpoints and excluding containments. The starts lost in this union number at most twice c times the total midpoint length. Choose fixed c small. This leaves a positive fraction of valid origins and (2) on all required intervals. Initial contacts no longer retained need not be removed from the path system.

This completes the extraction with exactly the occupied-label hypothesis of §1. In particular the same result applies near nonbare rim steps, since all but an arbitrarily small fixed fraction of them have bounded maximum by clipping. All substantive comparison statements here are written arguments. The proof does not include arms with a nonvanishing unpaid unit fraction in their own price.

## 8. Uniform interpretation and several routes at the same arm

For fixed switch data constants and a prescribed positive lower density \(\delta\), the theorem gives a sufficiently small **constant** \(c_\delta>0\) for which \(\delta M\) contacts satisfying \(\ell_i\le c_\delta\min(p_i,M)\) are impossible at uniformly growing prices and \(o(M)\) labels. Otherwise take counterexamples with constants decreasing to zero, choosing the stage in each sequence so the price lower threshold and the inverse label density also tend to infinity. This contradicts (1). The conclusion is uniform at the specified density. It is not the claim that for one fixed c all possible lower densities are excluded.

The same proof also applies when arm i consists of a private collection of actual physical options, all joining the same contacts and projecting to proper C-ears, with the following properties. The option set \(A_i\) of true prices has minimum \(a_i\), maximum \(p_i\), a unit step and \(|A_i|-1\ge c_2 p_i\) for a positive fixed \(c_2\). Require the small minima (3), allowing an initial \(o(M)\) loss. The supports of all choices are disjoint between records off the final receiving sites and obey the same switching privacy. The designated score of a record can use a different projection from the small minimum and unit step. There is no separate length condition on a single such projection.

Indeed take a projection achieving \(p_i\), of score at least \(P_i\). This suffices for the high matching and midpoint separation tests. After the top discard \(p_i<M\) the designated score is at least every offered price. Thus [the route version](off_rim_price_tail.md#2-ladder-version-for-private-changes) works in the upper-tail count. In either projection argument or local installation, use the entire menu \(A_i\) as a single variable term with maximum at most the actual scale bound. Its excess cardinality is linear, its maximum minus twice its minimum is at least half its maximum by (3), and its unit step gives difference gcd one. The same uneven sumset argument now needs no extra charge for bare steps in those arms. The later angular and coverage tests only use the actual minimum choices.

As a concrete sufficient test suppose each collection is the full terminal menu of a connected physical subgraph with \(z_i=o(p_i)\) sites of degree less than three, with the same support and projection hypotheses. On the subfamily with \(p_i=O(M)\), the [unit-pair test](physical_tile_cut.md), [linear terminal cardinality](linear_terminal_unbounded.md) and [the connected signed bound](general_signed_distance.md) give all the requirements. For the minimum use the same positive-excess charge as in §2 and
\[
            E(A_i)\ge c_0a_i-\xi p_i-C_\xi(z_i+1)
\]
for any fixed \(\xi>0\). Thus \(a_i=o(p_i)\) uniformly after \(o(M)\) losses, implying (3) under the indicated price cap. One can remove this cap if additionally the large-price subgraphs each admit a terminal path of \(o(M)\) logical steps with the whole true choices along it, since [short-path minima](shadow_prices.md#6-short-physical-minima) then give \(a_i=o(M)\) as well.

This last version covers multiple genuinely interchangeable projections. It does not upgrade a three-value list to a full connected subgraph when extra contacts would invalidate the required paths or their privacy.

The [finite controls](check_no_rate_switches.py) and [receipt](check_no_rate_switches.txt) exercise coarse orders with repeated labels, vertex privacy of the local installation, the right-to-left parity choice and the interval charges. They do not certify the existence of the hypothesized graphs or the limiting steps.
