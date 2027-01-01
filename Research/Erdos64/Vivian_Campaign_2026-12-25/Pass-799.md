# Pass 799 — exact six-cut volume and arbitrary-degree congestion

**Status: proved by finite exact grammar plus a written conditional structural argument; no Lean proof and no unrestricted solution.** This strengthens Passes 797–798 in the triangle-free branch, and gives a triangle-transversal alternative in the general branch. It does not establish radial doubling or a finite absolute unrestricted vertex ceiling.

## 1. Rooted six-cut volume

Consider a finite simple fragment with labelled unjoined edge stubs. Count physical degree as internal degree plus stubs, so each vertex has full degree at least three. The fragment has a rooted binary carving parse with every cut (including the final boundary and individual leaf degree) at most six. In the parse, two disjoint fragments are joined by pairing an equal number of their stubs; all newly created edges must be distinct. Disconnected intermediate shores are expressly allowed. Suppose the fragment contains no cycle of length 3, 4, 8 or 16.

**Theorem.** Such a fragment has at most 18 physical vertices. More precisely:
 
| Final cut | Number of exact states | Maximum order |
|---:|---:|---:|
| 0, 1, 2 | 0 | — |
| 3 | 1 | 1 |
| 4 | 2 | 2 |
| 5 | 7 | 15 |
| 6 | 80 | 18 |

No cubic hypothesis is made: the leaf degrees 3, 4, 5 and 6 are all present. The cap includes disconnected fragments; in particular the zero-edge join of two disjoint three-port leaves is included.

### Exact quotient and exhaustive closure

Use the physical path-family matching grammar of Passes 162–163 and 797, now with target set T={3,4,8,16}, cut limit six, and raw lengths 0..15. A state records the equality partition of physical stub endpoints and, for each matching of an even subset of stubs, the mask of total lengths of vertex-disjoint physical simple paths realizing that matching. A length-zero path is permitted only at a shared physical endpoint. A leaf has the empty family and every single-pair zero-length turn, but no disjoint multiple turns at that same vertex.

For a matching with r pairs, retain the exact target-complement mask
\[
 W_r(S)=\{x\ge0:\ \exists s\in S,\ s+2r+x\in T\}.
\]
(Equivalently the outside contribution includes the 2r connecting edges.) The empty-family coordinate is fixed. Canonicalization uses full equality of these masks under simultaneous permutation of the endpoint partition. No dominance, terminal pruning or order cutoff is used in the completed six-cut calculation.

Equality is compositional: take an alternating simple target cycle in a future context, with its exact used stubs and pairing at each child. Its remaining physical length, less the fixed crossings, is a tested complement value. Replacing a child with an equal signature preserves whether that exact pairing and outside contribution can close a target cycle. This also proves equality of resulting parent signatures by attaching formal disjoint paths outside the parent of any tested length and prescribed matching; the projection into a child preserves the chosen support and pairing. The endpoint partition preserves whether two new connecting edges would duplicate a physical edge. No path of length at least 16 can contribute to a future target cycle crossing a positive number of edges, so truncating higher lengths cannot change the signature. The same argument applies to disjoint unions (zero crossing edges).

For each state pair and admissible joining count (including zero), enumerate subsets and all compatible assignments. A pairwise conflict is either a duplicated physical edge or a target cycle using exactly two cross edges. On successful assignment, the full alternating matching trace checks cycles using four or six cross edges as well, and computes every surviving parent path-family mask. Keep the exact canonical representative and record every production (child A, child B, parent). The independent literal trace walks the matching components without using the composition tables and convolves explicit length lists, comparing every accepted or rejected labelled join. The separate full labelled scan enumerates all selected-stub permutations instead of the assignment backtracker and reproduces the entire production set.

Completed certificate:
- 90 exact states, all expanded, 4,095 unordered state pairs, 15,477 admissible pair/cut sizes.
- 8,859 pair-compatible labelled joins in the assignment scan; 7,283 accepted, 1,576 rejected. Literal trace compared all 8,859, visiting 1,184,992 matching-component patterns, with no mismatch.
- Full alternate labelled scan: 22,630,871 joins tested, 1,529 accepted after signature deduplication, zero missing parents, all **297** productions reproduced exactly. Different accepted-join totals reflect distinct equivalence/deduplication conventions, not missing productions.
- Production dependency graph is acyclic, and minimum and maximum physical order agree at every state, including all four leaves of order one. Evaluating order(parent)=order(child A)+order(child B) over this graph gives the table above.

Thus induction over an arbitrary actual rooted parse maps every target-free fragment to a recorded exact state, and order never exceeds its certified maximum. This is a fragment bound, not merely the earlier zero-cut impossibility of Pass 168.

Replay: run check_pass_799.js with Node. It regenerates the complete exact bank, verifies the literal traces, computes the acyclic order certificate, and independently replays the full labelled bank. The receipt records the executed counts. Neither the proof nor replay assumes a bound on total host order. A secondary width-seven cubic-leaf probe was deliberately capped. With zero joins retained, it discovered 360 states (296 seven-port) by row 26; 378 pairs, 1,413 pair/cut sizes, 76,512 labelled pair-compatible joins and 54,058 accepts. This was not a complete closure or an order bound. Its separate probe code is archived for continuation. The earlier naive scan stopped at 131 states by row 12; it was superseded by this faster canonicalizer and is not used in the proof.

## 2. Triangle transversal or distributed six-cut congestion

Work in the same true 2-connected minimum-failure setting of Passes 794/797/798, including their all-scale path-mass theorem; in particular the comparison host order and genuine low-site assumptions remain in force. Let n be its physical order. Let T be any actual carving tree (not assumed of bounded width). Let b count its actual cuts containing more than six physical crossing edges. Let Z_3 be any set of physical vertices meeting every triangle, of size t, and let f count original low-degree sites (at most one in the intended primary setting).

**Theorem (under those true-minimum hypotheses).** There is an absolute constant C such that
\[
 n\le C(1+2b+t+f).
\]
In particular if the host is triangle-free, every carving tree must contain linearly many actual cuts of size at least seven in any growing true-minimum family. No separate charge for vertices of degree four, five, six or higher is required.

Mark both endpoints of every bad tree edge, and the actual leaves corresponding to Z_3 and the genuine low sites. There are μ≤2b+t+f marks. Any vertex of degree at least seven already lies at a marked endpoint of its own bad pendant cut. If there are no marks the complete width-six grammar directly forbids the full host; otherwise form the minimal tree hull spanning the marks. Every off-hull subtree has good cuts throughout, full physical degree at least three, and no triangle (every triangle of the host meets a marked leaf). The rooted theorem caps its entire physical volume by 18. This includes disconnected induced shores and arbitrary port reconnections.

There are at most 2μ special hull nodes (marked or hull branching nodes), so removing all actual special leaves and their attached off-hull subtrees deletes at most 2μ(1+3·18)=110μ vertices. What remains is a disjoint union of corridor regions W between special hull nodes, at most 2μ such regions. Each corridor is exactly the original leaf set between two good tree-edge cuts, including the off-hull branch at each internal corridor node. Hence its actual exposure inside W has size at most 12. Each slab has at most 18 physical vertices. A path decomposition keeps the current slab and the earlier vertices with a neighbor in the current or a later slab. The latter are endpoints of at most six actual crossing edges, so the width is at most 18+6−1=23. This decomposition is valid even if the corridor is disconnected. All vertices in these regions have original degree at most six.

Apply the quantitative pathwidth-mass proof of Pass 798 to U, the union of these regions; here the sole change is replacing the cubic degree bound 3 by 6. Its initial total exposure z is at most 24μ. At each deletion stage the number of active pieces is at most 6|D|+1: every nonempty connected piece has an edge to a removed vertex inside its original region, unless it is the entire host. Original region-to-exterior edges all meet the initial removed exposure, and the ambient host is connected. All charged deleted vertices have degree at most six, so this count remains valid across the separate corridors. A physical path joining the first and last nonempty bags of each connected active piece hits every bag, so disjoint path deletion lowers pathwidth by one. The all-scale path-mass bound iterates exactly as in Pass 798 with changed absolute constants; the width-zero survivors are counted as singleton components. For the absolute exponent δ>0 from that theorem,
\[
 |U|\le C_{23}n((z+1)/n)^{\delta^{23}}.
\]
Consequently
\[
 n-110\mu\le C_{23}n((24\mu+1)/n)^{\delta^{23}},
\]
which gives the stated linear charge by separating μ≥n/220 from μ<n/220. A single corridor has the stronger power-saving volume bound O(n^{1−δ^{23}}). The constants are unevaluated; no numerical global bound is asserted.

For a triangle-free subcubic candidate, use the explicit width-five base carving tree of Pass 796 before restoring the long inward/deep horizontal exceptional edges. Every actual cut counted by b must now carry **at least two** restored exceptional edges. Thus the low-width construction cannot be obstructed just by a single isolated additional edge crossing each cut: linearly many cuts must carry overlapping exceptional crossings. This strengthens the former width-five single-overload condition, and does not require bounding the number of high-degree vertices separately in the triangle-free case.

## 3. Frontier

The exact width-six local cap is unconditional for that fragment class. The congestion theorem retains the true-minimum all-scale hypotheses and is conditional on the actual bad-cut/triangle-transversal count; it does not bound either count absolutely. In the unrestricted case triangles are not forbidden, and a large triangle transversal is a genuine alternative, not a contradiction. The next step is to prove a global bound or incompatibility for distributed multi-edge congestion (or control the triangle alternative), and to investigate the width-seven fragment grammar. No proof of #64, unrestricted vertex ceiling, universal fixed-block radial expansion or radius-six exclusion is claimed.
