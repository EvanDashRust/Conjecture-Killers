# Pass 244 — Connected Eulerian carriers, adaptive cycle merger, and a forced compatible carrier

**New actual class exclusion.** A graph partitioned into the certified three-, four-, and six-port modules below, whose loopless physical quotient is 3-edge-connected, has a simple dyadic cycle. In particular, arbitrary interconnection of eleven classified cubic six-port modules of order 18 cannot be a least counterexample if the quotient is 3-edge-connected. The quotient need not have a long simple cycle, and its port labels are arbitrary. The proof forces a compatible carrier using an auxiliary bridgeless cubic graph, then simplifies a closed trail using interval-bearing turns.

**New synthesis with the principal branch.** The affine even-support selector and the connected-exterior matching strategy now apply to connected Eulerian carriers, not only a single quotient circuit. At a branching quotient node several passages can be merged without changing their total physical price. An exact demonstration selects weight 128 with rank 66 and cap 188 on eleven modules, realizes six disjoint crossing cycles first, then merges them into a **single actual 128-cycle**. This is a constructed demonstration, not an unrestricted solution.

The local bank is the same 160 six-stub fragments (26 fully cubic, 134 higher-degree with the selected support restricted to degree at most two) used in [Pass 242](Pass-242.md). The principal branch's latest [connected-exterior pricing criterion](https://github.com/EvanDashRust/Conjecture-Killers/blob/15c10df1d1815414192b28248d5b02c75cf64bdb/Research/Erdos64/work/astra63/finite_descent.md) allows replacement by a different interior pairing linked to an actual exterior pairing; its [chain rigidity](https://github.com/EvanDashRust/Conjecture-Killers/blob/15c10df1d1815414192b28248d5b02c75cf64bdb/Research/Erdos64/work/astra63/chain_rigidity.md) shows why uniform local replacement cannot always shorten a pole. Here we use that same flexibility to preserve exact total length while merging cycles, rather than promising universal order shortening of an arbitrary piece.

## 1. Local prices that allow adaptive merger

Let a vertex-disjoint module partition of a physical simple graph be given. A port is an actual edge incidence at the boundary, distinct as an incidence even if several ports lie at the same physical site. A nonempty even subset S of a module's ports has an even number of labels. For any perfect matching P of S define L(P) as the set of prices (total numbers of internal edges) of vertex-disjoint simple path systems realizing P. A path of length zero may join two labels on the same site. No other component is included in the price. A pair of perfect matchings P,Q is **linked** when their union on the labels is connected, counting a coincident edge twice in the two-label case.

Define the exterior-connected price menu and the adaptive price menu respectively by

    C(Q) = union_{P linked to Q} L(P),
    A(S) = intersection_{all perfect matchings Q of S} C(Q).

For a specified P the same-price replacement is restricted to L(P). For a specified actual exterior Q it is enough to use C(Q), and the interior pairing can change. The menu A(S) guarantees a connected merger at that price for **every possible exterior pairing**, without requiring all interior pairings to realize the price. For four labels, a price realized by at least two of the three distinct matchings belongs to A(S); conversely a price realized by only one matching fails for exterior Q equal to that matching. For six labels the intersection is genuinely a larger-menu hitting condition.

### Carrier merger lemma

Fix a nonempty connected Eulerian subgraph F of the physical quotient (each retained quotient edge is a real intermodule edge, and every visited module has positive even incidence count). Fix a price w_v in A(S_v) for each visited module v. Choose any path system of that price locally, which exists by definition. Join these path systems by the retained physical boundary edges. This gives a vertex-disjoint union of simple physical cycles, at least one crossing each visited module, of total length

    |E(F)| + sum_v w_v.

There may be several cycles. If there is more than one, connectedness of F implies some module is visited by at least two distinct resulting cycles: otherwise the sets of quotient edges belonging to each cycle have disjoint quotient vertex supports. Remove the path system at that module and retain the exterior (including all retained boundary edges). The resulting exterior paths through the incident labels define a perfect matching Q; cycles disjoint from this module do not enter Q. Those exterior paths are disjoint, counting a zero-length exterior segment when necessary. As w_v is in C(Q), install another disjoint path system of exactly w_v whose matching P' is linked to Q. Then all crossing cycles at this module form one cycle, with no other cycle or length changed. Iterate: the number of cycles strictly decreases until it is one. Thus the displayed total is the length of a **single simple physical cycle**.

There is a mixed version: at some modules pin a particular P and use L(P), while at others use A(S). Split the pinned quotient vertices according to their chosen disjoint pairs. If the resulting quotient remains connected, the same proof merges at adaptive modules only; pinned path systems remain unchanged. Another sufficient version picks an Euler circuit of the connected even quotient and uses the specific transition matching P_v of its successive visits at every module; no adaptive condition is then needed, since the Euler circuit already specifies the single connected route. All local path systems must have distinct interiors, not simply separate distance estimates.

## 2. Selecting a dyadic total by a nondegenerate even affine product

This uses the principal branch's [even-support theorem / witness moments](https://github.com/EvanDashRust/Conjecture-Killers/tree/ce93fad1b855c9fb803f24536fadd32ec215924f/Research/Erdos64/work/astra63). We give the needed argument directly, so the extension can be checked separately.

Fix the carrier and one of the three matching modes above. For each visited module fix an affine family a_v+U_v of binary internal edge masks with precisely the specified boundary parity (the boundary incidences are fixed). All directions in U_v are even-weight binary cycle-space elements. Require the Hamming weight of EVERY mask in the family to belong to the appropriate menu (A(S_v), or L(P_v) at a pinned module). The masks themselves need not individually be vertex-disjoint path systems, and may contain internal cycles or, at higher-degree hosts, vertices of even degree greater than two. Only their exact prices will be used for the physical realization.

Let p>=4 be a power of two. Assume the combined base cardinality, including the fixed carrier edges, is even. Assume the sum of the alternating intersection ranks of U_v is at least p-2, and that every combined mask including the boundary edges has weight strictly below 3p. The direct sum of the local spaces is orthogonal across modules for the binary dot product, so it contains a nondegenerate even-weight subspace W of dimension d=p-2 (take symplectic pairs in a basis). All affine masks a+W have even weight.

For a binary edge mask x let e_j(x) be its jth elementary symmetric function over F_2. By binary parity of binomial coefficients, the predicate p divides |x| is, on even masks,

    f(x) = sum_{0 <= j <= p-2, j even} e_j(x).

Indeed e_j(x) equals binomial(|x|,j) modulo two, so on even cardinalities the odd terms vanish; summing all j<p counts subsets of the low binary digits of |x|, odd exactly when those digits are zero. The degree of f on the affine W-coordinates is at most d. Its top coefficient from e_d equals det(V V^T), where V has one row per direction basis vector. To see this, sum all d-column minor determinants after substituting the affine coordinates; over F_2 the permanent equals the determinant, and each determinant equals its square. Cauchy-Binet identifies the sum with det(V V^T). Constant offsets and lower-degree terms cannot affect this coefficient. Since W is nondegenerate it equals one. Summing f over the d Boolean coordinates thus gives one modulo two. There is at least one selected internal mask tuple with total weight divisible by p. It is not the zero mask, since the carrier has fixed nonempty edges. The strict cap below 3p implies the selected weight is p or 2p.

Finally realize the selected prices by the local path systems and the connected-carrier merger lemma, or by the pinned Euler transitions. Hence H has a single simple physical dyadic cycle. No assertion that parity alone ensures connectedness is made: the menu and carrier hypotheses are the bridge.

This differs materially from Pass 242: there is no need to pin a *simple quotient circuit* carrying all local ranks. A connected carrier with branching Eulerian incidences is sufficient. In particular whenever a quotient is 4-edge-connected one can find a spanning connected even carrier by taking two edge-disjoint spanning trees (Nash-Williams–Tutte), keeping the first and adding from the second the tree join for its odd vertices; that supplies a carrier, but not automatically the price/parity/rank hypotheses.

### Concrete exact finite merger

Fragment 36351 (18 vertices, six stubs) on S={0,1,2,4} has A(S) equal to the complete interval [8,16]. Two matchings (0,2;1,4) and (0,4;1,2) realize every price in that interval; the third is unobtainable, so the all-pairings intersection would be empty. For both parities the entire six-dimensional even internal affine space lies in A(S); rank six. The even coset prices are 8,10,12,14,16 and odd prices 9,11,13,15. Explicit bitmask bases are in the receipt/replay. Use eleven copies on a connected four-regular quotient composed of two spanning circles. Take one even and ten odd cosets. Boundary edges number 22; total rank=66, upper weight cap=22+16+10*15=188<3*64. Thus p=64 meets the selector hypotheses. The exact price tuple (8,11,11,11,11,9,9,9,9,9,9) plus 22 edges is 128. The replay selects actual masks in the specified cosets and initial local path systems whose union has six cycles. Five same-price switches reduce the cycle count 6,5,4,3,2,1. It then validates all 128 physical vertices are distinct and consecutive edges exist (including the final wrap). This demonstrates the requested combination of the two methods on a truly branching carrier. It is not a claim that these particular templates are inevitable in the unrestricted minimum.

## 3. Forcing a dyadic-bearing simple circuit without an affine rank budget

For a pair ab of ports call the turn **good** if its actual simple internal path-length menu contains an entire integer interval [a_0,b_0] with

    b_0 + 1 >= 2(a_0 + 1).

The extra one counts a retained intermodule edge. A simple quotient cycle visiting only good turns then lifts to every integer in the sum of its local augmented intervals, an interval [L,U] with U>=2L. If physical length is at least four, the interval contains some dyadic >=4. The audited templates below have L>=4 on any quotient circuit of length at least two; more generally it suffices to explicitly require U>=4. Use one actual disjoint internal simple path at every visited module (a vertex-simple quotient circuit visits each module only once). Parallel quotient edges are allowed; the two-edge circuit is fine when the two actual ports are distinct and the physical lift is simple.

At a visited module of positive even carrier degree choose a perfect pairing P on the retained incidences, all of whose turns are good. Say P is safe if for every subpairing R consisting of at least two of its pairs there is no perfect matching Q of those same labels consisting entirely of bad turns and linked to R. This is finite and depends solely on the local turn-goodness graph. On four incidences it is equivalent to the existence of an all-good perfect pairing and the absence of an all-bad perfect pairing. On higher even degree it is enough to check subsets of the chosen P.

**Compatible circuit lemma.** When such safe pairings are available everywhere on a nonempty even carrier, there is a vertex-simple quotient circuit containing only good turns. Pair the incidences locally; this partitions the retained edges into closed trails, using each edge once. Take any such trail. If v occurs several times, the original turns used there form a subpairing R of the initially chosen P, unless a previous shortening changed v's turn. The subtrails between successive visits to v have prospective closing pairs Q at that vertex. Those pairs form a perfect matching linked to R because the original trail was a single closed trail. Since R is safe, some closing pair is good. Keep the subtrail with that closing turn; it is a strictly shorter closed trail, and v occurs only once in it. Other turns are unchanged. Iterating terminates at a vertex-simple good circuit. A changed vertex cannot become repeated later, so each repeated vertex still uses a subset of its original safe pairing. The physical interval argument gives a dyadic cycle.

This lemma does not require a deep cycle-length theorem or require the carrier to be connected. In the bank data, four-label subsets of 26 cubic fragments pass 218 of 390 safe tests (208 of those allow the two-group strengthening below). The full six-label set of no cubic fragment passes the safe-pairing test directly. In contrast, 41 of the 134 higher-degree fragments have a safe six-label pairing (17 pass the stronger all-good-pairings split test). Those full-six cases already give an unbounded class with arbitrary even quotient. Most importantly, the cubic six-port obstruction can be removed for eleven whole template types by forcing a permitted four-port carrier.

## 4. The forced carrier: an auxiliary cubic perfect matching

We now give an unconditional-in-size result for a structural class, without choosing which quotient edges to retain in advance.

Suppose a physical graph is partitioned into vertex-disjoint modules, with actual intermodule edges represented by a loopless 3-edge-connected quotient. Every module is one of the following:
* **3 type:** exactly three boundary incidences and every two-port turn is good.
* **4 type:** exactly four boundary incidences, admits a safe pairing of all four, and admits a partition of the incidences into two pairs such that all four cross-pair turns are good.
* **6 type:** exactly six boundary incidences, partitioned into three two-element groups, with this property: omitting any two incidences in *different* groups leaves four incidences admitting a safe pairing.

These are sufficient, not necessary. They include actual full cubic 6-stub types below. An actual 3-edge-connected physical graph automatically gives a 3-edge-connected quotient for a partition; if all degrees of the quotient are even the bound strengthens to 4-edge-connected.

Replace each quotient vertex with a small gadget. For a 3 type, use one vertex with all three actual quotient incidences. For a 4 type, use two vertices joined by one internal edge, each receiving its two grouped incidences. For a 6 type, use three group vertices receiving two incidences each, with a new hub joined to all three. Retain all original quotient edges between their assigned gadget vertices. The auxiliary multigraph is connected cubic.

It is bridgeless. No external edge can be a bridge, since a path in the quotient avoiding that edge can be lifted through the connected gadgets. If an internal gadget edge is a bridge, its removal separates a single group vertex from the rest of its gadget, with all other gadgets intact. The components of the auxiliary graph after the deletion give a nonempty proper set S of wholly included quotient vertices on the group-vertex side, excluding the split vertex. (The group vertex has two external neighbors, and no original loops.) Exactly the two external edges from that group cross the original quotient cut of S; there are no other cross edges because the auxiliary deletion was a bridge. This contradicts 3-edge-connectivity. The argument covers parallel quotient edges.

By Petersen's theorem the auxiliary bridgeless cubic multigraph has a perfect matching. Equivalently it satisfies Tutte's criterion: every odd component of the graph minus a vertex set X receives an odd number of cut edges, hence at least three by bridgelessness, so the number of such components is at most |X|. See [Henning and Shozi, Discrete Mathematics 346 (2023), 113263](https://doi.org/10.1016/j.disc.2022.113263) for the classical theorem. Apply the matching to decide which **external** edges to omit.
* At a 3 type, exactly one incidence is omitted, leaving a good two-port turn.
* At a 4 type, the internal gadget edge is either in the matching (omit nothing, use a safe pairing on four) or neither group vertex uses that internal edge (omit one incidence per group, leaving one per group, whose turn is good).
* At a 6 type, exactly one hub edge is matched. The other two group vertices match via an outer edge each. The two omitted labels belong to different groups, leaving a safe four-port pairing.

At every original quotient vertex the retained degree is two or four. This is a nonempty even carrier. Apply the compatible circuit lemma and its interval lift. This proves a simple dyadic in the original graph. There is no upper bound on the number or arrangement of modules. In particular, for a 3-edge-connected graph made entirely by joining any of the eleven certified cubic six-port templates, the result holds with arbitrary intermodule wiring satisfying that connectivity. No assumption that the quotient is Hamiltonian or that it offers an appropriate long simple cycle is needed.

### Eleven full cubic six-stub templates

Each has order 18, no internal C4, C8 or C16 by direct DFS, and full cubic degree when its six stubs are attached. In each case exactly the following three omission pairs fail to leave a safe quartet; they partition the six labels into groups. Every other omission pair is certified safe.

| Bank ID | Forbidden omitted pairs |
|---|---|
| 34513 | 03,12,45 |
| 34608 | 01,23,45 |
| 35015 | 01,23,45 |
| 35062 | 01,25,34 |
| 35460 | 01,23,45 |
| 35558 | 03,12,45 |
| 37880 | 01,23,45 |
| 38273 | 01,23,45 |
| 38299 | 01,23,45 |
| 40619 | 01,23,45 |
| 41096 | 01,23,45 |

The actual edge lists and incidence occurrences are preserved in the replay. They are not merely abstract length options. Also, among the nine classified three-pole apex fragments of Pass 242, histories 1,3 (order seven) and 6,7,8 (order fifteen), using zero-based IDs in the replay, have all three good pair turns. Thus the mixed 3/4/6 gadget criterion applies to these three-poles as well as the certified four-port intervals; it is not limited to the artificial 6-regular quotient.

## 5. Exact finite replay and scope of progress

[Replay](EulerCarrier244.js) uses only the previously archived physical graph bank, explicitly enumerating all binary internal masks with each even boundary parity and recording actual disjoint path pairings and internal cycles. Over the cubic fragments, 10,804 failed same-pairing absorption instances on four/six labels with linked exterior pairings include 2,110 fixed by a different linked pairing at the same price. The higher-degree fragments add 4,823 repairs. The cubic fragments have 24,203 previously split support/exterior instances that can be joined at the same price (higher-degree adds 161,110). These are counts of support-and-exterior-pairing instances, not distinct graph isomorphism classes or unrestricted counterexample exclusions. The affine search checks all subspaces of the even direction space on the 26 cubic fragments, sorted by nondegenerate dimension, and all their affine cosets. Four-label exterior-universal menus give rank six in four subsets (all of 36351), while three six-label subsets give rank two; the all-matching universal menu is empty on all full-six subsets. The explicit eleven-module witness demonstrates use of the adaptive menu without requiring impossible all-matching universality.

The independent direct DFS rechecks all 165 two-port masks of the eleven six-pole templates and scans their internal C4/C8/C16. The auxiliary-gadget tests use 120 arbitrary label permutations on mixed 4/6 and full 6 quotients built from two or three spanning circles (guaranteed at least four-edge-connectivity). An additional 60 tests mix the three independently certified apex types by using a cubic 3-edge-connected Moebius ladder with extra matching/circle edges. Each fixture checks the auxiliary degree and every edge against disconnection, finds an actual perfect matching, checks safe retained port sets, constructs initial trails and shortens them if needed, then finds each exact internal simple path by DFS and validates the complete dyadic physical cycle. There were 271 total shortening steps across the 180 successful quotient checks. The explicit 128-cycle adaptive experiment is separate. [Receipt](EulerCarrier244Results.json). The tests illustrate and verify the finite template premises; the unbounded graph reduction follows by the proofs above, not by sampling quotients.

**Remaining obstruction:** show useful port-module decomposition or a sufficiently high-rank priced carrier in an unrestricted smallest dyadic-free graph. The six-pole and three-pole finite classes are real exclusions, but the current theorem does not imply that a least witness decomposes into these templates. Many candidate fragments (including four cubic templates with no safe quartet) remain outside it, and triangle-free or high-degree graphs without suitable modules are not handled. The affine synchronization hypotheses likewise require actual supply; the price-merger experiment is a checkable constructed case, not a proof of Erdős #64. No unrestricted proof or Lean certification claimed.
