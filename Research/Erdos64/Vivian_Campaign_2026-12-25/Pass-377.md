# Pass 377 — Projected near-cycle complexity and a finite high-width slot count

28 December 2026 UTC. **Written finite structural bound, with independent graph and projection controls.** The rank theorem of Pass 376 counted physical near-cycles, possibly many all hidden in one private body. We now separate internal carrier slots from genuinely cross-slot cycles, and use an actual logical edge deletion that kills every near witness while preserving chosen circuits. The restored rigid atom's three-connectivity then gives a finite count of all surviving bridges. The result bounds the number of wide active slots in terms of a much coarser near-cycle complexity, without a degree cutoff or a bound on relative gaps. It also constrains the block geometry of these slots. The unrestricted ceiling remains open.

## 1. Projection and carrier count

Use the genuine rigid opening of a least-order weak singleton failure X below the one-defect minimum N, or one of its actual proper descendant bodies, as in [Mabel's geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/general_pole_geometry.md) and [Pass 376](Pass-376.md). Let R be its simple 3-connected restored logical skeleton, e the omitted formal marker, O=R-e, and P the actual physical opening of O. All slots are genuinely private series of ordinary bodies and real joins (including identifications). Their physical edge sets are disjoint, and their open interiors disjoint from all anchors and other slots. Every nonbare slot supplies a real interval of excess at least one. An active slot has a cubic endpoint in R by [the three-direction comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/three_direction_gap.md); its endpoint argument applies to descendant atoms in the actual first-failure derivation too. Use only this endpoint conclusion, not its stopped-gap test.

Fix a positive integer U and consider the actual near-cycles in P of length D+j where D>=4 is a power of two and 1<=j<=2U. For this purpose a near-cycle is always a simple physical cycle, never a logical weighted walk.

Every simple physical cycle is either confined to a single slot (possibly including either of its anchors) or crosses a sequence of distinct slots and anchors in a simple logical cycle of O. Indeed a passage in the interior of a slot has only its two anchor exits. Returning to the same anchor repeats a vertex unless the entire cycle is in that slot. Otherwise each visited slot is traversed between its two distinct anchors, and the successive anchors are distinct by simplicity. A cross-slot cycle cannot project to two parallel logical edges since O is simple. All its logical edges are genuine and independently substitutable.

Call a slot a **carrier** if it contains an actual near-cycle wholly within the slot; let C be the set of carrier logical edges, t=|C|, and G=O-C (retain all original anchors). A slot body's internal near-cycles may be arbitrarily numerous, but they cost only one carrier here. A carrier cannot be bare. Because a physical slot is a series of ordinary blocks and bridges, a cycle confined to it actually lies within one of its nonbridge constituents, not in a fictitious crossing of independent joins.

For every physical near-cycle crossing slots and avoiding the carrier slots, record its simple logical cycle vector in GF(2)^{E(G)}. Let V be their binary span and r=dim V. Define the **projected complexity** mu_U=t+r.

This is at most the rank of the physical near-cycle span in P. To see this, define a linear projection on physical edge vectors by taking, for each slot, the parity of the selected slot-edges incident with one fixed designated anchor of that slot. A confined cycle has parity zero on every slot, since it uses either zero or two edges at its own anchor. A traversing cycle maps to exactly its simple logical circuit. Choose one physical near-cycle per carrier. These t vectors have edge-disjoint supports, hence are independent and in the kernel of the projection. The image has dimension at least r because every recorded generator comes from a true near-cycle. Rank-nullity gives

    mu_U=t+r <= rank_GF(2){actual cycles in P, D+j, 1<=j<=2U}. (1)

The reverse inequality need not hold: internal rank could be large within a single carrier.

## 2. A comparison that kills all near-cycles while protecting a real circuit

Assume

    U >= 3+2(t+r).                                        (2)

A logical edge will be **wide** if it is nonbare and offers some actual interval [a,2a+c] with c>=1 and width a+c>=2U. Let F denote all wide logical edges of O. No bound on their actual true maxima is imposed. Other edges can have arbitrary full menus satisfying the already available weak test.

Take an ordinary spanning forest T of G, spanning every component. On the cycle space of G the projection to actual logical edges outside T is injective; an even edge set entirely within a forest is empty. Choose r pivot coordinates of that projection that remain injective on V. Delete those r logical edges, denoted E_p. This deletion preserves the forest T and kills every crossing near-cycle that avoided carriers. Remove whole slots for C and E_p, including the actual slot edges and open material; retain the anchors. Every near-cycle in the resulting physical opening would also be an original near-cycle. If it were confined to a slot, that slot was a carrier; if it crossed slots, its projected vector was a nonzero member of V and is hit by a pivot. Hence the remaining physical graph has **no** near-cycle in the entire indicated offset range.

This deletion theorem uses a logical spanning forest only for topology and accounting. It does not contract any true interval in a cycle test or assume that the original slot interiors have small rank.

We can protect a selected simple logical circuit Q of G provided its vector is not in V. Extend Q minus one edge to a spanning forest of G and put that edge back. The resulting spanning graph has exactly one circuit Q, with the forest in all other components. Projection from the cycle space to edges outside this protected unicyclic spanning graph has kernel exactly the span of Q. Since Q is not in V, it is injective on V. Choose r pivot coordinates there instead, killing every recorded crossing near-cycle while leaving all edges of Q (and therefore their real physical slot realizations) untouched.

### Why a wide surviving circuit is impossible

Suppose either deletion choice retains a wide f on a simple logical circuit Q in the edge-deleted opening. Choose its cubic endpoint v in restored R, and let g be the other edge of Q at v. Remove v and all its incident slots; the two opposite endpoints x,y of f,g are distinct, and the remaining part of Q joins them. Keep the connected logical component containing x,y and expand every surviving real slot in it. This is a connected actual chamber K strictly below the order of X. The original intervals on f and g give independent outside paths through v meeting K only at x,y. For g bare its interval is [1,1] of excess -1, otherwise it offers excess>=1. The combined interval has excess >=0 and width >=2U.

Here the truncated physical degree charge of K, exempting x,y at threshold two, is at most

    k <= 3+2(t+r) <= U.                                   (3)

To check this count, first take R-v-e; removing the cubic v costs at most three logical incidences, and removing the marker costs at most two further ones. The thresholds at x,y consume one of the missing original v incidences at each (all original logical degrees are >=3). If v is a marker end the charge bound before other omissions improves to one. Deleting the t+r carrier and pivot slots costs at most two further **logical directions** per slot. Restricting to a whole surviving connected component costs no additional incidences. Every retained anchor receives at least one physical incidence per retained logical direction, and all retained open interiors have full stars. Hence even an identified port losing two literal physical edges is charged by its actual truncated deficit, not by the literal count. This is exactly the distinction in [Mabel's four-contact review](https://github.com/EvanDashRust/Conjecture-Killers/blob/787a901fb63219c1a10edceab0b591f777c58a4c/Research/Erdos64/work/astra63/four_contact_review.md).

The generalized near-return theorem of [Pass 376, Section 1](Pass-376.md) now forces an actual near-cycle with 1<=j<=2U inside this chamber or using the unchanged f,g outside interval. In either case it is a near-cycle in the remaining physical opening: the f,g whole slots survived the deletion. But all such near-cycles were hit. Contradiction.

Two conclusions follow.

* After the global forest pivot deletion, **every wide edge that survives is a bridge**.
* Before the pivot deletion, if a noncarrier wide f lies on a logical circuit in G, then **every** simple circuit in G containing f belongs to V. Otherwise protect that particular circuit and apply the same contradiction.

No condition on the excess beyond the weak interval on f and g, and no need to force the near-cycle to lie only inside K, is used: both possible near-cycle origins were killed globally.

## 3. A finite bridge theorem for the original rigid skeleton

We use the following elementary useful count. Let R be a connected simple 3-edge-connected graph and let H be obtained by deleting a set of m edges, not necessarily with H connected. There is a connected graph H^+ obtained from H by restoring just enough deleted edges to join its components in a tree. Every original bridge of H remains a bridge of H^+: restoring a tree of connections between components cannot give a second path within one component. Write F' for the still-deleted edges, h=|F'|<=m.

Contract each connected component of H^+ with all its bridges removed to a vertex. The resulting bridge tree T_B is a genuine tree for topological counting. Mark a tree vertex if its original part contains an endpoint of one of the h still-deleted edges. There are at most 2h marked vertices. If the tree has an edge, every leaf and every degree-two vertex of this tree must be marked. Otherwise the associated original vertex set of R has respectively one or two edges leaving it, contradicting 3-edge-connectivity. Each unmarked vertex therefore has degree at least three. With M marked vertices, the number of unmarked vertices is at most the number of leaves minus two, hence at most M-2. We obtain at most 2M-3<=4h-3 bridges when the tree is nontrivial. A trivial tree has zero bridges.

There is also a useful sharper bound at small h. Each tree edge separates original vertices along a cut with exactly that bridge edge in H^+. At least two members of F' cross this cut, by 3-edge-connectivity of R. Distinct bridges cannot have the same crossing subset of F': if they did, choose one member of that nonempty subset, and orient both bridge cuts toward the same endpoint of that member. Both bridge edges lie on its unique tree path, so the cuts are nested. The nonempty intermediate part between them then has just the two bridge edges out in H^+, and no F' edge crosses its boundary (the two crossing subsets coincide). That is a forbidden two-edge cut of R. Thus the h omitted edges provide distinct subsets of size at least two, one per bridge. Altogether

    #bridges(H) <= beta(h):=max(0,min(4h-3,2^h-h-1))
                <= beta(m).                              (4)

The sharper bound gives beta(0)=beta(1)=0, beta(2)=1, beta(3)=4. This is a physical edge-cut count in the original logical skeleton, with no assumed bounded degree. The restoration H^+ is used only in this topological proof; it never enters any dyadic-avoidance comparison.

## 4. Finite number of wide edges

Apply (4) to the forest-pivot deletion in Section 2. Its logical graph H is R with the marker and the t+r carrier and pivot edges removed, so m=1+t+r=1+mu_U. Of the original wide edges, at most t+r were deleted as carriers or pivots (the marker was not a slot); every remaining one is a bridge. Consequently

    |F| <= mu_U+beta(mu_U+1) <= 5mu_U+1
    whenever U>=3+2mu_U.                                 (5)

In particular if mu_U=0, there are no widths >=2U at U>=3; if mu_U=1 and U>=5, at most two such slots; if mu_U=2 and U>=7, at most six. These are bounds on the **number of slots**, not on the number of internal paths or the sizes of their full menus. They are independent of the original order, degrees and relative gaps. Equivalently, if q slots have qualifying width >=2U, then for U>=3

    mu_U >= min(floor((U-3)/2)+1, max(0,ceil((q-1)/5))).   (6)

This improvement over merely counting the rank of all physical near-cycles matters when many near-cycles live in just a handful of actual slots. Either the internal carrier count must increase, or genuine cross-slot complexity must increase, or a high-width tail is small. In particular linear growth of the high-width tail with U cannot remain hidden inside one repeatedly used private body. This is an effective *conditional* tail bound in terms of actual near-cycle complexity, not a numerical width cutoff independent of all graph data. It is complementary to Mabel's [tightness by number](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/weak_activation.md) theorem, which obtains a different asymptotic tail statement and does not posit such a rank control.

## 5. Bound cyclic block orders and incident wide slots without degree hypotheses

Return to G=O-C before choosing any pivots. A nonbridge block B of G containing a wide edge f has its **entire** cycle space contained in V. The circuit conclusion of Section 2 puts every simple cycle through f in V. In a 2-connected block the cycles through one prescribed edge span the entire cycle space: for a simple cycle not containing that edge, link the two endpoints of f disjointly to two distinct sites of that cycle, stopping at first hit. The two paths avoid f since they start at separate endpoints and are disjoint. Add each of the two resulting terminal arcs to f, giving two simple cycles through f whose mod-two difference is the chosen cycle. For a cycle already containing f there is nothing to check. Thus all block cycles are in the span as claimed.

Write r_B=|E(B)|-|V(B)|+1 for each such block. Distinct blocks have disjoint edge sets; therefore the sum of these r_B over all blocks containing a wide retained nonbridge edge is <=r. The block order itself is bounded by the number of omitted carrier edges, despite the possible arbitrary degree:

    |B| <= 2r_B+2t <= 2(r+t)=2mu_U.                       (7)

Indeed each vertex of B has degree at least two there. If a vertex v has degree exactly two in B, it either lost an original edge among the t carrier edges and marker, or it has some neighbor in G in a branch off B. The latter follows since original R has minimum degree three. Such a branch attaches just at v (otherwise it extends the maximal 2-connected block). If no deleted edge had an endpoint inside that branch, removing v would separate it even in original R, contradicting 3-connectivity. Assign the degree-two vertex either a deleted endpoint at itself or one deleted endpoint in this branch. The different branch assignments are disjoint because they attach at different vertices of B. Thus at most 2(t+1) vertices in B have degree two, even if endpoint multiplicities or very high degrees occur. Now 2|E(B)|>=3|B|-2(t+1) and |E(B)|=|B|-1+r_B yield (7). No global bound on the number of degree-two vertices of all blocks is inferred from this individual payment.

There is also a finite per-anchor cap on wide incident edges using the same topology. In any 2-connected B and any vertex v of B, deleting v stays connected, so its cycle rank after deletion is r_B-deg_B(v)+1>=0. Thus deg_B(v)<=r_B+1. Original R-v is connected: deleting its at most t+1 omitted edges produces at most t+2 components. Each block of G incident to v (including single bridge blocks) corresponds to a distinct component of G-v. Hence there are at most t+2 such blocks. At v each surviving incident wide edge is either in one of the supported cyclic blocks (charge at most r_B+1 across that block) or a bridge (charge one). The total block rank charges are <=r, so adding back at most t wide carrier edges gives

    deg_F(v) <= r+2t+2 <= 2mu_U+2.                        (8)

The total number bound (5) and block structure (7) describe where high logical widths can escape without assuming a global upper degree. They do not bound the degree contributed by low-width or bare slots, nor the true maximum of a low-width menu. That is still a major obstacle at maximum circumference in Mabel's conditional ceiling.

## 6. Controls and next steps

The independent [JS control](Pass377Control.js) and [receipt](Pass377Control.json) check 350 synthetic 3-connected wheel-based logical graphs with 1,750 carrier/rank witness-family instances. They construct 1,153 protected-circuit pivot systems, 1,750 global pivot and bridge-tree tests (5,653 deleted pivots and 5,439 distinct crossing-subset checks), 599 supported-block size tests, 12,365 individual wide-degree tests, and 1,750 high-edge-count tests. Separately 160 synthetic physical expansions provide 2,601 actual simple cycle projections (210 confined, 2,391 cross-slot), with 160 kernel/image carrier-versus-rank tests; 9,900 numerical budget rows confirm the elementary bound. The synthetic witness families are arbitrary actual cycle vector sets with the specified support structure, not asserted dyadic-free near-cycle populations. There is no new Lean claim.

Mabel's [abcc646 conditional regional search](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/gap_region_search.md) is unchanged, likewise Eastern 55ced8d and Clarence 83e9975. Our deletion theorem does not assume the fixed-degree or bounded-ratio inputs of that search. It forces near-cycle complexity to grow if many widths grow. If that complexity stays bounded, all wide slots are confined to a bounded collection of small cyclic blocks or small physical edge cuts after deleting a specified number of real slots. The next task is to use those actual low-cut structures and the projected rank to constrain degree escape at maximum scale, or convert a large projected witness family into an exact dyadic. The bridge cut bound is not by itself a bound on the orders of the surviving bridgeless parts, nor a way to promote a near-cycle to an exact one.

**Unrestricted vertex ceiling remains open.**
