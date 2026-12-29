# Pass 419 — genuine circumference-nine and ten exclusions by repair-directed finite search

29 December 2026 UTC. Written proof with exact finite verifier. This closes the genuine active-octagon exceptions at logical circumference nine and ten, and introduces a smaller, complete repair-directed search. It also sharpens the repeated three-edge bundle bound and gives an explicit finite order bound for the local circumference-nine side. The unrestricted problem remains open.

## 1. Repair-directed enumeration, without an assumed order cutoff

Use the precise armed leaf-block hypotheses in [Pass 417](Pass-417.md): actual simple 2-connected logical block B containing a K4 subdivision, each slot bare or admitting a true interval [l,2l+1], all bivalent sites but possibly one armed, every internal simple circuit and every distinct armed-pair path plus its arms avoiding physical powers of two. No logical four-cycle. Logical octagons are allowed at this topology stage.

The starting subdivisions are all positive integral branch-length assignments on K4 whose seven cycles have lengths at most nine and not four. There are only 7^6 assignments, since each branch belongs to some triangle of that subdivision. Enumerating and quotienting by the four branch labels leaves 304 labeled survivors and 26 length-vector representatives. Any B in question contains one of these actual subdivisions.

Keep the ear test and frozen-bivalent pruning from Passes 417–418: a simple ear addition must be consistent with all old path lengths plus its new length, avoiding logical four and staying within circumference nine. Old paths of length at most nine are enumerated, so the test is a necessary overapproximation for permissible ears. A currently bivalent site with no allowable ear starting there must stay bivalent in any extension. In a 2-connected supergraph, any added incidence at an old vertex either is a chord or starts an ear through an outside component attaching elsewhere to the current graph.

Here is the new search rule, eliminating the need to explore **every** arbitrary ear at each partial graph Q.

Let V_2 be the current bivalent sites, F the frozen ones. For any proposed subset S of V_2, run the necessary price test assuming the sites of S are armed, allowing one arbitrary exception within S. If this test rejects, then in **every permissible supergraph of Q**, some site of S must gain degree: otherwise all these sites are actual bivalents and at most one is unarmed, contradicting the rejection. The test uses only circuits and armed paths in Q with actual weak slots, so the supergraph cannot invalidate their price conditions.

First test F. A rejection there kills the whole branch. Next test V_2 (or reject it directly when its distance-two conflict graph has no vertex covering every conflict). If this final-block test survives, report a remaining candidate, not a solved case. Otherwise construct a small necessary repair set: start with S=V_2, and greedily try removing each nonfrozen site. Keep a removal only if the same necessary price test still rejects the reduced S. This leaves a rejected set containing F. Every permissible extension must repair at least one member of S−F.

**Branch only on allowable ears incident with one of the sites of S−F.** This is complete: in any actual permissible extension B, some such site gains degree, hence has an added incidence that starts a genuine new ear in B. It is immaterial whether some other unrelated ear would normally be added first; the current Q and that new ear are actual subgraphs of B. At each recursive state the same argument applies. If an actual finite B existed, it could always choose one of the enumerated repair ears until either Q equals B or the final-block price test retains a candidate. A strict ear adds an edge, so this path through the finite B cannot go on forever. The greedy choice of S need not be minimal and the necessary price test need not be sufficient. The rule never discards a branch solely because a site remains bivalent at an intermediate stage.

Deduplication is the exact canonical length-multigraph key of Pass 418 (collapse degree-two chains, refine vertex classes, then enumerate permutations within the classes and encode every length multiplicity; use labeled fallback when too large). Equality of full keys implies logical graph isomorphism. Price variables are not identified by coarse refinement. The search uses a guard against excessive order and a cap on visited states; they flag incompleteness rather than prove a contradiction. The circumference-nine stack actually empties well before either guard.

## 2. Modular screens for every template, not only octagons

Consider a real tested circuit or armed-pair path of r logical slots, of which k are active and b=r−k are bare. The total interval is
\[
     [L+b,\;2L+k+b],\qquad L=\sum_{i\text{ active}}l_i.
\]
If k=0 test the exact bare price. Otherwise an avoiding interval with preceding dyadic D and lower D+j requires
\[
          1\le j\le\left\lfloor\frac{b-k-1}{2}\right\rfloor,
          \qquad L=D+j-b .
\]
The logical lower is at least r. Therefore D is divisible by \(m=2^{\lfloor\log_2 r\rfloor}\) (when r is a power, equality of the lower with that power is already disallowed). For the short test templates we can use \(m\) capped at eight. This gives the necessary modular constraint
\[
       \sum_{i\text{ active}} l_i\equiv j-b\pmod m
       \quad\text{for at least one permitted }j.                       \tag{1}
\]
It is valid for wildly different preceding dyadics in different templates, because only residues are compared on the **same** physical slot identities. For r=5 with exactly one active, its lower price is 1 mod 4; for r=6 with one active it is 0 mod 4. This generalizes the octagon rules of Pass 418.

For a proposed bare/active assignment, the new verifier retains the earlier individual signed tests, merged intervals of identical active subsets, exact octagon subset phase tests, and the octagon bipartition constraint. Additionally assign each active variable a domain of residues mod eight. Each (1) determines the permitted residues of the sum of its variables, by lifting the residue condition from m to eight. Iterate generalized arc consistency:
- For a given template compute every attainable sum residue from the current domains by finite addition mod eight.
- If it misses the permitted set, reject.
- For each variable in the template, keep just those residues for which some sum of the other current domains can reach one of the permitted residues. Repeat while any domain decreases.

Prefix and suffix mod-eight sums make these tests straightforward finite set operations. Empty domain means no actual possible prices. No consistent residue assignment is considered a proof of feasibility. We can also apply all these necessary tests to any partially assigned state, using solely the templates already completely assigned. Unassigned slots are **omitted along with their templates**, not considered bare.

The binary assignment search uses the necessary active-count inequalities per template before these modular/merged-interval tests. If r is itself a dyadic of size at least four, at least one slot must be active; for r≥3 at most floor((r−3)/2) may be active. These follow directly from the signed interval test. All remaining choices are branched explicitly.

## 3. Stronger repeated-three-edge-bundle bound

We strengthen the circumference-eight/nine bundle bounds of Pass 418 (13/39) to **11/20**. The proof also justifies the additional topology pruning rule in the current verifier.

Retain the notation of [Pass 418 §2](Pass-418.md#2-a-new-non-asymptotic-restriction-on-repeated-length-three-paths). Suppose Q consists of m≥4 internally disjoint logical three-edge paths a-u_i-v_i-b with common poles. Every pair forms a logical six-cycle, hence at most one active edge can occur in their union (if at least two, signed cost is at most two). Consequently in the entire bundle at most one path is nonbare, and it contains at most one active edge. Call that path exceptional if it exists.

The repair construction and witness counts in Pass 418 apply unchanged. At most three original paths can lack a non-opposite-chord repair in the actual armed block. Choose one repair witness per remaining original path, producing a 4/5-slot a,b passage at circumference eight, or 4/5/6-slot passage at nine. A witness uses at most two original paths and one outside component of Q, and intersects at most five of the chosen witnesses counting itself at circumference eight, or twelve at nine. Every original path occurs in at most three witnesses at eight, or five at nine. Discard the witnesses touching the exceptional nonbare original path. The loss is at most three or five respectively.

All remaining witnesses use **entirely bare original paths** as their base. The following stronger restrictions hold.

* A witness whose length is five can only arise from a four-edge ear from u_i to its opposite pole b (or reflected), together with a-u_i. That ear plus the old bare two-edge u_i,v_i,b passage makes a six-slot cycle, so the ear has at most one active slot. If it is all bare, the five-witness plus a spare bare three-path is a forbidden bare octagon. If one active x, the six-cycle requires x≡0 mod4 by (1), while the octagon with a spare bare three-path requires x≡2 or 3 mod8. Contradiction. A spare bare path exists since m≥4 and at most one is exceptional. Neither template shares extra interior with that spare path. Thus **no retained five-witness** survives.
* A four-witness from a same-side chord is all bare, since the chord forms a triangle with the common pole. A four-witness from a two-edge ear replacing an existing bundle edge is likewise bare, by the triangle test. The other four-witness types are a three-edge ear to the opposite pole or (at circumference nine) a two-edge ear to an opposite-side site of a different original path. In either case the ear and the existing short bare passage form a logical five-cycle. There can be at most one active slot on that ear, and its lower x must satisfy x≡1 mod4 by (1). Thus every retained four-witness is bare or singly active with lower congruent to one modulo four.
* Two internally disjoint retained four-witnesses are impossible by their octagon: if both bare it is physical eight; if one active its residue must be 2 or 3 modulo eight, incompatible with x≡1 mod4; if both active their sum must be 3 modulo eight, incompatible with sum≡2 modulo four.

At circumference eight all retained witnesses therefore have length four and every two intersect off their poles. At nine they may also have length six, but a six-witness cannot be disjoint from any other length at least four because their union would exceed circumference nine. Hence, if nonempty, the retained witness family is pairwise intersecting at both cutoffs. Choose any one witness. It meets every retained witness, so their counts are at most five and twelve respectively by the prior witness-intersection counts. Add the exceptional-path losses and at most three unrepaired:
\[
                         m\le5+3+3=11\quad(C=8),
             \qquad m\le12+5+3=20\quad(C=9).
\]
The case m<4 is automatic. This argument uses the actual chosen intervals and does not require those three-edge paths to be induced or their interior sites to stay bivalent. It strengthens the current search's short-bundle topology pruning safely.

## 4. An explicit finite local order ceiling through nine

There is also an independent numerical consequence of the bundle bound for arbitrary 2-connected B with the stated armed tests and circumference at most C∈{8,9}. This is a ceiling for this **local block class**, not for the original problem.

Fix any vertex v. Since B is 2-connected, B−v is connected. Choose a spanning tree of B−v and take its minimal subtree T spanning all neighbors of v. Every T leaf belongs to N_B(v). Any two such leaves close a real logical circuit through v, so the diameter of T is at most C−2.

For any vertex w of T, choose in each branch of T−w a leaf of T there. The branch path from w to that leaf followed by its edge to v is an actual logical v,w path. These are pairwise internally disjoint. Those of length two number at most one (two give a four-cycle); those of length three at most eleven for C=8 and twenty for C=9 by §3; those of length four at most two by Pass 418's three-four-path exclusion; any of length at least five at most one by circumference. Thus the maximum degree of T is at most 15 or 24 respectively.

Every vertex of T has at most one neighbor in N_B(v), since two make a square through v. At circumference eight T has diameter at most six, so choose a center with every T site of depth at most three. For every root branch choose its furthest leaf (it is in N_B(v)); the resulting v-center paths constrain the number of branches with depth two to at most eleven, those with depth three to at most two. At any level-one vertex in a depth-three branch, at most eleven of its child subbranches can reach depth three: the paths from that level-one vertex through one furthest mark in each such subbranch to v have length three and disjoint interiors. Count neighbors of v at each depth:
- center at most one;
- depth one at most one by the square exclusion;
- depth two at most 11+2=13, one mark per relevant level-one parent;
- depth three at most 2·11=22, one mark per relevant level-two parent.

Hence deg_B(v)≤37. At circumference nine a diameter-seven T can be split at its center edge into two trees of rooted depth at most three; if diameter≤6 use a single center. Repeat the same marking count separately in each half (its furthest leaves, unless the half is a singleton, are genuine T leaves); per half the bound is 1+1+22+40=64, so deg_B(v)≤128. For a singleton half the count is trivially within that bound.

Every two vertices in a 2-connected graph lie on a common simple circuit, so B itself has diameter at most floor(C/2), at most four. Elementary breadth-first counting then gives
\[
\begin{array}{c|r|r}
C & \Delta(B) & |B|\text{ upper bound}\\ \hline
8 & 37 & 1,775,594\\
9 & 128 & 264,273,921
\end{array}
\]
via \(1+\Delta(1+(\Delta-1)+(\Delta-1)^2+(\Delta-1)^3)\). These numerical bounds on the local leaf sides require no received price cap and no assumption on their initial order. They are independent of the much smaller actual search traversal below. They do not bound the order of arbitrary opened atoms with larger circumference.

## 5. Completed finite certificates at genuine circumference nine and ten

[Verifier](Pass419Control.js) and [receipt](Pass419Control.json). It uses the repair-directed rule §1, residue constraints §2, the strengthened bundle restriction §3, the earlier frozen-bivalent and four-restricted-three-path rules, plus a greedy topology screen for three internally disjoint four-edge paths. That greedy screen only rejects on actual exhibited paths; failing to find them has no mathematical implication. For the three-edge bundle cap it likewise uses only positively exhibited mutually disjoint paths. The receipt records all starting branch-weight representatives and traversal counts:

- 117,649 K4 length assignments, 304 survivors, 26 isomorphism classes.
- 164 topology states; 21 frozen conflict prunes, 17 group/topology prunes, 88 symbolic partial-price prunes.
- 38 repair cores, maximum size four, total size 76 over these cores.
- 2,024 complete price assignments, 1,459 partial modular/signed checks (9,766 DPLL states). The interval and modular screens also eliminate earlier branches during propagation.
- Largest visited topology order 14. Remaining stack 0. No final survivor, overflow, or cap.
- 200,000 independent test fixtures for general residue implication (1), including the 256 avoiding intervals. No counterexample.

This is a **complete necessary-state traversal**, not a cutoff in the order of B and not a finite search over a bounded range of actual slot prices. All pruning rules exclude only configurations that cannot occur in a valid B. A surviving state would have been reported, not declared feasible or excluded by an arbitrary maximum size. The finite exact checks are written/JavaScript, not a new Lean replay.

The same repair-directed enumeration also completes at circumference ten, **with both numerical three-edge bundle limits disabled** (the independent no-three-four-edge-path and the general restricted-ear pruning remain sound at ten). [Verifier](Pass419CircumferenceTenControl.js) and [receipt](Pass419CircumferenceTenControl.json): 262,144 K4 branch assignments, 853 survivors, 66 representatives, 1,954 topology states; 229 frozen prunes, 236 group/topology prunes, 1,168 symbolic price prunes; 321 repair cores of maximum size four, total size 737; 128,815 complete assignments, 83,988 partial tests, 463,206 DPLL states. Largest visited topology order 22. No final survivor and empty remaining stack. Actual logical octagons remain in this enumeration. The order bound for C=9 is not used for C=10.

Therefore the genuine active-octagon exceptions at logical circumference nine and ten are closed. With [Mabel's prior patch-enlargement limiting inputs](https://github.com/EvanDashRust/Conjecture-Killers/blob/431c4edf0f9dc1fc10ef8372031bdcc284381cd1/Research/Erdos64/work/astra63/weak_all_pairs.md#where-enlargement-can-fail), take b=11: the exceptional finite leaf-block pattern would have circumference less than eleven, and such a K4-containing armed block has just been excluded. This forces linearly many bounded all-pairs adjustable patches with **logical circumference at least eleven**. The constants in that limiting packing theorem remain unevaluated. The small-patch supply is enriched, not transformed into a bound on the number or arrangement of patches.

The unrestricted counterexample ceiling and the proof of Erdős 64 remain open. The repair-directed search can now address larger finite sides, but no length-three bundle count beyond circumference nine was presumed, and no completion beyond circumference ten is asserted.
