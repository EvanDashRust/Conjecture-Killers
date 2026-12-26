# Pass 187 — bounded physical menus and modularly rigid two-rail pieces

December 26, 2026 UTC. Unrestricted Erdős #64 remains open. These deductions concern actual paths and finite topological controls, not a Lean-verified graph proof.

## 1. A packed family of extra ears yields short menus at selectable ports

Continue with [Pass 186](Pass-186.md). The following statement needs only the disjoint physical rail and ear system, not minimum degree or an order-minimal host.

Let (n) be the total order of (r) pairwise vertex-disjoint simple rails, all in a finite simple graph (X) whose simple paths have length at most (T ≥ 3). Let (m) be the size of a family of vertex-disjoint extra ears: two distinct ends on the rails, interiors off all rails, no rail edge in the ear. Suppose the prices of the ears are at most (P). Partition every rail into consecutive nonempty intervals of at most (B) sites, where (1 ≤ B ≤ T+1). Let (v) count the intervals, so (v ≤ n/B+r). Assume (m ≥ 8v).

**Claim.** There are (Ω(m/(B L))) mutually vertex-disjoint actual cycles, each of length (O((B+P)L)), each containing at least one extra ear; here (L=1+⌈log_2(2T+4)⌉). Each cycle supplies two actual internally disjoint paths at a **selectable** pair of ports with prices differing by exactly one or two.

Construct a logical multigraph (J) with the intervals as vertices and the packed ears as edges, including loops and parallel edges. Each interval contains at most (B) ear endpoints, so deleting an interval removes at most (B) edges. A logical simple path lifts by joining the ear ends along the intermediate intervals, because the intervals are disjoint and the ears are private off the rails. Its physical price is at least the logical edge count, hence the logical longest path is at most (T). A logical simple cycle (including a loop or a parallel pair) likewise lifts to a simple physical cycle: each visited interval uses one subsegment joining two distinct ear ends and the offrail interiors are disjoint. Simplicity excludes a physical cycle of length two (a direct extra edge cannot duplicate a rail edge). The physical length is at most ((B-1+P)k) for (k) logical edges.

### Reduce huge components without a logarithm of total order

Even when (v) is huge relative to (T), use the DFS tree of each connected component of (J) (ignore loops and multiple copies for DFS). Its depth in edges is at most (T), and every edge has ancestor-related ends. Cut its preorder into consecutive windows of (W=⌈ T^3⌉) sites, including a possibly short final one. At each noninitial window delete the proper ancestors of its first site (from the whole multigraph). Every edge crossing between windows is hit: its earlier endpoint is an ancestor of its later endpoint, whose subtree preorder contains the first site of the later window. The number of noninitial windows in a component of order (q) is at most (q/W); thus at most ((T+1)v/W) intervals are deleted in all, and at most (B(T+1)v/W ≤ v) ears are lost for (T ≥ 3). All surviving components now have order at most (W). This is a disjoint deletion partition, not an overlapping cover.

While at least (2v) ears survive (using the **original** interval count), find a logical cycle with (O(L)) edges. A loop or parallel pair already does. Otherwise the graph is simple; peel sites of degree at most two. Since the edge count was at least twice the order, a nonempty minimum-degree-three core must remain (a nonempty simple 2-degenerate graph has strictly fewer than twice its order edges). A component of the core has order at most (W); a BFS tree therein has a non-tree edge yielding a cycle of length at most (2⌈log_2 W⌉+1). Indeed, if no such cycle exists, the BFS ball grows by branching at least two after its first layer, exceeding the order by that depth. Lift this cycle and delete all its intervals. This destroys at most (B(2⌈log_2 W⌉+1)) ears per step. The initial cut removed at most (v) ears and fewer than (2v) survive at termination: at least (m-3v ≥ 5m/8) ears are charged to the selected cycles. Their physical supports are disjoint, proving the count and price.

For each physical cycle of length (c ≥ 3), choose two sites at cyclic distance (d=⌊(c-1)/2⌋). The two arms have prices (d,c-d), differing by one for odd (c) and two for even (c). Their union is exactly the physical cycle; choosing them uses no comparison beyond the finite host order. This is a **free-port** menu, not an adjustable route at externally prescribed terminals.

### Consequence of the previous exposure inequality

For the actual host inputs of Pass 186, if the bare rails are sufficiently numerous in total order compared with ((r+|C|+1)L), then (ν=Ω(n/L)). If (|X|=O(nL^A)) for a fixed (A ≥ 0), half the maximum packing has price (P=O(L^{A+1})). Write (m) for that short family. When (r ≤ m/16), take (B=min(T+1,⌈16n/m⌉)). If truncated, every rail is one interval and (v=r); otherwise (v ≤ m/16+r ≤ m/8). Hence (B=O(L)). The preceding construction gives
```
       Ω(n/L^3)  — private free-port menus at actual prices O(L^{A+2}).
```
The condition on (r) is stronger than merely having a large number of isolated bare sites; it is satisfied if (n) is large enough compared with ((r+|C|+1)L) at the absolute constants of Pass 186. The logarithm depends on the longest physical path, not the total graph order or number of rails.

The supplied ports may be on ear interiors or on a rail segment at the wrong position. Connecting them to two prescribed source tips without losing privacy is a separate problem. Even on one rail, choosing a nearly antipodal pair on a neutral detour cycle may reuse a rail segment needed by the fixed exterior. Do not infer the linked-obstruction bounded-change premise from this statement.

`ShortEarCycleMenus.js` independently checks the logical-to-physical lifting and the deletion partition. On 300 random rail systems it processes 144,564 packed ears and finds 3,749 disjoint physical cycles (98,506 sites), each with a valid one- or two-unit menu. On 300 simple compressed graph systems it finds 1,259 cycles with no loop/parallel shortcut; the separate simple 4-regular circulant exercises a four-edge BFS lift. On 400 artificial multigraphs it checks 109,391 edges across DFS windows with no surviving cross-window edge. These are topology and price controls, not tests of minimum degree or a dyadic-free host.

## 2. Rich pairs of intervals: exact main-port menus or modular phase rigidity

Let (A,B) be two disjoint nonempty physical rails (or intervals) each of length at most (b-1). Take (k ≥ 5) disjoint extra ears between them, with prices (p_i ∈ [1,P]), all endpoints distinct and interiors off both rails. In order along (A), their endpoint coordinates are (x_1<…<x_k); the corresponding (B) coordinates (y_i) are all distinct, but in arbitrary order. For any (i<j) a simple alternative (A)-terminal path follows (A) to (x_i), traverses ear (i), follows (B) between (y_i,y_j), traverses ear (j) in reverse, and continues on (A) to its far end. All interiors are legitimate and its gain over bare (A) is
```
             D_{ij}=p_i+p_j+|y_i-y_j|-(x_j-x_i).
```
These alternatives separately preserve the same two (A) ports. The union of their prices and the bare price has diameter at most (2(b-1)+2P). Let (g=gcd_{i<j}|D_{ij}|), allowing zero terms.

### A positive gcd and a four-extreme exception theorem

For (i<j<l), put (e=dist(y_j,[min(y_i,y_l),max(y_i,y_l)])). Direct subtraction gives
```
             D_{ij}+D_{jl}-D_{il}=2(p_j+e).
```
In particular (g>0), and any monotone triple gives (g divides 2p_j). A permutation of at least five sites has a monotone triple (Erdős–Szekeres), hence (g ≤ 2P). More precisely every ear other than the two (x)-extremes and two (y)-extremes is the middle of some monotone triple: it has vertices on both sides in the first order and on both sides in the second. If neither an increasing nor decreasing triple were possible, every earlier and every later vertex would have to be strictly on the same vertical side, contradicting the second condition. Therefore
```
              g divides 2p_i  — for every nonextreme ear.
```
This exceptional set is geometrically determined, not an arbitrary set of size four. The same holds with any integer divisor (h) of (g).

If (g=1) or (2), the exhibited main-port menu is already good. One needs at most (3+⌊log_2(2P)⌋) detour differences to certify its gcd: begin with the three from a monotone triple, then append a difference strictly decreasing the positive gcd until it reaches (g). Thus using at most twice that number of actual extra ears suffices for the same small menu. In particular, five unit-price ears suffice. More generally, five odd prices and, for every odd prime (q ≤ P), five prices not divisible by (q), force (g ≤ 2). Otherwise at most four exceptional ears could account for the five prices contradicting (4 divides g) or (q divides g). This is a sufficient condition, not a characterization by unweighted multiplicity alone.

### Poor pairs have a single phase and complete modular congruence after pruning

If (g>2), or more generally if (h>1) divides (g), retain only good ears with (2p_i ≡ 0 mod h). At most four extreme ears are removed. For retained (i<j), the equation (D_{ij} ≡ 0) gives
```
        (x_j-p_j)-(x_i-p_i) ≡ |y_j-y_i| (mod h).
```
Write (u_i=x_i-p_i-y_i), (v_i=x_i-p_i+y_i) modulo (h). Every pair shares its (u)-coordinate or its (v)-coordinate. A set of pairs with this property lies on one common coordinate line: if two have different (u), they share (v), and every other member must share that (v) as well. Thus there is one sign (ε ∈ {-1,1}) and one phase (a) such that
```
                 x_i-p_i-ε y_i ≡ a (mod h)
```
for **all** retained ears. Further any pair whose second-rail order disagrees with (ε) has (2(y_j-y_i) ≡ 0 mod h). Put (d=h/gcd(h,2)). Such an inversion must be inside one residue class of (y mod d).

There is additional physical content: in the subgraph consisting only of these two rails and the retained ears, **all simple paths between the two original (A) ends have length congruent to the bare (A) price modulo (h)**. This covers arbitrary alternating paths, not only one (B) excursion. Proof:

* Reverse (B) if necessary (coordinate translation changes only (a)), so different residues occur in matching order. Divide the retained ear list along (A) into maximal consecutive runs of the same (y mod d). Their order along (B) is the same. Indeed an inversion is possible only at equal residues; if equal-residue sites have a different-residue site between them, the relative orders with that middle site preclude their inversion. Within a run the order need not be the same.
* Every boundary between consecutive runs gives a two-edge cut in the pure rail-and-retained-ear system, one rail edge from each of the gaps. The two (A) ends lie on opposite sides. A simple path between the ends crosses this cut an odd number of times, hence once forward. In fact every edge of both gaps is either unused or used in the forward direction: a gap has no internal ear contact. The (A) edges before the first and after the last retained ear are likewise used forward; the end portions of (B) are dead ends and cannot be used.
* On (A) use potential (x mod h), on (B) use (ε y+a mod h). A forward rail segment costs its potential difference. An ear has cost (p_i), equal to the potential difference in either direction because (2p_i=0 mod h). Inside a residue run, a backwards rail segment between retained contacts has twice its length divisible by (h): for (B) this follows from the common residue mod (d), for (A) from (x_i-p_i=ε y_i+a mod h) and (2p_i=0 mod h). Therefore its cost equals its potential difference as well. A simple terminal path decomposes into these rail segments and full ears. Telescope the differences to the original (A) endpoints.

The result holds with any extra rail edges or attachments **omitted**, not after reintroducing them. For a pair in which every ear satisfies the good condition for (g>1), the complete pure-ladder terminal-price difference gcd is exactly (g): the detour prices are included and every alternative is congruent. For (g=1) this equality is immediate. The deletion of the exceptional extreme ears is required for this proof; no congruence of the unpruned general ladder is asserted.

For many disjoint rich interval pairs (no reused interval and packed ears), the good branch gives independent actual menu supports of the same original interval endpoints, provided each alternate support on the other interval is reserved rather than used by a different required main passage. The poor branch does not give local increments but places all nonextreme ear endpoints in a single residue phase and orders the phase changes across the two rails. An absolute bound on the count of these congruent ladders in a true minimum host would still require control of lost incidences and private decorations. This is a precise local dichotomy for rich interval pairs, not a conclusion that the Pass 186 ear supply is always concentrated in such pairs or that every supplied ear yields a good menu.

A useful negative control: take an ordered ladder with every original edge subdivided into length three. The two rails and rung ears have (p_i=3), matching coordinates, and all detour gains six. Every cycle length is a multiple of three and thus nondyadic, even with arbitrarily many ears. This bare example has bivalent vertices and is not an actual minimum-degree-three host; it shows why an argument assuming the rich family alone forces gcd one or two cannot work.

`TwoRailPhaseMenus.js` checks 38,660 coordinate/price systems, including every five-ear permutation with every price assignment in [1,3], 2,000 forced congruent cases, 1,000 arbitrarily reordered within-residue group cases, and randomized others. All 490,505 detour formulas, 801,845 triple identities, 135,235 phase pair checks and 7,719 divisor controls pass; 3,017 poor cases, maximum four exceptions, always at extremes. Independently enumerate 54,363 complete simple terminal paths in 1,092 small systems after pruning; 1,091 all-good systems agree in exact full gcd, and the one nontrivial removed-extreme test agrees in congruence. The proof concerns weighted rail subdivisions exactly, not an arbitrary weighted-path surrogate.

## 3. Cubic carving-width-six finite frontier

Resumed the exact batch-count screen of Pass 186 with targets 4,8,16,32, retaining the preexisting 4,841 contextual retirements. First stage 24,353 → 24,566 states, cursor 3,242→3,418; 213 new states, 70,459 literal count audits, no mismatches. Second stage 24,566 → 24,982 states, cursor 3,418→3,601; 416 new states, 71,817 literal audits, no mismatches. Both stopped at time caps, with no empty completion; not closure.

Rebuilt the saturated contextual index at 24,982 and computed 4,973 verified retirement maps (368 not implied by raw unsaturated cover), cut3..6 counts 1/10/208/4,754. All 4,973 direct covers rechecked, and every permutation-composed replacement chain checked against its own surviving root; maximum chain length five, no cycles. Thus 20,009 physical representatives survive in this bank. Use these maps for the next continuation, retaining all literal reconstruction ancestors. This is finite target-language contextual dominance, not an unconditional identification of ordinary path spectra.

Replay with the Pass 186 batch implementation; start from CubicCarvingSix20735.json and all previous deltas through CubicCarvingSix24353Delta.json, then append CubicCarvingSix24566Delta.json and CubicCarvingSix24982Delta.json in sequence, replacing stats at each stage. CubicSixRetire24982.json records the full new retirement map. Pass187Results.json gives the exact control and closure receipts. General width-six remains at 53,221. Unrestricted problem remains open.
