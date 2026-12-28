# Pass 342 — Parity-active socket trees and order bounds without a degree cap

28 December 2026 UTC. **Written high-arity reductions and a new effective conditional ceiling, with independent exact parity replay.** The number of external incidences of a bare component can be enormous without requiring many different physical socket sites. The new argument charges the exact part of a connecting tree that is active in the quotient cycle space, even when the remainder is disconnected. This gives a price obstruction on arbitrarily many repeated labels, not just the component's total degree. For bounded distinct sockets and a bounded-diameter quotient we can replace the previous bounded-degree order argument by the existing marked-radius theorem. The unrestricted ceiling remains open.

## 1. Delete arbitrary selected slots and choose actual socket trees

Use a true opened rigid logical skeleton X=R−st below the one-defect minimum N, as in Passes 338–341. R is simple 3-connected; the virtual marker st is absent. Every nonbare real slot has a chosen integer passage interval [l_e,u_e] of excess a_e=u_e−2l_e≥1. Give it signed cost −a_e; a genuine bare edge has signed cost +1. Every simple logical circuit has signed cost at least three by the exact physical interval test. All private interiors and real incidences are retained for this interpretation; an edge in a logical tree does not need to be a unit physical passage.

Select any nonempty subset F of the nonbare slots. Delete them, leaving the real logical residual graph L=X−F, which may still contain other passing heavy slots. Contract each connected component of L for an auxiliary multigraph Q, with the selected F links as its edges. Allow parallel edges and loops. Q is connected and has no intercomponent bridge: a bridge there would also be an actual bridge in X. A loop is itself an even edge set. Thus every selected link belongs to the binary cycle space of Q and its uniform selection probability there is 1/2.

Within each component v of L choose **any actual tree T_v connecting all its selected-slot sockets**. A socket is the original anchor, not a new copy at the end of an edge; sockets can repeat. Trees may be minimal Steiner trees and may contain genuine remaining nonbare slots. No full star is claimed inside these trees. In a component with one distinct socket use the singleton tree. Different components use disjoint anchors and actual slots.

For any even edge set S of Q, the selected heavy endpoints in each component have even total parity. Put red tokens on the actual sockets at both ends of every edge of S. There is a unique parity join in T_v: take tree edge g if one side of T_v−g has an odd sum of red tokens. Use the symmetric-difference convention, so a token repeated at one site twice cancels. Restoring the selected S and all these tree joins gives a literal even edge set in X. It need not be connected; decompose into real edge-disjoint simple circuits. In any nonempty S the lifted even edge set is nonempty because none of the selected edges belongs to any tree.

For a fixed tree edge g the inclusion condition is a linear functional on the binary cycle space of Q. Thus it is either identically zero, or true with probability exactly one half. Call the edge **active** in the latter case. This is a precise algebraic property of the real socket positions and the quotient topology, not of the chosen physical slot prices.

## 2. Exact active-cut characterization, including arbitrary repeated labels

Fix g in T_v. Put the socket labels on either side of the cut of that tree edge. Consider the connected components of Q−v (ignore loops at v).

The following is equivalent to activity:

* Some selected loop at v has its two actual sockets on opposite sides; or
* Some one connected component of Q−v has selected links attaching at actual sockets on **both** sides of the cut.

For sufficiency a split loop is already an even set toggling the parity. In the other case take two of the indicated links; join their other ends by any simple path in the same connected quotient component. This gives a simple quotient circuit, allowing two parallel links if their other end is identical, with precisely one of its two incidences at v on the chosen side. Hence the functional is nonzero.

For necessity decompose any even quotient set into simple circuits, loops included. A circuit avoiding v contributes zero. A nonloop circuit through v uses two links whose exterior ends belong to one connected component after deleting v. By failure of the second test these sockets are on the same side, giving even parity. A loop also gives even parity by failure of the first test. Summing confirms identically zero.

In particular a component of Q−v may contain arbitrarily many labels, but all its attachments behave as a single class in the silent-cut test. If Q−v is connected and there are no selected loops, then every edge in a minimal socket Steiner tree is active, since each of its sides contains a selected socket. For a quotient with cutvertices many edges can be silent, even when they have many selected sockets on both sides. One can find the active edges by ordinary component searches and port-side tests; no optimization of a matching with overlapping physical returns is required.

## 3. A signed parity-tree inequality

Let beta be the dimension of the cycle space of Q. For the uniform even set S its lift above has expected signed cost exactly

    (sum_(active tree edges g) w(g) − sum_(e in F) a_e)/2,

where w(g)=1 for bare edges and −a_g for remaining heavy slots. Indeed every selected edge of Q appears with probability one half, every active tree edge appears with probability one half, and no silent edge appears. On a nonempty S the circuit decomposition has integer signed cost at least three. Therefore

    sum_(e in F) a_e + 6(1−2^(−beta))
                      <= sum_(active tree edges g) w(g).      (1)

All tree edges on the right are actual logical slots with passing independent intervals. There is no use of a weighted closed walk as a physical simple cycle. The signed lower bound is applied only to the even-set circuit decomposition. The inequality is valid for EVERY permissible choice of the socket trees. Since both sides' unrounded price sums are integers, the additive margin is at least 3, 5, or 6 for beta equal to 1, 2, or at least 3.

Useful consequences:

* Any selected family F with many large excesses attached only to a small actual socket-tree support is excluded. Repeated incidences cannot falsely increase the right side. In a component with just one distinct socket its tree contributes zero, independently of its degree.
* If F consists of all heavy slots, the right side is exactly the number of active bare tree edges. Thus A≤sum_v |E(T_v)|−6(1−2^(−beta))≤n−|V(Q)|−6(1−2^(−beta)). More importantly, one may use any cheaper actual Steiner tree on the true sockets rather than count the whole bare component. This is independent of the p_v arity-squared charge of Pass 341.
* If only the very expensive slots are selected, a remaining nonbare edge that is active in a chosen tree **subtracts** its own positive excess. It does not pay for an expensive slot by being silently assigned a unit physical price. This allows a mixed-scale cut proof: arrange inexpensive heavy links along actual socket trees, and use the connectivity characterization of §2 to certify their negative contribution. Dropping silent edges or retaining any smaller actual support gives a sound necessary numerical test.
* The bound also applies after restricting to any nonempty set of selected slots whose residual quotient has no bridges; the opened 2-connected body supplies this automatically. It does not require the connected-exterior theorem or control of maximum turn gaps.

This is a hereditary parity-price certificate for disconnected exteriors, complementary to Mabel's [connected exterior and short parity join](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/connected_exterior.md). That result needs a common block when the whole exterior is connected and obtains additional detour estimates. The current inequality makes no such assertion and is based on an arbitrary support tree inside each component.

There is also a local packing interpretation. For a fixed threshold t≥1 delete just the slots of excess at least t. Partition the remaining graph into any disjoint actual connected subgraphs of logical diameter at most t, meaning a path of at most t edges inside each part between any of its sites. Every projected simple circuit using only the selected heavy edges has a real simple lift: its turns cost at most t each in signed units, and each selected edge costs at most −t. This would give total cost ≤0. Consequently the graph of those very expensive edges between these clusters must be a forest, without loops or parallel edges. This is a local metric forest test even if arbitrarily many exterior labels share vertices. It does NOT cap the number of clusters.

## 4. A distinct-socket deficit bound instead of total arity

We now specialize F to all nonbare slots so that the components are actual bare-unit subgraphs as in [Pass 341](Pass-341.md). For each component v let k_v be the number of DISTINCT sites incident with at least one deleted slot, and g_v the number of old marker labels there; this is different from p_v, the total deleted incidences which may greatly exceed k_v. Suppose k_v≤K with K≥2. If a turn uses two distinct sockets in a component having at least two vertices, each site has internal degree at least one by connectedness. Therefore its ordinary deficit below three is at most two, independently of its external multiplicity. The two selected terminals each have deficit below two at most one. Sites not incident with a deleted slot retain their logical full degree except possibly the original marker labels. Thus the charge in the actual [site-deficit bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/site_deficit.md) is at most 2k_v−2+g_v. A same-socket turn is trivial and has zero deficit. Uniformly for every turn,

    2d_v−b_v <= 3K−4 + floor(3g_v/2).                         (2)

The upper charge retains the actual smaller-order comparison and does not assume the vertex has degree at most three in the original graph.

Suppose every selected heavy excess satisfies a_e≥3K−3. On a simple quotient circuit visiting j components (including a one-vertex loop), (2) sums to at most j(3K−4)+3, because sum g_v≤2. But the left side of the first alternative of the Pass 341 deficit law is at least j(3K−3)+3, strictly greater. Thus EVERY simple quotient circuit requires an actual induced cycle in a visited bare component of length at least its total selected widths plus four. No bound on p_v, the total outgoing incidences, was used. In particular if every component has physical order at most B, every involved interval width is ≤B−4 and the quotient circumference is bounded by

    c=max(2, floor((B−4)/(3K−2))),                            (3)

since w_e=l_e+a_e≥3K−2. Q is bridgeless, so every F edge is accounted for. These conclusions also apply when the two old marks occupy the same component or repeated sockets occur.

For the actual rigid atom, the per-component order follows from the same effective embedded-loss theorem used in Pass 341. Mark only the distinct sites incident to heavy slots and the old ports in the bare component. This costs at most K+2 marked sites, no matter how large p_v is. Every set avoiding those marks has all its R exterior neighbors inside the component. Thus with the previously returned but unevaluated embedded-loss coefficient A_* use

    B=A_*(K+3).                                               (4)

This genuinely substitutes a distinct-site bound for a total-degree hypothesis.

## 5. An upper anchor order at arbitrary quotient degree

Assume the hypotheses of §4, fixed passing slope δ>0, and that the loop-deleted quotient Q is 2-connected, allowing a single site or a two-site parallel block as separate trivial cases. Even with unbounded degree at its vertices, its diameter is at most floor(c/2), since each pair of distinct sites belongs to a common simple circuit. Every connected bare component has actual internal distances at most B−1. Accordingly the original opened logical graph X has diameter at most

    r=B(1+floor(c/2)),

by lifting a shortest quotient path, taking real bare paths through each visited component and the selected slots as logical edges. At this point we use **logical**, not physical, distance. The actual private slot maximum prices satisfy the circuit mean bound with fixed Λ=1+1/δ by passing interval excess and the signed cycle inequality. All actual interior sites outside the two marker labels retain their physical stars; X corresponds to a body below N.

Use [Pass 330's degree-free weighted radius theorem](Pass-330.md) on the original opened graph with boundary S={s,t} and this fixed r and Λ. Its computable coefficient gives

    n_anchors <= 2 C_(r,Λ).                                  (5)

This step is why no degree bound on Q is required. Its original written physical bounded-radius inputs and numerical histogram certificates are not evaluated here. The hypothesis that Q is 2-connected can equally be replaced by any **known bound on the diameter of Q**; for example bounded length of the chains in its block tree gives such a bound using (3) on every block. The count does not treat an arbitrary 2-edge-connected quotient as necessarily 2-connected.

The full maximum of each real slot is bounded by (B−4)/δ from its excess, since every selected quotient edge lies in a circuit. Using J=max(1,ceil((B−4)/δ)) and the previous price-to-order function U(J), each actual private slot has bounded physical size K_phys=J[U(J)+2]+2 under the earlier stated comparison. The 2-degenerate logical edge bound now gives actual rigid-body order ≤(1+2K_phys)·2 C_(r,Λ). These are effective conditional upper orders in terms of K, δ and the cited constants, with no cap on total connector incidences or maximum physical degree.

The new missing distinction is between truly many DIFFERENT sockets in a component and high multiplicity at few sites. The latter cannot by itself evade (1)–(5) under the stated high-excess and quotient-diameter hypotheses. The difficult case includes unbounded distinct sockets, small excesses and arbitrarily long block-tree chains; no unrestricted upper bound follows. In particular the returned numerical radius/embedded-loss constants have not been evaluated.

## 6. Independent controls

[Source](Pass342Control.js), [receipt](Pass342Control.json). Independent exact binary enumeration on 1,463 retained signed logical graphs checks all 3,746 even quotient edge sets, literal evenness of lifted sets, 8,294 active/silent tree-cut characterizations, and the precise signed expectation identity. This includes 3,676 split-loop cases, 3,866 active edges and 4,428 silent edges. The tests do not presuppose signed circuit avoidance; they check the identity for arbitrary signed inputs. Another 183,750 arithmetic cases test the distinct-socket charge and margin. These are exact finite controls, not a new proof-kernel replay or a physical counterexample.

Collaborator tips unchanged from the last check: [Mabel 4778751](https://github.com/EvanDashRust/Conjecture-Killers/commit/47787510388061368a5cf223149f6b0f0ae6cb54), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). **Unrestricted ceiling open.**
