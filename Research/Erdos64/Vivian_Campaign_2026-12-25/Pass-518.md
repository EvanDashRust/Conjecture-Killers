# Pass 518 — Genuine unit switches from full ordinary bodies, with a sparse conflict repair

30 December 2026 UTC. Pass 517 yielded private two-price passages from source cycles, but the differences could all have a large common divisor. Here the sources are **actual full ordinary two-port bodies**, not arbitrary cycles. Their comparison licenses a difference of one or two between any two internal roots, and exactly one for the prescribed two ports or when at least one root is a port. We give a physical way to use this fact even with packing contacts and crossed approaches. A two-port conflict graph is sparse; its repair needs no separation at all in the coordinates of the original approaches. The remaining cost for many old contacts is stated explicitly rather than assuming that a full body can be used while simultaneously keeping all its shared packing sites in target turns.

## 1. Actual full source bodies

Use the one-defect minimum N (infinity if none). Let G be a finite simple dyadic-free graph of order at most N. Let X contain every original degree-below-three site and any protected sites. Let W be the union of an inclusion-maximal packing of actual cycles of length at least L>=4 in G-X. Thus G-X-W has circumference below L. As in Pass 517 and [Mabel's no-log local cut theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/local_path_cut.md), write K=C L^d for the absolute polynomial local cycle-cut constant.

Take k **vertex-disjoint full ordinary bodies** Y_i below N, all in G-X, with their actual two distinct bivalent ports a_i,b_i. Each is 2-connected and every nonport retains its entire star from G. In particular every exterior incidence of the body is at one of its two actual ports. No extra edge between nonports is omitted. This last hypothesis is stronger than just finding an ordinary subgraph of G. The bodies may be actual disjoint raw occurrences in a physical derivation. Bodies that share a named port are not automatically disjoint for this result.

Let P_i be the true maximum simple a_i-b_i passage price. For each i write T_i=V(Y_i) intersect W and r_i=|T_i|. These are real physical contacts. Call bodies with r_i>=2 high-contact, and those with r_i=0 or 1 low-contact. These terms concern the packing intersection, not vertex degree. For the low-contact quota argument below suppose each such body contains a designated actual cycle Q_i of length s_i>=T>=L; these designated cycles are automatically disjoint because the bodies are disjoint. No assumption of low relative excess is needed for these source-cycle certificates.

Two actual facts about the body itself are used:

* [Fixed two-spare step](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ac8d3b4bbcd924d9630a5b1c19019ea08540909/Research/Erdos64/work/astra63/fixed_two_spare_step.md) supplies two simple paths differing by one or two between **any two specified distinct sites** in Y_i: it is square-free and has only two bivalent vertices in total.
* If one prescribed root is an original port, at most one bivalent lies outside the two roots, so [spare unit](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ac8d3b4bbcd924d9630a5b1c19019ea08540909/Research/Erdos64/work/astra63/spare_unit.md) supplies difference exactly one. At the two original ports this also follows from [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ac8d3b4bbcd924d9630a5b1c19019ea08540909/Research/Erdos64/work/astra63/unit_passage.md). The order comparison applies in the actual body, without adding a fresh cap at the two roots.

Every simple path in Y_i has length at most 4P_i^2. Indeed any cycle has length <=2P_i by two disjoint approaches from the actual ports and the longer arc, and the 2-connected path/circumference bound then gives this estimate. These facts permit genuine small-step menus with controlled maximum lengths even when the full raw body's order is enormous.

## 2. Unit/2 menus immediately available at high-contact bodies

At every high-contact body choose two distinct actual W contacts u_i,v_i. Prefer an original port as one of them if available, so that the difference is one rather than merely one or two. Take the two actual paths furnished by the indicated fixed-root theorem. Their support lies inside the chosen body's full physical graph and is private from all other selected bodies.

For the target rim geometry, delete **only** the W sites in the union of the two chosen paths other than their own two endpoints. Do this at all selected high-contact bodies. Call the set D of these old sites the target holes. It has order at most

    |D| <= sum_i min(r_i-2, 8P_i^2).                         (1)

For the second estimate each of the two paths has at most 4P_i^2 interior sites (a harmless overcount). In particular a huge body with a much smaller witnessed pair of paths need not pay all its contacts. We remove the deleted sites only from the target turns used in a subsequent projection; they remain actual sites of the original graph available to the selected options. All other W vertices can be retained, even other contacts of the same body that are not on either option.

The remaining target rims consist of real path intervals (cut any unaffected cycle at an arbitrary edge if a linear bin is required). Both selected paths at each body meet the retained target rim vertices **exactly** at their own designated tips. Every body has a true two-price return into this protected target set, with a unit or two-unit difference and shorter price at most 4P_i^2. The different body supports are disjoint, including designated tips. Within a given body the alternative paths may intersect each other; only one is chosen in any actual cycle. This is precisely the privacy condition of the finite adjustable projection theorem.

In particular if r_i=2, no target hole at all is needed. It is essential not to retain all other old contacts if they are actually used by either source path: doing so would make the supposed alternative meet an adjustable target turn internally.

## 3. Low-contact bodies: weighted quota with distinguishable ports

Use a separate low-contact body subbank; the high-contact constructions of §2 are not silently used simultaneously with it. Reserve its sole W contacts by setting X'=X union all those r_i=1 contacts. Their number B_1 is at most the number k of low-contact bodies. Put W'=W-X'. There is no target site inside any low-contact body: r_i=0 means none, and r_i=1 means its only W site was reserved.

Use the original vertex-capacitated source quota network of Pass 516. The source group at body i consists of **all its actual surviving sites** (not just the designated internal cycle). Its quota is b_i=2-r_i, equal to two for a zero-contact body and one for a singleton-contact body. Physical paths may transit other source bodies. Stop them at their first W' site. Groups of target vertices have capacities c_g and size <=A c_g. All vertex capacities are one.

Suppose T>=4 A K. Take a maximum integral flow. Call a low-contact body served when its quota b_i is saturated. The original total length of designated cycles of unserved bodies is at most

    sum_(unserved i) s_i <= 2K(x+B_1).                      (2)

Indeed take a minimum cut, omit the source cycles whose whole quota arcs were cut, and delete X', the cut real sites and the cut target groups. Let U denote the uncut sources and S_U=sum_(i in U)s_i. The graph deletion H has order at most x+B_1 + A(t-sum_(cut i)b_i), where t is the flow value. Any surviving vertex on an uncut source's designated cycle is in its surviving source group; a physical path avoiding H to W' would cross the network cut. Thus every component of G-H meeting one of the uncut cycles avoids W and has circumference <L. The local cycle cut bound gives

    S_U <= K(x+B_1) + K A sum_(i in U)b_i
        <= K(x+B_1) + 2 K A |U|
        <= K(x+B_1) + S_U/2.

Cut source quota arcs are saturated in every maximum flow, so this pays all unserved source cycles. This proof works with the groups consisting of full bodies: we omit an uncut/cut source's designated cycle as a whole from the cycle bank, and never delete its full order merely to translate a group arc cut. It is not a claim that all flow origins coincide with the designated cycles.

The inequality is a sufficient quota bound. In fact large ordinary bodies can be contact-rich by the argument in §5; the proof does not assert that every raw descendant has this low-contact configuration.

### 3.1 Trim the actual accesses at their own complete body, not a chosen route

For a served body, trim each assigned path to its last visit to its originating body, then keep the remainder through its first target W' site. This starting site is necessarily one of its **two actual ports**, since the path eventually leaves to reach W' and the interior of a full body has no exterior incidence. If the quota is two, both different ports are used. The two paths cannot share a site by vertex capacity. If the quota is one, its actual exit port is different from the reserved sole contact, even if that contact happens to be a port.

Different paths retain private vertices. They can still touch a different chosen body by a real exterior port, an issue not solved just by trimming an originating path at its last own visit.

**Port caveat.** A path can visit another body and then leave again through the very same port, without traversing any internal edge of that body: it may use two exterior edges at the port. Thus it is not correct to charge every such passage to both ports. This is accounted for by the sparse conflict graph below. It is precisely the full-star boundary, not a presumed necessity of two different external ports, which is used.

### 3.2 Crossed accesses among served bodies form a 2-degenerate conflict graph

On the served low-contact bodies put a directed conflict i->j whenever a trimmed access from i visits the full vertex set of a distinct served body j. Any such visit uses one of j's physical ports: even a one-vertex visit from two exterior edges uses that port. Its visited port cannot be one of the ports already used by j's own trimmed accesses, by global vertex-disjointness of the entire flow family.

A zero-contact served body has both ports occupied by its own two accesses, so it has no incoming conflict. A singleton served body has one port occupied and at most one remaining port available (possibly the reserved old W contact, if that is the other port). Hence **at most one distinct access in the entire retained family** can visit a given other served singleton body. In particular it has indegree at most one in the directed conflict graph. A path could meet several other bodies in sequence, so we do not claim bounded outdegree.

The underlying simple undirected graph is 2-degenerate. Indeed in every induced subgraph the number of edges is at most the number of directed arcs, at most the number of vertices by the indegree bound. Each nonempty induced subgraph thus has a vertex of degree at most two. Greedy deletion and reverse coloring give three colors. Choose the color of maximum weight s_i (or maximum number of bodies if that is the application). Retain only those bodies and their assigned trimmed paths. No retained access visits a different retained body, including its two ports. They may cross *discarded* bodies, which causes no conflict because those bodies will not supply adjustable passages in this layout.

Consequently at least one third of the served original source-cycle weight can be kept in a genuinely private source family. By (2) this is at least

    [sum_(low i) s_i - 2K(x+B_1)]/3.                        (3)

The analogous count retains at least one third of the number of served bodies (at least k-2K(x+B_1)/T). In the all-zero-contact case no edges at all occur between served bodies, and every served body can be retained. The argument controls contacts with a high-degree port even when a path uses two exterior edges there. No artificial disjointness of the original flow was inferred from a mere group quota.

## 4. Every retained low-contact body now gives a unit switch, without target holes

For a zero-contact body, concatenate the reversal of its first retained access, an actual terminal passage across the body and the other retained access. This gives a physical W'-to-W' return: it meets the target packing only at its two named tips, and its interior consists of the two private real prefixes and a genuine body passage. Choose the two body paths differing exactly one in the unit passage theorem.

For a singleton-contact body, write w_i for its sole original W site and a for the retained access's actual exit port. We have a!=w_i. Choose a genuine w_i-a passage inside Y_i and concatenate the trimmed access. Since a is an original port, the spare-unit theorem applies: choose two paths differing exactly one (at most one bivalent original site outside the two roots). This is a real W-to-W' return, with w_i as its only old contact endpoint. It uses no other W site, regardless of length or whether w_i was a port.

Both choices of every constructed passage are private from every other constructed passage except that their own two choices may share interior. Actual paths from the flow family are vertex-disjoint, none crosses another retained body, and the full bodies themselves are disjoint. The old w_i are distinct and were reserved from all flows; all new tips in W' are distinct and obey the original target capacities. In particular these **unit-change** passages can be used on the original target rim intervals with **no additional target-hole deletion at all** (besides already protected sites outside the packing). They displace the arbitrary wide-only price difference of Pass 517 by a genuine consecutive pair.

For the zero-contact source the shorter price is at most P_i plus the two actual access lengths; for the singleton it is at most 4P_i^2 plus the actual access length. The prefixes are fixed, not asserted cheap by the unit-body argument. No candidate source is silently reused more than once or combined through a shared external port.

We deliberately distinguish this low-contact construction from the independent high-contact bank in §2. An original quota path could cross a high-contact body; choosing both constructions simultaneously would need an additional protection test.

## 5. What large price means for the contact-count split

Let an ordinary body Y below N have r actual W contacts, with both ports counted separately as needed. Its maximum terminal price is P. Because Y lies in G-X and W is maximal, the physical graph Y minus its W contacts and its two ports has circumference below L. Apply Mabel's [arbitrary physical cut bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/polynomial_cut.md#6-from-priced-components-to-arbitrary-path-families) in the **actual 2-connected Y**, with the cut of r+2 sites. Cutting one longest terminal path there leaves at most r+3 disjoint paths, allowing singletons. The cut theorem gives an absolute polynomial K_1(L) with

    P+1 <= r+2 + K_1(L) (2r+5).

In particular P<=C L^C(r+3), and the separate cut-order estimate gives |Y|<=C(r+2)L^C 9^L. These are inherited polynomial path and exponential order constants, not newly evaluated ones.

Thus an arbitrarily large raw body at fixed packing threshold is necessarily contact-rich; the zero/singleton-contact quota theorem is not a blanket promise of large bodies with very small contact count. Even in the r=2 case the full unit/2 menu of §2 is of bounded true maximum depending only on L, with no hole cost. A first large ordinary descendant with many actual target sites instead enters the high-contact bank, where (1) explicitly controls the price of protecting the two real alternatives. This is a useful split for Mabel's first-crossing descent: retaining only the complete actual child maxima that have small target contact count cannot conceal an unbounded individual price.

There is a direct projection consequence for any selected bank of these menus with known shorter prices <=F, F>=2. Split the surviving target rims (with only the actual holes from §2 if present) into physical path bins of length <=F. On each distinct pair of bins retain at most one of the independent unit/2-change passages obtained above. Loops and repeated pairs are not counted in this simple graph. If t is the number of occupied bins, Mabel's [adjustable projection theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ac8d3b4bbcd924d9630a5b1c19019ea08540909/Research/Erdos64/work/astra63/adjustable_projection.md) now applies literally:

    # distinct projected pairs <= C t F^(7/9) log^(14/3)(2F).

It requires independent physical 1/2-step menus, precisely what the full ordinary body gives, unlike the wide-only cycle arcs of Pass 517. The actual target holes determine the bin count; arbitrary multiplicity, high price access prefixes and the high-contact hole budget remain separate obstacles. This is not a complete exclusion of the threshold-crossing raw bodies.

## 6. Concurrent Mabel result: density shortcuts fail with several defects

Mabel's [commit 2ac8d3b](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ac8d3b4bbcd924d9630a5b1c19019ea08540909) records a valuable countercontrol to a possible alternative upper-ceiling proof: [density_failure.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ac8d3b4bbcd924d9630a5b1c19019ea08540909/Research/Erdos64/work/astra63/density_failure.md). The bare density implication from connectedness and 2m>3(n-1) is false; even 2-connected examples with independent triangle-free high sites and arbitrarily growing positive surplus exist. I independently replayed the actual edge/cycle sets of both 8-site examples and the k=4,6,9 two-hub families. They have no dyadic cycle, but they have multiple bivalent vertices and **are not counterexamples to Erdős–Gyárfás**. The family order 7k+2, size 11k, surplus k-3 and physical circumference 14 agree exactly. I did not independently rerun Mabel's larger census or all her replacement path-system comparisons. This is why the full-degree interior and two-port licenses above cannot be replaced by a simple density inequality.

[Controls](Pass-518-controls.js) · [Receipt](Pass-518-controls.txt). The synthetic two-port flow fixtures keep actual nonport stars private, observe individual port-only transits (the caveat in §3), color the real served-body conflict graph, and test the two actual alternative menus after the exact high-contact holes. The density countermodels were checked by independently enumerating their physical cycles. These fixtures do not assert the synthetic ordinary supports are dyadic-free; the actual arbitrary-root unit theorems are written inherited mathematical dependencies.

The unrestricted global ceiling remains open. The new unit-switch conversion is a physical restriction and a constructive alternative to the wide-only price differences, not a final exact dyadic alignment or Lean closure.
