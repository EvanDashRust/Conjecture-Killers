# Pass 280 — Effective radius-three closure and bounded components in every finite distance layer

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This extends the explicit exterior-radius argument of [Pass 279](Pass-279.md). No lower-bound order row was searched. The exact new local result is valid without the stable routing hypotheses; the application to strict core packing inherits those hypotheses.

## 1. Effective radius-three bound

Let G be a finite simple dyadic-free graph and U,S disjoint vertex sets. Every site of U is cubic, all of its neighbors are in U union S, and it has distance at most three to S in this subgraph. At an actual unrestricted or one-defect order minimum, assume U is nonempty. Then

    |U| <= C3 |S|,    C3 = 52*(1+3*(2^40−1))
                           = 171523813932952.

The constant is deliberately loose. No global upper degree bound, connectivity of U, or 3-connectivity of G is needed. For general G, the same proof works with 26A instead of 52, where A is the absolute hereditary linear edge bound for dyadic-free graphs from [Liu and Montgomery, Theorem 1.1](https://arxiv.org/abs/2010.15802).

### Power-path hitting set and locally full stars

For p=2,4,8,16 select a maximal collection of simple p-edge paths between distinct S-labels with pairwise disjoint interiors in U (separately at each price). The pair graph on S is simple: a repeated pair produces a simple physical 2p-cycle. A dyadic in it would physically lift to one in G. At the actual minimum the pair graph is 2-degenerate because a nonempty 3-core of it would be a smaller prohibited graph. Its order is smaller than the actual minimizing order since U is nonempty. Thus at most 2|S| paths are selected at each price. Let Z be the union of their interiors. Then |Z|<=2(1+3+7+15)|S|=52|S|.

On U−Z mark a vertex M if it sees S. Each surviving site sees at most one S-label by the p=2 packing. Between distinct marks no physical simple path of length 2, 6 or 14 can avoid Z: its two actual S-incidences either close a physical dyadic at one label or enlarge the appropriate disjoint packing. We also have no physical squares or octagons.

Work locally in a ball of G[U] far from Z, so all tested U-stars are retained. Marked sites have degree two in U; unmarked sites have degree three. Every site is within distance two in U of a mark. Divide the unmarked sites into A (adjacent to a mark) and B (not adjacent to a mark). Each A has exactly one mark neighbor, since two different marks cannot share a neighbor. Every B sees at least one A by the radius premise. In the physical graph W induced by A union B, A-sites thus have degree two and B-sites degree three, and the B-only induced graph has maximum degree two. For a member a of A write m(a) for its unique mark. Each mark owns at most two A-sites.

We use the following rule throughout. A simple W-path of length four between different A-sites a,b forces m(a)=m(b), since otherwise adding their two distinct mark edges yields a forbidden length-six mark-to-mark path. No third A-site can have that same owner. If a,b share both a mark and a simple W-path of length two, the physical square is forbidden.

## 2. Eliminate the B-components

### The B-only components are isolated sites or edges

Take a physical B-path u-v-w. The sets of A-neighbors of u and w are nonempty and disjoint (a common neighbor would give a square). For every choice a at u and b at w, the physical path a-u-v-w-b has length four. Hence all chosen A-neighbors of both endpoints have the same mark owner. There can be at most two such A-sites. Therefore each endpoint has exactly one A-neighbor and two B-neighbors.

It follows that any finite B-path component with at least three sites is impossible (its endpoint would have B-degree two). On any simple path of nine B-sites, vertices 0,2,4,6,8 have unique A-neighbors all owned by one mark. A mark has at most two A-neighbors and each A has at most two B-neighbors, so it can serve at most four distinct B-sites in this manner. This excludes all B-components with a path of eight edges. The remaining B-cycles have lengths three through eight. Lengths four and eight are dyadic. In odd cycles of length five or seven the two-step equality identifies more than four B-sites at one mark. On a six-cycle the three B-sites in either parity class need different A-neighbors (sharing would make a square via the middle B-site) yet the same mark, impossible. On a triangle all three B-sites have the same owner by the same path argument, and their A-neighbors must be distinct by square exclusion. This is also impossible. Thus each B-component is a singleton or an edge.

This proof is local: a B-site with its radius-ten ball clean has its whole B-component certified, by following B paths at most eight edges and testing the two final incidences. A long B component cannot escape the test without supplying such a path.

### Short chains leaving a B-component

Walk from a B-site along one of its A-neighbors, continuing along the unique other W-edge until another B-site is reached. An initial chain from a singleton B-site has at most two consecutive A-sites. Otherwise at distance three take an A-site a_3. The other two A-neighbors of the singleton give two length-four paths from a_3. Their endpoints are distinct and different from a_3. If an endpoint coincides with the second A-site on the chain, its degree two forces the chain to end there; if it coincides with the third, there is a square. The owner rule would therefore make three A-sites share one mark, impossible.

For an initial chain from one endpoint u of a B-pair u-v there is at most one consecutive A-site. Otherwise take a second chain site a_2. The two A-neighbors of v each give a length-four path from a_2 via the first chain site and u-v. The first A-site cannot be a neighbor of v while it has a second A-chain neighbor (its W-degree is two). If a_2 itself is a neighbor of v there is a square. Thus the two paths again have distinct other A-ends and would share one mark with a_2, impossible.

In particular every A-chain from a B-site reaches another B-site within those bounds. There is no direction from B that stays within A indefinitely. An A-chain of exactly one site cannot join a singleton B-site w to another B-site u. Choose a different A-neighbor a at u (both B kinds have at least two), let b be the chain site, and let e be either of the two other A-neighbors of w. The two paths a-u-b-w-e of length four would force three A-sites to share a mark; if e=a the physical square is already forbidden. A loop chain of one A-site would require a repeated edge and is impossible in the simple physical graph.

### No singleton B survives

A singleton therefore has three outgoing chains, each containing exactly two A-sites. If the three chains do not loop back, their far A-sites are distinct, and every pair is joined by a simple length-four path through the singleton. This violates the owner bound. If one chain loops back to the singleton, it has two A-sites a,b making a triangle with it, using two of its three incidences. The remaining chain again has two A-sites. Its far site is joined by length-four paths to a and b, using the opposite sides of the triangle on the two separate choices. Both are simple, and again contradict the owner bound. Two loops cannot fit at a cubic singleton. Thus none exists.

### No B-pair survives either

All B-components would now be edges, and all A-chains from B contain one A-site, joining two different B-sites. Suppress each such A-site just for combinatorial incidence, ignoring the unit edge of each B-pair. The resulting graph on the B-sites is simple and 2-regular: every B has two A-neighbors; a repeated pair produces a physical square; loops are impossible because the two W-neighbors of an A-site are distinct.

Follow this 2-regular graph, enumerating its link-interior A-sites. Any three consecutive links with distinct A-sites give a physical length-four path between the first and third A-sites using the middle link. Their mark owners must agree. A walk with five distinct successive links therefore gives three distinct A-sites with the same owner, impossible. A cycle of length three would force all three owners equal, also impossible. A four-cycle lifts, with its actual A-sites, to a physical octagon. Thus no B-pair can survive.

All these B-eliminations use bounded local tests. In the last argument follow at most five projected links, each of physical length two; the classification of B-components and exclusion of singleton B at the reached sites require at most another fourteen edges of clean neighborhood, including the mark endpoints of the tested paths. A conservative radius twenty-eight clean around a B-site suffices to exclude it. This accounting does not presume that the compressed graph stays simple after folding S.

## 3. Finish using the radius-two triangle argument

If a site of U were farther than forty from Z in G[U], all B-sites within twelve of that site would be excluded by the preceding local test. That clean neighborhood therefore has only marks and A-sites, with each A adjacent to one mark and with residual A-degree two. We can now use [Pass 279, section 4](Pass-279.md) verbatim: every unmarked A-component there is a triangle (follow four steps on both sides and use the forbidden mark path of length six). Distinct sites of a triangle have distinct mark owners by square exclusion. No mark can join two such triangles (two three-edge approaches give the forbidden six-edge mark path). Hence marks pair with marks between different triangles. Three seams at a triangle either connect to two distinct other triangles, giving a simple length-fourteen mark path by taking the long arc through each of three triangles, or all meet one triangle, giving a physical octagon from two short three-edge turns and their two seams. Both are impossible. All sites examined by this final test are within radius twelve of the initial root.

Thus every U-site is within forty edges of Z in G[U]. Because U is subcubic there, a radius-forty ball has size at most 1+3(2^40−1). The stated numerical C3 follows. The proof retains all actual high label incidences only when returning to S, and never counts an artificial apex path as a physical simple cycle.

## 4. A general bounded annular-component theorem

The following auxiliary effective statement works at **every fixed radius**, even before the above cubic radius closure is extended. It identifies the remaining obstacle as cross-layer reassembly rather than excessive length within a single distance layer.

Let S be actual boundary labels and U a set of ordinary subcubic vertices (only the maximum degree in U union S is needed) at distance at most r from S in that induced working graph. Choose a shortest-path forest rooted at S; interior vertices have one parent, and every interior subtree has at most two children per site. Write L_d for the sites at distance d, for 1<=d<=r. Let p_d be the least power of two **strictly exceeding** 2d and g_d=p_d−2d, so 1<=g_d<=2d.

For each distinct price p_d select a maximal family of private paths between real S-labels, with interiors in U, as before. Their combined interiors Z0 have at most 16r|S| sites at an actual minimum: the sum of the distinct powers is less than twice their largest, and the largest is at most 4r; each price has at most 2|S| paths. Delete those sites **and their shortest-path-forest descendants** in the first r layers, obtaining Z*. Each interior site has at most 2^r−1 descendants counting itself, so

    |Z*| <= 16 r 2^r |S|.

Every surviving vertex retains its original shortest-path arm avoiding Z0. Consider a simple layer-d path in the remaining graph. Its physical vertices all lie at distance d, while the interiors of their forest arms lie at strictly smaller depths. Two sites at index-gap g_d must have the same **first interior ancestor** (at depth one). Otherwise their forest arms have private interiors; even if their S endpoint is the same, their union with the layer segment makes a physical power cycle, and if the endpoints differ it makes a new private length-p_d passage avoiding Z0, contrary to packing maximality. One first interior ancestor can have at most 2^(d−1) descendants in layer d. Thus each residue class of the path indices modulo g_d has at most 2^(d−1) sites. The length in vertices of every such path is at most

    g_d 2^(d−1) <= d 2^d.

Each layer has maximum internal degree two because every site has a parent at a shallower depth. A finite path or cycle component has a simple path spanning its sites. Therefore every surviving component of every individual distance layer has at most d 2^d vertices. This also works for the first r layers in an otherwise deeper ordinary region, without statements about the omitted levels. It is an actual physical-radius decomposition, not a claim that the union of adjacent layers has bounded width or bounded volume.

## 5. Relation to the compressed core-port upper problem

Pass 279 compressed a maximal low-disjoint packing of arbitrarily strict qualifying cores into a hitting set S of all high vertices plus true ordinary deficit ports and the possible defect. For fixed coefficient lambda it satisfies |S|<=k+1+5n/(2lambda). Add the d exceptional sites farther than three from S to the boundary; all other sites are cubic and still within distance three. The new effective radius theorem gives

    n <= (C3+1)(k+1+d+5n/(2lambda)).

Choosing lambda>=5(C3+1) and licensing the corresponding bounded comparison threshold of Pass 279 yields n<=2(C3+1)(k+1+d). Thus bounded high count and bounded radius-three exceptions suffice for a genuine finite ceiling at the actual one-defect or unrestricted minimum, conditional on the strict-core packing theorem. This extends the previous radius-two alternative, with a deliberately coarse explicit constant. The annular theorem identifies a finite per-layer piece size for all radii; a global estimate for the connections between successive layers remains necessary. **The universal vertex ceiling is not yet established.**

For clarity the abstract per-layer argument alone does not forbid a large bipartite incidence graph between layers. A rate comparison between the exponential tail from uniform core coverage and the effective constants for radius closure would need independent proof. Do not silently make this leap.

## Verification and attribution

The [native finite control](Pass280Control.js) checks 500 random singleton-B configurations (including subdivided loops), 500 paired-B configurations with a simple 2-regular A-link projection, and 720 marked B paths/cycles for physical C4/C8 or mark-path witnesses of the specified lengths. The annular power gaps for depths 1 through 128 were checked. See [receipt](Pass280Control.log). These are synthetic local controls, not claims of minimum-degree-three counterexamples or a complete Lean graph formalization. The proofs above are written and use exact physical paths; no new Lean replay was performed.

Both principal [9fb6e05](https://github.com/EvanDashRust/Conjecture-Killers/commit/9fb6e050d1f47d64442d5901f8771746c98841a6) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the starting and intermediate branch checks. No collaborator scripts executed. No lower-vise graph enumeration.

Late principal update [9f84adc](https://github.com/EvanDashRust/Conjecture-Killers/commit/9f84adc281a5c6d98447d4c605a90206b23498b3): [simultaneous exterior](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/simultaneous_exterior.md), [tree rigidity](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/tree_rigidity.md) and [universal exterior test](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/universal_exterior.md). This is an obstruction to exterior-independent replacements: one exterior tests all bounded-order patches and exact linked-pairing price containment is necessary for universal safety. The reported exterior controls are not actual degree-restored dyadic-free minima. This supports keeping the real exterior in upper-side arguments. I inspected the statement and receipt, not the full proof or code execution.
