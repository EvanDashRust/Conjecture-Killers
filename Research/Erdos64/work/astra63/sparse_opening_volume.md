# The sparse parity alternative requires superlinear order in one logical opening

31 December 2026 UTC. Written use of [sealing](sparse_rigid_sealing.md), [the affordable exterior choice](sparse_ordinary_flank.md), [short access](prefix_no_local_arms.md) and [the bare order estimate](embedded_loss.md). In [Vivian 627 §§3–5](https://github.com/EvanDashRust/Conjecture-Killers/blob/9ba3fda3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-627.md) small components could point to an omitted interval, opposite rail, or a shared label. We use **the changed terminal path itself** as the base. The real step providing the unit change splits it into two flanks. Bare edges to the other flank can stay in the graph for the final order comparison, irrespective of multiplicity.

## 1. Statement

Use an actual ordinary raw X of order strictly below N, with maximum physical price between \(cH\) and \(CH\), c and C fixed positive and \(H\to\infty\). Assume only \(o(H)\) through prices of a specified parity through H. In the rigid occurrence Y of [the long flank](sparse_ordinary_flank.md), G denotes its opening without the marker. Then
\[
              \operatorname{circ}(G)=\Theta(H),\qquad
              |V(G)|/H\longrightarrow\infty.                   \tag{1}
\]
Both quantities in (1) are **logical**. There is a single simple terminal path L in G of \(\Theta(H)\) logical edges with all but \(o(H)\) edges bare. At \(\Omega(H)\) distinct starts on L there are vertex-disjoint simple logical paths, each meeting L just at its start, of uniformly diverging length. One can impose avoidance of any further specified set of \(o(H)\) sites off L. Each starts into a component off L containing or incident to a nonbare slot. The path itself need not be adjustable.

This is a single-opening conclusion, even for an initially unqualified root. It does not give a rate of divergence. A superlinear physical volume could already occur through the expansion of a small number of slots. Those internal sites are immaterial in (1).

## 2. The new base and the same exceptional slots

Take the last opening of [sealing §3](sparse_rigid_sealing.md#3-descending-only-when-there-is-a-second-compatible-giant), with its constant \(\epsilon<1/256\), original logical P and true minimizing cost at most \(\epsilon H\). The opening has common translation to X of price at most \(H/8\). The proof of [the long flank §2](sparse_ordinary_flank.md#2-any-division-into-many-short-independent-pieces-incurs-linear-damage) gives the first assertion of (1), as well as qualification at scale \(\Theta(H)\) for the derivation starting at Y.

Replace one P section by the proper green ear of the long-flank proof. Use a nonbare slot g of that ear as the reserve, the actual pair of consecutive costs inside g being \(o(H)\). Call the resulting logical terminal path L. Both the inserted ear's logical length and the cost of its physical realization with either reserve option are \(o(H)\). At **minima** L costs at most \(\epsilon H+o(H)\) and at least a fixed positive fraction of H, by the retained flank. All but \(o(H)\) steps of L are bare. Fix minima on all its steps except when using g as a reserve.

For fixed r any proper logical L-ear of at most r steps with total maximum at least \(H/64\) must use a slot in a list of \(o(H)\) exceptions. Indeed [the large raw test](sparse_rigid_sealing.md#2-a-large-raw-in-a-short-expensive-passage) gives one raw term of maximum at least \(\delta H\), for the **same** absolute \(\delta\) used there. The proof needs only that L at minima cost at most \(H/128\), all short logical paths have total minimum \(o(H)\), and all logical paths have total maximum \(O(H)\). Substituting the ear in L with the other costs minimized costs at most \(\epsilon H+o(H)<2\epsilon H\) outside the chosen raw in Y. If the slot was off the original P, it is one of the at most two marked slots at termination of sealing. Otherwise it is one of the \(o(H)\) nonbare slots of P.

Consequently both of these private families have \(o(H)\) records for any fixed r.

* Proper L-ears of at most r logical edges, with distinct designated first tips and a nonbare slot on each, having private open supports and no common edges.
* Arms with those length, nonbare and start conditions to \(o(H)\) sites off L, meeting L only initially and disjoint except at their receiving sites.

Discard the records using exceptional slots. For arms discard also singleton arrivals. Each remaining ear and each pair at a common label in the second test is below \(H/64\) at maximum, using the preceding argument up to \(2r\) steps. With r fixed, one nonbare step suffices for the dominance condition of [ear transfer](prefix_ear_transfer.md#4-application-to-logical-returns). Apply that count and [the shared-arm count](dense_star_arms.md#3-one-path-and-a-lower-price-threshold) at budget \(H/2\) with the common translation. The minimum on the **given template** is \(\Omega(H)\), so the \(o(H)\) price bound is uniformly little-oh of each tested budget from that minimum up.

## 3. Removing privacy in the local tests

Write U and V for the two flanks of L after dropping the step g, including the respective g ends. Either flank could be a singleton. On either flank with the other flank and g as exterior, **all ordinary** prices up to \(H/2\) have count \(o(H)\). Use both choices on g to select the specified parity after translation, with multiplicity at most two. For logical tests this covers every traversal avoiding the other flank and g. It may visit sites of the old P left out of L.

Let Z be any \(o(H)\) sites off L. Then for fixed r only \(o(H)\) starts can reach Z in at most r steps by a logical path meeting L just initially. In a private family truncate at the first Z hit. The nonbare paths cost \(o(H)\) by §2. For bare paths test U and V separately by [the sparse-set argument](prefix_no_local_arms.md#1-no-short-access-to-a-sparse-set). Indeed each flank of macroscopic length is short enough physically that twice its length is below the ordinary cutoff. A sublinear flank has only \(o(H)\) starts. These alternatives exhaust the cases by subselection. The bare paths are true physical unit paths and the two realizations of g stay outside. For intersecting approaches use induction on r. Take a maximal private list after truncation, with distinct starts. Any further start reaches its \(o(H)\) interior sites in at most \(r-1\) steps. Such sites are off L. A shared last site by itself is admissible.

Outside \(o(H)\) starts on L, **every** proper L-ear of at most r logical steps is bare. Indeed take a maximal list as in the first bullet of §2, allowing repeated second tips. Every remaining offending start has either the other orientation of an already used direct chord, or a short approach to the open interiors of the list. This costs \(o(H)\) by the preceding paragraph.

Furthermore every such ear with both tips on one flank has length equal to its original physical span, again outside \(o(H)\) starts. For the remaining bare ears this follows on the two flanks separately by [short ordinary changes](prefix_no_local_arms.md#2-all-short-returns-are-exact-locally) with the same fixed exterior. We need no equality for a bare ear crossing g.

## 4. Retain all bare incidences, even at repeated receivers

Call a component W of \(G-V(L)\) active if any edge inside it or joining it to L is nonbare. At least \(\alpha H\) different L sites touch active components for some fixed \(\alpha>0\).

Otherwise keep the L sites, all inactive components with their contacts, and **every bare edge on the L sites**. Mark both marker ends, all L sites touching active components, and both ends of nonbare L edges and nonbare chords. The chords here cost \(o(H)\) sites by §3 at \(r=1\). Every unmarked site retains the full star of the 3-connected completion in bare edges. The [embedded loss bound](embedded_loss.md) gives order \(o(H)\), contradicting the size of L. For any fixed J use [marked slot loss](marked_slot_loss.md) instead to force \(\Omega_J(H)\) different sites touching components with a slot above J internally or on a contact. No uniformity in J is asserted.

At **each** site x touching an active W there is a proper L-ear via W from x using a nonbare edge. Indeed any chosen nonbare edge touching W lies on some such ear by 2-connectivity of G. Take a simple terminal path through the edge and cut at consecutive L contacts around it. If one tip is x we are done. Otherwise join x inside W to its first hit on the interior of that ear and continue to the tip on the side using the chosen edge.

Fix t positive. Apply the tests in §3 with radius \(4t+4\), discarding their \(o(H)\) exceptional starts. For each surviving x take the first t steps of one such ear. These exist, stay off L after x and miss the prescribed \(o(H)\)-site set Z off L. The t steps need not include the nonbare edge.

Fix one of the paths and its first off-L site v. Every start of a path intersecting this path, including its own start, has an approach of at most \(2t\) steps to v, missing L after its start. There are at most two such starts on each flank. Indeed take a shortest path tree rooted at v off L and append any three such starts of one flank as leaves by their actual first edges on shortest approaches. The three pair passages are proper ears of length at most \(4t\). By §3 all are bare and exact in the physical flank coordinates. But the tree distances via the middle leaf sum to more than the outer distance, whereas the physical spans add exactly. This is the local fan test of [Vivian 627 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/9ba3fda3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-627.md).

Thus greedily one can retain at least a quarter of the paths, **independently of t**. Let t grow sufficiently slowly. This proves the disjoint path assertion, and counting the distinct logical sites gives (1). No large matching between the two flanks was assumed. By [affordable bands](affordable_bands.md) any such linear matching would itself require diverging bare lengths on almost all its members.

## 5. Direct scope

Under a denial \(R/K\to\infty\), the selected private raws of [large proportional failures](large_proportional_failures.md) with \(q_j=O(h)\) meet (1) at \(H=h/32\), uniformly on every bounded ratio. Each such raw therefore contains a single opening of logical order \(\omega(h)\) and circumference \(\Theta(h)\). If these actual opening orders were \(O(h)\), the surviving selected raw maxima would have to satisfy \(q_j/h\to\infty\). Neither alternative contradicts the general physical volume bounds yet.

[Local checks](check_sparse_opening_volume.py) and [receipt](check_sparse_opening_volume.txt) address prescribed feet, overlapping prefixes and preservation of unmarked stars. They do not test the asymptotic inputs.
