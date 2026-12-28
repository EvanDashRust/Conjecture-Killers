# Pass 339 — Expensive-slot barriers, unique exterior labels and exact tight-cycle scale rigidity

28 December 2026 UTC. **Written structural deductions for a first failing rigid body, with independent integer and route controls.** Mabel's three-unit signed margin and unique admissible paths now give an actual tree decomposition around *every* root, not just an abstract weighted cut packing. A nonbare slot of excess at least two is a bridge in the induced reachable region. At excess at least three, distinct bridge components cannot reuse an exterior neighbor at all. Tight cycles also have a strong exact scale-overlap restriction. These are new pruning and physical-boundary constraints for the unrestricted ceiling strategy; no unconditional finite ceiling or successful regional round is claimed.

## 1. Set-up and the rooted reachable tree

Use the opened simple logical graph X of [Pass 338](Pass-338.md), with real bare units and real private heavy slots with chosen intervals [l,u], heavy excess a=u−2l≥1. The marker st is absent from X; R=X+st is the restored 3-connected skeleton, solely for connectivity. Every simple circuit in X has signed cost w(C)=2L(C)−U(C)≥3 and its full independent interval [L,U] misses all dyadics. Bare contributes +1, heavy contributes −a.

[Mabel's signed cost and admissible-path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/8f92df76927e4cfe91956bfb90dbc6d482ca17cb/Research/Erdos64/work/astra63/bare_terminal_count.md) defines admissible as no consecutive bare edges, proves any admissible nonbacktracking walk is simple, and any two endpoints have at most one admissible path. In particular any admissible path and any subpath of it has signed cost at most one.

Fix an arbitrary anchor r. Let T be the set of all anchors reachable by such paths from r, **without stopping at a bare-only or low-degree vertex**. The union of paths is a tree H on T: each prefix is itself the unique path to its endpoint, so paths share their common prefix and cannot meet again after diverging. Every heavy edge touching T lies within H or within X[T], because we may extend from its reached endpoint along that edge unless it is the preceding edge. Every real edge leaving T is bare and its inside endpoint was reached over a bare edge. In particular r has no edge to the exterior.

For any x,y in T the unique H path consists of two admissible arms from their last common ancestor, possibly one empty. Each arm has signed cost at most 1 minus the sum of (a−1) on its heavy edges: replace every heavy cost by −1 and use the no-consecutive-bare condition. Thus

    w(H[x,y]) <= 2 − sum_(heavy f on H[x,y]) (a_f−1).         (1)

If P is a real logical path from x to y whose interior avoids T and whose edges are not the H path, the union is a simple circuit whenever the two paths are distinct and their edge sets disjoint. The physical intervals are independent across distinct slots. Consequently

    sum_(heavy f on H[x,y]) (a_f−1) <= w(P)−1.                (2)

This is an **actual exterior-return price toll**, not a shortest-path approximation. In particular a bare exterior path of length d cannot return across total surplus greater than d−1. An exterior route which itself is admissible has cost at most one and cannot cross even one positive-surplus heavy edge. No exterior path of nonpositive signed cost returns to distinct reached anchors.

## 2. Private exterior labels across expensive heavy bridges

Take P to be any chord of H in X[T]. It must be bare by (2), and equality holds throughout: both arms are nonempty, begin and end with a bare edge, alternate strictly, and all heavy edges on both arms have a=1. Their total signed cost is two; the fundamental circuit therefore has signed cost three. Thus **every heavy tree edge with a≥2 is a bridge of the induced graph X[T]**, because no fundamental circuit crosses it. This argument also proves every heavy edge of X[T] is a tree edge.

Delete the k heavy edges of excess at least three in H. This gives k+1 components, which are exactly the components after deleting those bridges from X[T]. An outside site z cannot have neighbors in two different components: both contacts are bare, so the path via z costs two and (2) allows total surplus at most one, whereas crossing an excess-three edge spends at least two. Hence each exterior label belongs to at most one component. Its degree can be arbitrarily large; it cannot be counted twice across components. For threshold a≥2 instead, a label may touch at most two components, and those must be adjacent via a single excess-two edge in the bridge tree. Indeed in the contracted tree all its pairwise distances are at most one, since every traversed bridge spends at least one. A tree has no triple mutually adjacent vertices.

**Global root-obstruction inequality.** If k≥1 expensive bridges (a≥3) occur in H, put q=|V(X)−T|. Then

    q >= k+1.                                                  (3)

Proof: the restored R is 3-edge-connected, so at each leaf component of the bridge tree at least one real edge goes outside T (the lone heavy bridge and at most one marker do not suffice). There are at least two leaves with distinct exterior labels, giving q≥2. Consequently the complement of any component has at least three sites: it includes q≥2 outside labels and at least one other tree component. Three-vertex-connectivity of R implies every component has at least three distinct exterior neighbors in R. Its d_i bridge incidences account for at most d_i distinct neighbors, and the virtual marker contributes at most one at each of its ends (total at most two). All other neighbors are outside T; their label sets are disjoint by the preceding theorem. Summing 3(k+1)−sum d_i−2 = k+1 gives (3). If the marker does not connect different components its exact contribution may be smaller; replace 2 by the actual number of its component boundary incidences.

Hence no admissible exploration reaches the whole opened graph if it sees even an excess-two heavy edge (a bridge contradicts 2-edge-connectivity of X). Every component of the forest of excess-three edges, having k edges, is fully reached from any one of its vertices and now forces at least k+1 distinct missing sites. In particular 2k+2≤|V(X)|. The sharper actual condition is (3) for **all** expensive bridges seen by any root. It requires no bound on physical slot lengths or vertex degree. This is an independently checkable constraint in the finite grammar, before expensive reconstruction.

If there are no unit-excess heavy edges, X[T] is a cactus: every fundamental circuit is an all-bare triangle, two such triangles cannot share an edge by the tight overlap test below, and edge-disjoint fundamental circuits span the cycle space. Any simple circuit must then be one of these triangles. In the general case every expensive edge remains a bridge of X[T] even when unit-heavy tight circuits occur elsewhere. These barriers force actual outside access rather than just incidence counts. A bound on the size of the exterior and on repeated access between different rooted trees is still needed for a global order ceiling.

## 3. Exact two- and many-route tight scale law

A tight circuit has w=3, and necessarily [L,U]=[D+1,2D−1] for a power D≥2. Suppose two such physical logical circuits have intersection exactly a nonempty path P and their remaining routes are internally disjoint from one another and from P. This is a genuine theta. Let l=L(P)>0 and u=U(P). Its cost is nonpositive by [Pass 338](Pass-338.md#1-set-up-and-the-three-unit-gap), so write u=2l+k with k≥0. Suppose the two scales are D≤E. Their residual paths have lower endpoints D+1−l and E+1−l, each of cost k+3. Nonempty interval requires D≥l+k+2. The third circuit has exact interval

    [D+E+2−2l, 2(D+E−2l)−2−2k].

Putting B=D+E−2l, its avoidance says some power J occurs in the integer window [B−k,B+1]. The lower end is ≥k+4≥4 by D,E≥l+k+2, so ordinary powers ≥4 suffice.

If D<E then E≥2D. Since l≥1, B+1<E+D≤3E/2. Since l≤D−k−2, B−k≥E−D+k+4>E/2. The **only** possible power in this window is E. Therefore

    2l <= D <= 2l+k=u.                                        (4)

The *shared physical route itself offers the smaller scale power D*. For equal scales D=E the window is strictly below 2D. Its lower end cannot exceed D, giving D≤2l+k. If k≤1, B is even and the only possible even power in [B−k,B+1] is B itself. Thus in that case

    D=2l for unequal scales;      D−l is a power of two for equal scales.   (5)

Now take arbitrarily many tight circuits with the same P and pairwise internally disjoint remaining routes. There are at most **two distinct scales**, and if two occur the larger can appear only once. Indeed if D<E<F, (4) for two pairs forces both D and E into [2l,2l+k], implying k≥D since E≥2D and D≥2l. But D≥l+k+2 gives k<D. If D<E appears and two copies of E occur, their pair would require E≤2l+k, while (4) and k≤D−l−2 give 2l+k≤D+l−2<2D≤E. Contradiction. This statement includes arbitrary excess k and real sums, not a uniform-modulus hypothesis.

## 4. Tight chord families in a rooted exploration

Apply the law to two distinct chords of H. Their fundamental circuits intersect only in the intersection of their tree paths. This is empty, a single vertex, or a connected path. If they overlap in an edge, all heavy edges on the shared path have a=1 and the path alternates except possibly the one double-bare turn at its last common ancestor. Therefore its cost is at least −1 and by the theta law at most zero: k in {0,1}. If the chord circuit scales are D≤E, the shared lower price is exactly D/2 when D<E; when D=E it has lower price D−2^j for some integer j≥1 (D−l≥k+2). In particular **any overlap containing a real logical edge has lower price at least half the smaller dyadic scale.** A small overlap cannot be dismissed as a harmless local chord. A shared bare edge by itself is impossible.

For a fixed last common ancestor and fixed unordered pair of initial bare exits, all chords in that class are a matching between the two exit branches. The common tree path of two chords in the class consists of the two common prefixes, each starting with a bare edge and strictly alternating. Each prefix has cost either 0 (last edge heavy) or 1 (last edge bare). Their sum must be nonpositive, hence both end heavy. In particular neither common prefix can be an entire arm ending at its chord endpoint, so the chord endpoints are distinct in each branch and none is an ancestor of another in its arm tree. In either exit branch the arm trie can branch only just after a heavy edge. Its number of endpoint leaves, and thus of chords in the class, is at most one plus the sum over its actual heavy-arrival fork vertices of (number of used outgoing bare choices−1). This is an exact ordinary tree leaf count, independent of slot price. In a cubic skeleton each such fork uses two bare choices.

A further small but exact classification: two distinct one-heavy chord circuits using the same heavy f have a_f=1 and D=l_f+3, and their overlap must consist of f and exactly one adjacent bare edge. They have the same scale; f alone would leave D−l_f=3, not a power, while two shared bare edges with f would give positive shared cost. The pairs of adjacent bare edges (one at each endpoint of f) therefore agree pairwise in exactly one coordinate; all such pairs share a common coordinate, and no two have the same pair. In a cubic skeleton this bounds this chord family by two. This is a restriction on rooted fundamental circuits, not on all cycles through f.

These conditions give a new way of generating or rejecting real first-body skeleton candidates: explore admissible trees before the full signed matching test, reject any invalid exterior return or expensive bridge reuse, and only insert fundamental chords of these exact scale classes. It is a necessary test, not a sufficiency test for independent physical realizations or for excluding every bare-only atom.

## 5. Cheap independent use of the embedded-loss ceiling

There is a complementary reduction to the existing, unevaluated [effective embedded-loss certificate](https://github.com/EvanDashRust/Conjecture-Killers/blob/8f92df76927e4cfe91956bfb90dbc6d482ca17cb/Research/Erdos64/work/astra63/effective_embedded_loss.md). On the same n anchors take the actual bare-only edge graph X−F (retaining all anchors), and mark the two ports and all heavy endpoints. Every nonempty set avoiding these marks has precisely its R exterior neighbors in that graph; if at least three other anchors exist those neighbors number at least three. The bare edge graph is an actual physical subgraph of order ≤N, dyadic-free. Thus if A_* is the returned bound of that cited theorem,

    n <= A_* (1+|marks|) <= A_* (2|F|+3).

This does not assume the graph with heavy edges shortened to units is dyadic-free. It supplies a finite anchor bound for any fixed heavy-slot count, and combines with [Pass 338](Pass-338.md#3-spend-the-strict-margin-once-and-halve-the-first-failure-price-bound) to cap total physical price in that restricted branch. For all-bare the same bound is 3A_*. But |F| is still uncontrolled globally; A_* is computable under the stated dependencies and unevaluated. The new root-obstruction theorem explicitly separates the missing exterior labels for expensive slots, which is the unresolved interface in trying to bound |F| or close a verified regional round.

## 6. Independent controls and research heads

[Source](Pass339Control.js), [receipt](Pass339Control.json). Exact integer interval enumeration checks 40,902 pair cases and 58,980 triples; it independently accepts 11,254 pair and triple cases under the avoidance condition and verifies the scale laws, including the larger-scale multiplicity prohibition. The logical graph test checks 9,003 inputs, of which 2,484 pass dyadic interval avoidance; 20,337 rooted explorations and 83,043 reachable-site records, with 2,281 fundamental chords, 21 heavy chords, and targeted overlap fixtures for both equal and unequal scales. It verifies expensive bridges and the corresponding exterior-label separation at every root. The fixtures with passing intervals are logical interval controls only; they are not physical dyadic-free one-defect witnesses, nor is a 3-connected first body inferred from them.

Collaborator tips checked: [Mabel 8f92df7](https://github.com/EvanDashRust/Conjecture-Killers/commit/8f92df76927e4cfe91956bfb90dbc6d482ca17cb), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), unchanged at the start of this pass. The full unrestricted ceiling remains open. No new Lean kernel replay is claimed in this pass.
