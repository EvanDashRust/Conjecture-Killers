# Pass 236 — An effective ceiling for cactus and bounded-block-excess exteriors

**Status: OPEN.** This pass extends [Pass 234](Pass-234.md)'s effective forest/pseudoforest ceiling to a deletion leaving arbitrarily many cactus cycles, and more generally to a bounded excess of cycle rank inside the non-cycle blocks. Neither a bound on maximum degree nor the growing embedded hypothesis is used. We also sharpen the three-hub pseudoforest target using an independent circular-word observation, with an additional equality exclusion. None of these results forces the requisite small deletion set in every actual minimum.

## 1. Setup and comparisons

Let J be the actual least-order two-defect witness (then fewest edges), or the least-rank two-defect witness (then least order). The properties and physical projection comparisons are as in [Pass 226](Pass-226.md) and [Pass 234](Pass-234.md): J is simple and 2-connected, precisely two nonadjacent sites s,t are bivalent, all others have degree at least three, J+st is simple 3-connected, and |J|>=M>=24 by the independent ordinary-link lower bound. No one-defect/growing comparison is used. In this pass write t_Y=|Y| for a deleted set (to distinguish it from the terminal t), and F=J-Y.

A block of F is either a bridge, a simple cycle, or a complex block (a 2-connected block other than a cycle). Isolated sites are not blocks. Let

    k = number of complex blocks,
    g = sum over complex blocks B of (r(B)-1),
    c = number of simple-cycle blocks.

Each complex block has rank at least two, so k<=g. The total cycle rank of F is f=c+k+g. In particular g=0 is exactly the cactus case: every edge of F belongs to at most one simple cycle.

Throughout "marked" means a site of F with an actual Y neighbor. Every nonterminal F-degree-two site is marked, and any F-degree-one nonterminal has at least two distinct Y neighbors. Every isolate, including an original terminal, has at least two. A terminal of F-degree one is marked too.

We repeatedly use the following actual path projection, proved in Pass 234. If a collection of physical paths of a fixed dyadic length D>=2 between distinct sites of a label set has mutually disjoint interiors outside the label set, project each to an edge on the labels. Equal pairs would give a physical 2D-cycle, so the projection is simple. Any logical dyadic cycle lifts to a physical one. It is 2-degenerate: at M use the smaller vertex set (selected paths have private interiors); at R lift a logical minimum-degree-three core, preserving cycle rank and obtaining a proper physical subgraph of J. A logical core of minimum degree three would have at least six distinct paths, with bivalent private interior sites in the lift, whereas J has only two bivalents. The rank of a proper edge subgraph of the bridgeless J is strictly less than R. Thus there are at most

    P(t_Y)=max(0,2t_Y-3)

projected edges on Y. We will also apply the statement with some articulation sites included in the label set, ensuring their path interiors remain private.

## 2. Budget the leaves of the block-cut forest

Use the usual block-cut forest of F, with a block node for each bridge/cycle/complex block, an articulation node for each cut vertex, and an incidence edge for each containment. A component consisting of one block is a single block node of degree zero. Let ell count block nodes of degree zero or one. Articulation nodes have degree at least two.

Count the following ordinary leaf or singleton blocks. At most two of them have to be omitted for containing an original terminal **in the open leaf interior**, or in a singleton block: those interiors are disjoint.

* For a leaf bridge, its non-joint endpoint (a leaf site) supplies a length-two path between Y labels through that endpoint. A singleton bridge supplies such a path using any nonterminal endpoint. Isolates also supply one such path each. Let m count these openings. Their interiors are distinct, so m<=P(t_Y).
* For a simple-cycle leaf of order at least five with no terminal in the open interior, all its non-joint vertices are marked. Choose three consecutive non-joint vertices and attach a Y contact at each end, giving a private length-four path. A singleton terminal-free cycle (even a triangle) likewise supplies a length-four path through three consecutive vertices. Let A count these leaf/singleton paths. There are no squares in J.
* For every remaining terminal-free open triangle leaf, its two non-joint sites are marked. Let l be the number of these triangles and X the set of their distinct articulation sites, u=|X|. For one triangle at each such joint, select the two non-joint sites and the joint as a length-two path in F, extended by the two Y contacts to length four. These u paths, and the A preceding paths, have mutually private interiors.
* Every complex leaf or singleton block is simply an exception, at most k such exceptions. We do not traverse a complex block.

In addition to the m paths, take the two length-two paths from the joint to a Y label through each non-joint site of each of the l good triangle leaves. Their interiors are disjoint outside Y union X, since a non-joint site belongs to no other block. Equal endpoints would already produce a square. Project these m+2l paths on Y union X. For t_Y>=2,

    m + 2l <= P(t_Y+u) = P(t_Y)+2u.                              (1)

The m paths alone are also valid on these labels; none of their private interiors is an articulation in X. This is what makes the count independent of the potentially unbounded number of leaf triangles at one joint. We deliberately use the two different projections at different scales rather than claiming their union gives a power-faithful graph.

## 3. Compress the block-tree chains without contracting the physical graph

Mark as essential every node in the block-cut forest with degree different from two, every complex block node, and every block or articulation node containing an original terminal (mark its articulation node if any and all blocks to which it belongs). Each original terminal has F-degree at most two, so it belongs to at most two blocks and gives at most three such marks. Denote the essential node count by E. Every open chain between essential nodes consists entirely of unmarked degree-two block/cut nodes, so no complex block or original terminal occurs there.

We will group the simple-cycle block nodes of such a chain in consecutive groups of three, treating the intervening bridge blocks as part of the group. **Each such group supplies a length-two or length-six path in F between marked sites whose support avoids both outward articulation sites of the group**. Here is a direct proof.

* If one of its cycles has length at least five, its only possibly unmarked sites are its two chain articulations. If they are adjacent, the other arc has at least three consecutive marked sites. If nonadjacent, each open arc is nonempty, so take the two marked neighbors of either articulation, giving a path of length two through that articulation. We may avoid either prescribed articulation. In particular if the long cycle is first or last in the group we can avoid the outward articulation, and a middle long cycle need avoid neither of its own joints.
* Otherwise all three cycle blocks are triangles, each with a single marked non-articulation site. If two successive triangles share an articulation, their marked sites join in two edges via that joint. If separated by at least two bridge blocks, the marked site of the first triangle joins the first bridge-interior vertex in two edges via the outgoing articulation: the bridge-interior vertex has F-degree two and is not a terminal. These paths avoid the outward group articulations.
* The remaining case has exactly one bridge between the first and second triangle and one between the second and third. Go from the first marked site straight to its outgoing articulation, cross the first bridge, take the two-edge route through the middle triangle's marked site, cross the second bridge, and go straight to the last marked site. This literal path has 1+1+2+1+1=6 edges and avoids the group's outward articulations.

Thus we can group every three successive cycle nodes of each open chain, with no spacer. Extend the paths by two actual Y contacts to get lengths four or eight. Call their numbers q4 and q8. If an opening had equal hub labels, it would close a physical dyadic. The paths are globally interior-disjoint: different groups occupy disjoint chain blocks, perhaps with a common articulation only at an outward boundary, which the selected path avoids. Distinct chains can meet only at essential nodes, and paths do not pass through such a boundary. In particular the length-four group paths are disjoint from the A+u selected length-four leaf/singleton paths. A triangle leaf's shared articulation is either essential, or it is adjacent to the essential leaf node along its chain; if an inward group is next to that articulation, it avoids it as an outward endpoint. Consequently by the two separate power projections,

    A+u+q4 <= P(t_Y),   q8 <= P(t_Y).                             (2)

This is a physical block decomposition, not an assertion that arbitrary block contractions preserve ordinary forbidden lengths.

For a forest on block/cut nodes, every nontrivial component has number of branching nodes at most its degree-one count minus two; singleton nodes are already counted in ell. Therefore the count of nodes of degree different from two is at most 2ell. Marking the terminal and complex nodes as above gives

    E <= 2ell + 6 + k.

Suppressing the unmarked degree-two nodes in this **auxiliary forest** gives a forest on E essential nodes with at most E edges. Those edges enumerate the open chains. With k_i interior simple-cycle nodes on one chain, the consecutive triple procedure gives floor(k_i/3) groups, hence k_i<=3 floor(k_i/3)+2. At most E-k essential nodes are simple cycle blocks. It follows that the total simple-cycle-block count satisfies

    c <= (E-k)+3(q4+q8)+2E = 3E-k+3(q4+q8).                     (3)

No bound on the sizes of individual blocks has been invoked.

## 4. The explicit order ceiling

Let P=P(t_Y), t_Y>=2. From (1), (2), and the disjoint leaf classification (including the at most 2+k exceptions),

    ell <= m + A + l + 2 + k
         <= m+P-u-q4 +(P+2u-m)/2+2+k
         <= 2P-q4+2+k.

Hence E<=4P-2q4+10+3k. Using (3) and adding the rank of the complex blocks gives

    f = c+k+g
      <= 3E +3q4+3q8 +g
      <= 12P+30+9k-3q4+3q8+g
      <= 15P+30+10g,                                            (4)

because q8<=P and k<=g. This provides an effective residual-cycle-rank cap even with arbitrarily many possible ordinary cycle blocks and no degree cap at either side of Y. Apply the general Pass 234 inequality |J|<=19t_Y-17+8f, yielding

    |J| <= 259 t_Y - 137 + 80 g       (t_Y>=2).                  (5)

In particular **if deletion of t_Y>=2 sites leaves a cactus, the actual extremal witness has order at most 259 t_Y-137**. The coefficient is deliberately conservative; all counting constants are effective. Conversely a large least witness must leave substantial non-cycle block excess after every small deleted set. The bound includes forests and pseudoforests (for which the more specialized ceilings of Pass 234 are sharper).

For t_Y=0,1 the projection capacities are zero: u=0 from the length-four paths, all good leaves/isolates and chain groups vanish, ell<=2+k, E<=10+3k and f<=30+10g. The general Pass 234 bound with P=0 gives |J|<=t_Y+250+80g. In the cactus case the sharper one-site exclusion below is useful.

## 5. No one-site deletion can leave a cactus

If Y is empty, J itself is 2-connected and a cactus, so is a cycle and cannot have only two bivalents. Let Y={y}. Then F is connected by 2-connectivity of J. If y is an original terminal, F is 2-connected, since (J+st)-y deletes the cap edge together with y. Otherwise F+st is 2-connected. If F has cut vertices, every leaf block's open interior must contain an original terminal, since otherwise adding the cap edge cannot repair the separation at its joint. There are precisely two leaf blocks, one with each terminal; the block-cut tree is a path. The terminals are not its cut vertices, since deleting a cut vertex that is one terminal would also delete the cap edge and leave the separation unrepaired.

Every cycle block in that path with length at least five has at most two sites not guaranteed marked (its two articulations, or one articulation and the leaf's terminal). A pair of marked vertices at cyclic distance two exists, contradicting the physical square through the only hub y. Indeed the distance-two step graph on a cycle of length at least five is 2-regular, and if no marked pair is adjacent there then twice the number of marked sites is at most twice the number of the other sites. The same reasoning applies to a singleton cycle with up to two terminals. Thus all cycle blocks are triangles.

Each triangle in a nontrivial block-tree path has a marked non-articulation site: in a leaf triangle it is the other site distinct from its terminal and joint; in an internal triangle it is the site distinct from its two joints. If two successive triangles are separated by zero or at least two bridge blocks, the length-two marked return of section 3 closes a physical square at y. They must therefore have exactly one bridge between them, and three consecutive triangles would then give the length-six marked return, closing an 8-cycle. So there are at most two triangles. An end run of at least four bridge blocks contains three successive internal degree-two nonterminal marked sites, another forbidden return. There are at most three bridge blocks before the first and at most three after the last triangle (and at most three if there are no cycles). With two triangles and the one internal bridge, F has order at most 1+2*2+7=12; fewer triangles or a singleton block are smaller. Hence |J|<=13, contradicting M>=24. This proof uses the actual capped connectivity, not an assumption that every arbitrary cactus exterior has a path-shaped block tree.

## 6. Sharper three-hub pseudoforest ceiling and unconditional exclusion of a pure terminal-free cycle

A separate refinement uses the circular-word observation from a companion check and independently replayed here. Return to the notation of Pass 234 (the letters m,q,e,b,I,c_C,c_tree and eta in this section denote those quantities, not the block-leaf counts above). Let |Y|=3 and suppose F has a pure degree-two cycle K missing both terminals. Every site of K has a Y label. Retain one such contact per site and the rim edges. Cutting one rim edge gives the three-hub word of Pass 234, so |K|<=8. Enumerating all 9,828 labeled circular words of lengths 3 through 8, with literal simple C4/C8 searches, yields only 6 words of length three and 30 of length five. In each word **every one of the three unordered distinct hub pairs occurs at cyclic separation two**. Thus K supplies a private length-four opening for any pair of hubs. These three options are used one at a time and are not asserted to have disjoint interiors from one another.

Two different m openings on three labels plus the complementary option from K would form a physical 8-cycle; hence m<=1. Any length-two F path between marked sites in *another component* is impossible: equal labels close a 4-cycle and distinct labels plus the option from K close an 8-cycle. It follows that q=1 (the one packed triple in K). Moreover there is **no second pure-cycle component at all**: in another cycle of length at least five at most two vertices are unmarked terminals, hence there is a cyclic-distance-two marked pair by the argument in section 5. In a triangle, the two terminals cannot both lie there (they are nonadjacent); the other marked pair similarly has a two-edge path. Squares are already excluded. So c_C=1.

Pass 234 equation (5) and its addendum (9) say

    |J| <= 3+6m+3q+5e+3b-5I+8eta-8c_tree+2c_C.

Here e+b<=2, so this is at most 24+8eta. We now exclude equality. Equality requires m=1, q=1, I=0, c_tree=0, e=2, b=0 and equality in the degree-two run accounting of Pass 234. There is exactly one ordinary exterior leaf (m=I+L-e); both terminal leaves are marked too. The ordinary leaf is marked but was **not** included in W (the degree-two sites plus terminal leaves). Its skeleton edge in the exterior (outside K) must contain at most one W vertex: if there were two consecutive W vertices along it starting at that leaf then they and the marked leaf give a forbidden two-edge path. Every other run outside K has at most two W sites, since q=1 and K supplies the sole triple. The skeleton-edge count of Pass 234 includes this edge (the ordinary leaf is not an isolate; no nontrivial tree component was allowed at equality). This forces at least one unit of strictness in the inequality that assigned at most two leftover W sites to each skeleton edge. Thus equality is impossible and

    |J| <= 23+8eta    if a terminal-free pure cycle is present.

In particular with eta=0 (**pseudoforest**) this entire branch is impossible already by the independent M>=24, without the stronger conditional lower bound.

If there is no terminal-free pure cycle, then c_C<=b. The earlier 6m+3q<=18 for three hubs, e+b<=2, and the same inequality give |J|<=31+8eta. Consequently the three-hub pseudoforest case has an actual finite order ceiling **31**, with no terminal-free pure cycle. The finite target of orders 24 through 31 is not excluded here. The complementary-pair observation first gives the 24/31 bounds; the equality exclusion above uses the additional no-other-physical-marked-return observation.

## 7. Verification

The native control verifies the local two-edge/six-edge choices for long cycles and triangle chains, and replays the complete leaf/essential/skeleton/opening count on 5,000 generated cactus forests plus 5,000 forests of ordinary blocks and rank-two theta blocks. Actual paths are searched and checked for disjoint interiors even at shared joints; chain paths forbid their two outward articulation sites. The physical hub projection inequalities are mathematical comparisons, not properties assumed for the synthetic forests. The control tests the counting bound using integers consistent with the projection constraints; the random forests are not proposed witnesses. The 9,828 circular words are separately enumerated. This is not Lean certification and does not prove unrestricted Erdős #64.
