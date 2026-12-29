# Pass 484 — Adjacent-pole critical wrappers and forced negative tickets

29 December 2026 UTC. Follow [Pass 483](Pass-483.md)'s residual g=4 short-strand graph J. We remain in a successful actual one-apex comparison below the one-defect minimum N. Mabel's pinned source remains [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63). The previous critical strand had a saturated ordinary arm and no actual power-minus-one price, so its positive-shift tickets alone could not close the two-step neighboring-mark test. A new small full-degree comparison forces a **negative-two** ticket on every such arm. This substantially strengthens the power coloring of the residual J graph, without any raw V/W or cheap-price requirement.

## 1. A critical arm wraps to an ordinary adjacent-pole body

Use one of the unresolved length-two strands a-w-b of Pass 483. Its midpoint w has its original two unit F edges and one full restored private arm to the single apex v. Keep the arm support with its actual endpoints w,v, omitting all other endpoint incidences. The critical hypotheses imply exactly one incidence at each end, all internal stars full, no direct edge wv, at least one ordinary raw block, and

    A = u + A_1 + ... + A_k,      u=k+1,

where A denotes the true independent through menu, all interfaces are actual units, and A contains no P-1 for a power of two P>=2. The support is a true serial chain, not a synthetic chosen path through several mutually interfering bodies.

Add a fresh edge wv to this arm alone. Call the resulting graph T. Its two ports have degree exactly two, every other vertex is full, and it is simple. It is 2-connected: adding the closing edge connects the two sides left by deletion of any chain joint, and each original nonbridge block has its own one-deletion connectivity. Any cycle lies inside a constituent body or traverses the entire arm with the new edge. The first cycles were dyadic-free in the original comparison, and the latter prices are exactly 1+A, dyadic-free by the critical hypothesis. Thus T is a genuine dyadic-free ordinary body with adjacent bivalent ports w,v and terminal menu

    menu(T) = {1} union A.

It is strictly below N since the arm support is a subgraph of the original successful comparison; adding one edge does not increase its order. Its two-port raw test V fails: a full interval [l,2l+1] would contain P-1>=3 for some power P>=4. For l=1 it contains three, and for l>=2 choose the smallest power strictly above l (if that power is four or greater). Such a number cannot belong to {1}; it would be an A-price excluded by criticality. This wrapper is an explicitly constructed ordinary failure of a sufficient interval predicate, not an unrestricted counterexample.

There is a local consequence of [Mabel's nearly linear price bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nearly_linear_prices.md). T has as its top opening a parallel pair consisting of the direct edge and the original nonbare chain. Let M_A>=3 be the largest opened logical circumference over the actual raw constituents of the arm (including their entire derivations). The top pair contributes logical size two and no larger parameter. Its true circuit minima/maxima are 1+min A and 1+max A. Hence

    1+min A <= C M_A log^4(2M_A),
    1+max A <= C M_A log^C(2M_A),                    (1)

with the same written comparison dependencies and unevaluated absolute constants. This pays the **entire** critical chain, not just one raw price, in terms of the largest actual inner atom. In particular arbitrary many modestly sized raw openings cannot produce an arbitrarily large critical arm while keeping M_A bounded. A growing arm needs a growing actual inner logical atom; compare the dominant-constituent conclusion of Pass 477 separately. Formula (1) is not an absolute bound on M_A or the size of the band.

## 2. Triangle and heptagon comparisons force negative-offset tickets

We can use the wrapper insight without assuming an interval at any raw body. Given a true full two-ended private arm A with both terminals of degree one in its retained support, attach a fresh simple 3-defect gadget at those two endpoints. Require its two chosen terminal degrees to be two, all its remaining vertices full except possibly one bivalent, and no dyadic cycle in the gadget. Then the two terminal degrees become three after joining, all other arm vertices stay full, and the whole fresh graph has at most one bivalent. If its order is **strictly below N**, a forced dyadic must use both pieces: the old arm had no dyadic and the gadget itself has none. Since the pieces share only the two distinct ports, the forced cycle is a real simple terminal passage through each, of prices a and c respectively. Hence

    P-c in A for some power P>=4
    and some actual gadget terminal price c.         (2)

This is an equality of selected actual arm prices. The gadget is used only as a fresh comparison; its path is not asserted to exist in the original F. To license the comparison one can count extra disjoint actual sites in the original host. The footprint of the gadget after identifying both ports is the number of its vertices minus two. Need arm support order plus that footprint strictly below N.

### First gadget: a triangle

The triangle with its third vertex bivalent has terminal degrees two and true two-port menu {1,2}; it is dyadic-free. It adds one new vertex to the arm support. For the critical arm, c=1 is impossible by A's exclusion of P-1, so (2) forces

    P-2 in A, for some actual power P.                (3)

The order license is automatic in the unresolved short-strand setting: the actual F neighbors a,b of w are two distinct sites outside the open arm and v, so the arm plus one fresh vertex is strictly smaller than the successful folded comparison. The added triangle path of length one is exactly the wrapper edge; its two-edge alternative is what makes the other degrees full. This is a genuine negative-two ticket at any true arm price scale, not an assumed price near an already chosen power. In particular P for (3) need not equal any of the powers furnished earlier by cyclic reassembly at different join counts.

### Second gadget: a 7-cycle with two disjoint short chords

Take vertices 0,1,2,3,4,5,6 in cyclic order on a heptagon, add chords 02 and 35, and choose the terminals 1 and 4. Vertices 1,4,6 have degree two; all four others have degree three. The gadget is simple and dyadic-free. Its only possible simple cycle lengths are 3,5,6,7: a cycle avoiding both chords is the heptagon, one chord gives a triangle or a six-cycle, and a cycle using both disjoint chords uses the two outside connecting arcs and has length five. Its terminal distance is three (the neighbors of 1 and 4 are disjoint and they are nonadjacent). It has actual simple terminal paths of lengths 3,4,5,6, and no path longer than six. For example the lengths can be attained by the paths

    1-2-3-4,
    1-0-6-5-4,
    1-0-6-5-3-4,
    1-2-0-6-5-3-4.

Thus the actual terminal menu is exactly [3,6]. The gadget adds five new sites after identifying its ports with w,v. If there are at least six other actual sites outside the arm support, or any other correct strict below-N size license, (2) gives

    P'-r in A for some r in {3,4,5,6}.               (4)

This is a second negative ticket, at a genuinely different offset range from (3). Its exponent can differ. When applying this to a large collection with much unused host volume the license is usually easy; for an isolated small arm it must be tested, and no claim about (4) is made when the license fails.

The seven-vertex comparison does not hypothesize existence of a 2-defect gadget with both ports nonadjacent; it has exactly THREE bivalents before attaching the full arm. The remaining one is allowed by N. The arithmetic/structural controls explicitly enumerate its cycle and path menus. In particular its arbitrary terminal interval was not inferred from a numerical detour inequality.

### Original positive tickets coexist with the new ones

For the critical saturated chain, decrease its k+1 unit join cost to any u' between zero and k+1 in the cyclic reassembly of Pass 474. Under its smaller-support comparison, this gives an actual arm price P_j+j for each integer 0<=j<=k+1, allowing small formal powers in the zero-unit short exceptions exactly as in that pass. For the collision arguments below the powers in (3) and (4) are genuine sufficiently large powers; equal exponents ensure this automatically. In particular one can choose a genuine power access P_0 for every critical arm, and tickets of offsets +1,+2. The negative and positive tickets are different actual choices of the same support and are never simultaneous uses of that arm.

Crucially (3) is stronger than the missing-prefix statement of Pass 483: the arm still may lack P-1, so its one-edge prefix need not itself supply a power. We instead obtain a true *power-minus-one* price from either endpoint of its short strand to v by adding one edge to (3).

## 3. A new power coloring on the residual short-strand graph

Keep the setup and J of Pass 483. Each edge e=ab of the bipartite J is a literal length-two physical path a-w_e-b in F, with its own disjoint critical arm from the midpoint w_e to the actual folded apex v. Label e by a single power P_e chosen to realize (3) on that arm. There are at most L such colors (take L to bound all relevant exponents, enlarging it by a constant if necessary for the two-unit comparison). All proofs here are performed in the one original successful folded comparison: the separate arms meet only at v, and the tested middle paths in F miss v and the hanging interiors.

If two distinct edges e,f have the same selected P, then there is **no real length-four simple path in F between their midpoints**. If there were, concatenate with the two actual independent arm choices of price P-2. The resulting simple cycle has length

    (P-2)+4+(P-2)=2P,

a dyadic. This tests a physical path, not a walk around a projection. All subsequent constraints are instances where the length-four route is actually exhibited.

### Each color induces a star forest

If J contains a simple three-edge path e_1,e_2,e_3 whose first and third edges have the same color, take the actual path from midpoint w_{e_1} to their common-side endpoint, traverse the middle length-two strand, then take the last unit to w_{e_3}. This has length four and private supports. Contradiction. Thus no color contains a three-edge simple path. Since J is bipartite, every connected monochromatic component is a star (an isolated edge included).

Further, no edge of J can join vertices in two different star components of the same color: choose a color edge incident to each of those vertices. They are disjoint and the joining strand gives precisely the length-four middle route, even if its own color is different. There are no extra leaf-leaf J edges inside one star, by bipartiteness. Consequently the selected negative-two ticket exponents decompose the entire short graph into at most L **induced star forests**, in the sense that the graph induced on the vertices incident to each color has exactly those color edges. This is stronger than the 2-degeneracy of J, and comes from actual arm prices. It does not bound the size of a single star (many leaves can share the same negative-ticket exponent); that residual cannot be hidden by calling the coloring proper.

### Bare-neighbor charging beyond J

Let e=zy and f=z'y' be distinct critical strands, choose one far endpoint y,y' of each, and suppose y,y' are distinct. If there is a site h with unit edges yh and y'h, avoiding the two midpoints and the apex, the physical route

    w_e - y - h - y' - w_f

has length four. Assume it is simple (in particular h is distinct from y,y',w_e,w_f); this is automatic for true bare incidences from the selected skeleton far endpoints to a separate marker/label set disjoint from the midpoints. Then equal P_e=P_f is impossible. This works even if the two strands belong to the same high star and share the other endpoint z.

Consequently, take any bank of critical strands with distinct designated far endpoints y in F, and suppose each of some designated subset has a genuine unit incidence to a site in a set H_0 disjoint from all these far sites and the selected midpoints. Assign one such target h per member of that subset. The map

    strand -> (h, negative-two ticket exponent)

is injective. Its count is at most

    h_0 L.                                           (5)

No degree bound on the sites in H_0 is necessary. The apex v is not one of the chosen physical middle-route targets. In particular, for a single z-centered short star, only L of its distinct leaves can have a bare direct incidence to any one other fixed actual nonapex site. More generally, for the Hall-selected private stars of Pass 483 §4, **all** leaves with a bare contact to the two real marker poles are bounded by 2L in total, not 2L per high hub (excluding any actual marker coinciding with a chosen far site, which can simply be charged separately). The same statement applies to any small external set of actual common unit neighbors.

This is a new no-raw obstruction to disposing of the low degrees of many critical strands using a few cheap shared rigid-band targets. Most of a genuinely large Hall star bank must have a more distributed third-incidence supply or nonbare additional links. This does not establish what those supplies do when assembled into a connected dyadic cycle.

## 4. More exact signed palette exclusions

At a hub z all distinct incident critical midpoints have a true two-edge path through z. If A_e offers P_e-2 and A_f has a genuine power Q_f, equality P_e=Q_f would produce 2P_e using that path. Thus for any two distinct incident strands

    negative-two exponent of e != zero-offset power exponent of f.

In particular a color simultaneously selected as a zero-offset and negative-two ticket on the same strand cannot occur as either corresponding color on another strand at that hub. This is a relation between the two actual palettes, not a requirement that each arm's different tickets share an exponent.

At a midpoint at physical distance t from another, the same calculation works with any true offsets h_1,h_2 satisfying h_1+h_2+t=0. In particular the heptagon comparison supplies an actual ticket P'-r for r in [3,6]. Two such equal-exponent tickets are incompatible if their midpoint sites have a private physical path of length r_e+r_f (between six and twelve). They also interact with positive-shift tickets: around a shared hub with distance two, a negative-r ticket at e and a positive-(r-2) ticket at f cannot have the same exponent, provided the latter offset is licensed by its u (always for r=3,4; for r=5,6 only when that arm has the requisite extra joins). No assumption is made that a single-raw-body saturated arm has all shifts up through four. For actual inter-midpoint distance four, negative-r tickets with r=4 interact with zero-offset, and r=5,6 with +1,+2 respectively. These constraints are exact and can be checked on any supplied path support.

### What these comparisons do not prove

The colors are powers, and the negative offsets are individual selected prices; there is no proof that the negative-two exponent equals the ordinary power exponent of an arm. Even for identical price menus at many sites, the selected exponent classes may be globally disjoint. An induced star forest with arbitrarily many leaves of a common color is still allowed; the extra bare-neighbor test charges only routes that really exist and are private. Neither the triangle nor the heptagon gadget can be treated as a path actually present in F. Their sole job is to obtain exact tickets using a strictly smaller physical comparison. In particular we have not derived a full weak interval from these finitely many tickets, nor supplied the spare residue reserve of the previous nested-bank argument automatically.

## 5. The remaining high-degree comparison after the new restriction

Let Z be the high set of Pass 483's critical graph J, and use its distinct-low-endpoint Hall allocation of q=floor(U/4-1) strands per z in Z'. If the number selected grows much faster than h_0 L, (5) says that at most a negligible fraction can finish their low endpoint's degree through bare edges into the same h_0 known targets. In particular in a single rigid band the real terminal arms cannot collectively account for those extra contacts. Internal long controlled links retain the power counts of Pass 483; for other critical edges one has the induced star-forest and mixed offset exclusions. This quantifies the residue-saturated high-degree star geometry by both **actual missing-arm negative tickets** and **an injection on its outside unit-neighbor labels**.

The next target is to use those additional actual contacts to force one of the mixed-palette collisions on a private route, or to bound the surviving high-ratio raw arm configurations via a smaller physical comparison. Formula (1) also locates the large-price version of this obstruction within growing genuine raw logical subtrees rather than an unbounded pile of uniformly small arms. No new named upper bound on global M follows.

## Status and controls

Every critical saturated strand now supplies a genuine power-minus-two arm price at arbitrary absolute price, and a distinct negative offset in [3,6] when its seven-vertex order license holds. This produces an induced star-forest coloring and an h_0 L bound on selected leaves' cheap common-neighbor exits; it is not simply another conditional raw interval. The adjacent-pole wrapper also gives a local true-price bound in terms of its inner logical atoms. The remaining generally dense dirty-core growth, absolute circumference and numerical vertex ceiling are open. [Controls](Pass-484-controls.js) independently enumerate the two small gadgets' cycle and terminal menus, check the signed ticket identities and the finite color/neighbor constraints. [Receipt](Pass-484-controls.txt). No Lean or unrestricted resolution is claimed.
