# Recurrence of the same label names at finite leaf blocks

29 December 2026 UTC. Written argument in the growing-sequence setting of [repeated leaf groups](repeated_leaf_groups.md). It concerns the local limit after deleting the sparse label set \(Y\). It uses chosen weak intervals on the slots. The power witnesses obtained by physical identification in that note are separate.

Take a positive-density, pairwise disjoint marked family of the bounded leaf blocks in that note. Preserve the joint, all the block slots and interior spokes, their chosen interval data, and which spoke ends have the **same actual label in \(Y\)**. Label names need only be recorded up to equality, represented by an equivalence relation on the marked incidences in each finite ball. Fix the uniform bounds on this family before taking the limit. Assume the degrees in \(F=G-Y\) are uniformly integrable, and use a uniform-site unimodular limit with finite chosen prices on all visible slots, as in the bounded all-pairs argument. Work on infinite connected limit components.

**Claim.** Almost surely every occurring marked leaf type, including its actual label names, recurs infinitely often in that connected component. Here a type records the fixed bounded graph, joint, spoke positions, chosen menus and assignment of label roles to their names. One can refine by further bounded discrete marks, such as the actual one- or two-incidence flags at the ends of the slots. No claim of identical full physical menus is made.

## 1. A finite pattern can be repeated with its actual label names

Use a finite connected pattern formed by finitely many marked leaves, joined at their joints by a private tree in \(F\) outside the open leaf interiors. It suffices to retain the tree edges, even where other edges exist. Bound its size, chosen prices and ambient degrees in \(F\) by fixed integers. Include in the label records the interior spokes of its leaves. There are finitely many such pattern descriptions before attaching the names.

The number of distinct assignments of actual names occurring in these patterns in a finite graph is \(O(|Y|)\), with a constant depending on the bounds. Indeed for each pair of names in a pattern choose a passage through the same leaf if possible, otherwise through two leaves and the intervening tree path. At least one leaf's variable passage is used. The available finite menu has difference gcd one or two. As in [the clique count](repeated_leaf_groups.md#1-a-linear-number-of-different-label-sets), assignments to distinct pairs can be colored to have disjoint supports off \(Y\). In the present case different occurrences can overlap, but the intersection degrees of the occurrences off \(Y\) are bounded. A pattern meeting a given site is within its bounded-radius neighborhood through bounded-degree sites, leaving only boundedly many choices. The palette argument therefore gives bounded degeneracy again. Each recorded label set is a clique, and the bounded pattern supplies only boundedly many orders of its roles.

For each fixed multiplicity \(m\), occurrences not admitting \(m\) disjoint copies off \(Y\) with their exact names are consequently supported at \(O_m(|Y|)=o(n)\) sites. For each deficient assignment take a maximal disjoint set of fewer than \(m\) occurrences and use the same intersection-degree bound. A fixed-radius neighborhood of these sites is still negligible by uniform integrability. It follows that almost every rooted limit graph has the following transfer property **at every finite pattern** of this kind. Arbitrarily many disjoint replicas off \(Y\), all with the same assignment of actual names, can be used in the finite tests. This follows by countable intersection over the bounds, radius to the root, descriptions and requested multiplicities. Every pattern actually seen in the limit has finite such bounds. Equalities of the recorded labels are preserved under this transfer. The replicas need not themselves lie in a single bounded ball of the original graph.

Each use below needs only finitely many replicas on one finite test. One cannot instead regard the common apex of the pair tests as an actual reusable internal vertex.

## 2. A linear bound independent of the prices on the tree

Consider any collection of marked leaf joints in a ball of radius \(r\ge1\) in such a limit component. Choose at most one assigned label per joint and require the chosen labels to be distinct. Then the number of chosen joints is
\[
                         O(r+1),                                    \tag{1}
\]
with constant depending only on the bounds on the marked leaves.

Use a distance tree from the center of the ball to the joints. If its center lies in the open interior of one of the chosen leaves, discard that leaf and start instead at its joint. Paths to the other joints cannot enter and leave an open leaf, whose only outside access in \(F\) is its joint. Prune unused branches. Distances on the resulting logical tree are at most \(2r\). For each role take the finite menu of prices from its joint to its chosen label through the leaf, including its spoke, with difference gcd one or two. Reduce to a common menu \(S\) at a bounded factor by finite coloring, and let \(a=\min S,\ b=\max S\). Put \(s=2r+2B\), with \(B\) bounding the logical length of each arm through a leaf. Give each edge of the tree its chosen lower price. Append a twig of cost \(a\) at each retained joint for this calculation only, and call the resulting metric on the label roles \(d\). The actual passages realizing \(d\) use separate copies of the two relevant arms and the intervening real tree.

Four labels at mutual distance at least \(2s\) are impossible. In six disjoint replicas from Section 1 take one path per pair. Each uses at most \(s\) slots and offers an interval of lower price at least \(2s\) and signed cost at most \(s\). For this test realize each arm minimum by a path at its slot lows, using the entire chosen menu to define that minimum. All six paths are private off the four labels, so [the seven-interval obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba46/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals) applies directly. A maximal such separated set therefore covers the retained labels by at most three balls of diameter at most \(4s\).

In one ball take a cyclic order on \(k\) labels. For each cycle edge, use its tree path in a separate replica. These paths close to a genuine simple physical cycle because intermediate vertices lie off the labels and no label is visited twice. The sum \(L_k\) of the chosen distances is even, since a closed walk on a tree crosses each tree edge an even number of times, including the twigs. On **every** cyclic order of \(j\ge3\) distinct labels there are \(2j\) independently selectable copies of the arm menu. By the explicit sumset calculation in the clique count there is a fixed even \(W\) such that all even prices in
\[
                    [L_j+W,\ L_j+2j(b-a)-W]
\]
occur. Enlarge \(W\) by one if necessary to make it even.

Let \(j_0=4s+W+4\). If \(k\ge4j_0\), rotate the full order so its first \(j_0-1\) edges sum to at most \((j_0-1)L_k/k\), by averaging. Take the initial \(j\) sites successively, closing each prefix by one metric edge. The baselines have increments between 0 and \(8s\) by the triangle inequality and the diameter bound. Starting at \(j_0\) the intervals above absorb every increment. But
\[
                  L_{j_0}+W\le L_k/4+4s+W < L_k/2,
\]
since \(L_k\ge2k\). The union contains a dyadic, a contradiction. Thus \(k<4j_0\), proving (1).

## 3. Charge a finite-multiplicity type to a single label

On the finite graphs orient the bounded-degeneracy graph of individual leaf label sets from earlier to later in a degeneracy order, retaining at each leaf its earliest label. An earliest label with at most \(d\) outgoing neighbors can be charged only \(2^d\) different label sets and hence a bounded number of full types. This last local upper bound passes to the equality-marked limit. A violation in a connected component would be witnessed by finitely many leaves in one finite ball.

If some type with its actual names occurs positively but finitely often in the component, select all occurrences of types of multiplicity between one and a fixed \(M\), choosing \(M\) so this event has positive probability. By the previous paragraph each earliest label pays for at most a fixed number of these joints. Use independent continuous priorities and keep the least in each nonempty charge class. This gives an equivariant nonempty set \(U\) with distinct assigned labels. It has positive root probability \(p\) by mass transport, since every vertex of a component with \(U\ne\varnothing\) can send unit mass to nearest members of \(U\), splitting ties. By (1),
\[
                          |U\cap B(v,r)|\le C(r+1)
\]
for every site and every radius. The multiplicity tests and the priority choices are measurable on the limit. They do not need to be observable within a fixed original ball.

## 4. A stationary geodesic through this law

From each member of \(U\) choose an infinite graph-geodesic ray in \(F\) equivariantly, for example by the first extendible choice in iid neighbor orders. Such a choice exists by local finiteness and infinitude. Condition on a root in \(U\), then move the root a uniform number of steps from \(0\) through \(R-1\) along its ray, retaining the ray as an oriented mark. Before conditioning, this is sending \(1/R\) units of mass per visited site from every member of \(U\). Any site receives at most \(C(R+1)/R\), since the contributing origins lie within radius \(R\). By unimodularity the law after forgetting the ray is dominated by \(2C/p\) times the original marked law.

Pass to a subsequential limit as \(R\to\infty\). Tightness follows from domination, since on each finite ball the extra marking is only the choice of the oriented ray edges. The same domination holds for the limiting marginal, first on finite ball events and then on all measurable events. The limiting path is a bi-infinite geodesic and the joint law is stationary under shifting the root one step forward along it. Indeed the initial endpoint is within fixed distance with probability tending to zero, and the difference of the two finite averages for the shift consists of the two endpoint terms divided by \(R\).

The component still has \(U\ne\varnothing\) almost surely. To see this without assuming it is a local event, dominate the moved laws by \(2C/p\) times the original law **restricted to components with \(U\ne\varnothing\)**. Every contribution in the transport above comes from such a component. The same restriction therefore holds after taking the limit. All the almost sure finite transfer properties persist by domination.

## 5. Equal menus on positive-density stations

Assign each vertex to a closest geodesic index, breaking ties by the smaller index. The cells are connected, since the same index wins on a shortest path to its base. Some cell contains a member of \(U\), hence by stationarity the cell at zero does so with positive probability. The bi-infinite geodesic cannot enter a finite open leaf. Choose one such joint in a cell, reaching it from the geodesic site by a shortest path inside the cell. The physical passage from that index to the assigned label goes along this path at chosen lows and then uses the leaf's menu. The connectors in distinct cells are private and avoid all open marked leaves. By countable choice of the menu and the logical length bound, there is a fixed finite menu \(S\) of difference gcd one or two and a fixed arm length bound at a positive-probability set of indices. Multiple choices within a cell can be resolved by priorities. Restrict to the invariant positive-probability case of positive asymptotic station density, using the pointwise ergodic theorem.

Write \(i_j\) for the successive stations in the positive direction. Thus \(i_j/j\) tends to a finite positive limit. The prices on the line edges are the chosen lows. Apply the pointwise ergodic theorem to their nonnegative truncations, and on the invariant sets of bounded conditional mean also to the prices themselves.

If the conditional mean is finite, visit the first \(j\) station labels in order, then close to the first, using a disjoint replica per pair as before. With \(a=\min S,\ b=\max S\), the even baseline is
\[
     L_j=2\left(ja+\sum_{t=i_1}^{i_j-1} l_t\right),
\]
where \(l_t\) is the line price. It grows linearly with a positive limiting ratio, and \(L_{j+1}-L_j=o(j)\). The \(2j\) independent menus again give all even prices on an interval of width \(2j(b-a)-2W\). Consecutive intervals overlap eventually and the baselines diverge, forcing a dyadic.

If the conditional mean is infinite, take the stations numbered \(m,2m,3m,4m\). Each of the three intervening segments of the geodesic has logical order \(O(m)\) and total chosen lower price \(\omega(m)\). Indeed after any fixed truncation its sum divided by \(m\) tends to the conditional truncated mean times the positive index-density factor. Let the truncation grow afterwards. Six replicas therefore supply the seven-interval obstruction, with branch signs \(O(m)\) and all branch lows \(\omega(m)\). In both cases the common geometric pattern and the number of copies needed are finite once the offending indices are chosen. A single finite transfer yields the physical contradiction.

This proves the recurrence claim. It gives no common bound on distances between successive occurrences of one named type and no bound on its true maximum prices. In particular infinitely many occurrences through one label do not furnish a cycle that can visit that label repeatedly.
