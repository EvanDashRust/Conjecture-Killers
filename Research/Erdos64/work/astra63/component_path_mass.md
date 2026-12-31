# Total longest block paths across an arbitrary sparse vertex deletion

31 December 2026 UTC. The main point is the payment in §2. One exterior vertex may see many components and arbitrarily many sites within each. At the last step toward that exterior vertex, two simultaneous paths lead to a tripod with a short arm to the **specified** exterior label. When that fails, a one-joint comparison gives either a unit change at the specified label or a two-step stub. We then apply the two-path test again at the end of the stub.

## 1. Statement

Let G be a finite simple dyadic-free graph on n sites, with \(n\le2N\) for the one-defect minimum order N, allowing infinity. Let z count sites below degree three. Let H be an arbitrary set of h vertices. Fix \(\epsilon>0\) with \(z+h=O(n^{1-\epsilon})\). In each component W of \(G-H\) take a longest simple path lying in one of its nonbridge blocks, of length zero when there is none. Write \(p_W\) for this length. For some \(\xi>0\) depending only on \(\epsilon\),
\[
                      \boxed{\displaystyle\sum_W p_W=O(n^{1-\xi}).}   \tag{1}
\]
In particular the sum of the circumferences of these components has a fixed power saving, **regardless of the number of components**. No such assertion is made here for a path traversing arbitrarily many blocks along their articulation tree.

The proof uses [private arms at actual labels](sparse_reachers.md), [tripods reaching those labels](sparse_tripod_labels.md) and [the two-connected path result](physical_path_power.md). All comparison hypotheses are inherited from G. The order threshold and exponents are unevaluated. The activation result below does not depend on the circumference or path result.

## 2. The aggregate path-to-label cut

In each W of a selected list take one simple path \(P_W\), possibly trivial. Put \(\mathcal P=\{P_W\}\). There is a choice of sets
\[
                       S_W\subseteq W\cup H,\qquad
                         \sum_W |S_W|=O(n^{1-\tau})                 \tag{2}
\]
with a fixed \(\tau>0\), such that in the graph of W with its edges to H **every** path from \(P_W\) to H meets \(S_W\). Either end can be cut. A vertex of H used in several cuts is charged separately for each one.

First, the number of W is \(O(1+z+h\log(2n))\). Set aside components containing an original low site or with order at least \(N-1\), which cost \(O(z+1)\). Each remaining component is full counting its edges to H. With no such edge it would violate N. Merge the exterior ends at one vertex. A duplicate gives a true power path of length two between distinct H sites. Otherwise the merger has degree at least two, or its one leaf edge can be pruned leaving all sites full except possibly one bivalent. The one-defect comparison forces a dyadic, impossible in the pruned case, and otherwise opening to a true power between different H sites. These powers are private off H across components. At each fixed power projection to H is simple by doubling and dyadic-free by the common multiplier. Its order is below N for large n, so it has at most \(2h\) edges by 2-degeneracy. There are \(O(\log(2n))\) possible powers.

Take a maximum family of disjoint paths from \(P_W\) to H in each W with H restored separately, counting endpoints in disjointness. Stop each path at its end labels and trim at its last visit to \(P_W\). Across all W these accesses are mutually disjoint except for possible common H endpoints, and the H ends are **distinct within each W**. We will bound their total count by a fixed power saving. Vertex Menger then gives (2). All uses below of a fixed power saving mean \(O(n^{1-\eta})\) with \(\eta>0\) depending only on the original \(\epsilon\), decreased a fixed number of times if necessary.

Accesses of length one or two already have the required bound by [private arms (2)](sparse_reachers.md#1-statement). For every other index i let \(y_i\) be its specified H end and \(v_i\) its last neighbor. The first application below uses the unit leg \(v_i y_i\). All linkages to the path list are taken in \(G-H\), and a linkage at i necessarily ends on the same original path \(P_W\). No assumption of distinctness between the y labels of different components will be needed.

## 3. Simultaneous two-start test

Here is the small variant of [the three-start cut](three_start_cut.md#statement) used in both applications. In a finite graph F with target set A and indexed start sets \(U_i\), take a maximal choice of t indices with two starts apiece simultaneously linked to A by \(2t\) pairwise vertex-disjoint paths. Trivial paths and target cuts are allowed. Some set S of at most \(8t\) vertices leaves the linkage rank of every unchosen \(U_i-S\) to \(A-S\) at most one.

Indeed let X consist of the \(d=2t\) starts used. Each \(X\cup U_i\) for an unchosen index has rank at most \(d+1\), since augmentation twice from X would preserve all d old source arcs and use two new starts. For \(U\subseteq V(F)-A\) write
\[
                       f(U)=|N_F[U]\cup X|-|U|.
\]
Its minimum is d by vertex Menger. The boundary and \(X-N_F[U]\) form a separator. Conversely take the components reached from surviving starts after a minimum separator. Their union misses A and both counted sets belong to that separator. The function is submodular. Use the largest minimizer \(R_0\), put \(J=F-R_0\), \(Y=\partial_F R_0\cup(X-R_0)\). Then \(|Y|=d\) and
\[
       g(U)=f(R_0\cup U)-d=|\partial_J U-Y|-|U\cap Y|
\]
is at least one for nonempty U in \(J-A\). For every unchosen i some such U, possibly empty, has
\[
                  g(U)+|U_i-(R_0\cup Y\cup N_J[U])|\le1 .
\]
Indeed enlarge an optimal side for \(X\cup U_i\) by \(R_0\). Its f-value cannot increase by submodularity and its remaining uncovered set cannot increase.

The maximal cost-one sets meeting Y are disjoint by submodularity and positivity on nonempty sets. Their union C has \(g(C)\le d\) and boundary of order at most \(3d\). Delete \(S=Y\cup\partial_J C\), costing at most \(4d\). Neither \(R_0\) nor C reaches a surviving target. If the displayed U is empty there is at most one uncovered start. If it meets Y it lies in C and all its neighbors are cut or blocked. Otherwise every route from its closed neighborhood to A has to use its single remaining possible boundary vertex, since \(|\partial_J U-Y|=1\). This proves the assertion.

Apply this alternative with \(U_i=N_F[v_i]\), the closed neighborhood of the designated center, and with A the surviving path sites. A simultaneous linkage of two starts per index gives two disjoint approaches from the center to two different A sites. Stop at the first A hits, start at the center on a branch already using it, and extend any other branch to the center by the indicated edge. The only conflict between indices can be a center lying on the linkage of another index. Each center sees at most one such index by disjointness. A third of the indices may therefore be kept with no conflict by 2-degeneracy. With a private unit leg to its own \(y_i\), this gives the tripods of [the label estimate](sparse_tripod_labels.md#1-statement). Consequently t is power-saving, and so is the residual cut.

## 4. The one-joint side

Discard the chosen indices and any access hit by S, costing at most \(t+|S|\) since \(S\subseteq G-H\). Put \(Y=H\cup S\). For each surviving i its center \(v_i\) can still reach the path list along its original access. Its next neighbor toward the path can also reach the list without \(v_i\). The rank-at-most-one test therefore gives a single separating vertex \(p_i\ne v_i\) on that original access strictly toward the path, possibly its tip there. Write \(D_i\) for the component of \(G-(Y\cup\{p_i\})\) at \(v_i\). It misses all the original paths. Its only exterior neighbors are \(p_i\) and members of Y. It meets no other surviving access: a point of the latter outside H can follow it to its path without \(p_i\). In particular it contains none of the other separations \(p_j\), and the \(D_i\) are pairwise disjoint. Its own access from \(p_i\) to the path does not re-enter \(D_i\).

Charge any \(D_i\) containing an original low site or of size at least \(N-2\). This costs \(O(z+1)\) indices. Take the others with all their actual incidences to \(p_i,Y\) and fold only the Y ends at a single new point \(y^*\). No edges between the outside sites are included. Any failure of simplicity or dyadic avoidance gives a true power opening between distinct Y sites, private off Y across tests. Its interior may visit \(p_i\), which is harmless by the preceding disjointness. As before there are \(O(|Y|\log(2n))\) failures, a power saving.

At success there are **at most two incidences into Y**. Otherwise the folded site is full, only \(p_i\) could be deficient and we could prune it if a leaf, contradicting N. Keep only the original final edge into \(y_i\), deleting the other Y incidence if present. Thus every site of \(D_i\) is full except at most one of degree two. We claim that the resulting \(p_i,y_i\) through paths either have a unit variation or all have length two.

To see this, take the chain of blocks and bridges between these ends. Every hanging part has a single joint and must contain the possible bivalent away from its joint. Otherwise it would be full with only its joint restored and contradict N after an optional leaf pruning. Thus the chain itself has at most one internal bivalent. If a hanging part exists, its joint is the only possible new bivalent and the original one lies off the chain. Every nonbridge block now supplies a unit step between its entrance and exit by [the one-spare theorem](spare_unit.md), extended through the other terms. Otherwise the chain consists of bridges and has at most one internal position. There is no direct edge between its distinct terminals, so the length is two.

In the unit case join to the original access from the path to \(p_i\). The resulting arms to the **specified** labels \(y_i\) have a consecutive pair of prices, hence price gcd one. They are jointly private off H, including their prefixes, and miss the path list internally. Thus [private arms (2)](sparse_reachers.md#1-statement) bounds this class too. No selected \(p_i\) is required to be close to its path endpoint.

## 5. The two-edge stub

The remaining indices have an actual stub \(y_i,v_i,p_i\) with this same final edge, and the original access itself uses that stub. This follows because every original \(p_i,y_i\) subpath within \(D_i\) is a through choice above. Drop those with \(p_i\) on the path by the direct estimate. Use the test of §3 again on the other indices, now in \(G-Y\), with centers \(p_i\) and target set the old path list minus Y.

In the linkage alternative the two approaches at \(p_i\) can be chosen to miss the open stub. Indeed \(D_i\) has only \(p_i\) as an exit in this graph, and no path to the target from \(p_i\) can use any of \(D_i\) internally. The same applies to every other such \(D_j\), except possibly for the initial part of a linkage starting in it. The only start within \(D_j\) from a selected closed neighborhood can be from \(N[p_j]\), as \(p_j\) is its sole outside neighbor. This linkage has to go through \(p_j\), so trim there. We obtain the required tripods with two-edge legs to \(y_i\), including all earlier disjointness and original-path restrictions. The tripod bound again gives a power saving and a new sparse cut S'.

Now discard chosen indices and accesses hit by S'. The new one-joint sides for the surviving centers \(p_i\), with exterior \(Y\cup S'\), contain both \(p_i\) and \(v_i\) and have separating vertex strictly farther toward their original path ends. In particular the fixed through passage to \(y_i\) has length at least three. The disjointness, degree and fold arguments of §4 apply afresh. After deleting the one possible unused exterior incidence, the bridge-only conclusion is impossible at this length. The remaining accesses all yield the unit case and are paid as before. This proves (2).

## 6. Restoring the cut for the path bound

Fix one path of the desired type in each eligible component W. The [vine construction](physical_path_power.md#2-a-ladder-with-most-of-the-length-on-its-rungs) in its block gives a 2-connected subgraph \(A_W\) containing the path, covered on vertices by at most three ordinary paths. Indeed take the two arcs of the vine cycle and the original path. Adding the omitted open intervals as ears preserves 2-connectivity. For a single edge take any containing cycle. The paths used to cover one \(A_W\) can intersect each other.

Apply (2) separately to the three lists, taking at most one path per component in each. The union of their separators in W with H restored is a set \(T_W\) meeting every path from \(A_W\) to H. Write \(J_W\) for the following induced graph of G. Take \(T_W\) and every component of \(G[W-T_W]\) meeting \(A_W-T_W\). The graph \(J_W\) contains \(A_W\). All stars in those components are intact since any other edge to H would contradict the separator. Therefore, denoting orders and low counts by \(n_W,z_W\),
\[
      \sum n_W=O(n),\qquad
      \sum z_W\le z+\sum |T_W|=O(n^{1-\tau'})
\]
for some fixed \(\tau'>0\). This allows the same actual exterior vertex to be present in several different \(J_W\). Excluding all its incidences from each individual test would not give the low count.

In \(J_W\) use the nonbridge block \(B_W\) containing \(A_W\). It has at most \(z_W+O(1)\) bivalents by the [ordinary hanging comparison](many_prescriptions.md#2-two-distance-observations). Each site lost on restriction to the block and not already low has an attached component there. The components at different such sites are disjoint and each contains a low site or has at least \(N-1\) vertices. Indeed otherwise restore its sole joint and prune a possible leaf to violate N. There are only constantly many of the latter at this order.

Let \(r\) count these nonbridge blocks, so \(r=O(1+z+h\log(2n))\). Decreasing \(\tau'\) if needed, their bivalent counts plus one each sum to \(O(n^{1-\tau'})\). Blocks of order b with bivalent count plus one exceeding \(b^{1-\tau'/2}\) have total order \(O(n^{1-\tau'/2})\), by \(b^{\tau'/2}\le n^{\tau'/2}\). On all remaining blocks apply [the physical path theorem](physical_path_power.md#1-statement) with exponent input \(\tau'/2\), getting \(O(b^{1-\gamma})\) for a common \(\gamma>0\). Their total contribution is at most \(O(n^{1-\gamma}r^\gamma)\) by Hölder, also a fixed power saving. This proves (1).
