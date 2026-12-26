# Pass 174 addendum — linear unmatched support at high vertices and continued exact frontier

## Marked graph lemma

Recall the marked core of [Pass 172](Pass-172.md). In an edge-minimal dyadic-free graph of minimum degree three, delete a high vertex v (degree d≥4) and suppress its degree-two neighbors. The marked edges form a matching, each containing one or two suppressed neighbors. Let J be the simple unmarked-edge graph, of minimum degree two and without 4- or 8-cycles. Let M be the marked core vertices (endpoints of the marked matching), U the unmatched core vertices, t=|U|. From Pass 172 every marked vertex has at most one distinct marked endpoint reachable along a simple unmarked four-edge path (only its own matching partner). Completely marked components of J are triangles, and each such triangle has at least two distinct singleton marked edges to mixed components. All these constraints concern physical paths in the original graph; no weighted shortcut is assumed.

**Claim.** The number of marked vertices lying in mixed components of J is at most 321t.

Let C run over connected components of the induced marked graph inside mixed components of J. Every such C has an incidence to U. Call a vertex nonleaf in C if its degree in C is at least two.

1. **A nonleaf core has bounded size.** For a marked vertex x in C, its neighbors in C induce disjoint singles and pairs, since two adjacent pairs sharing a neighbor would form a 4-cycle with x. Regard each such single or pair as a branch. A branch containing a nonleaf neighbor u has a two-edge path x,u,w wholly in C. Paths chosen from distinct branches are disjoint except for x: a second endpoint w lying in another branch would have joined the branches, and two branches with the same second endpoint give a 4-cycle. If three branches contain nonleaf neighbors, their paths give two different simple four-edge endpoints from one of the second sites, all marked, contradiction. Therefore every vertex has at most four nonleaf neighbors. The induced graph on nonleaves of a nontrivial C (with at least three vertices) is connected and has maximum degree at most four. It contains no path of length eight, since the middle site would have two distinct marked four-edge endpoints. Take its longest path of length l≤7. Every off-path vertex has a shortest approach to a site j of this path of length at most min(j,l−j), since it could otherwise extend the longer endpoint direction past l. At each internal path site at most two first edges leave the path, with at most three continuations per step. Thus the number of nonleaf vertices is bounded by the worst l=7 estimate
\[
              8+2(2)+2(2+6)+2(2+6+18)=80.
\]
The same bound trivially covers shorter paths (and components of size two have no nonleaf vertices).

2. **Only two nontrivial components per unmatched vertex.** If one w∈U meets three different marked components C of size at least two, then in each select a path w,u,x with u,x∈C (possible by connectedness). Concatenating pairs produces two distinct marked four-edge endpoints from one x, contradiction. Thus there are at most 2t nontrivial components. Furthermore every leaf in such a component has an unmatched neighbor by min degree two in J. For a fixed unmatched w and a fixed component of size at least three, two leaves with the same nonleaf neighbor cannot both be adjacent to w (a 4-cycle). Hence w meets at most 80 leaves of that component by part 1; a size-two component has at most two. Summing over U and its at most two nontrivial components each bounds all leaves by 160t. The number of nonleaves is at most 160t as well. So nontrivial components contain at most 320t marked vertices.

3. **Singleton components.** Each singleton marked vertex has at least two distinct neighbors in U. Choose two and add the corresponding edge to an auxiliary graph L on U, labelling it by that singleton. Distinct singletons cannot choose the same pair (4-cycle), so L is simple. If a vertex c of L has degree at least three and a neighbor b of degree at least two, choose an edge e at b other than bc and two distinct edges f1,f2 at c other than bc. Their marked singleton labels satisfy the prohibited two length-four paths from the label of e via b, the label of bc, c, to either label of f1 or f2. Consequently any degree-at-least-three vertex of L has only degree-one neighbors; its component is a star. Every other component has maximum degree two. Hence |E(L)|≤|U|=t, so there are at most t singleton marked components.

This proves the claim. If s is the number of entirely marked triangle components of J, their at least two singleton marked edges each lead to distinct marked vertices in mixed components (the marked edges form a matching), hence 2s≤321t. Thus
\[
 |M|\le321t+3s\le803t,\qquad d\le|M|,
 \quad\boxed{t\ge\lceil d/803\rceil}.
\]
Here d≤|M| because every marked edge carries at most two suppressed neighbors and has two distinct core endpoints. In the connected edge-minimal counterexample, U consists of vertices at graph distance at least three from v, so this supplies **linear unmatched support** at every high vertex, not just the previous existence of one unmatched vertex. In particular
\[
      |G|\ge 1+d+2\lceil d/2\rceil+\lceil d/803\rceil.
\]
No claim of disjoint support for different high vertices is made. The constant is deliberately coarse; the lemma is a finite necessary condition, not a contradiction for unrestricted order.

Independent small control on all 33,864 labelled simple graphs of orders 3–6: 548 graphs with min degree two and no 4-cycle (8-cycles impossible at these orders); 33,604 marked assignments, 16,582 meeting the four-edge endpoint restriction. All pure components, nonleaf degree/size, per-unmatched nontrivial component/leaf loads, singleton auxiliary star property, and linear mixed count agreed with the lemma. The test is on abstract J,M, not claimed realizable marked cores. See replay --core.

## General carving-width-six frontier

Resumed 39,001 states / cursor 421. Final **46,547 / cursor 501**, cut counts 3–6: 6,158,3,471,42,912. Stage: 36,756 state pairs, 130,996 pair-cuts; 65,450 count,53,756 Hall rejects; 244,124 CSP nodes,164,706 pair-conflict,396 four-conflict prunes,1,962 equivalent assignments; 50,023 accepted,7,546 new,42,477 dominated,241 retired-pair skips. Time cap, not closure; no empty state. All 46,547 raw/signature checkpoint hashes restored (30,546 appended to the old base), all 1,140 retirement maps rechecked. Exact small-cap audit on every current bank representative: 46,547 one-vertex,429,120 two-isolated,1,107,984 adjacent-pair,4,557,825 three-path,3,949,809 triangle assignments; no accepts, the same eight/four larger-cross witnesses individually rechecked. No conditional terminal skipping yet, no unrestricted or Lean proof.

- [MarkedCoreAndFrontierAudit.js](MarkedCoreAndFrontierAudit.js), --core exhausts the small abstract marked graph control; default restores latest checkpoint and audits caps, --continue seconds cap advances the frontier.
- [GeneralCarvingSixBitset46547Delta.json](GeneralCarvingSixBitset46547Delta.json) appends 7,546 parents to [39,001 delta](GeneralCarvingSixBitset39001Delta.json), [29,001 mixed](GeneralCarvingSixBitset29001.json) and [16,001 original base](GeneralCarvingSixCSP16001.json). [Results](Pass174AddendumResults.json).
