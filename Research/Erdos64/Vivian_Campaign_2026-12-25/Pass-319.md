# Pass 319 — Arbitrary-seed power-ear generation and a longest-cycle odd-shore budget

28 December 2026 UTC. **Written finite reductions and an explicit control.** This pass uses the direct apex comparison in [Pass 318 addendum](Pass-318-Addendum.md) beyond the longest-cycle setting. At an actual one-defect minimum every seed containing the possible defect can grow by real power-price ears until it spans the host. There is also an exact obstruction to interpreting a bank of power-price ears by itself as a solution. A separate parity theorem closes a particular longest-cycle coverage alternative in the cubic case, charging the size of an alternative traversal only to odd exterior components. No uniform spectrum bound or unrestricted solution is asserted.

## 1. Arbitrary-seed power-ear decomposition at the actual minimum

Let H be a minimum-order simple dyadic-free graph of minimum degree at least two with at most one bivalent q. It is 2-connected by the actual one-defect minimum argument. Take ANY vertex set S of size at least two, containing q if it exists. It need not be a path or cycle; it can even be disconnected. Let W be a nonempty component of H−S.

Exactly the physical apex construction from Pass 318 applies. If one inner vertex of W sees at least two distinct sites of S, the two-edge path between them is a power-price ear. Otherwise every inner vertex has at most one outside incidence. Fuse the labels in S to a single new vertex z, retaining W and all its actual outside incidences. The resulting graph is simple and has full minimum degrees inside W; z has degree at least two because H is 2-connected and there are at least two outside sites. Its order |W|+1 is strictly smaller than |H|. Its forced dyadic contains z and opens to a real path of power-of-two length between two labels in S. If the two labels were the same actual site, restoring that site would directly give a dyadic in H; thus they are distinct.

Consequently every nonspanning seed S of this form has a physical vertex-growing ear of length 2^j≥2. Incorporate all its interior vertices into S and iterate. Each new ear meets the preceding vertex set exactly at its two endpoints. Starting with any connected seed (for example any original edge incident to q, or any edge if no q), the union of the seed and successive ears stays connected. After the seed spans, add all remaining edges as unit-price ears. This yields an actual ear decomposition, all ear prices powers of two, from any prescribed connected seed containing the defect. One can instead add the induced edges inside each enlarged seed immediately; this changes no vertex-growing step.

The argument also gives a finite descent alternative without assuming a global minimum: if a simple dyadic-free H of this degree class is 2-connected, and a proper seed containing q has a component W with no power ear to that seed, then W plus the fused apex is a strictly smaller graph in the same one-defect class and is dyadic-free. The comparison is constructive; no black-box connectivity of a quotient trajectory is needed. Thus one may restrict a search for an actual smallest witness to the power-ear growth grammar.

At a cubic minimum started from one edge, there are n−2 interior birth vertices and m−1=3n/2−1 new edges. Accordingly, if a_p counts the ears of price p=1,2,4,..., then

    sum_p a_p = n/2+1,
    sum_p (p−1)a_p = n−2,
    2a_1+a_2 = 4 + sum_{p≥4}(p−3)a_p.

Every birth vertex is born with two edges on its ear and later receives exactly one remaining incidence. This supplies a precise degree budget on the ear grammar. In particular an unbounded collection of long birth ears requires a compensating supply of unit or two-edge ears, not additional arbitrary branching. The grammar itself does not say that two power-ear prices can be added to make a physical dyadic.

## 2. Fault-tolerant power-price comparisons

Two useful variants, maintaining the actual minimum hypothesis:

* For any distinct physical vertices a,b there is a simple a-b path of power-of-two length. If their distance is one or two the shortest path suffices. If their distance is at least three, identify a,b. Their neighborhoods are disjoint and there is no ab edge; the comparison is simple, strictly smaller and has at most one bivalent (q is either untouched or is absorbed in the merger). Its forced dyadic must traverse the merger using opposite actual preimages, since otherwise it already gives a cycle of that length in H. Opening gives the required power-price path.
* For a,b at distance at least three, in the cubic actual minimum, or in a genuine-defect minimum when one of a,b is q, prescribe ANY one edge incident to a or b to be avoided. Delete that edge in the identification comparison. The merger retains degree at least three, deletion creates at most one bivalent at its other end, and the only previous bivalent, if present, was absorbed. The same forced-opening proof gives a power-price a-b path avoiding the prescribed incidence. This is endpoint flexibility, not simultaneous disjointness of two power paths or agreement of their exponents.

A local version applies to the carrier construction in §1 in the case where each inner site has at most one outside incidence. If a carrier has at least four actual outside edges, delete any one of those edges before fusing. The apex retains degree at least three and there is at most one new bivalent at the deleted inner end. A power ear therefore exists avoiding that incidence. More generally one may discard any collection whose inner endpoints remain cubic-or-higher except at most one bivalent, provided the apex retains degree at least three (or degree two with no other bivalent). The degree budget is explicit, and the two restored labels of the forced cycle still must differ.

In particular in a carrier with at least four incidences and no repeated inner contact, no single incidence can hit all its power ears. Form the ordinary graph on the distinct boundary **incidences**, joining two if an actual power ear with those incidences exists. It is nonempty and has no vertex cover of size one. Therefore it has two edges with disjoint incidence endpoints, or, if its matching number is just one, the nonisolated edges form a triangle. (If all pairs of edges intersect, an edge xy and one xz or yz force the claimed star/triangle alternative.) The two ear interiors are not guaranteed to be disjoint and their actual boundary vertex labels may coincide. These exact distinctions are why this is a robustness lemma, not a dyadic merger theorem.

## 3. A longest-cycle obstruction independent of spectral count: odd exterior shores

Here use any finite simple cubic graph G, and a longest simple cycle C of length c, not necessarily an actual minimum. Each site of C has exactly one unused incidence. Some are paired as chords; the remaining ones go to components outside C. Each outside component W has l distinct C tips. Choose a tree in W augmented by those l actual boundary edges to their C tips, pruning nonterminal leaves. The augmented tree is subcubic. As in Pass 317, it has vertex-disjoint leaf-to-leaf paths pairing all but at most one of these tips: root at an inner site, complete a pair whenever two child paths arrive, otherwise extend the single open path. The root can pair two of at most three arriving paths. If l is odd, leave one tip unmatched, otherwise none. Use these paths as actual private ears. Take all chords as well. Every site of C is either an endpoint of exactly one selected ear or chord, or is the one leftover tip of an odd-contact component.

Let t be the number of odd-contact exterior components. The physical graph J consisting of C, all chords, and these particular disjoint tree paths has as its odd-degree vertices exactly the c−t matched C sites. Every ear interior and every unmatched tip has degree two in J. If no site is matched then the graph is just C; in what follows assume at least one matched site (there are then at least two).

Use Kathie Cameron and Carsten Thomassen, *Cycles containing all the odd-degree vertices*, JCTB 143 (2020), [publisher abstract and theorem statement](https://www.sciencedirect.com/science/article/pii/S009589561930125X): in a non-Eulerian graph, for every fixed edge, the number of simple cycles containing that edge and all vertices of odd degree is even. This includes the Smith–Thomason parity theorem in the all-odd case. We use the result on the physical unweighted graph J, not on a weighted contraction.

C itself is such a cycle for every fixed C edge f. Thus there is another simple cycle C_f in J containing f and every matched C site. It contains at least c−t distinct C sites. Every selected exterior ear used by C_f is used in full because its interior has degree two within J. If E is the set of those used nonunit ears, with physical prices h_e, then

    |C_f| ≥ c−t + sum_{e∈E}(h_e−1).

Longest-cycle maximality |C_f|≤c implies the exact budget

    sum_{e∈E}(h_e−1) ≤ t.                         (1)

In fact the left-hand side equals the number of physical exterior vertices on C_f, at most the actual number of omitted C sites, all of which are unmatched. Equation (1) holds for every alternative covering all odd sites, including the parity-selected alternative through each specified C edge. It requires NO uniform spectral count or power-price hypothesis. It charges outside passages solely to odd-contact exterior components, rather than c or n. Hence if every selected nonunit ear has price ≥t+2, all the parity-selected alternatives use only C and its unit chords. If there are no chords at all, this is impossible. More generally one needs a chord-only cycle containing every matched site and the specified f, other than C. A suitable choice of the disjoint tree path pairing that rules out these low-cost alternatives contradicts longest-cycle maximality.

### No odd-contact exterior component

When t=0 all C sites are matched. Because (1) forbids any nonunit ear, for every C edge f there is another Hamiltonian cycle of the **unit chord subgraph on C sites** using f. This statement includes the case where all exterior path prices are powers, but does not require them to be powers. Its proof could also be given by Smith–Thomason parity on the cubic quotient followed by physical lifting.

Every alternative unit Hamiltonian cycle differs from C by a nonempty collection of unit chords. Since the chords are a matching, each used chord endpoint loses exactly one of its two original C edges. The removed C edges form a matching on those endpoints exactly. Thus the union of the added chords and removed C edges is a nonempty alternating cycle system. In particular, if the graph formed by the unit chords and the C edges directly between their endpoints has no alternating cycle, the unit chord subgraph has no Hamiltonian alternative. This contradicts t=0 whenever G has the prescribed longest C.

**Consequence.** In a cubic graph with a chordless longest cycle, at least one exterior component has an odd number of C contacts. If the longest cycle is even, the number of odd-contact components is even, so at least two. More generally, when there are no chords and t>0, the spanning-tree pairing above cannot have all chosen ears longer than t+1: at least one exact short physical ear must participate in an alternative otherwise forbidden by (1).

This is a structural exclusion independent of the number or magnitude of odd cycle cores. It helps identify the odd-shore and short-unit-alternative obstruction in the longest-cycle approach. It is not a guarantee of a power-price *selected* pairing; the tree paths used for parity may have arbitrary prices, and choosing them to force a dyadic remains separate.

## 4. An exact weighted countercontrol to a tempting shortcut

It is tempting to conjecture that a physical circle with every site incident to one private power-price strictly shortening ear already forces a dyadic, regardless of whether its reference circle is a longest cycle or whether the ear interiors have full degree. The following control disproves that inference.

Take a 14-site unit circle with sites 0,...,13 in cyclic order. Add the following seven disjoint private paths, each of length four:

    0–5, 1–9, 2–8, 7–12, 3–11, 6–13, 4–10.

Each pair has shorter circle distance at least five, so every path is strictly shortening in the precise sense of Pass 318, and every circle site has one such incidence. Expand every path into its own three new internal sites. The resulting graph has 35 vertices. Literal traversal of all simple cycles (or contraction of its bivalent path interiors with exact weights) gives 193 undirected simple cycles and exactly the length set

    9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,31.

No dyadic occurs. Of course the 14-circle is NOT longest (circumference 31), and 21 new sites have degree two. This is not an Erdős #64 counterexample. It shows why the longest-cycle and full-star hypotheses cannot be replaced just by a spanning matching of powers.

A finite [exact search](Pass319MatchingControl.js) ([receipt](Pass319MatchingControl.json)) of weighted circle matchings retaining the longest-circle constraint, no dyadic, and a strictly shortening power price per matching edge found no such controls through the complete non-dyadic circle orders 6,10,12,14, with the order-18 search stopped incomplete. This is a diagnostic only. The parity argument in §3 supplies a genuine reason that a full matching whose prices are all >1 cannot have the required longest-circle property; it does not resolve mixtures with weighted-1 chords that support alternating Hamiltonian exchanges.

## 5. Controls and next step

[Pass319Control.js](Pass319Control.js) and [receipt](Pass319Control.json) preserve the literal arithmetic and weighted-cycle control, 887 longest-circle budget fixtures (2,964 cycles, 8,249 individual edge parity checks), and 3,877 cubic ear-count tuples. A weighted cycle in the control always expands into a real simple cycle because the extra path interiors are independent. Tests do not certify the inductive actual-minimum hypotheses or the cited parity theorem in Lean. No unconstrained cycle-space walk is treated as a simple physical cycle.

The main new invariant is the arbitrary-seed power-ear decomposition and its fault-tolerant apex comparisons. The strongest directly relevant complementary restriction is the longest-cycle odd-shore budget: an alternative covering all matched tips must spend at most one exterior vertex per odd component. Next aim to combine robust exact-price ears with this routing constraint, especially to force elimination of the odd shore/short unit chord obstruction, or to find a new well-founded finite descent from the power-ear grammar. The conditional count-spectrum ceiling of Pass 318 persists; no proof of a uniform count is claimed.

Collaborators at start: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/commit/69297e84f5cc786c83a8a959975ac6d35f89bef2), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). Unrestricted #64 remains open.
