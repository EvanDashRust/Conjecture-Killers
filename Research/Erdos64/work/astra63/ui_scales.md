# A degree-free localization estimate for private arms to bottlenecks

This gives one way of controlling multiplicity at unbounded-degree bottlenecks relative to the path mass, irrespective of the ambient order. It assumes adjustable arms. It does not prove that general incident edges provide such arms.

## Statement

Let F be any finite simple dyadic-free graph and h≥1 an integer. Maximize the union A of at most h vertex-disjoint paths in F, with trivial paths allowed, and put m=|A|. Let S be any set of vertices off A. A private arm joins a tip of A to a point of S, with interior off A and S. Suppose the supports of different arms are disjoint except at their S endpoints. In particular the tips on A are distinct. Within each arm suppose that simple paths with those endpoints offer lengths

    b,    p+T,    R ≤ b,    p+max T ≤ b,

where T ranges over a fixed finite list of finite sets of nonnegative integers containing 0 and having gcd 1 or 2. Options in a single support may overlap. There is no upper price hypothesis. For R sufficiently large the number of arms is

    ≤ 2|S| + O(m R^(−2/9) log^(17/3)(2R)).                       (A)

The constants depend only on the menu list. In particular S can be much larger than h. No claim is made here for S meeting A, for arms whose interiors ramify into each other, or for external hubs unavailable in a lengthening of the packing.

The proof uses the finite-menu projection bound in one_hub_fans.md, the elementary order/overlay proof in fan_scales.md, and a weaker point-vertex variant of projection proved below. All file names refer to work/astra63.

## Physical and order conventions

Join the selected paths end-to-end by formal edges to form a list P. Every simple path in this augmented graph has order at most m, by deleting the formal edges. Consequently two arms at one point of S have their tips separated in P by at least the sum of their long prices. Bins at a dyadic scale D consist of consecutive groups of D/128 sites on each physical path separately, allowing a shorter last group. The partitions are nested. Each arm's long path after deleting its A tip is a physical path of b vertices off A. Thus, when there is an arm, all h paths were used and b≤m/h. The number of bins is O(m/D) at any scale D used below, including D up to 2m/h.

Order comparisons always use the long prices. For two different points of S and one return at each between the same two bins, the two tip orders must be opposite whenever the sum of the long prices exceeds the sum of the two gaps. Otherwise the one-reversal path in P is longer. Two interlacing bin pairs each with two such returns in opposite orders at four distinct points of S are also impossible, by the four-ear path of fan_scales.md. Namely, in P order the eight tips are paired 16,25,38,47 and the replacement travels 1,6,7,4,5,2,3,8. The price excess pays for dropping the gaps 12,34,56,78. No parity filtering is required for these comparisons. All projection applications use physical edges only.

## Many arms at one scale

Fix dyadic D with D≤b<2D. Write N=O(m/D) for the number of bins. Each point s∈S has t_s arms of this scale on t_s distinct bins. Two different points cannot share three bins, since in each pair of those bins their orders must reverse. Call a pair of bins heavy if at least four points use both. The graph of heavy pairs is noncrossing by the four-ear comparison, choosing four distinct points. Every k bins therefore span at most 2k heavy pairs.

For dyadic t≥16 restrict to points with t≤t_s<2t. Select bins independently with probability 1/(2t). A point has a probability bounded below by a positive absolute constant of having exactly two selected bins and their pair light. Indeed at least binom(t_s,2)−2t_s pairs are light, and for each pair the probability it is exactly the selected pair is (2t)^(−2)(1−1/(2t))^(t_s−2). Keep one successful point per pair, losing a factor at most three. Joining its two arms gives a private physical ear with a menu of baseline at most 4D, fixing one arm at the long price and varying the other. Distinct points give disjoint supports including disjoint tips. The finite-menu projection bound, applied just to the selected bins, then gives on taking expectations

    #points in class t ≤ O((N/t) D^(7/9) log^(14/3)(2D)).

This bounds the number of arms by O(N D^(7/9) log^(14/3)(2D)) **per class**, independently of t. Sum over 16≤t<D^8, costing O(log D) classes.

For points with t_s≥D^8 there are at most m/D^8 such points. In every bin with at least two of them, choose one pair and join the two arms by the bin turn. This gives paths between the points, private except at their endpoints, with translated menus of baseline at most 5D. Different bins yield disjoint turns. By the three-common-bins observation at most two bins give each pair. Keep one per pair and use the point projection bound (P) below. There are O((m/D^8)D^4) bins with at least two such points. At most D arms are charged per such bin and at most one per remaining bin. Thus this last cost is O(m/D). This step removes any dependence on log m.

Summing the preceding bounds over dyadic D≥R/2 gives the error term in (A) for all arms at points of multiplicity at least 16 in their own scale.

## Points with few arms in each scale

At each point group the remaining arms arbitrarily into triples, leaving at most two ungrouped arms per point over *all* price scales. For a triple with prices a≤b≤c define S' and B' to be the dyadic floors of a+b and a+c. Each point appears in O(1) triples with any given S', because S'/2≤b<2S' and at most 15 arms remain per dyadic price class. The same holds at any given B' by using c. Color triples with constantly many colors so that two triples at the same point with the same S' or with the same B' have different colors. The conflict graph has bounded maximum degree.

Apply the proof of fan_scales.md in one color, with the following precise changes.

* Use a+b as short price and a+c,b+c as long prices. All are at most the P span of their own pair. No Helly cut or cap is needed. The three gaps and price comparison follow as there, with long prices below 4B'. The bins here are the nested physical bins already defined.
* Heavy graphs and the light-pair projection bound use just one S' at a time for short pairs, and one B' at a time for long pairs. Within each such family the points are distinct, hence all supports are disjoint. The menu for each selected pair has baseline at most its long price by varying one arm. This gives O(m R^(−2/9) log^(14/3)(2R)) light triples, with no bit restrictions for the order comparisons.
* For all-heavy triples the entire interval overlay is done with S' fixed, including all pair comparisons between events at different B'. Thus all compared triples still have distinct points. The lists of heavy long labels computed separately at each scale serve only as bin pairs in the reassignment. No route from a witness to a label is used alongside a route from a reassigned event. Hence the overlay bound O(m/S') holds as written, summing to O(m/R).

This counts all triples, proving (A).

## Point projection

Let X be a simple graph whose vertices are physical points and whose logical edges have private physical paths between those points with lengths p+T, p≤B, T as above. Different edge supports can only meet at common endpoints and miss all other points. If the physical graph is dyadic-free, then

    average degree of X = O(B^4)                                     (P)

for B≥2. The exponent is deliberately crude. It suffices that it is absolute. No degree splitting at a physical point is used.

Pass to a common menu, losing a constant factor in average degree. If max T=1, double all prices in this proof to make the difference 2. A dyadic of size at least eight in doubled units still works. Keep logical edges whose baseline parity agrees with the sum of two assigned endpoint bits, retaining at least half by random bits. Now every simple logical cycle lifts to an even baseline, and charging each edge its center w=p+1 (with updated p after any doubling), a cycle with k edges realizes every even value within k−O(1) of its center, by the finite sumset argument of one_hub_fans.md. We have 1≤w≤3B. Denote current average degree by d. Assume d≥C B^4 for a sufficiently large C.

### Vertex expansion without degree splitting

There is an n-vertex subgraph Z of minimum degree at least d/8 in which every subset of size s≤n/2 has at least a s/log²(2s) outside neighbors, for an absolute small a>0. Logarithms here have base two. To see this, recursively peel vertices of degree below d/8 and split any failing set W by replacing the current induced graph with the two graphs on W∪∂W and on the complement of W (thus ∂W is duplicated). All edges except peeled ones survive in at least one child. The two child orders strictly decrease.

The total number M of duplicated vertices, with multiplicity, is at most half the number of final vertex copies, counting peeled vertices as leaves too. Indeed charge |∂W|/|W| to each W vertex, carrying charges along its unique continuation at this split. If later duplicated, charge either continuation, or both for an upper bound. Along each root-to-leaf vertex lineage the sizes of charged sets drop by a factor at least 3/2 at each charge, since the next graph has order at most (1+a)|W|. Thus the total charge per leaf is O(a), at most 1/2 for small a. If the initial order was n₀ then M≤(n₀+M)/2 and at most 2n₀ vertices can have been peeled. Their edges cannot account for all d n₀/2 edges. A nonempty final graph Z follows.

Write L=log(2n). The expansion gives diameter O(L³) by ball growth.

### Short logarithmic range

Suppose L≤K log²(2B) with K a large absolute constant to be chosen. Put q=floor(a d/(100L²)). Take a simple path Q of q logical edges by minimum degree. Deleting its vertices leaves diameter O(L³). Indeed every surviving vertex has at least d/10 surviving neighbors, and sets of size at least d/10 up to half the remaining order have at least a/(2L²) times their size in remaining outside neighbors, even after this deletion. Both endpoints of any Q-subarc therefore admit a connecting path of length O(L³) internally outside Q, using their external neighbors.

Let U be the largest dyadic at most half the total center of Q, so U≥q/4. Use a prefix up to the first center sum ≥U. The prefix has at least q/(12B) edges and overshoots by at most 3B. Closing as above gives a simple logical cycle of center within O(BL³) of U. Since q/(12B)≫B L³ for d≥C B^4 at this logarithmic range, choosing C large also for bounded B, this gives U by the independent menu choices.

### Large logarithmic range

Suppose L>K log²(2B). The large-order argument of adjustable_projection.md applies with vertex expansion. Here are details to justify robustness without any upper degree bound. As there a depth-first search when floor(n/3) vertices are finished has stack length Ω(n/L²), since every exterior neighbor of the finished set is on the stack. Take a simple path Q of q=floor(sqrt n) edges. Delete Q and then repeatedly delete any nonempty set W of at most half the remaining order with fewer than a|W|/(4L²) remaining outside neighbors. Write M for the union of deletions *excluding* Q. Then

    |∂_Z M| ≤ q+1 + a|M|/(4L²).

While |M|≤n/2 this implies |M|=O(qL²). There is no first crossing of n/2. Just before such a crossing the next W would itself have size ≤n/2, and expansion applied directly to W gives |W|=O((q+1+|M|)L²)=O(qL⁴)=o(n). Hence a remainder Y of diameter O(L³) remains.

Let A' consist of Q vertices admitting a path to Y of length at most C₁L³ with no further Q vertex. Then |A'|≥c q/L². Otherwise grow from Q−A' in Z−A'. Until reaching Y, the growing set has size between q/2 and O(qL²) and grows by a factor ≥1+a/(2L²), since A' is small. Within C₁L³ steps this must reach Y. Trimming to the last Q vertex contradicts the definition of A'. Thus each pair of distinct A' vertices has a joining path of length O(L³) internally off Q, by erasing loops in their two approaches joined inside Y.

Take increasing prefix center coordinates x_i on Q. For i<j in A' a return as above contributes at most H=C₂ B L³ to the center. Thus for dyadic U≥128 B H one cannot have

    |x_j−x_i−U| ≤ U/(128B).

Indeed j−i≥U/(4B), the resulting logical cycle is simple, and the center error including the return is at most U/(64B), giving U. Place all coordinates in a half-open dyadic interval starting at zero of length between 4Bq and 8Bq. At each level split every parent of length 2U into P equal children, P the smallest power of two ≥256B. While U≥128BH, children paired by translation by U cannot both contain A' coordinates. Therefore at most half the children survive. At the stopping level the cell length is at least one, so after l subdivisions we have

    c q/L² ≤ |A'| ≤ 16 B q 2^(−l).

But l≥c' L/log(2B) in this range, since log q∼L/2 and log(BH)=O(log B+log L). Taking K large makes this impossible throughout L>K log²(2B). This finishes (P).

## Exact obstruction at bounded prices

Take h=1 and P a unit path of length 64(k+1), with designated tips at indices 64,128,…,64k. Use a single point s outside P. Join each tip to s by a path of length 10, with disjoint interiors. Within each arm add a private path of length four between its vertices at distances four and six from the tip, using three new internal vertices. These are all the edges. Each arm therefore has prices 10 and 12, a menu with T={0,2} and long price 12.

The only cycles internal to an arm are hexagons. Every other simple cycle uses s, exactly two arms and the intervening P interval. This follows by deleting s, after which all arm remainders attach singly to the path. Its length is congruent to 20,22 or 24 modulo 64, so it is never a power of two.

The path P is globally longest. Each arm contains 12 vertices outside P and s. A simple path can visit these interiors in at most four arms, since any visited arm not containing a path endpoint must consume one of the two incidences of the path at s. Thus any path gains at most 49 vertices outside P. Missing entirely either of the 64-site end margins of P loses at least 64 sites. A path meeting both margins can be extended to contain both ends of P, because each margin is pendant. Between these ends the only alternative to P replaces a subpath of length at least 64 by the traversal of two arms via s of length at most 24. This proves longestness.

Here |S|=1 and the arm count is k∼m/64. Thus even a common two-unit switch and diverging multiplicity at every used point cannot force o(m) when b stays bounded. This example has bivalent vertices and does not meet the three-neighbor clean-region tests.

## Uniformity check for (A)

Only the final leftovers in the triple grouping are charged directly to |S|. In particular no |S| log(m/h) term is implicit. The high-multiplicity estimate charges scales at cost O(m D^(−2/9) log^(17/3)(2D)), summable over dyadic D. The low-multiplicity grouping does not require that each point have only bounded total multiplicity, or that the three arms have comparable prices. Potentially repeated use of a point at distant scales occurs only in separate estimates. Any one comparison in the overlay is made with the small price floor fixed. Physical turns, selected projection ears, and paired-arm passages always use genuine edges of F.
