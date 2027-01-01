# Pass 707 — signed cut reserves and aligned nested separators

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 706](Pass-706.md) forces fresh growth from an already activated signed reserve; it cannot reuse the same reserve after its threshold is paid. Here real sparse edge cuts generate *new* reserve without presupposing positive region menus. Applied simultaneously to thin radial strips, the construction yields a dichotomy: long active returns have a genuine volume bill, while the other strips contain connected separators whose root-facing contacts all lie on a single inner BFS sphere. All separator and path constructions are in the actual physical graph.

## 1. Keep negative signed prices in the Steiner argument

Let G be a finite simple dyadic-free graph of order \(n\le2N\) with z vertices below degree three, N the one-defect minimum. Use any finite collection of h genuine two-ended regions with private open supports, edge disjointness, full interior stars and an actual exterior route for each, as in [Mabel's signed Steiner theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md). Write \(E_i=\max(b-2a)\) for its actual consecutive terminal price intervals; here **retain** regions even when \(E_i\le0\).

The original proof discarded all negative regions as they do not contribute to its positive-reserve assertion. Nothing in the isolation of the minimum connecting forest T requires positive menus. Delete open region interiors and edges, retain all terminals, choose the minimum connecting tree in each residual component, and split at terminals and branches. There are \(k=O(h)\) segments in the whole forest, also \(k\le n\). All region edges are nonbridges of the closure multigraph because each has a genuine exterior route. Call the nonbridge forest segments active. The signed-distance/independent-route proof bounds the loss on each forest segment just as before. On each simple closure circuit the sum of the signed maxima of **all** its edges, positive or negative, is strictly negative by dyadic avoidance. Uniform even-space averaging, independently on each nonbridge component, therefore gives the same estimates with the regional term now the ordinary signed sum, rather than its positive part. A component consisting only of region edges causes no issue: its regional sum is nonpositive. Define \(L\) as the total actual active forest length, and use absolute \(c_0>0\) from the physical signed comparison. Then
$$
                  \boxed{\sum_i E_i+c_0L\le
                    C(z+\sqrt{n h\log(2+n/h)}) .}              \tag{1}
$$
The square-root term can use k instead of h when k>0 (up to constants). In fact take cutoff \(10+\lceil\sqrt{n/k}\rceil\) in the original proof and use the actual segment count; if k=0 no forest payment is needed. No h≤n assumption is required for the statement with h because the number of forest segments is at most n and O(h). The whole signed proof still uses actual private changing route interiors and does not treat an arbitrary circuit in an unrealized weighted quotient as a cycle.

The local form of [Pass 706 §4](Pass-706.md#4-fixed-guards-every-transverse-layer-of-the-actual-return-forest-has-a-bill) likewise holds for each nonbridge component C, now with
$$
                    \Lambda_C=\sum_{i\in C} E_i+c_0 L_C .
$$
For active segment count \(k_C>0\), guard \(R_C\ge10\), its private fixed-guard halo with current order \(m_C(t)\), fresh shell \(s_C(t)\), and original-low count \(z_C\), one has
$$
 \Lambda_C\le C_1\{z_C+k_C R_C+s_C(t)+
             \sqrt{k_Cm_C(t)\log(2+m_C(t)/k_C)}\}.               \tag{2}
$$
The isolation proof is independent of every regional sign; missing F-incidences remain confined to excluded real terminals. Thus every component having positive large \(\Lambda_C/k_C\) and negligible original low cost has the same fresh-shell law (8) of Pass 706. Alternatively choose a uniform guard R and sum (2) over all components; the aggregate fixed guard is simultaneous and the halos remain private. Components with no forest segment have nonpositive regional sum and can be omitted for an upper bound. With \(k_{\rm act}\) total active segment count and \(\Lambda=\sum E_i+c_0L>0\), the summed inequality has the right side \(C_1(z+k_{\rm act}R+s(t)+\sqrt{k_{\rm act}m(t)\log(2+m(t)/k_{\rm act})})\) (adjust constants). If \(\Lambda/k_{\rm act}\) is sufficiently large and z negligible, choose \(R=\lfloor\eta\Lambda/k_{\rm act}\rfloor\) as in Pass 706. It forces the aggregate private fresh-shell law up to threshold \(c\Lambda^2/[k_{\rm act}\log(2+\Lambda/k_{\rm act})]\). In particular one does not need to prove positivity of every separate component in order to use the aggregate reserve.

### Removed single edges are genuine negative regions

For a bridgeless G, choose any set D of h distinct actual edges and take each selected edge as a region with no open interiors. Its terminal menu is {1}, so \(E_i=-1\). Every selected edge has an exterior path avoiding itself (possibly using other selected edges), and all independence hypotheses hold trivially. Let F=G−D. With T and its active length as above,
$$
                   \boxed{c_0L-h\le C(z+\sqrt{nh\log(2+n/h)}) .} \tag{3}
$$
Thus a cut whose **active physical connector length** greatly exceeds its true cut-edge count generates fresh positive reserve automatically. None of the selected edges individually had a positive menu. If \(c_0L-h\) is large relative to the active segment count, (2) forces the new physical halo shells. This is a route to regenerating signed reserve, not a claim that every sparse cut has long active connections.

## 2. Exact activity test by exterior terminal classes

The remainder is geometric and does not use cycle-length avoidance until (3). For edge deletion D, keep the real terminal set (endpoints of D) in each residual connected component X of F. Contract each X to a vertex of a quotient multigraph Q; the edges are exactly D. Allow loops if D contained an edge internal to a residual component. For each X let \(T_X\) be its minimum connecting tree. Work also with the uncontracted closure (all \(T_X\)'s plus the actual selected edges; subdividing its segments does not change bridge status).

Define an exterior equivalence of terminals of X in the closure: retain all selected edges and other trees, but remove all tree edges of \(T_X\) (keep its vertices). Two terminals are equivalent if they lie in one connected component of this graph. For a tree edge f of \(T_X\), let A,B partition its terminals by removing f. Then
$$
       \boxed{f\text{ active}\ \Longleftrightarrow\
           \text{some exterior class meets both A and B}.}     \tag{4}
$$
If a class meets both sides, an exterior path between those terminals together with the tree path shows f lies on a circuit (or use the residual connectivity after deletion of f). Conversely, a path avoiding f between its ends can cross from the A-side tree to the B-side tree only by using a subpath outside the \(T_X\) edges between terminals on opposite sides. A path may make several visits to the tree; choose the first transition across the cut. All edges which leave the tree are at terminals. This proves (4) even if exterior classes connect several terminals through shared sites. In particular the active tree is exactly the union, over exterior classes, of their minimal connecting subtrees inside \(T_X\). This is a union of actual edges; different classes can reuse parts of it and those parts are charged once.

When every selected edge joins different residual components, one convenient sufficient test is to take a connected component Y of Q−X. All terminals of X incident via selected edges to Y belong to the same exterior class: a Q walk inside Y lifts through the real other trees. In the physical graph these are precisely the attachment groups arising from connected components of G−X. This sufficient criterion is enough below. Exterior classes can also merge through a shared terminal of X; no necessity of the simpler Y criterion is asserted.

If \(s,t\) are in one exterior class, their entire tree path is active and has length at least \(d_{G[X]}(s,t)\). More generally for each class the active subtree has length at least half the minimum spanning tree cost of its terminals in the intrinsic shortest-path metric of X (double the subtree and shortcut its terminal tour). Metric packing gives the same kind of estimate without an MST computation: p≥2 terminals pairwise intrinsic distance≥d have tree balls of radius (d−1)/2 disjoint, each with that much available length. For multiple classes use their **union**, not an unsupported sum of overlapping subtree costs.

## 3. A bond has no inactive forest edges

Suppose D comprises every edge between two nonempty connected induced shores X and V(G)−X (a bond). The quotient Q has two vertices joined by h selected edges. In each shore every terminal belongs to a single exterior class through the other connected shore, by (4). As every leaf of a minimum connecting tree is a terminal, the two trees are wholly active. In particular, if \(P_X,P_{\bar X}\) are their respective intrinsic boundary diameters (zero for one terminal),
$$
                         L\ge P_X+P_{\bar X}.                   \tag{5}
$$
Likewise replace either diameter by a stronger tree packing bound. Combining (3) yields
$$
           P_X+P_{\bar X}\le C(h+z+\sqrt{nh\log(2+n/h)}).
$$
If the sum of true intrinsic boundary spreads is much greater than h, the positive reserve \(c_0L-h\) also gives local fresh halo growth. This applies to **any connected component of the complement of a nonempty BFS ball**: the component itself is a connected induced shore, and its complement is connected because it consists of that ball and other outside components each having an edge to the ball. It applies without a bound on maximum degree. The edge count h is actual, and one cannot substitute just the number of high-degree sites on a single shore.

There is an available improvement in the edge-minimized true host: every edge has an endpoint of degree at most three. Otherwise deletion of an edge whose endpoints both have degree≥4 preserves the degree constraints, dyadic avoidance and original defect; in a 2-connected host deletion also preserves connectedness, and contradicts minimal edge count after minimizing order. We are not assuming every comparison subgraph is edge-minimized. Under this property every edge across a BFS cut between depths a and a+1 can be charged to a degree≤3 endpoint. If \(S_j=\{v:d(v)=j\}\), then its true edge count satisfies
$$
                      h(a)\le 3(|S_a|+|S_{a+1}|).              \tag{6}
$$
This permits sparse layer cuts even with unbounded high degrees in the real minimum. The bound uses both sides of the cut.

## 4. Cut many radial strips at once

Fix an actual root v and a true geodesic P to a vertex w of depth R, and choose a list of distinct cut depths \(a_1<a_2<\cdots<a_s<R\); delete all actual edges between layers \(a_j,a_j+1\). Every F component lies in one strip between consecutive cut depths, or the initial or final end region. The quotient Q has only edges between neighboring strips, because real edge depth changes by at most one. P projects to a path visiting one residual component per strip, in order, with no repeated component.

Consider an internal strip \(a<d\le b\), for consecutive cuts a,b with b≥a+2. Each F component X in it has terminals only on its two faces, depths a+1 and b. Say this strip is **active across** if some component X has a connected component of Q−X incident to actual terminals of X on **both** faces. Then by §2, one tree path inside X between those terminals is active. Their real depth difference forces its physical length at least \(b-a-1\). For distinct active-across strips these witnessing paths lie in distinct actual F components, so their lengths add inside the total active length L:
$$
             \boxed{L\ge\sum_{\text{active-across strips }(a,b)}
                                             (b-a-1).}         \tag{7}
$$
A loop of the quotient is not being used as a geometric route: each counted segment is a real tree path whose active status follows from the explicit exterior class test. In particular a long original cycle crossing several strip cuts might project to a closed walk that cancels a longitudinal tree path; the exterior-class criterion avoids that false argument.

### The alternative is a real aligned separator

If the strip is not active across, let X be the residual component containing the segment of P in this strip. The preceding and following P components lie in different components of Q−X; otherwise the actual P-entry and P-exit terminals of X would give a mixed-face exterior group. Since the prefix and suffix of the quotient P path avoid X, root v and far vertex w lie in different components of G−X. Thus **X itself is a genuine connected separator**. Let \(U\) be the component of G−X containing v, and \(W\) the one containing w. Both have nonempty attachments to X, and every vertex of X adjacent to U or W is an actual terminal (all original edges leaving X were deleted cuts).

The U attachment group includes the P-entry terminal at depth a+1; the W attachment group includes the P-exit terminal at depth b. Each group is contained in a component of Q−X. By absence of active-across, neither can meet both faces. Therefore all root-side exterior neighbors of U lie at depth a+1, and all far-side exterior neighbors of W lie at depth b:
$$
       \boxed{\partial_G U\subseteq X\cap S_{a+1},\qquad
              \partial_G W\subseteq X\cap S_b.}                 \tag{8}
$$
In particular \(|\partial_G U|\le h(a)\), \(|\partial_G W|\le h(b)\) (also bounded by the corresponding sphere sizes). Here the boundary is the **actual external vertex boundary** of the connected set U or W. Since U contains the entire ball \(B_a(v)\), its entire genuine boundary is a subset of the next sphere, not a cloud of labels at arbitrary remote locations. The boundary may omit some vertices of that sphere; equality with the whole sphere is not claimed. Every other complementary component of G−X attaches only to one face in this inactive-across case (otherwise its class would be mixed too). In a 2-connected host the two displayed boundaries have size at least two because the remaining side is nonempty.

For two distinct inactive-across strips ordered from root toward w, the corresponding X's are disjoint, connected and on strictly separated depth intervals. The later X is in the non-root component of G−(earlier X) containing the corresponding geodesic suffix: it contains a suffix site, and its connectedness prevents meeting the earlier X. Thus the earlier root component avoids the later X. Every path in the earlier root component from v still avoids the later X; hence the earlier root component is contained in the later one. Inclusion is strict by the intervening P sites (for consecutive strips one can use the earlier P-entry site, which is no longer deleted and is before the later X). We obtain a **strictly nested chain of connected root sets with aligned actual external boundaries** on distinct BFS spheres:
$$
                            U_1\subsetneq U_2\subsetneq\cdots.  \tag{9}
$$
This is stronger than a small separator somewhere in the strip; it specifies distinct single-depth boundaries and a radial ordering. It does not say the separator component has bounded order, nor that each boundary has just two labels. The previous two-label nesting theorems cannot simply be used for every chain in (9).

## 5. Thin radial blocks give a quantitative volume-or-nested-cut dichotomy

Use q disjoint completed radial blocks I_i of width k sufficiently large, with volumes v_i, in an edge-minimized true 2-connected host. The root-to-w geodesic reaches beyond the last block; if the last block ends exactly at eccentricity, choose its exit cut strictly before that end. From near the first quarter and last quarter of each block choose cut depths \(a_i,b_i\) such that their adjacent layers are wholly in I_i and \(b_i-a_i-1\ge c k\). By (6) and averaging over each quarter independently there are choices with
$$
                 h(a_i)+h(b_i)\le C v_i/k.
$$
Indeed the sum of \(|S_a|+|S_{a+1}|\) over any consecutive candidate range counts each site at most twice. Rounding or endpoint clipping removes at most a constant number of candidates and is harmless for k sufficiently large. Choose all these cuts, so \(h\le C H_0\), \(H_0=\sum_i v_i/k\), and the central strip of each block is a strip between two consecutive selected cuts (the gaps between different blocks may supply further strips).

If p of those q central strips are active across, (7) gives \(L\ge cpk\). If \(pk\) is at least a sufficiently large constant times \(H_0+z\), then \(\Lambda=c_0 L-h\ge c'pk\) and we may absorb z in (3). Monotonicity of the square-root-log expression and the same inversion as earlier yields
$$
                  \boxed{n\ge c''\frac{p^2 k^2}
                            {H_0\log(2+pk/H_0)} .}              \tag{10}
$$
If h>0 this regime holds, for example, for p a fixed positive fraction of q with \(\rho=H_0/q=o(k)\); it is not inferred from a constant-width cutoff. The aggregate fixed-guard version of §1 supplies actual private transverse fresh shells of size at least \(c pk\) while below the corresponding (reduced) volume threshold; the guard can be taken from the full actual \(\Lambda/k_{\rm act}\), and the positive lower bound here suffices for a conservative threshold. No promise is made that these transverse shells lie inside the original root-depth strips.

Every one of the remaining q−p central strips instead gives an actual connected separator and strictly nested root set from (8)–(9), with external boundary size at most \(C v_i/k\) on its own inner sphere. If \(p<q/2\), at least half of all blocks thus produce aligned nested separators. For mean layer mass \(\rho\), at least a quarter of all blocks are inactive-across with boundary size≤\(C'\rho\), by Markov's inequality and the sum of all cut-edge counts. These are real vertex boundaries, not abstract terminals of a weighted skeleton. This handles the case where collapsing the cut regions into a common tree makes all long longitudinal paths inactive: the collapse is not free, but identifies actual ordered separation in the host.

The theorem offers a new regeneration route even if the old signed zones have paid their volume thresholds. Wide thin blocks can be cut using their real low-mass layers; either the reconnecting returns themselves generate signed reserve or the graph is forced into an ordered family of aligned, relatively narrow separators. To obtain the strategic fixed-block expansion or an improved unconditional radius floor, the relevant outstanding target is a bound on the length/total volume of such chains when their boundary sizes exceed two. The existing ordinary two-label nesting theorem applies only to the subfamily satisfying its hypotheses. No claim that small aligned separators are impossible in general has been made.

## 6. Verification and status

The new [deterministic controls](check_pass_707.js), [receipt](check_pass_707.txt) check exterior class activity equivalence (including shared terminals), the all-active bond claim, the real strip path or separator alternative, strict nesting and face alignment, explicit dual-lane active strips, and even-space averaging with negative edge prices. The tested generic graphs deliberately may contain dyadic cycles. The geometry controls use pruned connecting trees; activity is independent of the optimization and the signed bound still requires the genuine minimum tree. No end-to-end Lean verification is claimed. Mabel was last observed unchanged at [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9); Clarence and Eastern unchanged. No new numerical radius floor or unrestricted order ceiling.
