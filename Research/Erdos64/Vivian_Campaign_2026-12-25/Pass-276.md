# Pass 276 — A density theorem for distinct high-degree sites: removing the residual two-connectivity assumption at the two-defect minimum

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass targets an upper-order bound, not a further numerical lower-bound row. The result is a global implication at the auxiliary two-defect minimum. In particular it is independent of the number of incidences at a hub and the sizes of the components hanging from its neighbors. It depends on the prior written many-hub theorem, not on a new complete Lean formalization of that theorem.

## Statement and precise order convention

Let M be the minimum order, if it exists, of a nonempty simple dyadic-free graph of minimum degree at least two and at most two bivalent vertices. Choose W attaining M, with the fewest edges second. This is the **auxiliary two-defect minimum**, not the unrestricted minimum-degree-three minimum. For each fixed integer Delta >= 3 define

    Y = {v in W : deg_W(v) > Delta}, k = |Y|,
    F = W-Y, f = |F|.

Let C = C_Delta >= 1 be an integer upper bound for the constant in the principal branch's [linear many-hub theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9955434c3ca42cea85f90d6f5f02efdc835a6505/Research/Erdos64/work/astra63/many_hubs.md). Set B = 4C, L = floor(log2(B+2)). Then

    M <= B+2   OR
    f <= 2C [10+(1+4 Delta L)k].

Consequently M <= A_Delta(1+k) for an absolute constant depending only on Delta (conditional on the cited written theorem). For each fixed cutoff Delta, a growing least two-defect obstruction would have **linearly many distinct vertices above that cutoff**, not merely linearly many incidences belonging to a small hub set. This eliminates every fixed-number-of-hubs family of least two-defect obstructions even when the hub degrees grow arbitrarily and deleting the hubs disconnects W or creates arbitrarily many articulation vertices.

No value of C is certified effective. The conclusion is not a bound on the actual unrestricted minimum from M, nor does it bound k independently of M.

## 1. Strict physical deficit and the frontier pieces

Write b(S)=sum_{v in S}(3-deg_{W[S]}(v))_+. By order and edge minimality W has exactly two bivalents s,t, both outside Y. Indeed a minimum with one bivalent shrinks on deleting it; if there are none, deleting an edge produces at most two bivalents at the same order. Every proper nonempty S has b(S)>=3. Otherwise it has minimum degree at least two with at most two bivalents, or just one leaf whose deletion leaves a nonempty graph with at most one bivalent. Either is a smaller witness. This is the same strict deficit convention as [Pass 267](Pass-267.md) and the [physical cap lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/9955434c3ca42cea85f90d6f5f02efdc835a6505/Research/Erdos64/work/astra63/minimal_cap.md). In particular W+st is simple and 3-connected.

Take the block-cut tree of **each** connected component of F. Use the usual convention that a bridge is a two-site block and an isolated site forms its own component. For a component with more than one block, let U range over the interior of each leaf block, omitting its unique articulation a. Its F-boundary consists exactly of a, and U contains no articulation of F. For a component with only one block (including the singleton case), take the whole component as U, with no articulation. Call the resulting family of nonempty sets the frontier pieces.

All U are mutually disjoint. A gate a is never a member of any U. At most Delta pieces can have the same gate, since each consumes a distinct incident F-edge at that gate. Mark one member of each end-block interior and at most two members of each single-block component (two whenever possible).

These marks meet every component of F-v for every v: if v is a cut vertex, each direction of the block-cut tree contains a leaf block, whose marked interior misses v. If v is not a cut vertex, its component stays connected after deletion and has two distinct marks unless it was a singleton, which vanishes. All other components retain a mark. The same holds without deleting any vertex. Therefore every nonempty set U' avoiding all the marks has at least two distinct F-neighbors outside U': otherwise U' contains a component of F or of F-v. This argument does not require F itself to be connected or 2-connected.

Add s,t and three arbitrary sites of F to the marks as needed. The safe raw bound is

    |Z| <= 5+2*(number of frontier pieces).

The three arbitrary sites guarantee a surviving site outside any set with boundary at most two. If f<3 there is nothing to prove.

Let Bmark be the sites of F with at least one actual W-neighbor in Y. For a nonempty set S avoiding Z and Bmark, its W-boundary equals its F-boundary, and the additional edge st cannot touch S. If its boundary has size at most two, deleting that boundary would separate S from at least one of the three padded sites in W+st. This contradicts 3-connectivity. Hence each nonempty S avoiding Z has boundary >=2, and boundary >=3 if it also avoids Bmark. These are exactly both hypotheses (T) of the many-hub theorem. No use of a virtual edge occurs in any dyadic path below.

## 2. Every small free frontier piece pays a real power passage between hubs

A free piece omits both original defects. For any free leaf interior U with gate a, at least two different Y labels meet it. For a free entire component, at least three different Y labels meet it. To see this, if the total number of distinct exterior labels were <=2, retain U and precisely those labels with at least two contacts into U. Omitted singleton labels lose at most one at their interior endpoint; retained labels cost at most one apiece. Thus the paid induced region has b<=2. It is proper: a leaf has another component of F-a on the other side, and a free entire component misses both original bivalents in F. This contradicts strictness. The gate is just one exterior label for a leaf.

Suppose M>B+2 and a free piece has |U|<=B. If any v in U has two distinct Y-neighbors x,y, use x-v-y as a power-length-two passage. Otherwise form a small graph on U, its gate a if present, and one fresh site z, keeping all U-edges and folding **only** the edges from U to Y onto z. Do not keep edges between exterior labels (in particular no edge az). This is simple because every U-site had at most one Y-neighbor. All U degrees are still their original degrees, at least three. The degree of z is >=2 for a leaf or >=3 for an entire component. The gate has degree at least one. If its degree is one, prune it, costing at most one bivalent in U. If it has degree at least two, only it and z can be bivalent. In the no-gate case only z might be bivalent.

The resulting graph is nonempty, simple, of minimum degree at least two, at most two bivalents, and order at most B+2<M. By M it has a dyadic cycle. That cycle must use z since all other edges were physical edges of W. Open it at z. Its two incidences came from two actual Y-labels, and the rest of its vertices are distinct in U or U+a. If those labels were equal, this yields a forbidden physical dyadic in W. Hence the labels differ, and the lifted simple path has exactly the dyadic length, with internal support contained in U or U+a. We have established for **each** small free frontier piece a physical power passage of length p in {2,4,8,...}, p<=B+2.

The construction neither assumes that W had a dyadic nor treats a folded cycle as an already existing physical cycle. Its opening between distinct labels is the output.

## 3. Count small pieces without paying a quadratic number of label pairs

Select one such path from each small free piece. Fix its power length p. Paths from different pieces can intersect outside Y only at a common gate, since the leaf interiors are disjoint and contain no other piece's gate. At most Delta share any given gate. Keep at least a 1/Delta fraction with completely disjoint interiors, by selecting one per shared gate; those with no gate create no conflict.

Form a graph on Y with an edge for each retained path. Repeated unordered endpoints would produce a physical simple cycle of length 2p, a power of two at least four, so the graph is simple. Any simple dyadic cycle in it lifts to a simple physical dyadic of length p times its logical length, using the disjoint interiors. Thus the graph is dyadic-free. It is 2-degenerate: otherwise a nonempty subgraph of minimum degree at least three on at most k<M sites would contradict M. Here k<M since s,t are outside Y. It has at most 2k edges. Consequently the original number of pieces of length p is <=2 Delta k, without a factor k squared. There are at most L=floor(log2(B+2)) possible powers p>=2. At most two pieces contain either defect. All large pieces have >=B+1 sites, and they are mutually disjoint.

If q is the number of large pieces, the raw accounting is therefore

    #pieces <= 2 Delta k L + 2 + q,
    |Z| <= 9 + 4 Delta k L + 2q,
    (B+1)q <= f.

This explicitly allows disconnected F, arbitrary numbers of one-exit directions, and arbitrary hub degrees. It counts marks at a gate even if the gate is itself an original bivalent. No degree bound on Y was used.

## 4. Absorb the large pieces

Apply the written many-hub theorem to the dyadic-free graph J=W with the actual deletion set Y and marks Z just constructed. Only F has a degree bound, and both conditions (T) were checked above.

    f <= C(1+k+|Z|)
      <= C(10+(1+4 Delta L)k+2q).

Since B=4C and (B+1)q<=f, we have 4Cq<=f. Hence

    f <= C(10+(1+4 Delta L)k) + f/2,
    f <= 2C(10+(1+4 Delta L)k).

If M<=B+2 we were already in the finite alternative. For example take
    A_Delta = max(B+2, 20C, 1+2C(1+4 Delta L)).
Then M<=A_Delta(1+k). This is non-effective because C was not evaluated. If a fixed K bounds k, then M<=A_Delta(1+K), a true finite ceiling on this auxiliary class. In a hypothetical family of arbitrarily growing strict minima the argument treats M as the valid comparison threshold, not as an already known finite constant from which a tautological bound is extracted.

## 5. Scope and the remaining global obstruction

Unlike the earlier fixed-hub theorem, no connectivity of F is assumed here. Unlike Pass 260's large-core degree inequality, this forces a lower density of **distinct** vertices above every fixed cutoff, not just contact density or the count of sites with neighbors at hubs. Even the case of a few unbounded-degree vertices surrounded by many low-degree sites is controlled at the auxiliary minimum.

This does not close the upper vice for unrestricted #64. The two-defect minimum is a different comparison class, and a bounded two-defect graph need not give a one-defect or minimum-degree-three counterexample. A large unrestricted minimum need not be a least two-defect graph. In addition, the lower density constant A_Delta^{-1} may decay as Delta grows. A degree-tail distribution with positive but decreasing densities at every fixed cutoff is not excluded. To transfer this argument to the actual one-defect minimum N (or unrestricted order minimum) one needs a new reduction for the small free leaf whose folded comparison has **two** bivalents. The proof above may not assume that such a comparison has a dyadic under N-minimality. One-defect-local tests, a physically valid two-port reassembly, or an independent global forcing theorem are possible next targets. No additional order-32 search was run.

## 6. A direct alternative for a 3-connected unrestricted minimum

The same accounting does provide a useful, but different, statement at the actual unrestricted minimum. It does not identify the two minima.

Let J be a dyadic-free subgraph of a simple 3-connected graph H, and let z count the J sites missing any H incidence. Write Y for a set of k hub sites such that F=J-Y has maximum degree <=Delta. Assume:
* |H|>B+3;
* there is no dyadic-free graph of order at most B+2 of minimum degree two with at most **one** bivalent;
* no nonempty dyadic-free graph of minimum degree three has order at most k.

The last two assumptions hold for J=H an unrestricted order minimum of order greater than 2B+3, with k<|J|. Indeed a small one-defect graph with a bivalent can be doubled by identifying just that site, producing a genuine unrestricted graph of order <=2B+3; without a bivalent it is already such a graph. The same comparison works for subgraphs of the actual minimum, with the stated host hypothesis.

Use the same frontier pieces in F. Call a piece damaged if it contains any of the z loss sites; there are at most z such pieces. Put these loss sites and three arbitrary F-sites into Z in addition to the leaf marks. The proof of (T) is now by H directly instead of W+st. An undamaged small piece retains all H incidences on its interior, so it has at least three distinct exterior labels by 3-connectivity of H and |H|>B+3. Thus a whole component has at least three Y-labels and a leaf interior at least two. The preceding fold and physical opening argument applies unchanged.

The difference is that a small undamaged folded graph could be dyadic-free with **exactly two bivalents**. Let r count such exceptional pieces. The two-defect minimum is no longer assumed. All other small undamaged pieces supply real power passages, bounded by 2 Delta k L as before, since the last assumption again makes each equal-price pair graph 2-degenerate. The marking bound is now

    |Z| <= z+3+2(2 Delta k L+r+q+z),
    f <= 2C[4+3z+(1+4 Delta L)k+2r],

where q is the number of large pieces, again absorbed by (B+1)q<=f. In particular

    4Cr >= f-2C[4+3z+(1+4 Delta L)k].

For J=H an unrestricted order minimum that is 3-connected, a sparse high set k=o(f) therefore forces linearly many **bounded, actual, exceptional leaf interiors**, not merely a small comparison somewhere. The same conclusion holds with z=o(f) in the stated subgraph version.

These exceptional pieces have a particularly restrictive physical shape. A whole-component fold cannot be exceptional (z-fold has degree at least three). For a leaf, the new folded apex must have degree exactly two, so it has exactly two physical edges to two distinct members of Y. Those two edges use distinct internal sites, since a shared interior neighbor would already supply length two. The gate must have one or two internal incidences. It cannot have just one: such a leaf block is a bridge, with U a singleton, and that singleton of full degree at least three has two actual Y-neighbors, supplying the length-two passage. Hence the gate has exactly two incidences in the block.

In particular for **J=H and Delta=3**, with Y all sites of degree greater than three, these exceptional regions U+a form vertex-disjoint genuine cubic three-port caps on at most B+1 physical vertices. The gate a is cubic with two neighbors in U and one edge to the rest of F, so it has no Y-neighbor. Both Y exits are at distinct sites of U, and the third exit is at a. All three actual ports are bivalent in the cap, all other vertices are cubic. No two exceptional pieces can share the same gate, which would require four F-incidences at that gate. Their two hub-ports touch *different* hubs, and every simple passage from one hub to the other through the cap avoids a power length, by the dyadic-free fold test. Thus a large sparse-hub 3-connected minimum has a linear supply of bounded actual three-port pieces of this precise type. The topology and route restriction can now be used rather than searching unrelated small exceptions. This alternative still allows the sparse-hub case if those caps exist and reassemble; a closure theorem for them is missing. It also does not assume the actual unrestricted minimum must be 3-connected.

## 7. Verification and dependencies

[Lean arithmetic](Lean276/HubDensity276.lean) compiles in Lean 4.19.0 with no sorry; the four roots verify the degree-deficit and absorption inequalities, not the graph construction or the asymptotic many-hub proof. The graph arguments above are written. [Independent control](Lean276/LeafHubControl276.py) enumerates every labeled simple F through six sites and 2,250 additional random graphs of orders 7--21; checks the leaf-interior/disjointness property, bounded repeated gates and mark coverage after every single deletion (or every eligible subset for small graphs). It also checks arbitrary physical fold instances with three actual labels, including 491 eligible cases and 120,690 literal folded dyadic cycle traversals. It distinguishes 81,470 distinct-label path openings from 39,220 same-label physical cycles; these are only control graphs, not claimed counterexamples. [Receipts](Lean276/LeafHubControl276.log) and [Lean receipt](Lean276/HubDensity276.log). No collaborator scripts were executed.

The many-hub theorem is due to the principal branch's earlier written work, including a [written independent review of the many-hub fan estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/9955434c3ca42cea85f90d6f5f02efdc835a6505/Research/Erdos64/work/astra63/many_hub_review.md). This pass supplies the marking/absorption reduction needed to apply it at the auxiliary minimum without assuming residual 2-connectivity. It does not independently certify its full dependency cone.

Principal head at start [9955434](https://github.com/EvanDashRust/Conjecture-Killers/commit/9955434c3ca42cea85f90d6f5f02efdc835a6505): arbitrary overlapping chorded hexagons, all proper nonempty subsets of covered regions have deficit >=3, equality in a piece of at most seven sites. Clarence head [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf): incidence audit and M32 certificate. Neither settles unrestricted upper order.
