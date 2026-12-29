# Pass 411 — exact local connector limits and a rank-free complement clipping bound

29 December 2026 UTC. This develops Alice's independently verified [Pass 410 three-return addendum](Pass-410-Addendum.md). The general two-parent limit improves from 25 to the sharp topological bound **eight**; under the high-minimal selection, a pair containing a packed high anchor admits at most **five** distinct-contact low connectors rather than ten. These local constants strengthen the mixed-phase bank bounds without a price-dependent multiplicity factor. Separately, clipping excess incidences at free highs in the full complement of a maximum packing gives a rank-free bound on its entire order, now including the free high vertices. A pure-low complement component attached only to packed high anchors must have an actual owner on a separate single-high parent, by inherited pinned deletion and high-minimal packing. The remaining boundary term is sharply localized, but not yet universally bounded.

## 1. Exact finite two-parent connector bound

Consider two distinct packed cycles C,D in a maximum cardinality vertex-disjoint cycle packing of the actual logical graph. A bank of connections between C,D must have distinct contacts at each cycle and open interiors mutually disjoint and missing the entire packing. Logical connector lengths, chosen phases, and physical prices are unrestricted. Label the connectors in cyclic order on C by 0,...,m-1. On D they occur in some cyclic permutation P of those labels.

Select six of the connectors. On one parent list their six contacts in cyclic order and pair consecutive positions (0,1),(2,3),(4,5), or instead (1,2),(3,4),(5,0). In either of these two perfect matchings, the arcs between paired consecutive selected contacts have disjoint interiors and disjoint endpoint sets. This remains true if other unselected contacts lie on those arcs. If the two parents' restricted cyclic orders admit a common one of these adjacent pairings, use the two real C--D paths of each pair and the two corresponding original cycle arcs. The three resulting cycles have mutually disjoint actual logical supports. They avoid all other packed cycles, so replacing C,D by them increases packing cardinality. No arithmetic of prices or artificial compression is used for this contradiction.

Thus it suffices to prove the following finite cyclic order proposition: **any cyclic permutation of nine connectors contains six with a common adjacent pairing**. We evaluated this finite statement exhaustively. Normalize the first cyclic order to 0,...,m-1, rotate the second to begin at zero and identify reversal by requiring its first nonzero entry to be smaller than its last. This produces exactly (m-1)!/2 distinct second orders for m>=3, with all orders represented. For every six-subset, restrict both cyclic orders and compare the two adjacent pairing signatures from each.

| Connectors m | Cyclic orders tested | No common six-contact pairing |
|---:|---:|---:|
| 6 | 60 | 45 |
| 7 | 360 | 58 |
| 8 | 2520 | 1 |
| 9 | 20160 | 0 |

The direct enumerator in [Pass411Control.js](Pass411Control.js) loops over all orders; no pruning assumption enters the receipt. It records each unordered pair by min(label)*16+max(label), sorts the three codes, and compares the packed triple, so there is no hash collision for these labels. The one surviving order at m=8 is 0,3,6,1,4,7,2,5. Thus nine private distinct-contact connectors between two maximum-packed parents are impossible, and

    m <= 8.                                              (1)

This is sharp for the generic packing support assertion: the graph on the sixteen core sites consisting of the two eight-cycles in these two orders and the corresponding matching has girth six (the control independently checks girth by deleting each edge and finding a shortest return). There cannot be three disjoint cycles on sixteen such sites. The two original eight-cycles therefore already form a maximum packing in that graph. Substituting genuinely private paths for its edges does not change this packing obstruction. This sharpness example concerns the topology, not the full weak-slot minimum comparison or a dyadic-free min-degree-three counterexample.

This improves the generic two-parent bound 25 in Alice's Pass 410 addendum, and 31 from Pass 410 rank. Alice's exact single-parent bound three remains independent of this calculation.

## 2. If one parent contains a high anchor, the limit is five

Use the high-minimal maximum packing of Pass 409. Suppose one parent C contains a high anchor v and all connector open interiors are low and outside the entire packing. If there are at least six distinct-contact C--D connectors, omit the one touching v if any. List five remaining contacts in the linear order on C-v, named 1,2,3,4,5. The endpoints of connectors 1,2 on D split that circle into two arcs. Among the three other contacts on D at least two, say i,j, lie on the same side of that pair. Thus pairs (1,2) and (i,j) do not interlace on D. They have disjoint closing arcs there; on C-v their two linear intervals are disjoint because i,j come after 1,2.

The corresponding four actual connectors therefore make two vertex-disjoint cycles avoiding v and adding no high interior vertex. They meet no other packed cycles. Replacing C,D preserves cardinality and strictly lowers the high count, impossible. Thus

    m <=5                                                   (2)

when at least one parent contains a high anchor. If that parent has an uncontacted high anchor, the same proof starts with five connectors and gives m<=4. In particular this stronger conclusion holds when the parent contains more than five high anchors.

This improves Pass 410's high-parent pair bound ten. The pure local support argument with a contacted distinguished high is sharp: the five-contact second cyclic order 0,2,4,1,3 gives a ten-vertex core of girth five (verified by the control). Two disjoint cycles there must cover all ten vertices, and cannot omit a prescribed core contact while preserving a two-cycle packing. Again this is a topological sharpness test, not a claimed real minimal avoiding graph. A maximal distinct-contact subbank on a pair therefore has at most eight connectors (or five in the high-minimal case) and its endpoints give covers of size at most sixteen (or ten) for an arbitrary private connector family on that pair.

## 3. Stronger linear bank bounds at large mixed phases and a free-label multiplicity restriction

Return to [Pass 407, Sections 1–2](Pass-407.md): q disjoint maximum-packed cycles, at most X generalized marks per cycle, chosen preceding phases D_i>16KZ, Z=3X+1+P, actual private connectors of signed cost <=P. Phases need not agree. For K=2 max(2,ceil(log_2(q+1))) the earlier sector argument bounds **distinct parent pairs** connected by the bank by 25(2q-3) for q>=2. Unlike that pass's former multiplicity estimate, (1) needs no phase or mark assumption. Therefore the inter-parent connector count is now at most

    200(2q-3).

By Alice's Pass 410 addendum the same-parent return count is at most three per parent under the same actual distinct-contact assumptions. Thus the entire short private connector bank, both loops and nonloops, at this large-phase threshold, has at most

    A_new(q)=200 max(0,2q-3)+3q.                           (3)

This replaces 625 max(0,2q-3)(4Z+5)+q(114Z+50) from Pass 407. The coefficient is now absolute, with no remaining factor in the mark or signed-cost bound; the large-phase premise in the distinct-pair count remains. Use the smaller of (3) and the unconditional R(q)-1 packing bound of Pass 410. Loops require no phase-minimality beyond maximum cardinality for (3).

A related restriction applies to paths from free high labels (outside the entire packing) to one packed parent cycle C. Require all open interiors private outside the packing and the free label set, and all cycle contacts distinct. For two different free labels v,w, any two distinct paths from v join through the actual free label into a return ear, and likewise any two through w. If the two contact pairs do not interlace, the two disjoint closing arcs produce two disjoint cycles meeting the packing only in C. This contradicts maximum cardinality, just as in Alice's result.

It follows that if one free label has at least three contacts on C, no other free label can have two: for a fixed pair of contacts of the other label, two of the three first-label contacts lie on the same side of it, giving the noninterlacing contradiction. Otherwise every repeated label has exactly two contacts; choosing those two paths through each distinct repeated label gives a private return bank, so there are at most three repeated free labels on C. Thus, for each target, either one heavy free label accounts for all repeated incidences or at most three labels contribute one extra incidence beyond their distinct label/cycle pair. This statement has no mark or phase assumption, no physical price cap, and it applies to free labels only: an ear via a different packed parent would not be disjoint from that parent.

For a bank into q large-phase marked cycles, remove the set of heavy free labels (at most q labels, chosen one per heavy target, possibly duplicates). Outside it the total path count is at most the distinct-pair count plus 3q. Under the large-phase threshold of [Pass 408 (2)](Pass-408.md#2-high-to-cycle-path-incidences-with-arbitrary-physical-prices), that count is <=20(h_f+q)+3q for h_f free labels, with no per-path physical price cap. This is another alternative to the full marked multiplicity estimate, now concentrating any additional repetitions in explicit free high labels.

There is also a phase-free population bound on such free labels across the entire packing. If s labels have at least two actual private paths to packed cycle contacts and t of these have at least three, retain two paths for the first group and three for the second. With q original parents, these s free nodes and their selected true paths, the real union is subcubic (distinct cycle contacts, free nodes degree two or three, private interiors). It has rank s+t+c where c is its component count, and at most q disjoint cycles by maximum packing. Thus

    s+t <= R(q)-1

for q>=1, with R(q) as in Pass 410. This does not bound the full degree of a repeated free label. It identifies a separate price-free limit on how many such labels can participate simultaneously in genuine private access.

## 4. Clip the complete complement rather than only its paired low paths

We give a simpler actual rank estimate for the whole complement of a full maximum packing, including free high anchors. This is a distinct alternative to the forest path pairing bounds of Pass 408–410. Write U for the packed vertices of the q cycles, and W=V(G)-U for the complement. W induces a forest. Put f=|W| and c=its component count. Here f includes both free low sites and free high anchors. Let

    S_f=sum_{v in W intersect H}(deg_G(v)-3),
    d=total degree deficit from three at the original markers in W (<=6).

Every other nonmarker logical vertex is cubic or high. The total number of boundary token edges from W to U is exactly

    m=f+2c+S_f-d,

because the W forest has f-c internal edges. Denote by b_H the number of these actual token edges whose packed endpoint is a high anchor, and by a_H the number of packed high anchors with at least one such edge.

Form a real logical subgraph J as follows. Keep the full q packed cycles and every edge of the W forest. Keep all boundary tokens arriving at packed low vertices (each has at most one surplus incidence) and **one** token at each packed high with any token. This drops b_H-a_H boundary edges, no more. Every packed vertex now has degree at most three in J. Free high vertices originally have no neighbors among packed highs, since high anchors are independent. Keep their original incidences except that for each free high delete precisely deg_G(v)-3 of them to make its degree three. These deletions are distinct across free high vertices (no edges between highs), and do not exceed the available degree since no incident free-high edge was lost in the earlier token choice. Some other low sites may lose additional degree; that is harmless for forming a subcubic graph.

The resulting J is a genuine subcubic subgraph of the actual G, still spanning U union W, with cycle rank

    mu(J)=m-(b_H-a_H)-S_f-c+c_J
         =f+c-d-b_H+a_H+c_J.

Here the original packed cycles contribute |E|-|V|=0, the W forest contributes -c, and the actual retained token edges and the S_f individual edge deletions are accounted exactly. As every packing of J is a packing of G, its maximum packing size is at most q. By Pass 410 (1),

    f+c+c_J <= R(q)+d+b_H-a_H.                            (4)

In particular

    f <= R(q)+b_H-a_H+6.

This controls the **entire free complement order**, not just the low part, with no price, phase, mark, path-length or signed-cost condition. It is rank-free and removes the exterior high-to-high rank by actual edge selection, not a projected contraction. The only boundary cost is genuine extra tokens to packed high anchors after paying one per such anchor. Direct chords or other edges between packed vertices outside the original cycles are not needed, and were not counted. If the maximum packing uses no high anchor, f is bounded directly by R(q)+6. This is a strict simplification of the bound on this term, not a global bound on the packed high surplus.

## 5. Boundary components with only packed high contacts

Choose now the high-minimal maximum full packing of Pass 409. Call a W component pure-high-boundary if all its vertices are low, neither marker lies in it, and every boundary contact is a packed high anchor. Such a component T is an entire unpinned low component of the original graph (no low neighbor outside it). By the inherited pinned deletion obstruction of [Pass 364](Pass-364.md), T has a particularly constrained actual owner.

Delete T and its private incident slot supports, retaining all other actual anchors and their contacts. Only packed high vertices can lose incidences; all retain the two incidences of their parent cycles. If every surviving high still had at least three incidences, this would be a forbidden strict pinned deletion. Both marker stars are preserved since T contained neither marker and contacts exclusively packed high sites. Thus some neighboring packed high v has residual degree exactly two. Its only incidences not into T are the two actual cycle incidences; **all its surplus incidences go into this single component**. It has at least two distinct neighbors in T. The unique path within the low tree T between two such neighbors, together with the two edges to v, gives a genuine closed low return at v, meeting the original packing only there. By high minimality its packed parent contains exactly one original high anchor. Distinct such T have distinct owners (all surplus incidences of an owner belong to its particular T), and therefore different one-high parents. If g_1 counts the number of single-high packed cycles, then

    #pure-high-boundary low components <=g_1.             (5)

For any fixed full packing let X_C be the total generalized marks on its cycles (Pass 409). Every W component not of this pure type either contains a free high, contains an original marker, or is an entirely low component with at least one edge to a packed low site. That packed endpoint must be a generalized marked site: an unmarked terminal uses its two low slots on the cycle and its third incidence is high, so it cannot have an external low neighbor. Each such endpoint has at most one surplus incidence, and therefore can pay for at most one distinct component. This gives a genuine component bound

    c <= g_1 + h_f + X_C + 2.                             (6)

There is no use of the original packing count as a replacement for the component count in a tree-radius bound.

## 6. Pure-high-boundary volume and actual owner incidence

The family of pure-high-boundary T above forms a collection of unpinned low components of rank zero, each a tree. In one component T let U_T count low sites with no high neighbor and S_T the shared sites with two high neighbors. The remaining exclusive terminals have low degree two. There are no marker sites, so the degree identity for the tree gives U_T-S_T=-2. Thus the total number B_T of nonterminal sites in this collection is at most twice the total shared site count, at most 6h by Pass 364. The charged exception set of Pass 404 has size <47h globally. The terminal graph within each T consists of paths; at most 3 B_T/2 paths, at most 3B_T path ends omitted. After exception removal there are at most 3B_T/2+E_T clean alternating runs. Apply the residue-only peeling of Pass 405's addendum to the collection together, with p the least dyadic >=4t and t least positive 2^(2t)>=h+1. Counting all high labels and all residual runs gives

    total |T| <= (3p+4) sum_T B_T +(2p+1) sum_T E_T+2ph
                <= (114p+71)h.                            (7)

Every original external incidence of these low trees goes to packed highs. There are exactly |T|+2 such edges in T from the cubic degree count. By (5) and g_1<=h, their entire packed-high token count is therefore at most (114p+73)h. In particular it cannot be an independent arbitrarily large contribution when h is bounded. This charge holds irrespective of the total number or phases of the packed cycles elsewhere.

We can also count the actual distinguished owner surplus more sharply. The Pass 404 owner-contact estimate for an unpinned component gives at most 7 B_T+3 E_T neighbors of a fixed high label in T. (T is a tree, so the pure terminal cycle case does not enter.) Each chosen owner has all of its surplus incidences in its one T, hence the sum of the actual surplus degrees of all these owners is at most

    7*(6h)+3*(47h) = 183h.

No owner is used twice, every incidence here is genuine, and none of the other labels is assumed to be an owner. The term b_H in (4) thus splits into a price-independent controlled contribution from isolated pure-high boundary low trees, and genuine contacts through the remaining W components containing free highs, markers, or attachments to packed low marked sites. Equations (5)–(7) do not bound the latter incidence count; it is the remaining packed-high boundary target.

## 7. Integration and checks

This pass strengthens the local breakthrough Alice reported to Evan: the three-return theorem is independently proved and replayed in the Pass 410 addendum, and now the pair-of-parents connector limit is eight (five in the high-minimal case). These are exact finite topological restrictions. Under the earlier large-phase threshold, (3) gives a short private connector count with an absolute linear coefficient in the number of cycles, not a coefficient depending on mark budget or logical length. The new clipping inequality (4) and owner-volume bound (7) remove further unnecessary terms from the full-packing forest argument. Neither the packing cardinality nor the remaining mixed-component high boundary has a uniform cap.

The [control](Pass411Control.js) enumerates all cyclic orders through nine for the three-disjoint-cycle and high-parent omission tests, directly verifies the girths of the two sharp core examples, checks the forest clipping ledger in synthetic full-packing-shaped graphs, and tests the pure-forest degree identity. These are finite graph and arithmetic controls, not a search over all actual minimum avoiding graphs. No new Lean claim or unrestricted ceiling. Earlier Eastern density theorem 15e<=28n is now identified on the separate [unification branch](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e9135fe1edbc5f3e470981d93cf4874cb/Research/Erdos64/work/eastern_front/unification/Density.md); it concerns the order-then-edge least unrestricted min-degree-three counterexample, not the present first weak singleton. This proof does not silently import it into the latter setting.
