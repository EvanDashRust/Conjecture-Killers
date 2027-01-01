# Pass 786 — Complete bounded six-jump terminal interval profiles and the two-geodesic C12 collar

1 January 2027 UTC. **Erdős #64 remains OPEN.** Pass 785 reduced the cubic bipartite radius-six terminal case to an unavoidable root-free three-parent jump-six merger in a globally least counterexample. Here we classify its actual geodesic interval using a bounded forward star grammar, and derive a separate geometric collar obstruction on **every** pair of disjoint six-step arms. The collar argument incorporates an independent parallel research handoff, with its scope and depth exceptions reviewed below. This is an interval classification, not a search over complete radius-six graphs.

## 1. The bounded directed geodesic interval

Let a,v be a mandatory-ancestor pair with jump six, in a subcubic graph with no C4/C8/C16, with v of inward degree three. In the radius-six use a is the actual center o. Use levels
\[
                         a,\ U,\ X,\ Y,\ Z,\ W,\ v .
\]
These are exactly the sites on all actual geodesics a-to-v. Every site other than a has all of its actual inward parents in this interval: appending its onward geodesic to a shortest prefix gives a shortest route to v, which must pass a. We classify the directed interval edges, not any same-level or outside edges. The radius-six cubic bipartite application has no same-level edges.

There are two or three U neighbors of a (at least two by the mandatory Menger property, at most three by degree). W has three sites. Every X has exactly one inward U by C4 through a, and every Z exactly one outward W by C4 through v. Each U has one inward edge and hence one or two X in the interval; similarly each W has one or two inward Z. These are distinct actual branch groups. Every central Y has at least one X predecessor and at least one Z successor, so its directed type must be
\[
                   1\to1,\qquad 1\to2,\qquad 2\to1.
\]
The split's two Z must belong to different W groups, otherwise a physical square goes through Y and their common W. The merger's two X must belong to different U groups for the symmetric reason. Each X and each Z has central degree one or two.

There are additional analytic constraints worth distinguishing. If one X reaches two different W branches, all its onward routes use one Y: otherwise choosing distinct Y and W gives two internally disjoint four-edge X-to-v paths (the Z also differ, since their outgoing W is unique), a forbidden C8. The common Y is a split. Dually a Z reachable from two U branches uses one merging Y. If no central split or merger occurs, the X-Z connections via individual Y form contacts grouped by U,W. Any X touching two Z must lead to the same W by the previous argument, and any Z touched by two X must derive from the same U. Thus all interiors for different U,W pairs are disjoint. Two contacts in a fixed U,W pair cannot use both distinct X and distinct Z (that gives two internally disjoint length-four U-W paths, a physical C8). The simple graph of represented U,W pairs has maximum degree at most two, since each U has at most two X assigned to its groups and vice versa; a four-cycle in this graph would lift through the chosen actual length-four connectors to C16. These are useful structural deductions; the following exact grammar handles also split and merger Y sites.

## 2. Exact bounded generation, with no unspecified vertices

Permute U groups and W groups so their doubled branch sizes occur first. Let \(u\in\{2,3\}\) count U, \(d_X\in[0,u]\) count U branches with two X, and \(d_Z\in[0,3]\) count W branches with two Z. The other branches have one corresponding site. This represents every interval up to permitted group permutations; sites within each group remain labelled.

Start with the two actual disjoint trees a-U-X and Z-W-v. For the central level each Y is specified exactly by its nonempty subset of X and nonempty subset of Z of total size two or three. At most one vertex of each such type can occur because duplication makes a square. Only the three types above are used, and the split/merge same-branch exclusions already proved are enforced. Process X labels in order. A new central vertex is assigned to its least adjacent X; choose its types in increasing fixed enumeration order. Finalize an X only once its central degree is at least one, and never allow any X or Z central degree above two. At the end require all Z central degrees at least one. This generates every admissible labelled central type set exactly once within each branch-size row, not counting isomorphisms across doubled groups as distinct restrictions.

When a new Y is added with its prescribed neighbors, every newly formed simple cycle uses two of its incident edges. For each neighbor pair the literal previous graph DFS rejects an actual simple path of length 2, 6 or 14, which would close respectively C4, C8 or C16. The previous graph already avoids all three by induction, beginning with disjoint trees. No possible target-cycle closure is hidden by order canonicalization. At most twelve Y vertices can be generated (at most twelve X stubs and each Y uses at least one). The fixed levels together have at most twenty sites; a checked 32-site bit mask covers the whole finite search. Thus the complete generator does not need to choose an order cutoff based on observed survivors.

All 28 branch-size rows finish. The [exact replay](check_pass_786.js) has 1,078,907 admissible-capacity proposed insertions and 2,720 terminal labelled interval representatives, with physical orders 14 through 28. Because the maximum surviving order is 28 and they avoid C4/C8/C16, they also avoid every higher dyadic length automatically as intervals. This **does not** imply a dyadic-free cubic completion. The surviving graph already has all geodesic paths a-to-v specified. All U and W groups participate, so no U, X, Z or W can be a common intermediate vertex of every route; a common Y would have to reach all three W but has at most two outgoing Z of unique W. Thus the surviving profiles have no internal mandatory vertex for the interval endpoints, as required. Additional non-geodesic edges in a full graph were not included.

## 3. An exact radius-six outward volume bill for each profile

A useful extra lower bound follows from the fact that **no outward edge from an exterior site can enter the open interval**: every inward predecessor of an interval site must itself be in the interval. In the full cubic bipartite radius-six host, each interval site of degree two is missing exactly one outward incidence, and sites of degree three have none. (Root degree is two or three in the interval; v has all three already.) Write \(b_i\) for the interval count in layer i, and \(f_i\) for its distinct missing outward incidence sites.

For every layer separately, two missing sites with a simple interval path between them of length 2,6 or14 cannot share an outside target (that would make a dyadic). Build the exact resulting conflict graph on the \(f_i\) sources, and partition them into independent sets of size at most three, the maximum number of physical incidences a target can receive. A small bitmask set partition computes the minimum number \(m_i\) of outside targets required for those incidences. This is a relaxation of the actual outside graph, so a valid lower bound even if there are other restrictions or incoming neighbors of those targets from outside the interval.

Let \(u_i\) be the number of outside layer-i sites and \(g_i\) the outward edge count from outside layer i to outside i+1. With \(g_0=0\), the incoming count at outside layer i is exactly \(t_i=f_{i-1}+g_{i-1}\). Cubicity and bipartiteness give
\[
       g_i=3u_i-t_i,\qquad
       \max(m_{i-1},\lceil t_i/3\rceil)\le u_i\le t_i.
\]
Also \(u_i+b_i\le3\cdot2^{i-1}\) for i≥1 by the ordinary degree-three BFS bound. At i=6 require \(g_6=0\) since the assumed host has radius six from a. For each layer and g_i value retain the smallest cumulative outside order, over all allowed integer u_i. This is an exhaustive **relaxed arithmetic** calculation: every actual completion of that profile satisfies its inequalities, including the exact conflict lower bounds, so its order is at least the computed minimum. Conversely satisfying the arithmetic does not construct or certify a graph.

The table gives the terminal profile count and the range of these total-order lower bounds among its surviving labelled profiles (dash means no interval):

| u | d_X | d_Z | profiles | relaxed order lower bounds |
|---:|---:|---:|---:|:---|
|2|0|0|6|26|
|2|0|1|6|28|
|2|0|2|0|—|
|2|0|3|0|—|
|2|1|0|27|26–30|
|2|1|1|46|28–32|
|2|1|2|14|34|
|2|1|3|6|36|
|2|2|0|60|32–34|
|2|2|1|160|30–36|
|2|2|2|172|34–38|
|2|2|3|144|38–40|
|3|0|0|15|28–34|
|3|0|1|24|32–36|
|3|0|2|6|38|
|3|0|3|6|40|
|3|1|0|24|32–36|
|3|1|1|52|34–38|
|3|1|2|60|36–40|
|3|1|3|84|40|
|3|2|0|6|38|
|3|2|1|60|36–40|
|3|2|2|128|40–42|
|3|2|3|264|42–44|
|3|3|0|6|42|
|3|3|1|84|40|
|3|3|2|264|42–44|
|3|3|3|996|44–48|

Thus the densest three-arm both-side-doubled profiles require at least 44 total physical vertices, some at least 48, but the whole profile bank only gives a modest uniform 26 from this arithmetic. No new global order floor follows. None of the 2,720 profiles was refused by the relaxed volume calculation alone. The more relevant structural use is to know exactly which actual local profiles and missing-slot patterns need further exterior constraints. In particular the W uniqueness count is \(3-d_Z\), the degree of this root-free terminal vertex in the terminal quotient of Pass 785.

## 4. Independent geometric C12 collar check

Independently of the interval enumeration, choose any two internally disjoint actual six-edge geodesics from a to v (they exist by the mandatory property). They give a real C12 with vertices \(c_0,\ldots,c_{11}\), center \(c_0=a\), terminal \(c_6=v\), and depth profile \(\min(i,12-i)\) relative to a, numbered cyclically. In a cubic bipartite graph every possible interior chord of this cycle has shorter odd span 3 or5, hence gives C4 or C8; so the C12 is induced. Each c_i has exactly one exterior neighbor z_i. The following proof uses the physical cycle, not arbitrary conceptual spokes.

**Shared neighbors.** A shared \(z_i=z_j\) can meet only ports of cyclic separation four: separation two produces C4, six produces C8. Relative geodesic depths differ by at most two at any shared neighbor, leaving only the six pairs
\[
  (9,1),(10,2),(11,3)\quad\hbox{or}\quad (3,7),(4,8),(5,9).
\]
There is no possible triple sharing since these port pairs contain no triangle; sharing therefore gives a matching. A root-side and terminal-side pair cannot coexist: their two shorter four-edge intervals along C12 are disjoint (if they overlap at an endpoint they also violate the matching), and replacing each by its actual two-edge exterior chord yields C8. Nor can the two extreme choices on either one side coexist: both chords plus the two physical length-two arcs connecting corresponding ends give C8. Hence there are at most two shared neighbors, consisting only of adjacent choices on one side if two exist.

For relative depth about a, the pairs (9,1),(11,3) force depth two, and (10,2) forces depth three: depth one would make the shared neighbor adjacent to a and give C4. The terminal-side extreme pairs force depth four; the middle terminal-side pair (4,8) can have depth three or five as a neighbor of the C12. **Depth five is excluded only if this shared vertex belongs to the a-to-v geodesic interval** (then it must also neighbor v, producing C4). We do not assume that an arbitrary depth-five exterior neighbor of the collar belongs to that interval. Equivalently when measuring from v, the dual root-side exclusion holds about v; the distances from a and v of arbitrary exterior sites need not sum to six. This correction to the initial research handoff is necessary for arbitrary graph extensions.

**Edges within the first collar.** If distinct z_i,z_j adjacent, the real three-edge connector \(c_i-z_i-z_j-c_j\) and bipartite parity require cyclic separation three or nine; the other odd spans one/five give C4/C8. A shared neighbor at ports i and i+4 cannot be adjacent to any first-collar vertex because no port j satisfies that separation condition for both i and i+4. Its third edge must therefore leave the collar.

Edges between private z's have unique start i for the pair \(z_i,z_{i+3}\) with cyclic indices. Consecutive starts yield C8 via their two three-edge connectors and two single cycle edges. If there were five starts, their positive cyclic gaps of at least two would, up to rotation/reversal, be (4,2,2,2,2), (3,3,2,2,2) or (3,2,3,2,2). In every case the actual graph contains C16. Explicit witnesses with c_i denoted i and private z_i denoted \(12+i\):
* For starts \(\{0,4,6,8,10\}\), the cycle is \(0,1,2,3,4,16,19,7,6,18,21,9,8,20,23,11,0\).
* For either starts \(\{0,3,6,8,10\}\) or \(\{0,3,5,8,10\}\), the cycle is \(0,1,13,22,10,11,23,20,8,7,6,5,4,3,15,12,0\).

All z sites used in these cycles are endpoints of selected private edges, so no sharing at other ports can invalidate the physical witness. Thus there are at most four private collar edges. This conclusion does not require a census. The accompanying exact local checks over the 64 potential shared-pair subsets and private-start masks confirm the same maxima (11 admissible shared matchings, maximum two shared pairs; 179 all-private start subsets, maximum four edges and 24 maximum patterns).

If t shared pairs occur, the 12−t distinct first exterior neighbors have \(3(12-t)-12=24-3t\) degree slots remaining after their cycle attachments. At most four collar edges spend at most eight slots, so at least \(16-3t\) real incidences reach outside the entire first collar. Every such vertex is at true distance two from C12. Cubicity then gives
\[
                   |N^2[C12]|\ge24-t+\left\lceil(16-3t)/3\right\rceil
                   \ge26,
\]
or at least 30 if t=0. This corroborates the modest order floor in the table, but the central point is the exact **one-sided sharing and sparse internal first-collar restriction** on every geodesic C12. These rules can constrain any extensions of the enumerated intervals without assuming their unknown parts form a separate graph-order problem.

## 5. Current limits and next attack

The local profile space for a root-free six-jump pure-three terminal merger is now finite, explicit and small in physical order. It leaves 2,720 labelled grouped-size representatives, not 2,720 realized counterexamples. The terminal quotient of Pass 785 relates every such merger's \(3-d_Z\) unique-inward previous-layer neighbors to the five-jump tickets, allowing an actual interaction test across terminal vertices rather than an unrestricted graph-order enumeration. We will use that relation and the C12 collar on every selected pair of real arms. Profiles alone do not solve the restricted radius-six case. The general radial expansion theorem, universal numerical radius floor and unrestricted proof or ceiling remain open.

[Deterministic native replay](check_pass_786.js), [receipt](check_pass_786.txt) include all 28 finite interval rows, exact cycle screens, per-profile conflict-set partition and relaxed layer budgets, and local collar checks. The algebraic and geometric proof of the grammar is separate from the enumeration; no end-to-end Lean certification or full graph census is claimed. Native Dot compute only.
