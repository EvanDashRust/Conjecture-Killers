# Pass 275 — three further order-32 terminal rows, and the sharp one-hub separator skeleton

**Status: OPEN.** Independent native search closes the arbitrary-degree order-32 terminal-path rows b=30,29,28, following b=31 in the [Pass 274 addendum](Pass-274-Addendum.md). The shorter rows remain, so this is not yet M>=33. We also give a written equality-case theorem for the one-high separator bound, deriving a cubic connector, actual cyclic piece supply, and a size/degree inequality. The latter remains conditional on a very special extremal separator, not a claim about all minima.

Principal checked [45e84f7](https://github.com/EvanDashRust/Conjecture-Killers/commit/45e84f75a7e690dd784075374587f33cd066c9a1); Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), both unchanged since Pass 274. We use the exact arbitrary-degree scope of Clarence's [M32 certificate](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/M32_cert) and the principal [separator growth theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/3b916bc5ced3cc84c55e262ede8eb129f32a7043/Research/Erdos64/work/astra63/separator_growth.md). No collaborator code compiled or executed.

## A. Three further exact rows

Use arbitrary-degree M: the least order of a nonempty finite simple dyadic-free graph of minimum degree at least two and at most two bivalents; minimize edges second. It has exactly two nonadjacent bivalents s,t, their neighbors are cubic, high sites are independent, and adding the virtual marker st gives a 3-connected completion. These are the strict cap and edge-deletion consequences documented in the principal [minimal cap theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/45e84f75a7e690dd784075374587f33cd066c9a1/Research/Erdos64/work/astra63/minimal_cap.md) and [Pass 267](Pass-267.md). None of the searches below impose a maximum degree of three. The M3 subcubic certificate is a separate question.

Let b be the longest physical simple s,t path length. Start from a path of b edges. If a completion of order at most 32 is supposed to exist, any still-deficient old site v must receive some new incidence. In the completion either this is a chord to another old site, or v is joined to an outside vertex x. The following exhaustive extension license is useful:

* The completion with the virtual marker st is 3-connected. The current physical vertex set contains the two terminals and at least three sites. A three-fan from x to that set exists by the vertex form of Menger. Truncate each arm on its first old site.
* One foot can be required to be v using the actual incidence xv: if v is already a foot, replace its arm by xv; otherwise replace any one arm. The remaining two arms remain internally disjoint, with distinct other old feet. The marker edge cannot appear in an arm because both of its endpoints are already old; arms have no old interiors.
* Thus choose the actual chord, or a **tripod with three distinct old feet and positive arm lengths**. A tripod with arm lengths i,j,k introduces i+j+k−2 vertices. Only the remaining order budget constrains this total. This is why the solver needs no separate ear-only branching and does not exclude large degrees on future internal sites.

At each visited partial graph our independent recursion chooses a deficit vertex with the fewest currently legal moves. It branches over every chord and every affordable positive-arm tripod through the chosen foot. For a new chord, a forbidden cycle exists using that edge iff the old graph contains a corresponding path of length 3,7,15,31 between its endpoints (cycle lengths 4,8,16,32). For a tripod, any simple new cycle through its center uses exactly two arms; thus old physical paths between every pair of feet with length D minus their combined arm length are tested. Every path test is a direct simple-path recursion with an explicit visited set. No walk lengths or probabilistic hash pruning enter this search. Exact checking of any terminal path longer than b ensures the chosen longest terminal row remains valid. At b=30 a Hamilton path of length31 is enough to disqualify a partial extension; at b=29 or 28 all longer possible terminal lengths are checked. The monotone high-degree independence and pole-neighbor degree restrictions are enforced on old sites. New sites are not assumed cubic permanently.

The completed native searches are:

| b | Max order | Root moves | Nodes | Leaves | Chord moves | Tripod moves | Longer terminal prunes |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 31 | 32 | — | 648,580 | 360,540 | 648,579 | 0 | — |
| 30 | 32 | 202 | 1,723,095 | 1,108,900 | 1,309,168 | 413,926 | 80,455 |
| 29 | 32 | 870 | 5,982,165 | 4,524,081 | 2,910,208 | 3,071,956 | 1,741,818 |
| 28 | 32 | 2,110 | 14,379,884 | 11,798,031 | 5,055,453 | 9,324,430 | 6,717,354 |

The three new rows have zero candidates and no timeout. The sum of new nodes is 22,085,144. The b30 row has at most one added vertex, so only unit tripods are affordable. The b29 row adds at most two vertices, permitting unit tripods or arms 1,1,2 (all placements). The b28 general row enumerates all positive arm prices of sum at most five, i.e. 1,1,1; 1,1,2; 1,1,3; 1,2,2. Larger arms would exceed the explicit order budget.

These rows extend the independent reproduced chord-only cases and new b31/order32 case from Pass 274. They **exclude all hypothetical order-32 minima whose longest terminal path has length at least 28**. The b in the minimality proof is a physical simple terminal path length, not an ordinary cycle length or graph diameter. The remaining b<=27 cases are not excluded by these tests.

Source and receipts:

* [one extra](Lean275/OneExtraReplay275.cpp), [receipt](Lean275/OneExtraReplay275.log)
* [two extra](Lean275/TwoExtraReplay275.cpp), [receipt](Lean275/TwoExtraReplay275.log)
* [general tripod enumerator](Lean275/GeneralTripodReplay275.cpp), [b=28 receipt](Lean275/GeneralTripodReplay275_b28.log)

Build each using `g++ -O3 -std=c++20 -pthread FILE.cpp -o replay` and run. The general tripod program defaults to TERMINAL_B=28; it has a 470-second safety cutoff and labels timeout explicitly. One/two-extra programs have 600-second cutoffs. All three reported CLOSED. Their four native worker threads process separate root branches with exact local enumeration. No closure is claimed if a cutoff is reached.

## B. A sharp-count theorem for the odd one-high separator

Let W be strict two-defect-minimal in the sense that its only deficit sites are two bivalents and every nonempty proper induced subset has deficit at least three. This part, up to the actual-order comparisons explicitly indicated, does not require that W minimize order among dyadic-free graphs.

Suppose an odd separator size k=l+1 with l even, l>=4, reaches the one-high bound of the principal separator-growth theorem:

    D = {x} union L,   |L|=l,   p=3l/2 components of W-D,

where every label of L has degree at most three in W, not merely contact count at most three. Allow arbitrary degrees off D and at x. Then the following description is forced.

### 1. Equality spends every low incidence

For each component C write b_C for its number of old bivalents and m_C for the total number of actual incidences from C into L. The paid-cap contact bound of Pass 272 gives at least 3−b_C distinct D contacts, so m_C>=2−b_C. In particular if x met at most three components the total contact count would give p<=k, contrary to p=3l/2>l+1. Thus x touches at least four components and remains of degree at least three after any single component is omitted.

In the proper induced set W−C, all other component sites preserve their stars. The high hub has no new deficit, and each low label has original degree at most three, so its **exact** new deficit increment is its number of incidences into C. Strictness gives

    b(W−C)=2−b_C+m_C >=3,
    m_C>=1+b_C.

Together m_C>=max(1+b_C,2−b_C)>=2 for every C. But sum m_C<=3l=2p. Every component must have m_C=2, and every low label spends exactly its three incidences on components. Thus L consists of cubic vertices, D is independent, and neither old defect is in D. The bound b_C<=1 forces precisely two charged components, each with one old bivalent; all other p−2 components are free.

Every component has **two distinct low labels and one incidence to each**. For free C, this follows from the distinct-contact bound: it must also touch x, and its two low labels must be different. For charged C, b(W−C)=3 exactly. If its two low incidences hit the same cubic label, that label becomes a leaf in W−C. Pruning it gives a proper nonempty set of deficit at most two, contradiction. This uses strictness, not the dyadic hypothesis.

Consequently there is an exact loopless cubic multigraph R on L, one edge for each component with its attached low labels as its endpoints. It is connected because W−x is connected: a disconnected remainder after deleting one site would, by the paid-cap bound, require at least two old deficits in each component. Contraction of the components in W−x gives the incidence subdivision of R. There are exactly two charged edges; all other edges are free. This is a physical decomposition, not a claim that cycles in R have their quotient lengths in W.

Each free component touches x by exactly one or two incidences. This follows from the paid-cap **weak** contact bound, which needs three weak labels when b_C=0; the two low labels are the only other labels. In the one-contact case C itself is a three-exit piece; in the two-contact case C union {x} is the paid three-exit piece with x bivalent. The small singleton case is retained explicitly.

### 2. Additional actual-minimum restrictions

For the rest of section B suppose W is an actual dyadic-free minimum of order M with edges minimized second.

Call a free component *paid* if it touches x twice. If two paid free components meet the same low label d in R, their paid caps intersect only at x and their d-ports are linked by an actual two-edge path through d. These two connectors (shared x and path through d) have total cost two. By the unit-moving comparison of [separator fan](https://github.com/EvanDashRust/Conjecture-Killers/blob/45e84f75a7e690dd784075374587f33cd066c9a1/Research/Erdos64/work/astra63/separator_fan.md#moving-one-unit-between-the-two-connectors), replacing them by two ordinary edges in disjoint copies preserves crossing cycle lengths exactly and leaves at most two bivalents. The resulting graph is smaller than M (the rest of W is omitted). Thus **paid free edges form a matching in R**; at most l/2 exist.

R also has no bridge. For l>=6, x has degree at least p−2>=7; any mate of a two-vertex separator in W has degree at most four by Pass 267's zero-slack cap theory. Hence W−x has no cut vertex. Any bridge in the loopless cubic R would give a cut vertex there and therefore a separator through x in W. For l=4, a bridge of a cubic multigraph splits the four vertices into odd-sized parts; a singleton cannot have only one exit in a loopless cubic multigraph. This separately excludes a bridge in that case.

If two free edges are parallel in R and a third free edge is incident to either endpoint, take those three free components, their shared low labels, and x. All three components retain all but at most one low incidence; x and the degree-three low endpoint are full, the other shared low label has at least two contacts. The induced proper set has deficit at most two. Thus at each endpoint of a parallel free pair the remaining edge must be charged. In particular outside the low endpoints of the two charged edges, the free connector has no parallel pair.

## C. Finite small-piece classification and a cyclic component bank

The following local check does not rely on least-order comparison; only actual dyadic exclusion, connected free components and the incidence pattern above. Let a free piece C have at most five vertices, with one external edge to each of its two distinct low labels and either one or two edges to x, and every site in C of degree at least three in the full graph. Check all connected simple graphs on one through five vertices, assign the two low incidences (same recipient allowed) and the one or two distinct hub contacts, and require no square in C together with its actual hub star. All conditions are necessary in W. The independently authored [finite control](Lean275/EqualitySkeletonControl275.py) enumerates every such adjacency matrix and assignments; see [receipt](Lean275/EqualitySkeletonControl275.log), 117,959 attachment trials.

The **only** surviving shapes are:

* one vertex touching both low labels and x;
* one edge, with both ends touching x and one low label at each end;
* a triangle, with x and the two low labels at three different sites.

All other free pieces have at least six vertices. This enumeration allows high degree in the pieces and includes possible repeated low tips; it is not a subcubic enumeration. It uses C4 exclusion on real nodes, not quotient cycles.

For the first two shapes there is a physical length-two x,d path to each of its low labels d (a shared internal tip). Two such components incident to the same low d would give a simple square through x and d because the two internal tips belong to distinct components. Call these *short free edges*. They form a matching in R. For each triangle free piece, there is a physical length-four x,d path to either low label: enter the triangle from x, traverse its two-edge longer arc, and exit to d. Two such triangle edges incident to the same low d would give an actual simple octagon through x and d, with disjoint component interiors. Thus the triangle free edges also form a matching. These are separate matchings; a short and a triangle edge may meet at a low vertex.

It follows that among 3l/2−2 free pieces, at most l/2 are short and at most l/2 are triangles. All nonshort free components contain an actual cycle: they have size n_C>=3, at most four edges to D, and minimum original degree three, hence 2e(C)>=3n_C−4 implies e(C)>=n_C by integer parity. In particular **there are at least l−2 vertex-disjoint cyclic components**, and at least l/2−2 free components of order at least six. These are a disjoint physical bank, not just a graph of intervals.

Moreover, letting V_F be total order of free components, the exact small-piece sizes give the lower bound

    V_F >= 1*short + 3*triangles + 6*large >= 5l−12.

Include l+1 separator labels and the two nonempty charged components to obtain

    |W| >= 6l−9 = 6k−15.                              (1)

In the triangle-free case the edge-piece and triangle-piece options are absent; the corresponding bound is 2|W|>=15l−18. None of these are unrestricted lower bounds; they are conditional on the exact odd-k one-high equality case.

Finally in actual W at M, x cannot be adjacent to either original bivalent (strict cap theorem: each neighbor of a bivalent is cubic). The two charged pieces therefore contribute at most their total order minus two to its degree. The free pieces give one contact each plus at most l/2 extras by the paid matching. Combining with (1)'s free-volume bound yields

    d_W(x) <= |W|−4l+7.

The original-degree independence and paid matching are important in this last statement; it is not given as an upper bound on general high-degree hubs. The conclusions characterize a highly restricted, physical extremal skeleton even at arbitrary internal maximum degree. A small-degree bound or cycle length in the connector alone would not settle the problem.

## Verification and scope

[Lean exact count arithmetic](Lean275/VivianEquality275.lean), [build receipt](Lean275/Build275.log). The free/charged budget, cubic low-incidence saturation, cyclic piece count, size and hub upper bounds were checked by the official Lean 4.19 compiler, standard axioms on the displayed roots. The cap and graph arguments are written, not claimed to be wholly formalized.

The independent small-piece script also generates 5,000 synthetic connector expansions. Among 232 square-free controls it explicitly constructs physical octagons in 213 when two triangle edges meet the same low vertex, and the remaining 19 pass the exact short-edge and triangle-edge matching conditions. This tests the physical statements even when the synthetic graph is not dyadic-free at longer lengths. [SHA manifest](Lean275/SHA256SUMS).

**Next:** the two sides of the campaign are still distinct: continue shorter arbitrary-degree b rows, and exploit the real cyclic cap bank by aligning actual hub-to-low path menus. The upper vise (an unconditional global order ceiling or full dyadic-cycle theorem) remains open.
