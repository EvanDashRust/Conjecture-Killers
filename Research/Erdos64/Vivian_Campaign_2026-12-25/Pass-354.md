# Pass 354 — Transfer from real two-lead bodies to small terminal trees

28 December 2026 UTC. **Written finite structural reduction with independent controls.** The proper-pair interval requirement in Mabel's arbitrary-contact cover and our Pass 353 does not follow merely from ordinary recursive weak slots. Here we give one precise way it DOES follow for low-contact tree regions, with a comparison-order hypothesis appropriate to a minimum-order first failed singleton test. The proof uses actual blocks, shared vertices and unit leads, not a virtual price on an unspecified multi-contact passage. Three-contact terminal trees then pass exact doubling; four-contact terminal trees pass near-doubling with a detailed deficit classification. Five-contact terminal trees admit a disjoint split with no loss of contacts when the core connectivity survives. Genuine central multi-contact blocks remain.

## 1. Precise availability hypothesis

Use an actual ordinary full body X below the one-defect minimum N with gap (L,L+G), G>=2L. Require G>=4 for the short bare-route argument below. Its low-path core S has the properties of [Pass 348](Pass-348.md) and [Mabel's proper-pair cover](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/proper_pair_trees.md). In particular each remote connected component Y has at least two distinct contacts T_Y in S; any proper path (open interior nonempty and entirely in Y) between different contacts has actual length at least G.

We will assume the **smaller-singleton** interval condition for the ordinary full blocks used below: if P is one of these blocks, its true terminal menu plus two ordinary lead edges contains an interval [l,u] with u>=2l+1. This is the specific hypothesis licensed for a constituent smaller in order than a first failing ordinary singleton/word under the [first-failure comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/first_bad_slot.md) when its chosen test requires such an interval; for example at the unit threshold with weak excess one. It may also simply be checked directly for the individual blocks. We do **not** assert it follows from recursive availability on only those canonical slots of some arbitrary larger derivation. There can be a chain slot that passes as a whole although a constituent singleton fails, as emphasized in [two-lead replacement](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/two_lead_test.md).

Removing the two lead prices from the interval gives in the real raw body menu [l−2,u−2], with positive lower end and excess

    (u−2)−2(l−2) >= 3.                                   (1)

This precise three-unit reserve pays for real bridges in what follows. No artificial vertex is kept in a physical comparison.

## 2. Exact reduced terminal tree for a region without a central block

For a remote component Y, let K_Y include all vertices of Y, its contacts T=T_Y and every edge of X incident to Y, but no edge directly between contacts. Its vertex/block incidence tree has a vertex node for every site and a block node for every nonbridge block or bridge. The minimal subtree spanning all the contact vertices is called the contact subtree. Each contact is a leaf of that subtree: deleting a contact keeps Y connected and every other contact attaches to Y, so a contact is not an articulation of K_Y.

Every actual block lies on this contact subtree. Indeed if a block hangs off the subtree at some real attachment site, the connected physical side beyond it contains no contact. With its single possible deficient attachment it would give a smaller one-defect graph (prune that attachment if its degree in this side is one). All its other incidences are retained because every internal vertex of Y is full in X; the order is strictly below N, and the actual subgraph is dyadic-free. This is impossible. Site leaves inside a block represented in the subtree are not discarded; the statement concerns block nodes, not the degree-one vertex nodes for ordinary internal sites.

Assume no **nonbridge block node** of the contact subtree has three or more incidences there. Every such block therefore has exactly two distinct route sites in the subtree; otherwise it would not lie on a chain between contacts. Within that block all sites except those two have full degree (a third contact or external branch would give another incident direction in the subtree). The two route sites have degree at least two in the block. If one had degree at least three, the block by itself would be a one-defect graph below N. Consequently both are bivalent in the block. These are actual smaller ordinary full two-port bodies, so the smaller-singleton condition of Section 1 applies. Replace each represented block node by an edge between these two sites, keeping its real full through menu. Bridge blocks are simply their real unit edges.

This yields a tree with contact leaves and internal vertices that may have degree two or higher. Suppress each maximal chain through its internal degree-two vertices into a single edge. Each resulting internal node has degree at least three, and the leaves are exactly the contacts (a two-contact tree has just one compressed edge). A chain consisting only of bare edges is a single bare edge: two consecutive bare bridges at an original degree-two chain joint would make that internal physical vertex bivalent, contrary to full degree in X. More generally a chain of k>=1 nonbridge blocks and a real ordinary bridges has a<=k+1. Its consecutive block interfaces are actual shared sites, of cost zero, or actual unit edges; no double-charging a shared vertex. With (1) on its k constituents, choose their full intervals independently and add the bridge cost. The resulting complete passage interval has excess at least

    3k−a >= 2k−1 >=1.                                    (2)

Thus every reduced tree edge is either genuinely bare of price one or offers a weak interval [l,u] with u>=2l+1. These are real intervals on private interiors. For a path in the reduced tree between two contacts, the independent sum of its chosen intervals is an available proper path interval in K_Y. No other contact occurs internally (the contacts are leaves), and the ordinary blocks and bridges along that path are separate except for successive chain joints. We do not assert that all paths through a genuine central block can be replaced by tree paths when its block node has three or more incidences; that is exactly the excluded structural case.

In particular, **every actual two-contact remote component** has this reduced-tree description automatically. Its sole compressed edge is not bare (remote interior nonempty and min through price >=G). Its proper menu therefore contains an exact-doubling interval, under the smaller-singleton assumption. The two-contact-only escape of Pass 348 disappears on this hypothesis, even if the piece is not a complete canonical slot. This avoids assuming without proof that arbitrary two-contact pieces pass merely because some displayed larger series slots pass.

## 3. Three and four contacts: exact deficit count

A finite tree with t leaves and all internal degrees at least three has at most t−2 internal vertices. Thus its leaf-to-leaf logical distance is at most t−1. Every proper pair's actual through length is at least G>=4. In particular, a reduced route of at most three edges between contacts cannot be all bare (it would have actual price at most three).

For a route with n logical edges, of which k are nonbare weak edges, its chosen interval excess is at least

    k−(n−k)=2k−n.

This is the actual independent sum, not an estimate of path extrema. Hence:

* t=3: the reduced tree is a star; every route has two edges with at least one nonbare, so excess >=0. ALL proper pairs supply exact doubling [l,2l].
* t=4: the reduced tree is either a four-arm star or has exactly two adjacent cubic branching nodes (a double star), with two contact leaves on each side. In either case every route has at most three edges, hence excess >=−1. ALL proper pairs have at least a near-doubling interval [l,2l−1].

The double star has a stronger structure. Call its middle edge f and its two leaf groups left/right. The within-group pairs have length two and exact doubling. At most one leaf arm in a group can be bare, since a pair of bare arms would be a real price-two proper path. A cross pair has length three, and can fail our exact-doubling test only if precisely two edges are bare and the remaining weak interval has excess just one. If f is weak, both leaf arms must be bare for such a deficit, hence at most one cross pair can be truncated. If f is bare, there cannot be a bare leaf arm in EACH group: that would give a length-three entirely bare proper pair. Thus at most one leaf arm in the whole double star can be bare. If it is present, at most TWO cross pairs can be truncated, and both are incident with that very same contact. Otherwise none is truncated. These are sufficient interval tests using actual chosen intervals; a pair indicated as potentially truncated might in fact have a different exact interval available.

Therefore every reduced-tree four-contact region supplies the interval menu of [Pass 353](Pass-353.md) with at most two truncated pairs, and if there are exactly two they share a contact. Under the cut-constrained pair LP the total weight of those two is at most one (degree one at their common contact). If at most one is truncated its weight is at most one half. Each 2-contact or 3-contact tree region has zero truncation budget by the preceding exact tests.

**Consequences.** If all remote components have at most four contacts, have no central nonbridge block node, and meet the smaller-singleton availability test, then all qualify for the full cover of Pass 353. Its weighted truncation budget is at most the number of regions, and is strictly smaller whenever at least one of them is a 2/3-contact region, a four-arm star, or a double star with at most one possible truncated pair. In that case a gap G>=max(2L,4) is impossible. Thus in the only potentially surviving all-tree small-contact case, EVERY region is a double star with a bare middle edge, a single bare leaf on one side, and exactly two truncated pairs incident to that contact, and the optimal pair weights saturate their total defect one. A single remote component of any one of these 3/4-contact tree shapes is excluded in all cases by adaptive payment with no interaction partner (Pass 353's single-region near-doubling exclusion); the two-contact exact case is excluded by Mabel's proper cover. The multiple exceptional-double-star pattern is not asserted impossible by this pass alone.

## 4. Five contacts: a physical split into disjoint smaller resources

A reduced terminal tree with five leaves has at most three internal vertices. If its diameter is at most three, every pair interval has excess at least minus one as above. If its diameter is four, there are exactly three cubic internal vertices on a path. The two end hubs each carry two contact leaves, and the middle hub carries one contact leaf. Split it into two disjoint resources:

* the left hub, the actual edge/chain from it to the middle hub, their two left contacts and the middle contact;
* the right hub with its two right contact arms.

Discard the entire right-to-middle chain. These two retained subtrees share NO vertex or edge, hence the actual region interiors that they use are private across the two resources. If an edge stood for a physical chain or full block, retain or discard its whole actual expansion. All contacts are still represented; the three-contact resource uses paths of at most three logical edges, each with at least one nonbare and hence near doubling. The remaining pair supplies exact doubling. This also works with the roles of left and right exchanged.

Mabel's covering theorem allows splitting a region into multiple disjoint resources when the degree coverage, cycle realization and connectivity tests remain true. Here coverage is unchanged (each contact belongs to one new resource), and cycle realization holds by actual interior disjointness. The connectivity test is automatic when S itself is 2-connected: deleting a site leaves the core connected whether or not its remote pieces are split. For a core with articulations one must check that the retained pair resources still connect the required sides; this is NOT automatic and we do not discard the condition.

When S is 2-connected, every covering core bridge count is zero. In Pass 353, for the uniform half payment the upper bound is 2R>=B+T−D_*>=B+T/2, while the dual payment is at most B when no block contains both marks off its exits and at most B+2 otherwise. Thus any near-doubling cover with total contacts T>=5 is impossible with a 2-connected core. Here T counts the new resources with multiplicity, which is the original total number of contacts in this split. If T<5 use the two-, three- and four-contact deductions above: a sole multi-contact region has no adaptive interaction partner, two exact two-contact components have zero deficit, and the one exact direct pair is covered by Mabel. Hence an actual 2-connected low core with tree-decomposable remote regions of contact counts <=5 cannot support such a gap under the smaller-singleton hypothesis. No common high-price band or triangle arithmetic is needed for the proper pairs that these real subtrees supply.

## 5. A conditional extension to arbitrary contact counts under a relative margin

This extension states its stronger assumption separately. Suppose each ordinary raw block in Section 2 has an interval with excess both >=3 and >=gamma times its lower endpoint, where gamma>0 is fixed. This holds if the corresponding two-lead singleton interval has positive fixed relative excess, with the appropriate direct comparison on the raw interval; it is NOT a consequence of weak availability alone.

For a nonbare compressed edge with k blocks and a<=k+1 bridges, let L_c be its interval lower price and A_c its excess. Since a<=2k and each block excess >=3, at least one third of the sum of block excesses remains after paying the bridges:

    A_c >= (1/3) sum block excess >= (gamma/3) sum block lower.

Each block lower is positive, so L_c<=3 sum block lower, and

    A_c >= (gamma/9) L_c.

Set delta=gamma/9. On any proper pair route in the reduced terminal tree of t contacts, the number of bare edges b is <=t−1. Its chosen total lower price is at least the actual minimum >=G. Thus the total excess obeys

    excess >= delta(G−b)−b
            >= delta G−(1+delta)(t−1).

Consequently if G>=(1+1/delta)(t−1), all proper pairs in this tree have exact doubling. Mabel's arbitrary-contact proper cover then rules out any collection of such tree-like regions satisfying this bound and all covering hypotheses. This is an explicit scale condition when t is not restricted to four or five, at the cost of a fixed relative margin. It makes no assertion about a lower bound on gamma for the remaining interval problem.

## 6. What this does and does not close

This pass is a transfer of a known singleton interval availability test to arbitrary real two-contact components and finite terminal trees. It does not assert that canonical weak-recursive availability alone guarantees that test on every arbitrary ordinary block. In a first-failure argument with minimal largest constituent order, the smaller-singleton condition is a natural route to the transfer because each tested ordinary block is strictly smaller than the parent body. Nonetheless its particular first-failure hypothesis must be checked. The gap theorem is conditional on such an actual large gap, not a claim that every unrestricted minimum produces one.

A remaining remote component may have a genuine central nonbridge block with at least three directions toward contacts, rather than the assumed real ordinary two-port tree. Alternatively a large tree contact count can allow too many consecutive bare branching edges along some pair paths, or the smaller-singleton interval test itself may fail. The special multiple-double-star deficit geometry and arbitrary core connectivity when splitting five-contact trees also need treatment. The unrestricted ceiling is not established.

## 7. Independent controls and Mabel's update

[Control](Pass354Control.js), [receipt](Pass354Control.json). Enumerate the reduced tree shapes through five leaves and all bare/weak edge patterns, retaining those with no wholly bare terminal route (the necessary condition at G>4; for the four-contact comparison G>=4 suffices). There were 282 patterns across seven shapes, 96 with the required property, 847 pair routes, 19 four-contact pattern tests including four with two possible deficits (all share a contact), and 48 checks of the disjoint five-leaf split. Another 5,000 synthetic chain products checked excess >=2k−1 and the relative-slope bound for gamma=1/4. The controls test the elementary combinatorics, not physical dyadic-free realization of the synthetic trees or a new Lean verification.

Mabel's [fa9f4ff](https://github.com/EvanDashRust/Conjecture-Killers/commit/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed) remains the arbitrary-contact exact-doubling cover input. Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the start. No external scripts executed.

**Unrestricted ceiling open.**
