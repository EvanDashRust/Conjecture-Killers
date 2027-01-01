# Pass 745 — lift the odd divisor to the physical graph; exclude growing minimum-exposure cores

1 January 2027 UTC. **OPEN.** This pass combines the contact forest of Pass 743, the odd-factor strengthening of Pass 744 and Mabel's minimum-exposure pocket theorem. It removes the high-degree obstruction for this particular large-core formulation: one obtains a noneffective order bound on the minimum exposure region without any bound on maximum degree, and without assuming that its small separator has small total incidence mass.

The new physical transfer and local defect charge may be used for arbitrary growing low-deficit expanding regions, not merely minimum-exposure regions. The exclusion of growing minimum-exposure regions is conditional on the already stated written inputs. There is still no bound on the entire minimum if it contains a bounded qualifying region, and no new unrestricted radius floor or certified solution.

## 1. Inputs and general physical-region setup

Let N be the one-defect minimum in [terminal_comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). Let U be a real induced dyadic-free graph of order u, either u<N or U itself an order- and edge-minimized one-defect minimum of order N. Assume along a growing-order regime u→∞ that U has expansion α up to half its order, 0<α≤1, α^{-1}≤polylog(u), and only o(u) sites of U-degree below three. No maximum-degree, high-surplus or ambient-cut estimate is assumed. In particular we need not assume that U is 2-connected.

As in [Pass 743](Pass-743.md), from Mabel's [embedded_loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/embedded_loss.md#a-finite-localization-of-the-missing-case), mark all U-degree<3 sites and pad to at least three marks. The disjoint minimal open shores have full U-stars, exactly two real exterior poles, each pole has two contacts, and no pole lies in another shore. Every full body has order at most K=max(4,ceil(3C)) where C is the input absolute unevaluated constant. Suppress only its open interior to an exact raw menu edge. Keep distinct actual pole labels. There are no parallel body edges, by the forest argument in embedded_loss with precisely the above order comparison. The body edge e has difference gcd one, min d_e and max p_e with p_e−2d_e≥3 by the written [full_third](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) and terminal comparison, and p_e≤K. The actual pairs of poles are nonadjacent, so no parallel bare edge occurs.

Write Q for this simple contact skeleton, F for its body-edge forest, q=|Q|. Every simple logical cycle has genuine independent physical lifts of all menu prices. We have |F|≤q−1 and u≤q+K|F|, so q≥u/(K+1). From Pass 743, actual removal of an outside-neighbor label set in U transfers expansion to Q at least α/(1+α), with no maximum-degree loss. That separator argument and these skeleton properties do not need 2-connectivity of U.

Choose integer
$$
                 t=\left\lceil\max\{2,K,(\log q)^4,(1+\alpha)/\alpha\}\right\rceil .
$$
Then t is polylogarithmic in u, and t^300≤q for sufficiently large u. The weighted-expander input applies: all nonbare maxima are bounded by K, none are in an occupied range at p_e≥t^6, and γ=δ=1/K works for the relative margin and menu-cardinality conditions. If the input required an ambient order comparison for the menus, it has already been checked specifically at the actual proper body, not on any artificial graph.

Use the strengthened conditional statement in [Pass 744](Pass-744.md), with the exact weighted and protected-routing dependencies there. Delete a set D⊂Q of at most t^146 residual logical vertices. The remaining J_Q=Q−D has expansion at least 1/(8t), its large block is bare, and there is an odd prime ℓ≥3 dividing every simple path length between distinct robust sites. All such paths lie in its large bare block. Robust refers to survival in the giant after at most two other deletions in J_Q.

The central problem is that D may have large actual degree mass. We cannot delete all bodies incident with D, since that could cost linear order. We will delete **only the actual residual labels** in D.

## 2. Forest-controlled physical volume after arbitrary label cuts

Since Q's vertices are actual distinct sites in U, remove D from U. For any S⊂J_Q of size at most two, remove these actual sites too. Let A be a connected component of Q−D−S, and consider a component P of U−D−S containing an actual residual label in A.

Every residual vertex in P is in A: an actual path between residual vertices projects to a logical walk after replacing each complete through passage by its forest edge. A body whose two poles have been deleted may survive as a component, but cannot connect new residual sites. A body with exactly one pole deleted can hang off its surviving pole, but again cannot create a residual-to-residual connection.

Every open body interior in P has at least one pole in A, and its other pole in A∪D∪S. If its other pole were a surviving residual site outside A, its edge would connect two distinct logical components, impossible. The number of such open bodies is bounded by the number of forest edges in Q[A∪D∪S], regardless of the total incident mass at D or S. Because F is a forest,
$$
 \boxed{\quad |P|\le |A|+K(|A|+|D|+|S|)\le
                   (K+1)|A|+K(|D|+2).\quad}                 \tag{1}
$$
This counts high-degree exterior labels once, not once per incidence. It is why retaining actual shared labels, rather than merging the contact tree, was essential. It is also the reason that merely using a general collection of weighted gadgets without a forest order license would not suffice.

If a physical component contains only open sites with no residual label, then it lies in one private body and has order at most K. Both assertions continue as upper bounds after any further actual vertex deletions.

## 3. Actual pruning and transfer of robustness

Prune U−D to retain actual vertex expansion at least α/2 by the procedure in [expander_entrances §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/expander_entrances.md#2-two-elementary-expansion-facts). This deletes at most an additional 2|D|/α vertices. Its proof is a vertex-boundary accounting and does not need a bound on degrees. For the local parameter here, |D|≤t^146, α^{-1}≤t, so the no-crossing estimate O(t²|D|)≤O(t^148)=o(u) easily holds. If D were empty we first delete one arbitrary actual residual site as well, only for a later nonempty-deletion license; this does not modify the logical graph J_Q on which the odd-divisor condition has been established. In all cases let K_0 contain all the actual removed sites (including D), with
$$
                 1\le |K_0|\le O(t^{147}),\qquad
                 J_U=U-K_0,\quad |J_U|=u-o(u),\quad
                         \beta=\alpha/2.                    \tag{2}
$$
For the optional one extra site the same estimate follows by pruning from U with the union of the initial deletions. There is no requirement that the additional pruning consist of residual labels; it can cut open body interiors.

**Claim. Every robust site of J_U is an actual residual site robust in J_Q.**

An open body vertex cannot be robust in J_U: delete the at most two actual body poles that are still present, leaving its component inside a body of order ≤K. This is a valid deletion of at most two other vertices of J_U, and its component is smaller than half.

Now take an actual residual site v that remains in J_U. If it is not robust in J_Q, there is S⊂J_Q with |S|≤2, v∉S, such that v lies outside the giant after removing S. The expansion lower bound 1/(8t) and the ordinary giant estimate give a small logical component A with |A|≤16t. In J_U remove just the still-present actual labels S∩J_U (at most two). The physical component of v is a subset of the corresponding component in U−D−S. By (1) it has order at most
$$
                  (K+1)16t+K(t^{146}+2)=o(u),
$$
so it cannot be the giant of J_U (whose order before deletion is u−o(u)). Hence v is not physically robust. This proves the claim without assuming the physical pruning leaves every logically robust site robust, which would be false in general.

Take any simple actual path in J_U between distinct robust endpoints. It starts and ends at actual residual labels. Every maximal visit to an open body has to enter and leave through its two distinct poles, both still present; a return to the same pole would repeat that physical vertex. Neither a discarded pole nor a disconnected internal fragment provides a new connection. Thus projecting these passages gives a simple Q−D path between distinct logical robust sites. All its edges lie in the large bare block of J_Q, so it uses no F edge at all. The actual path length therefore equals the bare logical length. By Pass 744,
$$
 \boxed{\text{Every simple physical path between distinct robust sites of }J_U
                                \text{ has length divisible by }\ell.} \tag{3}
$$
This transfer pays nothing for a large number of edges into a high-degree deleted label. It uses the forest volume bound only for the small logical components in the robustness test; it does not try to bound all vertices at distance one from D.

## 4. A new minimum-exposure-core obstruction, at arbitrary degree

Here is the consequence using Mabel's [pocket_torso theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/pocket_torso.md#1-setup), itself a written result with the [bounded_joint_through](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/bounded_joint_through.md) and related dependencies. Its strong feature is that it permits deleting a small set of arbitrary degree mass.

Let G be an actual dyadic-free graph of order at most N (at equality we use a true order-and-edge minimum for the forest comparison when U=G). For each nonempty subset A, let b(A) count, once each, all marked sites in A, all sites in A whose degree in G is below three, and all sites of A having a G-neighbor outside A, precisely as in pocket_torso. Fix κ=1/10000, p≥1 fixed, and
$$
                        f(s)=\frac{\kappa}{(1+\log s)^p}.
$$
Suppose a qualifying nonempty region exists: b(A)≤|A|f(|A|). Choose U of minimum cardinality among qualifying regions. Thus b(U)≤u f(u), and b(A)>|A|f(|A|) for every proper nonempty A⊂U. If U=G is a true one-defect minimum, existence for sufficiently large order of G follows already from b(G)≤1 when unmarked. More generally only existence is assumed here. G-degree<3 and ambient exposure count as marks, so the number of U-degree<3 sites is at most b(U)=o(u). No upper bound on the sum of actual missing incidences is needed.

We verify the inverse-polylogarithmic expansion hypothesis for U. Let ∅≠S⊂U, |S|≤u/2, with B=N_U(S)\S. If |B|≥|S|/2, expansion is immediate. Otherwise consider the two proper nonempty child sets A_1=S∪B, A_2=U\S. In A_1 every S-site retains all its U-neighbors, and in A_2 every site outside B retains all its U-neighbors. The only possible new or duplicated exposed-site charges lie at B, so
$$
                     b(A_1)+b(A_2)\le b(U)+2|B|.
$$
Since |A_1|<3u/4 and f decreases, minimum-cardinality qualification gives
$$
 \begin{split}
 u f(u)+2|B| &\ge b(A_1)+b(A_2)\\
            &>(|S|+|B|)f(3u/4)+(u-|S|)f(u)\\
            &\ge u f(u)+|S|\{f(3u/4)-f(u)\}.
 \end{split}
$$
Thus the physical expansion α may be chosen as half that difference, which is inverse-polylogarithmic:
$$
       \alpha=\frac{f(3u/4)-f(u)}2
                 \ge \frac{\kappa p\log(4/3)}{2(1+\log u)^{p+1}}.
$$
This is positive and less than 1/2, for all sufficiently large u. Connectivity follows as well. We do not need the two-connected core extraction, since §§1–3 work without it.

Suppose, towards a conditional growing-order contradiction, that u tends to infinity. Apply §§1–3 with this α and f. The additional parameter for the *physical* pocket theorem is chosen separately:
$$
                s=\lceil t^3\rceil .
$$
Its hypotheses check as follows (t is polylogarithmic in u, grows at least as (log q)^4, and q≥u/(K+1)).
$$
 \begin{split}
 &(\log u)^4\le s,\qquad s^{300}\le u,\\
 &f(s^{120})\ge1/s,\qquad f(u)=o(f(s^{120})),\\
 &1\le |K_0|=O(t^{147})\le s^{83},\qquad
           \beta=\alpha/2\ge1/(2s).
 \end{split}
$$
Indeed log s=O(log log u), so the middle conditions follow directly for this fixed f; any fixed power of t is o(u). The last condition uses α^{-1}≤t. The exposure minimum is for U itself, not for its skeleton or for the pruned graph J_U; hence the two strict b-conditions of the source are satisfied in exactly the required physical graph. In particular we do not apply pocket_torso to a weighted graph with artificial vertices or prices.

The pocket theorem applied to G,U,K_0,J_U gives either a true edge between two robust sites of J_U or a maximal small two-neighbor side whose actual through path lengths between its two robust labels have difference gcd one or two. The first is impossible by (3), since 1 is not divisible by ℓ. All paths in the second menu are simple physical paths between those same robust sites in J_U; (3) says their lengths, and hence all their differences, are divisible by the odd prime ℓ≥3. The difference gcd cannot be one or two. This gives the contradiction.

**Conclusion under the cited written inputs:** for each fixed f above, the minimum-cardinality exposed region has bounded order, with no degree cap or degree-mass loss hypothesis. This is a distinct minimum-exposure criterion (in particular high-degree sites with a missing ambient neighbor are charged even if their induced degree is ≥3) and a separate odd-divisor/physical-transfer proof. It is not the first qualifying-core bound: [Pass 448](Pass-448.md) already obtained a noneffective arbitrary-degree bound for its minimum-deficit qualifying core by a different clean-ball assembly. Neither result establishes an absolute bound on the whole graph merely from the existence of a bounded qualifying core. The constants in all these inputs remain unevaluated.

## 5. A concrete radial lattice and local loss law

The conditional physical conclusion (3) itself is useful beyond minimum-exposure regions. In J_U, fix a robust root v. The shortest path to any other robust site must have length divisible by ℓ. Therefore every sphere at distance not divisible by ℓ contains only nonrobust sites. Along any geodesic starting at v, successive robust visits are spaced at positive multiples of ℓ. This forces at least ℓ−1 consecutive nonrobust layers between robust visits. It is a genuine obstruction localized in real physical distance, not just a modularity of edge prices.

We can charge these intervening regions using only the actual one-defect order comparison and Mabel's terminal gcd-one theorem, without a new use of pocket_torso's interior supply. Let n'=|J_U| and z' be the sum of positive degree deficits relative to three in J_U. The maximal small sides of J_U for cuts of at most two sites have at most 2/β vertices and each has one or two robust neighbors by the side decomposition. They are disjoint and nonadjacent. In all the following comparisons their order plus two is <N, since β^{-1} is polylogarithmic and u≤N grows.

**One-neighbor side.** With no deficient interior vertex, restoring its one actual exterior neighbor creates a smaller graph of minimum degree three except for the exterior neighbor. If that neighbor has degree one, prune it to leave at most a single bivalent. Either way one gets a smaller one-defect witness, contradiction. Such a side costs at least one unit of z'.

**Two-neighbor side.** We claim it costs at least two units of z'. Suppose the open connected side A contains at most one unit of deficit. Its vertices all have J_U-degree≥3 except possibly one bivalent. Retain A and its two actual poles x,y with all A-incidences (omit any pole-pole edge). Both poles have degree at least one. In this graph every simple terminal path is an actual J_U-path between robust sites and hence has length a multiple of ℓ.

If a root is a leaf, remove it and promote its unique neighbor as the new root, recording a fixed one-edge lead. Continue trimming a root until it has degree≥2. A newly promoted interior vertex originally had degree at least three unless it is the sole bivalent; hence at most one additional interior bivalent is ever removed beyond the original two leaf poles. If the two roots meet during trimming, the recorded leads give a path of length at most three between the original poles. Length one or two is forbidden by ℓ≥3. In the only possible length-three collision both original leaf poles and the sole bivalent have been removed, leaving all surviving vertices full except possibly the common promoted root, which originally had degree at least three and lost two neighbors. It has degree≥1. Prune it if it is a leaf; otherwise keep it. The remaining nonempty graph is a smaller one-defect witness (the remaining sites have full degrees apart from this last possible pruning loss). This also is impossible.

Thus the two surviving roots are distinct and have degree≥2. The trimmed physical graph has all nonroots of degree≥3 except possibly one bivalent: each deleted leaf loses an incidence only at the promoted root. Mabel's terminal gcd-one theorem applies at the strictly smaller order. Restoring the fixed leads to every through path preserves all path-length differences, so the original through lengths have difference gcd one. This contradicts (3). The open side must have had deficit at least two.

If m_1,m_2 count maximal small one- and two-neighbor sides respectively, their open interiors are disjoint. Thus
$$
                              z'\ge m_1+2m_2.                \tag{4}
$$
The robust labels R are independent by (3). A simple path between robust sites passes through successive two-neighbor sides; the multigraph of these sides on R is connected, so m_2≥|R|−1. Also |R|≥β n'/4 for large n': otherwise the side interiors have cardinality >3n'/4, and one can take a union of them of order between n'/4 and n'/2 (each side has O(1/β)=o(n') vertices), with all outside neighbors in R. Expansion gives the asserted bound. Therefore
$$
                 \boxed{z'\ge 2(|R|-1)\ge \beta n'/2-2.}     \tag{5}
$$
In terms of the actual deleted sites from (2), let z(U) denote its original truncated deficit. The positive-part function is 1-Lipschitz in the degree loss, so z'≤ z(U)+∑_{x∈K_0}d_U(x). In particular
$$
             \sum_{x\in K_0}d_U(x)\ge \beta n'/2-2-z(U).      \tag{6}
$$
Whenever the original deficit is little-o of βu, the polylogarithmic actual deletion has to pay a linear-in-βu total degree bill. This is a direct physical loss estimate, which does not require 2-connectivity of U or expose its original ambient cut. It does not forbid a large number of incidences into high hubs, nor give a uniform fixed-factor expansion across every physical ball of U. That is exactly the remaining hub/geometry issue when the minimum-exposure license of §4 is unavailable.

## 6. Reproducibility and status

The independent [checker](check_pass_745.js) and [receipt](check_pass_745.txt) exercise 3,000 actual exposure overlaps, 3,864 lifted component/forest bounds, actual small-component robustness failures under added pruning, 8,067 open-body isolations, 3,840 path projections and synthetic leaf-trimming cases (4,126 distinct-root results, 65 length-two collisions, one smaller-one-defect collision). These controls test elementary deductions on synthetic graphs, not admissible dyadic-free graph censuses. They do not establish the deeper weighted expansions or the pocket theorem end-to-end.

The minimum-exposure bound is a conditional improvement in how we handle the large-region/high-hub alternative, not a numerical discovery of a global smallest counterexample. The proper bounded-core-in-large-host branch remains, as do the unrestricted upper vertex and circumference ceilings. The ordinary radius floor remains six, with the radius-six residual case open. No counterexample or unrestricted proof has been found.