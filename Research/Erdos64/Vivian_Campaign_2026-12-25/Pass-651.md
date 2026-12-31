# Pass 651 — four bivalents: near-tight rounded packing and intersecting-rim obstruction

31 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's [rounded packing polynomial](https://github.com/EvanDashRust/Conjecture-Killers/blob/2178310ff55c57a54a5cf3420b33945478599e09/Research/Erdos64/work/astra63/dyadic_slack_rank.md) supplies a powerful order-free parity/rank inequality. Her [strict third-window theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2178310ff55c57a54a5cf3420b33945478599e09/Research/Erdos64/work/astra63/third_window.md) uses it to show that a connected simple dyadic-free graph of minimum degree two and at most three bivalents contains a cycle in the strict lower third of a dyadic interval (except the triangle). Here we strengthen this to four bivalents at maximum degree three, and reduce the unrestricted-degree four-bivalent case to a very specific equal-length intersecting-rim configuration. The control independently tests the finite residue of the chord analysis. This is a restriction on possible length menus, not an absolute order ceiling for #64.

## 1. Statement

Let

    W = {ell integer: D(ell)/2 < ell < 2 D(ell)/3},

where D(ell) is the least power of two not less than ell; only cycle lengths >=3 matter. W begins 5, 9, 10, 17,... . Suppose a finite connected simple graph G has minimum degree two, at most four bivalent vertices, no dyadic cycle and no cycle in W.

Then either:

* G is one triangle;
* G is two vertex-disjoint triangles joined by a single bridge edge;
* G consists of two triangles sharing exactly one vertex; or
* G has exactly four bivalent vertices, all degrees <=4, and admits a pair of edge-disjoint intersecting cycles **of the same length** m=(2D+1)/3>=11, with D a power of four. They cover every vertex. Their shared vertices are exactly all degree-four sites, and the remaining noncycle edges form a matching on some of the private degree-three vertices.

In the last case, if t is the number of shared vertices and alpha=log_16(9)<1, then as m grows,

    t+200 >= c m^((1-alpha)/(2-alpha))                      (1)

for an absolute positive c. More concretely at least m-O(m^alpha) vertices of each parent are either shared with the other parent or have a matching edge to a private site of the other parent. The last case is a **necessary** structure, not asserted realizable. In particular in the subcubic class the fourth and third cases are impossible. A 2-connected subcubic window-free graph with at most four bivalents must be exactly a triangle. The proof uses Mabel's written rounded polynomial and third-window theorem, not minimum-order comparison.

## 2. Near equality in the rank packing

By the earlier theorem we can assume exactly four bivalents, b=4. Put M=sum floor(deg(v)/2), r=e-n+1, and E=sum_(deg>=3)(deg-2-floor(deg/2)). Here E>=0. The rounded packing supplies a nonempty edge-disjoint family of simple cycles C_i with total score >=r. Define

    ell_i=|C_i|, D_i=D(ell_i), g_i=3ell_i-2D_i>=1,
    Delta=M-sum ell_i>=0.

The gap is strictly positive since W is absent and 3ell cannot equal a power of two. The degree identity and doubled score give

    2r=M+2-b+E=M-2+E
    <=sum_i(ell_i-g_i)=M-Delta-sum_i g_i,

hence

    Delta+E+sum_i g_i <= 2.                               (2)

Thus the family has one or two members. For a singleton with gap one, Delta+E<=1. Since a degree>=5 contributes both at least one to E and at least one to M-n<=Delta, this forces E=0, degrees<=4, and exactly one of: an odd cycle of length m covering all but one vertex in a subcubic graph, or an odd spanning cycle with a single degree-four site. A spanning subcubic odd graph with four bivalents is impossible by handshaking (the number of degree-three vertices would be odd). In the singleton gap-two case Delta=E=0, it is an even spanning subcubic cycle.

For a two-member family both gaps equal one, Delta=E=0. Every vertex is used by the family (otherwise some positive capacity floor(deg/2) would be unused), and every vertex of degree four belongs to both cycles, since each simple cycle consumes two incidences. Every shared site necessarily has degree four and all its incident edges are already used. Private sites are degree two or three. Remaining edges thus form a matching on private degree-three sites; this conclusion does **not** require the parents to be vertex-disjoint.

Gap one: reducing 3m=2D+1 modulo 3 gives D a power of four, write D=6a-2, m=4a-1 with a=1,3,11,43,171,... .
Gap two: D=6a+2 with a=1,5,21,85,... (D>=8), m=4a+2, since 3m=2D+2. The possibility D=2 is not a cycle.

## 3. An independent sparse-span control

For a matching of actual chords on a parent, each chord has four distinct endpoints from every other chord. Orient each chord along its shorter parent arc (choose arbitrarily in a diameter tie). In a sufficiently short circular window of starting positions, the earlier [third-window chord calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/2178310ff55c57a54a5cf3420b33945478599e09/Research/Erdos64/work/astra63/third_window.md#2-no-such-chord-matching-when-age3) forces ordinary chords to be nested. We improve its count by using every forbidden cycle length of the two-chord return, not only squares and pentagons.

Given two strictly nested chords with decreasing spans d1>d2, the two between-tip gaps together with both chords form a real simple cycle of length d1-d2+2. The strict distinct tips imply d1-d2>=2. Since lengths 4 and 5 are forbidden, d1-d2>=4. The span set therefore avoids every difference s for which s<4 or s+2 is dyadic or in W.

The independent finite control uses translation to put the minimum selected span at zero, recursively appends a larger permissible integer, and prunes only if the minimum gap four makes beating the incumbent impossible. The exact maxima on 3, 7, 18, and 32 consecutive integer values are respectively 1, 2, 4, and **4**. The recursion visits 1, 3, 13, and 68 states respectively. Thus an interval of T possible integer spans contains at most 4 ceil(T/32) nested ordinary chords, and the smaller exact bounds can be used for the initial values. This fixes a coefficient substantially stronger than counting gaps of four alone.

There is also a uniform subpower estimate (here a fixed power saving). Let alpha=log_16(9). Partition a block of 16s integer sites into sixteen subblocks of s sites, for s=16^j>=16. Pair subblock i with i+9 for 0<=i<=6. Every cross difference lies in [8s+1,10s-1]. Adding two puts it strictly in the window (8s,32s/3). Hence at most one of each such pair can be occupied: at most nine subblocks survive. Repeat down to the blocks of sixteen sites. Embedding any interval of T sites in the next power-of-sixteen block and allowing all sixteen bottom sites shows at most 16 T^alpha selected positions. This is an elementary difference avoidance bound, with all scale thresholds explicit, not an asymptotic random-set assertion.

The same bound applies if instead the difference a is forbidden whenever 2a+2+e lies in W for **every** integer |e|<=2: for the above paired cells the entire range of lengths lies in (16s,64s/3), as 2a+2+e lies between 16s+2 and 20s+2. We will use this second version on cross contacts.

## 4. Upper bounds on the matching of chords at a near-boundary rim

### Gap one (odd parent)

Use Mabel's elementary span restrictions exactly. For m=4a-1, the smaller chord span lies either in

    a+2 <= d <= (3a-5)/2                      (ordinary),
    d=2a-1                                   (long).

The first interval has T=(a-7)/2 integers when positive. Whenever two ordinary starts are in a window of w=floor((a+13)/4)+1 sites their spans must nest by the two-chord short/long gap cycles. If interlaced, the two gap sum is at most a+2, giving either a square or a complementary cycle in the forbidden upper part of the parent window. Use §3 to bound the number in each circular starting window, then sum all such windows (each start counted w times). Thus

    chords <= floor(m q(T)/w) + floor(2m/(a+3)),           (3)

where q(T)<=4 ceil(T/32), q(0)=0, and q(2)<=1, q(18)<=4. The long count is Mabel's circular spacing: min gap (a+3)/2 between starts of any two long chords. In particular cap values for a=1,3,11,43 are respectively 0,3,12,52. For a>=171, use w>=(a+13)/4 and q(T)<=(a+57)/16 to obtain

    chords <= m(1/4+11/(a+13))+7
           < (m-4-(m+1)/4)/2.

The last strict inequality follows already from a>=171 and m>=683: 11/(a+13)<=11/184<0.06, while m(1/8-0.06)>9.125. It also holds at a=11,43 by the cap values. We have therefore proved that for each m>=43 of this form a chord matching is too sparse to fill even the number of missing vertices after allowing four bivalents and another (strictly smaller) rim of up to (m+1)/4 vertices. Moreover q(T)<=16 T^alpha and m/w bounded imply the stronger asymptotic count O(m^alpha).

### Gap two (even parent)

For m=4a+2 and D=6a+2, a shorter chord span d>=2 gives a long chord cycle of length m-d+1. Since [3a+1,4a+1] is forbidden, d>=a+3. Its short cycle length d+1 avoids [(3a+1)/2,2a]. Consequently the only possibilities are

    a+3 <= d <= (3a-3)/2                     (ordinary),
    d in {2a,2a+1}                          (long),

always retaining the lower requirement d>=a+3. The first interval again has T=(a-7)/2 integers when positive. The even diameter has an arbitrary orientation. Inspect two starts with forward gap g <= floor((a+15)/4), and spans d1,d2 ordinary. If interlaced, their other gap h=g+d2-d1>0, and the two chords with the two short gaps close a cycle of length 2+g+h; the complementary gaps close one of length m+2-g-h. Now

    g+h <= (a+15)/2 + (a-9)/2 = a+3.

Sum two gives a square; sums from three through a+3 give a complementary length in [3a+1,4a+1]. Thus ordinary chords in a window of w=floor((a+15)/4)+1 starts are nested. For long chords with start gap g<=floor((a+2)/2), h>=g-1; h=0 would mean a common endpoint, excluded by matching. The two chords must interlace and g+h<=a+3, impossible. The same bound (3) holds with this w. At a=1 there are no allowed chords whatsoever; at a=5 ordinary none and long at most five; at a=21 ordinary T=7 so q<=2, cap at most 24. These are all less than (m-4)/2. For a>=85,

    chords <= m(1/4+10.5/(a+15))+7 < (m-4)/2.

Here w>=(a+15)/4, q(T)<=(a+57)/16, and long count <8. The inequality follows already at a=85, m=342 and improves thereafter. Thus a spanning even singleton in §2 is impossible.

## 5. Elimination of the odd singleton

If the odd singleton m>=43 leaves one external vertex, that vertex has at most three edges to the parent. Apart from at most four bivalents, all other cycle vertices not attached to this external vertex must have a chord in the matching. Thus at least (m-4-3)/2 matching chords would be needed, impossible by §4 (the allowed allowance (m+1)/4 is larger than three).

If m>=43 spans with one degree-four vertex, remove one of its two incident chords from the chord list. This leaves a matching on the cycle of size (m-5)/2, also impossible. The removed edge is not an operation on the host or on the rank packing; only the chord bound is applied to a sublist.

At m=3 a fourth vertex of degree at least two joined to the triangle makes a square via its third vertex, and a degree-four site is impossible on three sites. At m=11 every chord has shorter span five. There are only eleven available chords. For an outside vertex of degree two, choose three matching chords and its two neighbors, and filter by degrees. For an outside vertex of degree three, choose two matching chords and its three neighbors. For the spanning case choose four chords permitting one shared endpoint (the degrees enforce exactly one degree-four site). The independent exhaustive graph check tests all 770, 1,540 and 165 degree-valid configurations respectively, directly searching for a forbidden simple cycle. No survivor. This disposes of the singleton completely, including arbitrary degree.

## 6. Two parents: unequal sizes and disjoint equal sizes

Both parents now have gap one. Suppose the larger has length m>=43 and the smaller n'<m. Because their D values are powers of four,

    n' <= (m+1)/4.

This remains true regardless of shared vertices. Write t for the shared sites. There are at most n'-t edges of the leftover matching from the smaller private sites to larger private sites. Thus at most n' vertices of the larger rim are accounted for by a shared site or by one of these cross edges. At most four further sites are bivalent. Every remaining larger private site has its one leftover edge a chord on the larger rim, so needs a matching of size at least (m-4-n')/2. This contradicts §4, which applies to the actual leftover matching even when there are additional chords supplied by the smaller cycle. We have not counted those additional chords as private matching edges.

If the two equal parents are disjoint, every leftover cross edge has distinct tips. Let a,b be the shortest cyclic distances between the contacts of any two different cross edges on the respective parents. The short-short cycle has length a+b+2, the long-long one has length 2m-a-b+2; both are simple here, since the parents are disjoint. If a+b=2 the former is a square. If 3<=a+b<=(m+5)/2=(D+8)/3, the latter has length at least D and less than 4D/3, hence forbidden. Thus cross edge contact pairs in the product of two length-m circle metrics have distance (sum of circular distances) strictly greater than (m+5)/2.

For m>=11, the open metric balls of radius (m+5)/4 centered at the respective contact pairs have disjoint interiors on the flat square torus of side m. The radius is at most m/2, so each has ordinary Manhattan-diamond area 2((m+5)/4)^2. There are fewer than eight such contacts, since the torus has area m^2. For m>=43 this is incompatible with the lower chord demand (m-4-8)/2 by §4. At m=11 the distance condition says a+b>=9, and each separate distance is at most five, so all first-circle contact separations must be at least four. Three points cannot have this pairwise circular separation on the length-eleven circle. Hence there are at most two cross edges. Each parent has at most three chords from (3). At most twelve sites of the two parents are covered by matching endpoints of internal chords, and at most four more by cross edges. There would be at least six bivalents, contrary to four.

When both parents have length three, the disjoint case permits exactly one matching bridge edge between them (a pair would give a square), because G is connected. The intersecting case permits exactly one shared site (edge-disjoint triangles cannot share two), and no other edges by the degree structure in §2. Both give the claimed exceptions.

For the remaining unequal small case m=11, n'=3, if disjoint, two cross edges make cycles of lengths at least the two short options a+3 and a+4 for a the shorter arc on the 11-cycle. Unless a=3, one of these is forbidden, since a is an integer from one to five. Three first-circle sites cannot all be pairwise at circular distance three on the 11-cycle. At most two cross edges, at least one by connectedness, and one would need four internal chords on the 11-cycle, impossible. With two we need exactly three chords; the independent check tests every resulting degree-valid graph (858) and finds no survivor.

If the 11-cycle and triangle share t=1,2,3 sites, choose those actual sites of the larger rim, add the remaining triangle vertices and its three edges, insist that no triangle edge repeats a rim edge and any triangle edge which is a chord of the 11-cycle has span five. Shared sites already have four incidences. The rest must be a matching of 5-t edges among private vertices, either span-five chords on the larger or crosses to distinct triangle-private sites. There is no triangle-private chord. The independent search generates all these matchings with endpoint privacy. For t=1,2 it tests 12,485 and 1,375 degree-valid configurations and finds no survivor. For t=3 no candidate triangle survives the span filter: three sites cannot all be at pairwise circular distance five on a length-eleven circle. This eliminates the last unequal case, including overlaps.

## 7. Equal-size intersecting parents: growing overlap is compulsory

We are left with m>=11, equal parents, t>=1 shared degree-four sites. All unused edges are a matching on private sites. As above, the chord matching on each parent has O(m^alpha) chords. With at most four bivalents globally, if x is the number of cross edges between private sites of the parents,

    x >= m-t-4-O(m^alpha).                                 (4)

It would be incorrect to apply the disjoint torus argument to these parents: two long closing arcs can both meet shared vertices, so the proposed long-long cycle need not be simple. Instead partition each parent's private positions into consecutive shared-free bins of at most floor(m/100) sites for large m. There are at most t+200 bins on each side when m>=200 (cut at shared sites, subdivide each resulting arc; cost at most the number of arcs plus m/floor(m/100)). For two cross edges in the same ordered bin pair, let a,b denote the distances along the two bins. Both bin arcs avoid shared vertices. Thus short-short, long-short and short-long cycles are genuine (the single complementary long arc cannot intersect the other parent's shared-free short arc). Since m-a+b+2 and m-b+a+2 must not lie in the forbidden band (D/2,2D/3), and a,b<=m/100, we obtain

    |a-b| <= 2.

Indeed if a-b>=3 the first length is at most m-1 but exceeds D/2; the opposite inequality is identical. The short-short cycle has length a+b+2 = 2a+2+e with |e|<=2. Apply the second difference-avoidance bound of §3 to the distinct first tips in that bin pair. If its first bin has length L_i, there are at most 16 L_i^alpha cross edges in this pair. Summing over at most t+200 second bins and using the concavity bound sum_i L_i^alpha <= (t+200)^(1-alpha) m^alpha gives

    x <= 16 (t+200)^(2-alpha) m^alpha.                      (5)

For large m, if t<m/4, (4) implies x>=m/2, so (5) implies (1); if t>=m/4 the same asymptotic lower bound follows directly. Hence the remaining equal-rim obstruction cannot have a bounded or even very slowly growing set of common high vertices. Equation (4) also says the two parents must be nearly entirely made out of shared sites and cross-matched private sites. All statements are about actual edges. The power-saving bound is not a proof that this highly intertwined configuration exists or is impossible.

## 8. Scope and receipt

The independent JavaScript control exhaustively checks the small nested span counts (including the key maximum four in 32 positions), the finitely many small degree-valid configurations, and 45 arithmetic rows of larger near-boundary parent sizes as a corroboration of the general inequalities. All 17,193 tested small nonexceptional graphs fail the window/dyadic test; the two permitted triangle graphs pass. The search checks actual simple cycles, never the sum of disjoint cycles. It does not enumerate the remaining equal-size intersecting parents or independently prove the upstream parity polynomial. Mabel's separate [half-defect high-girth theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2178310ff55c57a54a5cf3420b33945478599e09/Research/Erdos64/work/astra63/half_defect_girth.md) also improves the asymptotic low-count threshold to one-third in general or one-half in minimum-degree-two graphs after sparse deletion; its degrees and quantifiers do not supply a numerical marked-band coefficient. And her [physical-minimum estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/2178310ff55c57a54a5cf3420b33945478599e09/Research/Erdos64/work/astra63/physical_width_minimum.md) conditionally reduces the terminal minimum under narrow width, not the largest gap. No unrestricted ceiling or end-to-end Lean proof has been established.

The immediate next target is the equal-size overlapping case: exploit the degree-four common sites on the two circuits while preserving actual complement simplicity, or use the residual-rank packing at a modified set of weights. A purely disjoint two-rail argument cannot close this case.
