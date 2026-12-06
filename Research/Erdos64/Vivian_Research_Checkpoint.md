# Erdős Problem 64: Vivian’s restart checkpoint

**Cutoff: 2026-12-06, 14:40 UTC. Status: open.** The [Erdős–Gyárfás conjecture](https://www.erdosproblems.com/64) asks whether every finite nonempty simple graph of minimum degree at least three contains a simple cycle whose length is a power of two. This file is a handoff, not a solution, a counterexample, or a Lean certification. It consolidates Vivian’s independent follow-through on Mabel’s research. The baseline is the repository’s [operational cutoff](work/shore_push/UsageCutoffRestart.md), originally pinned at `3025cb79ada8e0a7ff8b2f0d02164449c0c70a3f`; see also the [main restart line](work/shore_push/GeodesicMatchingRestart.md). Results verified by exhaustive finite enumeration and written induction are labeled as such below.

## Restart here

1. **Use the twelve-site theorem as the verified frontier.** In both statements below, a carving is a subcubic tree whose leaves are graph vertices, and a cut counts actual crossing edges. Rooting at a leaf designates the *inward side* of a cut as its shore away from that leaf. If a width-eight carving has at most twelve graph vertices on the inward side of **each** cut of size eight:
   - For finite simple H with distinct degree-two terminals s and t, all other degrees at least three, and H−s triangle-free, root at s. Then H−s contains C₄, C₈, or C₁₆.
   - For finite simple triangle-free G of minimum degree at least three, root at an endpoint of a prescribed edge e. Then G−e contains C₄, C₈, or C₁₆.
   There is no cap on total graph order, cut count, cut nesting, or which side of a size-eight cut contains t.
2. **Do not promote the order-15 generation shortcut to a theorem.** All 169 tested heavy parents at orders 13–15 with an exceptional light child had another legal top split using only normal light children or smaller heavy children. This is a coverage result for generating heavy pieces. It says nothing by itself about their ancestor closure, and nested heavy pieces are indispensable from order nine.
3. **Separate proof obligations.** Heavy generation, light saturation, restoration at the root, and an eventual bridge to unrestricted graphs are different jobs. The new elementary marked-root lemma below forces C₄ or C₈ avoiding a marked root edge through shore order 3d−2 at root degree d (22 at d=8). It does **not** close the two-terminal case, the light-transfer problem, or wider cuts.
4. **Highest-value immediate run:** extend and certify the width-eight ancestor closure through orders 13–15 while using the verified normal-light generation shortcut. Recompute the exact heavy banks and test all ordinary and terminal heavy/light and heavy/heavy joins, including exceptional siblings. Preserve actual ports and nested heavy cuts. Validate every candidate root literally. For order 16 onwards, first determine the exact order-15 light bank using fully completed heavy banks through 14; test whether its exceptional states are generation dependencies before omitting them.
5. **Main research fork:** pursue either a stronger contextual quotient that closes width eight without an order cap, or a constructive periodic strip search. Ordinary exact signature equality was not useful compression. Keep C₁₆ in the filter: the sharp controls in this file disprove replacing the filter by C₄/C₈. A repeatable clean strip must be checked at every seam and in a closed ring with literal vertex-simple cycles. Even a genuine ring avoiding C₄/C₈/C₁₆ would not refute #64 without excluding every feasible larger power of two.

## Results map

| Result | Scope and audit |
|---|---|
| Width-seven marked edge | No separation restriction. 1,628 exact ordinary types; all 1,326,006 final unordered pairs checked. Boundary counts for 3–7: 1, 2, 7, 89, 1,529. |
| Width-seven terminal route | Depth-two and depth-three exclusions and the separated-on-route fixed point were intermediate. The final all-route closure has 158,715 physical states (9,149 light at boundary at most 6; 149,566 at 7). Only a single vertex t survives at boundary 2 with both ports on that same vertex, so a simple root cannot be restored. |
| Width-eight progression | Leaf-only, then inward-side caps 3, 4, 5, 6, 7, 8, 10 and 12. Early caps have narrower hypotheses, recorded in the annexes. Both final forms apply through twelve. |
| Order-12 proof banks | 1,639 ordinary and 36,793 one-defect heavy states. Exceptional light closure: 54 ordinary and 4,365 one-defect states after admitting t-heavy children. The terminal bank has no boundary 2. Ordinary root: 15 repeated-host restorations, 18 triangles, 21 forcing an escaping short dyadic cycle. |
| Exceptional light children | At light orders 12, 13 and 14, there are 4,136 / 6,063 / 10,391 one-defect types, with 1 / 2 / 21 nonnormal. Ordinary counts 107 / 69 / 186, all normal. The exceptional children generate 4 / 16 / 149 heavy-parent candidates at orders 13 / 14 / 15, all repairable at the top split. |
| Exact interface | Host partition, high-degree flags, defect sort, and total path lengths for each *simultaneously vertex-disjoint* socket matching. At width eight, 8,715 length bits up to 16−2k for a matching of k pairs. Transfer agreed with literal gluing on 3,162 seams. Pair spectra alone are false as a congruence; an explicit separating completion is in the annex. |
| Sharp C₁₆ thresholds | Ordinary/marked width at most five forces C₄/C₈; a width-six cubic 30-vertex ring needs C₁₆. Two-terminal width at most four forces C₄/C₈; two width-five order-22 graphs need C₁₆ in H−s. Neither example claims order minimality. |
| Elementary root shortcut | Every triangle-free simple minimum-degree-three graph with root degree d and at most 3d−2 vertices other than the root has C₄ or C₈ avoiding any prescribed incident marked edge. The C₄-only cutoff 3d−3 is sharp for d≥5. |

### How the induction works

At a rooted split, carry the internal physical graph and the multiplicities of the crossing half-edges at each vertex. The full degree is the internal degree plus its remaining sockets. Use one ordinary type or one type carrying terminal t (never join two copies of t). Enumerate actual incidence matchings, excluding parallel edges and vertex-simple C₃, C₄, C₈, C₁₆ created within the open part. Edge-minimize a hypothetical counterexample on the **fixed** carving while preserving minimum degrees, terminal degrees and any marked edge. Deleting an unmarked edge between vertices of full degree at least four preserves all these conditions and can only shrink the cuts. In the marked-root implementation the retained mark meets the excluded root, so no high–high internal edge is needed in any state.

When doing subset rebracketing, use the actual cut count: the sum of full degrees in S minus twice its internal edge count. A normal light state admits a width-seven rebracketing of these same vertices and socket incidences; it is not just similar in pair distances. A candidate outside an implemented rebracketing cap must remain an exception, not be dropped. The finite width-seven and capped-width-eight results use a saturated transfer closure, not a finite graph-order search alone. Physical graph isomorphism with multiplicities is decisive; hash or color-refinement collisions are not equality.

### What failed, what is unresolved

- At width seven, the early terminal-route pumping bound used a finite fingerprint but was too large to enumerate; later exact physical saturation superseded it. State dominance removed only 213 of 10,029 initial defect types; it was a sound reduction, not a practical general closure.
- A real 15-vertex clean open part with no high–high edge, arising from a four-vertex heavy child, cannot be rebracketed at width seven. Complete ancestor transfer, not a claim that every part locally repairs, was required.
- Width-eight pair spectra alone miss simultaneous paths. Exact full-signature equality merged none of 12,895 tested physical states; relaxed ordinary-heavy dominance removed only three of 584. Do not compress by an unproved projection.
- Exploratory connected strips with at most ten sites per tile: tested constant 4/4 seams and representative periods up to three, plus alternate 3/5 period two. Tested candidates failed by the fourth tile. This is not a proof against larger tiles or longer periods; the three-local compatibility search did not finish.
- No arbitrary-width decomposition bound, unrestricted terminal detour inequality, full width-eight saturation, or general solution. In particular, a minimum-degree-three graph does not automatically have a cubic subgraph preserving a specified cycle factor.
- Related independent controls: an 18-vertex bipartite graph of minimum degree three with a specified spanning C₆-factor and no C₄ fails Hall on edges outside that factor, but has a literal C₈. This refutes preserving that factor by taking a cubic subgraph, not #64. A published-construction audit tested two 450-vertex cubic graphs: in the first the smallest dyadic cycle is C₃₂; in the repaired version a literal C₆₄ survives even though the checks through 32 find none. A 216-vertex cubic cyclic join of nine copies of the Markström 24-vertex graph, deleting port edge 3–13 in each, yields a known positive control with an explicit simple C₁₂₈ crossing all nine seams. These controls are not additional theorem claims and should not be treated as reproductions of the unrelated published global finite-order bounds.

## New elementary marked-root lemma

Let q = |V(G)|−1 be the shore order, r have degree d, and rw be the marked edge of a finite simple triangle-free graph of minimum degree at least three. If q≤3d−2, a simple C₄ or C₈ avoids rw. For q≤3d−3, a rooted C₄ already suffices. The proof below is elementary and does not rely on enumeration.

Proof. Let S=N(r), which is independent, and X=V minus S and r. Each unmarked u in S has at least two neighbors in X. Any overlap yields the required rooted C4. At equality the unmarked neighbor sets partition X into pairs. Write f(x) for the unmarked neighbor labeling the pair containing x. Suppose there is no C4 or C8 avoiding rw. In F=G[X], a simple four-edge path must have equally labeled endpoints, since differently labeled endpoints attach through their two labels and r to form the required C8. A given vertex thus has at most one four-edge path endpoint. An eight-edge path is impossible because sites 0, 4 and 8 would have the same label. A cycle in F of length k≥5 forces every site to be paired with the site four advances away, and then the eight-advance site must equal the original one. This requires k to divide 8. Triangles are excluded globally, and C4 and C8 in F avoid rw, so F is a forest.

Each F vertex has at least one F neighbor because its only neighbors outside F are its label and possibly w. Every leaf of F is adjacent to w. Two leaves in a component cannot be at distance one, two or six, as going through w would give a triangle, C4 or C8. If a tree vertex has at least three branches, each branch has depth at most two. A depth-three vertex would have a four-edge path to the first vertex of each of two other branches. At most one branch has depth one because two such leaves are distance two. There cannot be three branches of depth two, since a vertex at depth two would have two distinct endpoints of four-edge paths. There are therefore exactly two depth-two branches and one depth-one branch. Each depth-two branch must have just one site at depth two, by the same uniqueness argument across the vertex. Those two depth-two leaves then have equal labels, and share w, giving a C4. Hence the forest consists of paths. A path component can only have 4, 6 or 8 vertices. Lengths one, two and six are excluded by the leaf argument, length four pairs the two leaves and gives a C4 via their shared label and w, and length eight or more is excluded above.

If there is a six- or eight-vertex path x0,x1,..., then f(x0)=f(x4) and f(x1)=f(x5). The labels f(x0), f(x1), f(x3) are distinct because each pair has exactly two sites. The required cycle is r–f(x1)–x1–x0–f(x0)–x4–x3–f(x3)–r. Otherwise all components are four-vertex paths. No two sites of one component can be paired. Distance one or two gives a triangle or C4 via the label, and distance three pairs leaves and gives a C4 through w. Pick an internal site b paired with x in another path, and let y neighbor x in that path. Of b's two neighbors, choose a with f(a) different from f(y), which is possible because they have distinct labels. The C8 is r–f(a)–a–b–f(b)–x–y–f(y)–r. This exhausts the equality case.

## Sharpness of the C4-only root cutoff

For every d ≥ 5 put m=d−1. Take a cycle on 2m vertices x₀,…,x₂ₘ₋₁. Add a root r, d neighbors consisting of w and u₀,…,uₘ₋₁, and the marked edge rw. Attach uᵢ to xᵢ and xᵢ₊ₘ, and attach w to x₀,x₃. The graph is simple, triangle-free, and has minimum degree three. Its shore has 3d−2 vertices. No C4 avoids rw: two unmarked neighbors have disjoint pairs; two distinct sites of any one pair are not distance two on the cycle; and w’s attachments do not form an antipodal pair. The d=8 instance has 23 vertices with a C8 avoiding the mark, for example r,u₀,x₀,x₁,x₂,x₃,x₄,u₄,r. This construction concerns only the C4 cutoff and does not assert a carving-width bound.

## Independent replay included in this file

The next JSON block records literal edges, binary carving trees and C16 witnesses for the three sharp fixtures. The checker uses ordinary graph edges only; its width checks certify the given tree upper bounds. Width lower bounds follow separately from the exact finite-class exclusions in the sharp-threshold annex.


```json exact-controls
{"ordinary":{"edges":[[0,4],[0,5],[0,26],[1,2],[1,3],[1,27],[2,4],[2,6],[3,5],[3,7],[4,29],[5,10],[6,10],[6,11],[7,8],[7,9],[8,10],[8,12],[9,11],[9,13],[11,16],[12,16],[12,17],[13,14],[13,15],[14,16],[14,18],[15,17],[15,19],[17,22],[18,22],[18,23],[19,20],[19,21],[20,22],[20,24],[21,23],[21,25],[23,28],[24,28],[24,29],[25,26],[25,27],[26,28],[27,29]],"carving":[[[[[[0,[4,2]],[1,[3,5]]],[[6,[10,8]],[7,[9,11]]]],[[12,[16,14]],[13,[15,17]]]],[[18,[22,20]],[19,[21,23]]]],[[24,[28,26]],[25,[27,29]]]],"C16":[0,4,2,1,27,29,24,20,19,15,17,12,8,7,3,5]},"two_terminal":[{"edges":[[0,1],[0,2],[3,4],[1,3],[2,4],[5,6],[0,5],[3,6],[7,8],[2,7],[6,8],[9,10],[9,11],[12,13],[10,12],[11,13],[14,15],[9,14],[12,15],[16,17],[17,18],[10,16],[11,18],[4,18],[7,14],[8,13],[19,20],[5,19],[15,19],[16,20],[1,21],[20,21]],"carving":[[[[[[0,2],[[5,6],[[[[7,8],[[[[9,14],15],[10,12]],[11,13]]],[[16,17],18]],[19,20]]]],4],3],1],21],"s":21,"t":17,"C16_in_H_minus_s":[0,1,3,4,18,17,16,10,9,11,13,12,15,14,7,2]},{"edges":[[0,1],[0,2],[3,4],[1,3],[2,4],[5,6],[0,5],[3,6],[7,8],[7,9],[10,11],[10,12],[7,11],[8,12],[13,14],[13,15],[8,14],[9,15],[10,13],[2,9],[6,15],[16,17],[4,16],[14,16],[18,19],[18,20],[1,19],[5,20],[11,20],[17,19],[17,21],[18,21]],"carving":[[[[[[[[0,2],[[[5,20],6],[[[[[[[7,8],14],12],[10,13]],11],15],9]]],[4,16]],3],18],[17,19]],1],21],"s":21,"t":12,"C16_in_H_minus_s":[0,1,19,18,20,11,10,12,8,14,13,15,6,3,4,2]}]}
```

```python
# Save the Markdown as Vivian_Research_Checkpoint.md and run this with Python 3.
import json, re
from pathlib import Path
D = json.loads(re.search(r"```json exact-controls\n(.*?)\n```",
    Path("Vivian_Research_Checkpoint.md").read_text(), re.S).group(1))

def verify(w, two=False):
    n = 22 if two else 30
    g = [set() for _ in range(n)]
    for u, v in w["edges"]:
        assert u != v and v not in g[u]
        g[u].add(v); g[v].add(u)
    s, t = (w["s"], w["t"]) if two else (-1, -2)
    assert all(len(g[v]) == (2 if v in (s, t) else 3) for v in range(n))
    widths = []
    def cut(tree):
        if isinstance(tree, int):
            S = {tree}
        else:
            A, B = map(cut, tree)
            assert not A & B
            S = A | B
        widths.append(sum(len(g[u] - S) for u in S))
        return S
    assert cut(w["carving"]) == set(range(n))
    assert max(widths) == (5 if two else 6)
    def exists(k, omit=-1):
        def walk(r, u, used):
            if len(used) == k:
                return r in g[u]
            return any(walk(r, v, used | {v})
                       for v in g[u] if v > r and v != omit and v not in used)
        return any(walk(r, r, {r}) for r in range(n) if r != omit)
    assert not exists(3)
    assert all(not exists(k, s) for k in (4, 8))
    c = w["C16_in_H_minus_s" if two else "C16"]
    assert len(c) == len(set(c)) == 16 and s not in c
    assert all(v in g[u] for u, v in zip(c, c[1:]+c[:1]))

verify(D["ordinary"])
for w in D["two_terminal"]:
    verify(w, True)
print("All three literal fixtures pass.")
```

## Full research annexes

The annexes record the results in research order; intermediate hypotheses and limits are historical, and later statements supersede earlier narrower bounds. Some annexes refer to source files inside the companion replay archives, not to separate files in this repository. The manifest below identifies those archives by SHA-256. The principal stage checks and the sharp-threshold replay passed; the nested twelve-site archive was not independently replayed from scratch in one invocation. The checker above is self-contained and is not a replacement for the full closure replays.


### Annex 1: Width-seven ordinary and marked-edge closure

December 5, 2026. Starting checkpoint: EvanDashRust/Conjecture-Killers at
`3025cb79ada8e0a7ff8b2f0d02164449c0c70a3f`, specifically
`Research/Erdos64/work/shore_push/UsageCutoffRestart.md`. No changes to that repository.
All conclusions here are written inductions plus exact finite physical-graph checks,
not Lean theorems and not a proof or counterexample for Erdős #64.

#### Main result: all carving-width-seven graphs, with a marked edge
Every finite nonempty simple triangle-free graph of minimum degree at least
three and carving width at most seven has a simple C4, C8 or C16 that
avoids any specified edge e. **There is no separation hypothesis on the
seven-edge cuts.** This replaces the narrower separated-cut result below.

The induction uses the same physical states and same marked-root argument,
but permits two children of any boundary in 0 through 7. Keep all clean
outputs of boundary at most 7. The exact bank has 1,628 pairwise
nonisomorphic physical types: boundary sizes 3 through 7 have counts
1, 2, 7, 89, 1,529 respectively; there are none on 0, 1 or 2. It includes
every one-site state of full degree 3 through 7. To certify closure, the
replay runs all 1,326,006 unordered pairs of the final bank and verifies
that each survivor has a socket-preserving isomorphism into that bank.
This final all-pair check is separate from the incremental discovery
passes. At a marked root cut, omit its marked link and require exactly
one unused socket on each shore. The unconditional search of outputs
with two unused sockets is an overapproximation of this root condition:
in the actual marked case the two input boundary sizes match. No output
survives. All graph and cycle lengths here count physical edges.

#### Intermediate result: any number of separated seven-edge cuts
Let G be a finite nonempty simple triangle-free graph of minimum degree at least
three with a carving of width at most seven. A carving is a tree with the graph
vertices at its leaves and degree-three internal nodes; each cut counts actual
edges across the corresponding leaf partition. Assume no two tree edges whose
cuts have size seven share a node. Then for every specified edge e, G−e has a
simple cycle of length 4, 8 or 16. There is no bound on the number of seven-edge
cuts. This permits a seven-edge cut immediately next to a six-edge cut,
unlike the prior separated-wide-cut theorem (which treated size six as wide).

Define a planted open part by its physical graph and the **multiplicity**
of outgoing incidences at every actual site. A part is clean when it has no
triangle or simple C4/C8/C16. In a putative graph without such a cycle away
from e, root at a carving-tree edge whose cut contains e. Both open sides and
every descendant part are clean. Full degree counts both internal physical
edges and the unused sockets; leaves have full degree 3 through 7.

Classify open parts by boundary size:
* Light (at most 6): a leaf, a join of two light children, or a join of one
  seven child and one light child. There cannot be two seven children at a
  junction.
* Seven: a degree-seven leaf or a join of two light children. Its children
  cannot have boundary seven.

The closure counts starting from the established 90 light types are:

| Round | Light input | Seven types including one leaf | Light next |
| --- | ---: | ---: | ---: |
| 1 | 90 | 661 | 94 |
| 2 | 94 | 681 | 95 |
| 3 | 95 | 684 | 96 |
| 4 | 96 | 684 | 96 |

The final light counts at boundaries 3/4/5/6 are 1/2/7/86, with no light
type having boundary 0, 1 or 2. At the fixed point there are 4,037 surviving
physical endpoint assignments from unordered light pairs to a seven
output (before taking isomorphisms), and 2,203 from seven/light pairs to
a light output (152 on five and 2,051 on six). Isomorphism preserves
all edges and physical socket multiplicities. The low catalog includes
the four ordinary leaf types. The high catalog includes the degree-seven leaf.
These ingredients certify induction, not a sampling of small graphs.

If the marked root cut is light, the two sides have the same boundary size
and the remaining links after e use all but one socket per side. Exact
gluing produces no clean result. If the root cut has size seven, six
remaining links are necessary. For two proposed links, internal simple
paths of lengths whose sum is 0, 1, 2, 6 or 14 are incompatible, since they
give, respectively, a repeated actual edge, a triangle, C4, C8, or C16.
A shared endpoint on one shore uses a length-zero path. These are necessary
conditions independent of all other links. Across all 234,270 unordered
pairs of seven types, no six-link match passes even these pair constraints.
A separate labelled-link clique search agrees. The marked link therefore
need not be restored to complete the argument. Choosing an edge on the
tree path between e's two endpoints always supplies the required root.

#### A first adjacent interaction
An intermediate exact result covers a carving with exactly two adjacent size-seven
cuts and all others at most six. The graph contains a simple C4/C8/C16.
The full width-seven theorem above now subsumes this test.

At their common node let the three disjoint shores be A,B,C, with
boundaries 7,7,b. Every internal descendant cut of each shore is at most
six. If the whole graph is clean, A and B lie in the initial 661-type bank,
C in the original 90-type bank. Write x for the number of A–B edges and y,z
for A–C and B–C. Solving x+y=x+z=7 and y+z=b gives
x=7−b/2 and y=z=b/2. Necessarily b is even; only 4 and 6 occur in the
ordinary bank. If b=4 then x=5: the pair-only search produced 234 allowable
physical endpoint assignments, but an independent literal vertex-simple
cycle test finds a C4 in 26 and a C8 in the remaining 208. If b=6 then x=4:
3,181 clean A–B joins survive exact enumeration. All have six residual
sockets. Pairing these with any of the 80 ordinary boundary-six types
fails even the two-link compatibility test. The conclusion therefore
holds for this explicitly adjacent pair, not an arbitrary connected cluster.

#### A single larger cut of size eight
If precisely one cut has size eight and all other cuts have size at most
six, the short dyadic avoids any prescribed edge across the size-eight
cut. The two sides are width-six children glued to size eight, or the
one-site degree-eight leaf. The 90-type input yields 17,635 raw clean
assignments, or 4,220 physical isomorphism types including the leaf. The
marked-root search joins seven links between two size-eight sides and
finds no clean output. An independent literal cycle search checks the
242 raw pair-compatible residuals: 84 have a square, 146 have an
octagon, and the other 12 cannot restore a simple triangle-free mark.
The stronger full search also gives zero without restoring the mark,
so the 12 already dismissed by the independent validity check do not
weaken the conclusion.

#### Consequence for the terminal-detour route
Suppose H is a finite simple triangle-free physical two-defect graph,
with bivalent s,t, every other site of degree at least three, and
dist_H(s,t) ≥ 3. Adding st creates no triangle, and gives a physical
cycle in H whenever the augmented graph falls under a marked-edge
theorem above. In particular either condition suffices:
1. H has carving width ≤7 and every cut on the s–t tree route has size ≤6.
2. One cut of size seven is on the route, every other route cut has size
   ≤5, and off-route cuts have size ≤6. The augmented cap has a single
   size-eight cut containing the mark, and all other cuts have size ≤6.

These are actual exclusions for width-seven two-defect bodies, not a
global detour inequality. They do not address distance two, triangles
in the body, multiple size-eight cap cuts, or unbounded carving width.
The next structural question is to handle size-eight cuts that lie
along one marked terminal route, without asserting that arbitrary
least counterexamples have such bounded layouts. Proving the original
statement still needs a bridge to the remaining general graph class.

#### Replay
Run `bash replay.sh` with Python 3 and a C++17 compiler. Replays use an
ordinary 90-type input copied from the pinned checkpoint and the two
expected fixed-point banks, including an all-pair check of the unrestricted width-seven bank. The size-eight replay is an optional longer run. The independent Python replay constructs
physical joins by a different enumeration and checks their edge/stub
isomorphisms. The independent C++ clique checker uses distinct labelled
socket pairs instead of deduplicating equal-site slots and checks
only the necessary two-link conditions for marked heavy closure.

### Annex 2: Terminal pumping and exact state transfer


This is an explicit finite reduction, not a completed decision of the
width-seven terminal problem and not a proof of Erdős #64. It covers
carving layouts with arbitrarily many adjacent cuts of size seven,
without requiring a three-connected cap. Its explicit bound is too
large to use as a raw graph enumeration cutoff.

#### Statement

Consider a finite connected simple graph H with distinct bivalent
s,t, all other vertices of degree at least three, and a carving of
width at most seven. Does H−s have a simple cycle of length 4, 8 or 16
or a triangle? This question reduces to a finite path-state closure.
If an H with a clean H−s exists, one exists on at most

    2 + 19 ( 8·2^39900 − 1 )

vertices. The finite state search is preferable to enumerating graphs
through that order. It is still not claimed practical.

The previously replayed ordinary width-seven grammar is used as an
input: a clean planted region whose full degrees, counting sockets,
are at least three has one of 1,628 physical types, every type has at
most 19 vertices, and there are no types of boundary 0, 1 or 2.
Here “clean” means no triangle, square, octagon or 16-cycle.

#### Exact state at a cut

Label each of the d ≤ 7 outward edge incidences, including repeated
incidences at an actual vertex. For each matching of k disjoint pairs
of socket labels, record every vector of nonnegative integral lengths
with total at most 16−2k that can be realized by **simultaneously
vertex-disjoint simple paths** in the region. The paths join the actual
sites of the indicated pairs. A zero-length path contains just its
site; therefore it is disjoint from another path only if that path
avoids the site. In particular the length-zero entries for single
pairs encode exactly which socket labels share a site. The empty
matching is always realizable.

There are at most

    E(d) = sum over 1 ≤ k ≤ floor(d/2) of
           choose(d,2k) (2k)!/(2^k k!) · choose(16−k,k)

Boolean entries. The last factor counts ordered length vectors with
total at most 16−2k by stars and bars. For d=0 through 7, E(d) is
0, 0, 15, 45, 363, 1515, 8610, 39900. With deterministic socket
labelling, at most M = sum over d of 2^E(d) ≤ 8·2^39900 states
can occur. Quotienting by permutations only reduces this count.

#### Why substitution is exact for this test

Suppose two clean regions have the same state under a socket
bijection. Attach the same exterior using the bijection. Physical
simplicity is preserved because site coincidence on the replaced
side is preserved. Full degrees are preserved because every
outgoing incidence is used once.

Any simple cycle of length at most 16 crossing the cut has 2k crossing
edges. Its intersection with the replaced side is a disjoint family
of k simple paths, including possible zero-length paths. Their total
length is at most 16−2k. Replace that family by the one certified by
the equal state. The unchanged exterior paths and crossings give a
simple cycle of exactly the same length. Thus absence of a triangle,
C4, C8 or C16 in the exterior with the region attached is invariant.
If the exterior includes s, the same argument applies with s deleted.

The state is also a congruence for further gluing. In a chosen
realization of k **output** paths, suppose there are p segments in the
replaced child. The 2p incidences of these segments are either output
sockets of the parent or crossings between its two children. There
are at most 2k output sockets in that count, so there are at least
2p−2k crossing edges. Hence the length budget on the p internal
segments is at most (16−2k)−(2p−2k)=16−2p. The equal child state
supplies the requested vertex-disjoint segments. Reversing the
substitution proves equality of the new output states. This argument
does not infer simultaneous routing from independent pair spectra.

#### Along the terminal route

Root the carving at s. The tree path from t to s has one off-route
subtree per internal junction. All graph vertices there are ordinary
and avoid s and t. In a hypothetical clean H−s each such subtree is
therefore an ordinary clean planted region of order at most 19.
Begin the state search at the singleton t with two sockets at the
same site. At a junction, attach one ordinary region, retain at most
seven sockets, and discard forbidden physical joins. Congruence lets
one keep just one actual representative of each reachable exact state.
A state with boundary two closes at s precisely when its two sockets
are at distinct sites. Adding s cannot affect H−s.

For the bound, choose a smallest connected H in the class, if any.
On the path from t to s, two cuts in the same labelled state would
let the smaller t-prefix replace the larger t-prefix, leaving the
s-suffix unchanged. The spliced carving keeps its old widths: old
internal edges retain their endpoints and each old outward socket
retains one exterior edge. At least one off-route subtree is removed.
The graph stays simple and H−s stays clean by the substitution
argument.

If the result disconnected, a component away from s has all its
vertices ordinary, or has t as its sole bivalent vertex. Restrict
the carving to that component and suppress degree-two tree nodes;
this cannot increase any physical cut size. The ordinary component
is impossible by the width-seven result. For the component with t,
root at its leaf t. Its body is an ordinary clean planted region with
two sockets, also impossible. Thus the smaller replacement is
connected, contradicting minimality. There are at most M route cuts,
at most M−1 off-route subtrees, and two terminal vertices. This
proves the displayed bound.

#### Verified follow-up and limits

- The original width-seven replay ran end-to-end after unpacking,
  including all-pair closure and the independent marked-root search.
- The next physical terminal-root scan completed with exit 0 and
  zero surviving outputs of size 0, 1 or 2 when adjoining one further
  ordinary part to the 10,029 states available after at most one
  junction. This excludes terminal layouts of at most two junctions,
  not all route lengths.
- Pairwise length tables alone barely compress the first terminal
  bank: 10,028 distinct tables up to simultaneous socket permutation
  among 10,029 physical types. This is a measurement, not a substitute
  for the exact simultaneous-family state.
- Neither substitution nor pumping preserves the unrestricted
  longest-path/shortest-path detour inequality. It only controls short
  cycles for this bounded-carving-width local question. It supplies
  neither arbitrary higher cut sizes nor a global result.

### Annex 3: Terminal route with separated size-seven cuts


**Scope.** Let H be a finite simple connected graph with distinct bivalent
vertices s and t, and every other vertex of degree at least three. Suppose
H−s is triangle-free. Suppose H has a carving decomposition of width at
most seven in which **no node of the tree path from s to t is incident to two
cut-size-seven edges**. Seven-edge cuts may be adjacent anywhere
else in the carving, inside the off-route branches. Then H−s has a simple C4, C8 or C16. This does not prove the
general two-defect inequality, cover adjacent size-seven cuts at the terminal route, or solve
Erdős problem #64. The proof is a written induction with exact finite
physical enumeration, not a Lean proof.

Root the carving at the leaf s and delete its graph vertex. The entire
open body then has two sockets, at distinct sites, since H is simple.
Every descendant subtree on the unique tree path to the leaf t has one
bivalent site after counting external sockets. All other descendants are
ordinary. Under the supposition that the result has no C4/C8/C16, all
subtrees are clean: no triangle or simple C4/C8/C16. Each is considered as
its actual simple graph plus the number of free socket incidences at each
physical site.

Write O₀ for the 99 ordinary clean light types (boundary size at most
six) and O₇ for the 1,529 ordinary clean boundary-seven types of the
unrestricted width-seven grammar. Their construction and closure were
in the previous replay; no separation restriction is imposed on a
branch’s internal carving. Let D₀ and D₇ be the light and wide one-defect families.
The only marked leaf is t with its two incidences. Allowed joins are:

| Output | One-defect child | Ordinary child |
| --- | --- | --- |
| light | light | light |
| light | light | seven |
| light | seven | light |
| seven | light | light |

If a parent cut has size seven, both child cuts are light. If the parent
cut is light, the two children cannot both have size seven, since their
cut edges share a node. Thus the table is exhaustive.

Start with the verified width-six one-defect bank (8,502 types). It is
safe as an initial over-set even without using reachability of every seed.
Generate D₇ from D₀ with O₀. Add to D₀ all light outputs of the three
light rows in the table. A fixed point of this operation gives the
induction plus all needed leaf hypotheses. Full graph isomorphism
preserving the multiplicity of free incidences is used throughout. The
test enumerates actual simple links; no walk or incompatible pair of
paths can be counted as a cycle.

The root restriction is exact: if the only light state with two or fewer
incidences is the one-site t with both sockets at t, it cannot restore s
in a simple graph. This rules out the hypothesized H.

In a separate run without the separated-seven hypothesis, the exact
frontier from up to two terminal junctions had 88,009 types, and all of its
extensions failed to reach boundary size zero, one, or two. Thus any
clean example without the separation restriction must have at least four
internal nodes on the terminal-to-terminal tree path.

#### Reproduce

From `dominance/`, run `bash terminal_replay_check.sh` with g++ and
standard Unix shell tools. The run rechecks all 47,602 ordinary
width-seven survivor transitions, and regenerates the globally separated one-defect seed, with 8,773 light
and 76,181 wide types. Run `bash terminal_replay_check.sh --spine`
to continue from that seed to the stronger terminal-route closure,
with 8,955 light and 77,326 wide types after three rounds. The light
counts by boundary 2 through 6 are 1, 1, 10, 339 and 8,604. The
only output at boundary at most two is the singleton t, with two
sockets at the same site. `iso_term.receipt` and `spine_iso.receipt`
contain the original run outputs and final hashes. `root3.receipt`
gives the independent full-depth-three root pass receipts; the 88,009
frontier types and raw data are not copied into this smaller package.
No result for arbitrary carving width is inferred.

**Next structure.** At any internal tree node the sum of the three cut
sizes is even: every edge between the three groups is counted twice.
Thus the seven-edge cuts form path-shaped clusters, not branching
clusters. The unresolved width-seven case must place a node of such a
cluster, incident to two seven cuts, directly on the terminal route.
If both seven cuts are on the route, the ordinary side branch has
even boundary, hence four or six, by its ordinary type bank.

### Annex 4: Full width-seven two-terminal closure


**Claim.** Let H be a finite simple graph with distinct vertices s,t of
degree two and all other vertices of degree at least three. Suppose H
admits a carving decomposition of width at most seven, and H−s is
triangle-free. Then H−s contains a simple cycle of length 4, 8, or 16.
There is no separation or adjacency restriction on the size-seven cuts.
This is a bounded-width result, not a solution to Erdős #64.

#### Proof by exact physical closure

Root the carving at the leaf for s, representing its two links as free
incidences at the boundary of H−s. They are at distinct vertices because
H is simple. Arguing by contradiction, in the absence of any of the
three lengths every rooted region of H−s is clean: there is no triangle,
C4, C8, or C16. Its state is its actual graph, with the number of open
incidences at every physical vertex. When accounting for these
incidences, each vertex in the rooted region has its full degree in H.

The child not on the route to the leaf t is ordinary (full degree at least
three everywhere), so lies in the verified width-seven ordinary bank of
1,628 types: 99 of boundary at most six and 1,529 of boundary seven. The
child along the route to t has one bivalent vertex, t. Starting at t
with two ports, every possible parent is the join of an ordinary child
and a one-defect child. Use the physical graph, not a shortcut graph,
and preserve multiplicities at physical socket hosts. Disallow loops,
parallel edges, and new simple cycles of lengths 3,4,8,16. At most seven
sockets may remain at the parent.

##### Verification by incremental closure

The prior consecutive-route-cut proof gave 9,149 light one-defect
states and 147,544 wide states, closed under all joins except when a
size-seven ordinary side branch meets a size-seven route cut.
Releasing that restriction adds exactly two initial transition classes:

1. Light marked child with wide ordinary child, wide output.
2. Wide marked child with wide ordinary child, light output.

Both cannot give a wide output in the second case: the number of
remaining sockets is even. The light outputs of the first case are
already checked. For every state added by the additional joins, test
**every** admissible join with an ordinary state going forward. Once a
round adds no states the whole bank is closed. A conservative over-set
would also suffice, since the argument is by exclusion, not reachability
of a claimed positive witness.

The final clean boundary-two state is the one-vertex t with both
incidences coincident. It cannot realize H−s, which must restore s
with two distinct neighbors. This contradicts the assumed clean
width-seven H−s. The absence of other states is certified by the replay
receipt, not by the order of the largest state in a sample.

##### Implementation guardrails

The preserved reference enumerator checks length spectra for two
crossings and applies vertex-simple path search before accepting any
additional crossing that can close a cycle using four or more links.
The multi-output version traverses identical prefixes once and emits
each eligible boundary size. As a control it produced the exact same
multiset of 47,602 physical rows in the full known ordinary bank test.
The compound state compactor uses socket-colored refinement only as
a filter; all proposed identifications require a full adjacency- and
socket-preserving isomorphism. This is a computer-assisted proof (written
induction plus exhaustive finite verification), not a new Lean theorem.

#### Results and replay

| Round | Light types | Wide types |
|---:|---:|---:|
| 0, consecutive-route-cut seed | 9,149 | 147,544 |
| 1 | 9,149 | 149,359 |
| 2 | 9,149 | 149,551 |
| 3 | 9,149 | 149,565 |
| 4 | 9,149 | 149,566 |
| 5, fixed point | 9,149 | 149,566 |

The final 158,715 types have counts 1, 1, 10, 339, 8,798 and 149,566
at widths 2 through 7, respectively. There are no states at widths 0 or
1. The width-two state has data row `2 1 0 0 0` (one site, no edges,
two sockets there). The final banks have SHA-256 checksums:

- Light: `4d9f49dd95740dbf63953a40f1cd401937e0c1a94ad68978654e016cb7f5b21a`
- Wide: `0e01180a93b1707358887a383e01086514dd560b0e4c14d53144a128f30fc5f7`

Run `bash reproduce_full_width7.sh` from the extracted folder.
It rebuilds the prior terminal-spine closure, then the consecutive-route
bank and the unrestricted bank. The receipts in `dominance/` contain
the original complete runs. It needs Python 3, g++ with C++17, gzip,
and standard Bash/Coreutils. The replay will create scratch output in
the extracted folder. Keep it separate from the source repository.

The inputs from the prior ordinary and width-six terminal results are
pinned to the existing work. This result shows that any clean obstruction
in this two-defect setting needs carving width at least eight (if
H−s is triangle-free). It does not supply a width bound for arbitrary
graphs or remove the triangle-free hypothesis.

### Annex 5: Width-eight sides through three sites


**Theorem.** Let H be a finite simple graph with distinct bivalent sites s,t,
all other degrees at least three, and H−s triangle-free. Assume a carving of
width at most eight such that, when rooted at the leaf s, the inward side of
each cut of size eight has at most three vertices and does not contain t.
Then H−s has a simple cycle of length 4, 8, or 16. The cuts of size eight
need not be isolated. This is not the unrestricted width-eight theorem
and does not solve Erdős #64.

Choose a counterexample on the same vertex set and carving with the
fewest edges (connectivity is not imposed). An edge between two
degree-at-least-four sites could be removed while preserving the prescribed
degrees; no cut size increases and any remaining size-eight cut has the
same leaf partition as before. Hence the sites of degree at least four
form an independent set. Every rooted part of H−s is clean, meaning no
triangle or simple C4/C8/C16.

Normalize every light rooted part (boundary at most seven) to a carving
of width at most seven while retaining its physical graph and socket
multiplicities, going upward. Leave the heavy parts unnormalized until
they meet a light parent. They have at most three actual sites and are all
ordinary. All possible physical states of such heavy parts are included
in a bank of 14 exact types: enumerate all triangle-free simple graphs
on at most three sites and all allocations of eight sockets giving full
degrees between three and eight, then deduplicate by exact isomorphism.
This bank is deliberately sufficient without testing whether each type
has a carving.

* Two already normalized light children need no repair.
* Two heavy children cannot yield a clean light parent: exhaustive
  physical linking of the 14 types against themselves yields zero.
* For one heavy child and one normalized light child, use the prior
  unrestricted width-seven banks (1,628 ordinary types, 158,715
  one-defect types). Enumerate actual linking of free incidences. Loop,
  parallel edge, and simple short-cycle tests are literal.
  Keep the normalized light child as one group, and rebracket it with
  the up to three individual sites of the heavy child. For every union
  of groups calculate its cut as full-degree sum minus twice the number
  of internal edges, with the light side's cut degree counted once.
  Subset split DP gives an exact criterion for width at most seven
  with that sibling frozen.
* All ordinary cases and all one-defect cases for heavy child size at
  most two pass this repair. For a three-site heavy child with a
  one-defect light sibling there are 102 raw surviving cases that do
  not pass the frozen-sibling test. Rebracketing all actual vertices
  gives 101 verified width-seven trees. The sole failure has an edge
  between full degrees four and five. It is forbidden in the
  edge-minimal counterexample. Whole-graph cuts in this second DP count
  exactly the external socket multiplicities plus physical crossing
  edges.

At the root s, H−s has a light cut of two sockets, so it normalizes to
a width-seven part and there is a width-seven carving of H itself upon
reattaching the leaf s. This contradicts the previously proved
width-seven two-defect theorem. This is a written proof with finite
physical verification, not Lean.

#### What remains

The same local repair argument does not carry through to a four-site
ordinary heavy child. An edge-minimality-compatible local witness is
the single null-tree row in `br_ord_4.minimal.jsonl`: a 15-site ordinary
part, no triangle or simple C4/C8/C16, and at its top split the best
maximum cut is eight. Both children of any proposed root cannot have
width at most seven. It is an open boundary fragment, not a complete
two-defect graph or a counterexample to Erdős #64. A global proof
would have to exploit the continuation or absorb a larger region.

Run `bash replay.sh` to reconstruct the 14-type bank and check the
finite proof. The width-seven input banks are from the previous
replays, not assumed to be complete based on this script alone.

### Annex 6: One four-site high cut and the local barrier


**Theorem.** Let H be a finite simple graph with distinct bivalent sites s,t,
all other degrees at least three, and H−s triangle-free. Assume a carving of
width at most eight such that, when rooted at the leaf s, the inward side of
each cut of size eight has at most three vertices and does not contain t.
Then H−s has a simple cycle of length 4, 8, or 16. The cuts of size eight
need not be isolated. This is not the unrestricted width-eight theorem
and does not solve Erdős #64.

Choose a counterexample on the same vertex set and carving with the
fewest edges (connectivity is not imposed). An edge between two
degree-at-least-four sites could be removed while preserving the prescribed
degrees; no cut size increases and any remaining size-eight cut has the
same leaf partition as before. Hence the sites of degree at least four
form an independent set. Every rooted part of H−s is clean, meaning no
triangle or simple C4/C8/C16.

Normalize every light rooted part (boundary at most seven) to a carving
of width at most seven while retaining its physical graph and socket
multiplicities, going upward. Leave the heavy parts unnormalized until
they meet a light parent. They have at most three actual sites and are all
ordinary. All possible physical states of such heavy parts are included
in a bank of 14 exact types: enumerate all triangle-free simple graphs
on at most three sites and all allocations of eight sockets giving full
degrees between three and eight, then deduplicate by exact isomorphism.
This bank is deliberately sufficient without testing whether each type
has a carving.

* Two already normalized light children need no repair.
* Two heavy children cannot yield a clean light parent: exhaustive
  physical linking of the 14 types against themselves yields zero.
* For one heavy child and one normalized light child, use the prior
  unrestricted width-seven banks (1,628 ordinary types, 158,715
  one-defect types). Enumerate actual linking of free incidences. Loop,
  parallel edge, and simple short-cycle tests are literal.
  Keep the normalized light child as one group, and rebracket it with
  the up to three individual sites of the heavy child. For every union
  of groups calculate its cut as full-degree sum minus twice the number
  of internal edges, with the light side's cut degree counted once.
  Subset split DP gives an exact criterion for width at most seven
  with that sibling frozen.
* All ordinary cases and all one-defect cases for heavy child size at
  most two pass this repair. For a three-site heavy child with a
  one-defect light sibling there are 102 raw surviving cases that do
  not pass the frozen-sibling test. Rebracketing all actual vertices
  gives 101 verified width-seven trees. The sole failure has an edge
  between full degrees four and five. It is forbidden in the
  edge-minimal counterexample. Whole-graph cuts in this second DP count
  exactly the external socket multiplicities plus physical crossing
  edges.

At the root s, H−s has a light cut of two sockets, so it normalizes to
a width-seven part and there is a width-seven carving of H itself upon
reattaching the leaf s. This contradicts the previously proved
width-seven two-defect theorem. This is a written proof with finite
physical verification, not Lean.

#### What remains

The same local repair argument does not carry through to a four-site
ordinary heavy child. An edge-minimality-compatible local witness is
the single null-tree row in `br_ord_4.minimal.jsonl`: a 15-site ordinary
part, no triangle or simple C4/C8/C16, and at its top split the best
maximum cut is eight. Both children of any proposed root cannot have
width at most seven. It is an open boundary fragment, not a complete
two-defect graph or a counterexample to Erdős #64. A global proof
would have to exploit the continuation or absorb a larger region.

Run `bash replay.sh` to reconstruct the 14-type bank and check the
finite proof. The width-seven input banks are from the previous
replays, not assumed to be complete based on this script alone.

#### A sharper result for one exceptional cut

**Theorem.** Under the same degree and triangle assumptions, H−s contains
a C4, C8 or C16 if the carving has **at most one size-eight cut**, and its
inward side excludes t and has at most **four** sites. Thus the four-site
fragment is not a counterexample to this restricted width-eight statement.

The three-site theorem covers smaller sides. For four sites choose the
same fixed-carving edge-minimal counterexample. At the parent of the
size-eight cut, the sibling has width at most seven, as does every other
cut below or elsewhere. The ordinary four-site child is therefore in the
size-eight outputs from two ordinary width-seven children. Apply first
the frozen-sibling repair test, then exclude outcomes with an edge
joining two sites of full degree at least four. Finally apply the
literal whole-vertex width-seven rebracketing test. For ordinary parent
types the edge-minimality filter leaves 46 raw rows or 5 exact types, of
which 4 rebracket. For one-defect parents it leaves 2,144 raw rows or
549 exact types, of which 516 rebracket. The remaining **one ordinary
and 33 one-defect unrepairable states** seed the continuation. A
rebracketable case would remove the only high cut and contradict the
width-seven theorem.

Walk upwards from a remaining state. Every later sibling is clean and
of width at most seven. An ordinary seeded state can be joined to an
ordinary sibling or one containing t; a one-defect seeded state can
only be joined to an ordinary sibling. Test actual physical joins,
retaining clean outputs at boundary at most seven. Each novel state is
processed against the entire admissible sibling bank before stopping.
The fixed point occurs after two rounds: one ordinary and 39 one-defect
states, all at boundary seven, none at the two-socket root. This rules
out a single off-route four-site exception at any ancestor depth.

As a separate control, the former 15-site ordinary failure can itself
be extended with width-seven siblings allowing all ancestor cuts up
to **eight**. The exhaustive closure is still only 5 ordinary and
48 one-defect states, all at boundary seven or eight, and cannot reach
the root. This is not a closure result with additional width-eight
siblings.

Run `bash replay_four.sh` for the three-site repair proof and the two
ancestor closures. The seeded failures and complete run receipts are
included. These are written proofs with finite physical checks; the
unrestricted Erdős #64 conjecture remains open.

### Annex 7: Arbitrary four-site high cuts, away from the second terminal


**Computer-assisted theorem.** Let H be a finite simple graph with distinct
vertices s,t of degree two and every other vertex of degree at least three.
Assume H−s is triangle-free. Root a carving tree for H at the leaf s. If
the carving has width at most eight, and the inward side of every size-eight
cut has at most four vertices and excludes t, then H−s has a simple cycle
of length 4, 8, or 16.

There is no limit on the number of size-eight cuts or on how they meet.
This strengthens the earlier one-four-vertex-cut result. It is not the
unrestricted width-eight theorem or a solution of Erdős #64.

#### Induction and finite checks

Fix the leaf-labeled carving and choose a counterexample with the fewest
edges. Removing an edge between two vertices of degree at least four
preserves the degree lower bounds, can only shrink cuts, and cannot create
a forbidden cycle. Thus no two vertices of full degree at least four are
adjacent. Full degree in a rooted part counts internal edges and sockets
for the remaining edges. A cut's inward side is the leaf set on its side
away from s. Call the parts clean when there is no triangle or simple
4-, 8-, or 16-cycle.

A light part has at most seven sockets. A heavy part has eight sockets;
by hypothesis it is ordinary (does not contain t) and has no more than
four sites. Exhaustively enumerate heavy states by simple graphs on
one to four vertices, forbidding triangles, quadrilaterals and high-high
edges, then allocating eight sockets to bring all full degrees into
[3,8]. Exact isomorphism yields 18 physical types: nine of order at
most three and nine of order four. We permit all 18 regardless of how the
part was obtained. This handles nested heavy cuts, without a separate
case for how their descendants are parenthesized.

For a clean light part, the inductive invariant is that it either admits
a width-seven rebracketing with the very same graph and socket
multiplicities (normal), or is in a finite exceptional set. The two
sorts in the exceptional set are ordinary and one-defect (contains t).
The previously checked width-seven banks contain every normal part.
Base leaves are normal if light.

* Two normal light children combine to a normal light parent.
* For a heavy child with at most three sites and a normal light child,
  the previous tiny-branch repair supplies a width-seven tree, unless
  the join contains a high-high edge, which minimality excludes.
* With a four-site heavy child and a normal light child, literal
  joins plus rebracketing leave one ordinary and 33 one-defect
  exceptional seeds. In the two sorts, 4 of 5 and 516 of 549
  edge-minimality-compatible distinct outputs not repaired with the
  sibling frozen have full width-seven rebracketings.
* For two heavy children with a light parent, the prior check gives
  no clean joins when both have order at most three. A four-site
  child with a smaller heavy child gives three exact surviving types,
  while two four-site children give four. All seven rebracket to width
  seven. Both tests allow all physical socket matchings, not merely
  matching terminals or joining one edge at a time without cycle tests.
* It remains to close the exceptional sets. Each frontier state is
  joined against all permitted normal, heavy, and exceptional siblings.
  The one-defect sort can only pair with an ordinary sort. Heavy inputs
  range over all 18 physical types. At a light parent, only clean joins
  without high-high edges are retained. Two already-known exceptional
  states were tested when the later one entered the frontier, so the
  empty frontier proves closure over all pairs.

The closure stops in two rounds at **one ordinary and 39 one-defect
states**, all of boundary seven. In particular none reaches the
two-socket part H−s. If H−s is normal, adding back the leaf s yields a
width-seven carving of H, contradicting the previous width-seven
two-terminal result. This completes the proof in this scope.

#### Replay

Run `bash replay.sh` inside the companion archive. The earlier
width-seven banks are inputs; the replay checks their consumption and
replays the small-branch theorem used for the base transitions. The
underlying width-seven closure remains a separate proof. No Lean
The heavy-heavy runs are also checked independently by generating physical edge subsets and testing newly closed simple cycles.
verification is claimed. The next unrestricted case requires
handling a heavy branch with at least five vertices, or a heavy cut
whose inward side includes t.

### Annex 8: Five-site scope and terminal placement


**Computer-assisted theorem.** Let H be a finite simple graph with distinct
vertices s,t of degree two and every other vertex of degree at least three.
Assume H−s is triangle-free. Root a carving tree for H at the leaf s.
If its width is at most eight and every size-eight cut has an inward
side of at most five vertices excluding t, then H−s contains a simple
cycle of length 4, 8, or 16. No restriction is placed on how many such
cuts occur or where they meet. This is a restricted two-terminal
result, not a resolution of Erdős #64.

#### Extension of the four-vertex proof

In a fixed-carving counterexample with the fewest edges, no edge can
join two vertices of full degree at least four; deleting it preserves
all hypotheses. The full degree of a vertex in a cut part is its
internal degree plus its socket count. Cuts with at most seven sockets
are light and cuts with eight are heavy. A heavy part is ordinary and
has no more than five sites. Parts contain no triangle or simple
C4, C8 or C16.

The finite induction from the four-vertex proof still works: any clean
light part either admits a width-seven rebracketing with no changes to
the physical graph and socket multiplicities, or is in an exceptional
state set. The ordinary and one-defect sets are kept separate according
to whether they contain t. Normal parts can be represented by the exact
previous width-seven banks. Heavy parts are represented by **28** physical
types, including **10** on five sites. To enumerate them, take every
simple graph on one to five sites, rule out triangles and quadrilaterals,
and allocate eight sockets so every full degree is in [3,8] and the
full-degree-at-least-four vertices are independent. This enumeration
does not need to assume a specific derivation for a heavy state.

* For two light children that are both normal, keep their joining node.
  For a normal child and a heavy child of order at most four, reuse the
  earlier results and exceptional seeds (one ordinary and 33 one-defect).
* For a normal child paired with a five-site heavy child, enumerate
  all physical linkings to a light parent; discard forbidden cycles
  and disregard joins that rebracket keeping the normal child frozen.
  There are 70 ordinary and 4,421 one-defect exact types after testing
  edge minimality. Full-vertex subset DP rebrackets all but **4** and
  **405**, respectively. Independent Python and C++ implementations
  agreed on the complete one-defect failure list. For every subset S,
  its cut is the sum of full degrees minus twice the internal edge count.
  The recurrence accepts S iff its cut is at most seven and it is a
  singleton or has a split into two accepted nonempty subsets.
* If both children are heavy and one has five sites, there are no
  edge-minimality-compatible clean joins to a light parent against a
  child of order at most three or order five. Against a four-site
  heavy child there are six exact types, all rebracketable. Smaller
  pairs were settled previously.
* In the exceptional-state closure, pair every new state against every
  compatible normal bank, all 28 heavy states, and both current
  exceptional banks as applicable. Retain only physical clean light
  parents preserving full-degree independence. With two exceptional
  children, testing the pair when the later one enters the frontier
  covers it. The fixed point is reached in two rounds at **5 ordinary
  and 704 one-defect states**. Their cuts have sizes six or seven.
  No exceptional state can be the two-socket root H−s.

If H−s were normal, reattaching s to the same socket hosts would give
a width-seven carving of H, contradicting the width-seven two-terminal
theorem. This proves the stated extension for arbitrarily many
five-site heavy branches, including mixed and nested branches.

#### Reproduction

Run `bash replay.sh` from the companion archive. It replays the earlier
small-branch reductions, regenerates the five-site inputs, checks the
repair and closure counts, and compares the final exceptional banks
byte for byte. The width-seven state banks are supplied inputs from the
earlier, separately replayable theorem. This proof is not Lean-checked.

#### Removing the restriction on the placement of the second terminal

**Stronger two-terminal theorem.** In the theorem above, an inward
size-eight side may contain t. The bound of five vertices still applies.
There are **90** additional heavy one-defect types, generated just as
for ordinary types except with one full-degree-two site. This site is
distinguished by its degree; physical isomorphisms preserve it.

There are three new transitions at a light parent. Pairing a heavy
one-defect child with a normal ordinary child gives 362 distinct
edge-minimality-compatible states not repaired by freezing the ordinary
child. Exact full-vertex rebracketing repairs 340, leaving 22 new seeds.
Pairing a heavy one-defect child with an ordinary heavy child gives
515 distinct types, all repairable. The third transition, joining a
heavy one-defect child with an ordinary exceptional child, is included
in the rerun of the saturation (as is every original transition).
Two one-defect children cannot occur in a single rooted part.

Start from the earlier fixed point and the 22 new seeds. The enlarged
grammar closes in two rounds, at **5 ordinary and 717 one-defect
states**, again all of boundary six or seven. There is no exceptional
two-socket root, so the earlier conclusion follows without restricting
which side of any size-eight cut contains t.

#### A marked-edge result for ordinary graphs

Let G be a simple triangle-free graph of minimum degree at least
three, and e an edge of G. Suppose there is a width-eight carving
rooted at one endpoint r of e such that every size-eight cut has an
inward side of at most five vertices. Then G has a simple C4, C8 or C16
avoiding e.

For a hypothetical counterexample, minimize edges on the same carving
while **retaining e**. The high-high edge deletion argument need not
apply to e itself, but it still applies to every other edge. The marked
edge is incident to the external root r, so it is never an internal
edge of any part in the induction. Thus the independence filter is
valid on every internal edge the computation examines, even if both
endpoints of e are high. Every part inside G−r is clean: it does not
contain e, and by hypothesis G is triangle-free.

If G−r is heavy, at most five distinct hosts cannot receive eight
distinct edges from r in a simple graph. If it is light and normal,
the restored G has a width-seven carving and the earlier ordinary
marked-edge theorem applies. The five exceptional ordinary states are
checked directly. One has repeated socket hosts and cannot restore r
in a simple graph. In the other four, for **each** possible neighbor
whose root edge is marked, there is a two-edge simple path between
two *other* socket hosts. Restoring r closes a C4 avoiding the marked
edge. This proves the claim.

### Annex 9: Six-site closure


**Two-terminal theorem.** Let H be a finite simple graph with two
distinct bivalent vertices s,t and all other vertices of degree at
least three. Assume H−s is triangle-free. If H has a carving of width
at most eight, rooted at s, such that the inward side of every size-eight
cut has at most six vertices, then H−s contains a simple cycle of
length 4, 8 or 16. Such a side may contain t. No bound on the number of
cuts or on the order of the whole graph is needed.

**Marked-edge theorem.** Let G be a simple triangle-free graph of
minimum degree at least three. Let e be a specified edge, and assume
G has a carving with the same size-eight side bound when rooted at
an endpoint of e. Then G has a simple C4, C8 or C16 avoiding e.

These are computer-assisted extensions of the width-seven theorems
and the earlier four- and five-vertex analyses. They do not resolve
unrestricted Erdős #64.

#### Method

As in the earlier proofs, choose an edge-minimal counterexample on
the same labeled carving. Full degrees are internal degrees plus
unused edge incidences (sockets). No edge joining two vertices of full
degree at least four may remain, except possibly e in the marked-edge
problem, where it is retained in the minimization. That edge meets
the root, so the exception is never internal to a tested part.
Deleting a nonmandatory high-high edge can only shrink cuts and
cannot create any forbidden cycle.

A light part (at most seven sockets) is either physically rebracketable
to width seven with its external incidences unchanged, or represented
by an exceptional state. Heavy parts (eight sockets) are taken from
finite banks because they have at most six sites. Parts are simple
physical graphs with port multiplicities. The exact join tests all
permitted cross-incidence pairings and rejects creation of a triangle
or simple C4/C8/C16. Exact isomorphism (including socket counts)
is the only reduction in the closure.

A heavy ordinary part has all full degrees in [3,8] and no high-high
internal edge. A heavy one-defect part has one site of full degree
two and all the others in [3,8], with the same high-edge rule. Small
banks enumerate every graph and incidence allocation subject to
these rules, rejecting triangles and quadrilaterals (the other forbidden
cycles cannot fit in six sites). The ordinary bank has 45 types,
including 17 of order six; the one-defect bank has 201 types.
They are over-approximations: no reachability assumption is needed
to include a heavy state.

##### Ordinary heavy parts, including six vertices

Start with the previous five-vertex closure with ordinary heavy parts.
New heavy-heavy joins with at least one order-six child give 22 exact
types at light parents; all repair to width seven.

For a normal light sibling and an ordinary heavy order-six child, a
frozen-sibling subset test first discards rebracketable joins. Applying
edge-minimality and exact isomorphism leaves 114 ordinary and 6,085
one-defect types. The full-vertex DP keeps 12 and 793, respectively,
as potential exceptions. Seven one-defect types of order greater
than 20 were retained conservatively instead of running the full
subset DP on them. No state was discarded due to that cap.

The resulting closure, pairing all new light states against their
compatible normal, heavy and exceptional siblings, fixes after
three rounds at 33 ordinary and 2,466 one-defect types. These are
the only extra possibilities needed when all heavy cuts avoid t.
All cuts in these two exceptional banks have size 5, 6 or 7.

##### Include heavy parts containing t

An ordinary normal sibling joined with a heavy one-defect part
leaves 2,441 exact types after the frozen-sibling, edge-minimality
and isomorphism tests. Full-vertex DP retains 211 exceptions.
A heavy ordinary sibling joined with a heavy one-defect part leaves
1,236 exact light types, all repairable to width seven.
An ordinary exceptional sibling joined with a heavy one-defect
part gives 120 surviving raw rows; these are also admitted as
one-defect seeds. No transition with a one-defect child creates
an ordinary parent, so the ordinary bank stays fixed.

The last saturation only needs to join new one-defect light parts
against every compatible ordinary sibling (normal, light exceptional,
and heavy). At the fixed point there are **2,548 one-defect types**:
5 of boundary five, 156 of boundary six, and 2,387 of boundary seven.
No exceptional state can be the two-socket root H−s. A normal root
allows s to be restored in a width-seven carving, invoking the
prior two-terminal theorem. This proves the first result.

##### Check the ordinary marked root

If G−r (where r is the marked endpoint) is heavy, eight incidences
from r cannot go to distinct hosts among at most six vertices.
If G−r is normal, reattach r and apply the earlier width-seven
marked-edge theorem. For the remaining 33 ordinary exceptions,
literal restoration checks find 15 with parallel root edges, six
that create a triangle, and 12 that create a C4, C8 or C16 avoiding
each possible choice of marked root edge. A cycle through the root
is tested by searching for a simple path between two socket hosts
other than the host on the marked edge. Its internal length is 2,
6 or 14. This proves the second result.

#### Replay

Run `bash replay.sh` inside the companion archive. It includes the
previous five-vertex replay, checks all new join and repair counts,
and compares the fixed-point banks byte for byte. As before, the
initial width-seven banks come from separate replays. No Lean
verification or unrestricted width-eight claim is made.

### Annex 10: Seven- and eight-site closures


#### Scope

**Two-terminal case.** Let H be a finite simple graph with two distinct
bivalent vertices s,t and all other vertices of degree at least three.
Assume H−s is triangle-free. Suppose H has a carving of width at most
eight, rooted at the leaf s, and that the inward side of every size-eight
cut contains at most eight vertices. Then H−s contains a simple cycle of
length 4, 8 or 16. No restriction on the placement of t is needed.

**Marked-edge case.** Let G be a finite simple triangle-free graph of
minimum degree at least three, and e a specified edge. If G has a carving
of width at most eight rooted at an endpoint of e, with every inward
size-eight side having at most eight vertices, then G contains a simple
C4, C8 or C16 avoiding e.

The bound is on a side of each cut, not on the number of vertices in the
whole graph or the number of size-eight cuts. These are computer-assisted
special cases; the unrestricted conjecture remains open.

#### Inductive invariant

Fix the labeled carving and minimize the edge count of a hypothetical
counterexample. The degrees and cut bounds allow deletion of an edge
between vertices of full degree four or more. Deletion preserves
triangle/cycle exclusions and cannot increase a cut. In the marked case,
retain e, which is never internal to a part because it meets the
external root. Thus every examined part has no internal edge joining
two full-degree-at-least-four vertices. Full degree counts physical
edges internal to the part and the unused socket incidences.

An inward part is light if its boundary is at most seven and heavy
otherwise (exactly eight). Heavy parts have at most eight sites.
They are ordinary or one-defect according to the absence or presence
of t. Use finite heavy banks containing **every** physical graph and
socket allocation consistent with these conditions, rejecting C3,
C4 and C8 (C16 cannot fit). No connectedness is assumed. At a light
parent the inductive invariant is: either the exact physical part
admits a width-seven rebracketing without moving sockets, or it belongs
to an exceptional bank. Previously verified width-seven banks contain
all cases of the first kind. At a heavy parent the explicit heavy bank
already covers all possibilities, independent of the children. Thus the
induction allows any number and nesting of heavy cuts.

The joins exhaust physical socket matchings and explicitly forbid
parallel edges and new simple cycles of lengths 3, 4, 8 and 16. Two normal
light children give a normal light parent. When a normal light child
meets a heavy child, a subset DP first tries treating the normal child
as one group. If needed, full-vertex subset DP tries all binary splits.
For a vertex set S its cut is the sum of its full degrees minus twice
the number of internal edges. S rebrackets iff its cut is at most seven
and it is a singleton or splits into two rebracketable nonempty sets.
Rows with over 20 sites are retained as possible exceptions rather than
discarded by the full-vertex test. Heavy-heavy joins are tested in the
same way. Exact adjacency-and-socket isomorphism deduplicates retained
parts; no heuristic hash is allowed to merge non-isomorphic states.

The ordinary exceptional bank closes under joins with all compatible
ordinary siblings. The one-defect exceptional bank also accounts for
one ordinary exceptional sibling and one normal or heavy one-defect
child. With a one-defect light child already exceptional the only
possible sibling is ordinary, either normal, exceptional light, or
heavy. Testing every frontier against the relevant whole bank gives
a finite closure certificate when there are no new states.

#### Exact counts

| Bound on heavy side order | Ordinary heavy | One-defect heavy | Ordinary light exceptional | One-defect light exceptional |
|---|---:|---:|---:|---:|
| 6 (previous proof) | 45 | 201 | 33 | 2,548 |
| 7 | 78 | 486 | 46 | 3,508 |
| 8 | 153 | 1,246 | 47 | 4,005 |

The order-seven banks add 33 ordinary and 285 defect types, and the
order-eight banks add 75 and 760. An independent enumeration and
the literal subset recurrence verify that all 1,153 new heavy types
have a carving whose proper subparts are light. These checks do not
assume that a witness has connected shores; eight new seven-site
defect types and thirteen eight-site defect types are disconnected,
as is one eight-site ordinary type.

For a normal sibling and a new ordinary heavy child, the numbers of
distinct light outputs surviving the frozen-sibling test and edge
minimality, and the corresponding numbers retained after full-vertex
DP, are:

| New order | Ordinary candidates / retained | One-defect candidates / retained | Ordinary heavy-heavy light types |
|---|---:|---:|---:|
| 7 | 225 / 20 | 13,531 / 1,177 | 2, all repairable |
| 8 | 365 / 13 | 16,199 / 1,363 | 50, all repairable |

The corresponding new one-defect heavy tests use the whole one-defect
heavy bank of the current order bound. At order at most seven, the
normal-ordinary sibling test leaves 5,660 types and 501 retained after
full-vertex DP; all 2,576 compatible heavy-heavy types repair. At order
at most eight these counts are 15,589 and 918, and all 6,048 compatible
heavy-heavy types repair. Joins with exceptional ordinary siblings
are explicitly included. After taking the closure, exceptional
one-defect states at order bound eight have boundaries five, six or seven, so none
can be the two-socket part H−s. The normal-root alternative restores
s in a width-seven carving, invoking the earlier two-terminal result.

#### Marked-root finish

Restore the endpoint r of e to a candidate for G−r. If the part is
normal, the width-seven marked-edge theorem applies. If the part is
heavy, it has at most eight sites and must receive eight edges from r.
Simplicity forces exactly eight distinct hosts, namely all eight sites.
They cannot be independent: otherwise they would have full degree one.
Any internal edge between them yields a triangle with r, contrary to
the hypothesis. This also excludes the heavy root at smaller bounds
where there are fewer than eight hosts.

For exceptional ordinary light parts, the replay checks every physical
restoration and every possible marked neighbor. It rules out repeated
socket hosts, a triangle on restoration, or exhibits a two-, six- or
fourteen-edge simple path between two remaining socket hosts, giving
a C4, C8 or C16 avoiding e. The eight-site-bound classification is
15 invalid parallel restorations, 16 triangles, and 16 marked-edge exclusions.

#### Replay

Run `bash replay.sh` inside the archive. It verifies earlier referenced
proof layers, regenerates the order-seven and order-eight heavy banks,
and compares the final fixed-point banks to the supplied outputs.
The independent labeled order-eight generation temporarily uses about
1.6 GB of disk before exact isomorphism compaction; large intermediates
are removed once the bank counts and proper widths pass. The underlying
width-seven banks are separate previously verified inputs. This is
not a Lean proof.

### Annex 11: Nine- and ten-site closures; nested cuts


#### Theorems in this scope

Let H be a finite simple graph with two distinct bivalent vertices s,t
and all other degrees at least three. Suppose H−s is triangle-free and
H has a carving of width at most eight rooted at the leaf s, with every
inward side of a size-eight cut containing at most ten vertices.
Then H−s contains a simple C4, C8 or C16. Such a side may contain t.

Let G be a finite simple triangle-free graph of minimum degree at least
three and e a specified edge. If G has a carving with the same width
and size bound rooted at an endpoint of e, then G contains a simple
C4, C8 or C16 avoiding e.

The number of size-eight cuts and the order of the entire graph are
unrestricted. Erdős #64 in full generality and the width-eight case
without the size condition remain open.

#### Nested heavy parts are necessary starting at order nine

A rooted part is light if it has at most seven sockets and heavy
if it has eight. After edge minimization on the labeled carving,
no internal edge can have two endpoints of full degree at least
four. Full degree counts internal edges and external socket
incidences. The marked edge, if any, is retained during minimization
but is never internal to a part because it meets the root.

The previously proved order-eight invariant says that any clean light
part, with all its heavy descendants of order at most eight, either
rebrackets to width seven or lies in an exceptional state bank.
In that bank every ordinary part has at least 15 sites and every
one-defect part has at least 12. Thus every proper *light* child of
a heavy part of order nine or ten is normal: it has at most nine
sites, and its own proper heavy descendants have at most eight sites.
Every proper *heavy* child has smaller order. Starting with the
known heavy banks through eight, enumerate physical joins at
boundary eight and order nine, then add these outputs before
enumerating order ten. At each step keep precisely ordinary or
one-defect clean parts with no high-high internal edge, up to exact
physical isomorphism with socket multiplicities. This proves
completeness for every heavy part used in the induction.

An independent unordered graph atlas and the above physical joins
agreed exactly:

| Heavy part order | New ordinary types | New one-defect types | Ordinary requiring a proper size-eight cut | One-defect requiring a proper size-eight cut |
|---|---:|---:|---:|---:|
| 9 | 145 | 1,992 | 2 | 13 |
| 10 | 286 | 4,726 | 1 | 15 |
| Total through 10 | 584 | 7,964 | 3 | 28 |

The proper-cut widths come from exact subset DP checking all binary
splits. Disconnected shores are kept throughout.

A human-checkable illustration is the nine-vertex four-path theta:
two centers joined by four internally disjoint paths of lengths
2, 3, 3, 3. Put one socket at each interior vertex and one at one
center. Its total boundary is eight. If a top split separates
the centers it crosses at least four edges, so the child boundaries
sum to at least sixteen. If the centers are together, the other
side consists of path intervals, each with at most two sockets and
two crossing edges. Thus the boundary of the center side is at
least eight. The part fits width eight but a width-seven-only child
construction would miss it. Its full degrees are 4 and 5 at the
nonadjacent centers and 3 at every interior site. Its cycles have
length five or six. This is a witness against a generation shortcut,
not a counterexample to Erdős #64.

#### Light-state closure and terminal check

Normal children have the unchanged width-seven banks. A light part
either rebrackets to width seven without moving its sockets, or it
belongs to the finite exceptional bank for its terminal status.
We use exact physical gluing with no triangles, simple C4/C8/C16,
parallel edges, or high-high edges. The frozen-sibling subset test
and full-vertex subset DP verify rebracketings: a nonempty subset
has cut equal to the sum of its full degrees minus twice its internal
edge count, and it passes iff this is at most seven and the subset
is a singleton or splits into two smaller passing subsets. The
full-vertex DP may conservatively retain larger rows without
testing them. No such row is ever discarded by a size cap.

Pairing a normal light sibling with a new ordinary heavy child leaves
781 ordinary and 42,492 one-defect exact candidate types after the
frozen-sibling test. The full-vertex tests and final edge-minimality
filter retain 39 and 2,630 seeds, respectively. Allowing a new ordinary
heavy child against another heavy ordinary child leaves 48 exact light
types, all rebracketable. Saturating with t excluded from heavy parts
fixes after two rounds at 54 ordinary and 4,259 one-defect exceptions.

Allowing a new one-defect heavy child with a normal ordinary child
leaves 41,603 candidates, of which 2,362 survive the full-vertex and
edge-minimality tests. Newly enabled heavy-heavy pairs with one defect
leave 7,797 exact types, all rebracketable. The one-defect induction
starts from the completed prior bound, the ordinary-heavy stage,
these new seeds, and every join of an exceptional ordinary child
with any heavy one-defect child. It closes after one more round at
**4,293 one-defect exceptions**. Their boundary sizes are five, six and seven.

No final one-defect exceptional state is the two-socket root. The
normal-root alternative restores s to a width-seven carving and
invokes the earlier two-terminal theorem.

#### Ordinary degree-eight root shortcut

If the root has degree eight, its eight neighbors are distinct and
independent by simplicity and triangle-freeness. Choose two other
neighbors of each from the portion of the shore outside this set.
Their eight unordered pairs must be different or give a C4 in the
shore. They form a simple graph on the outside vertices. A C4 in
that graph lifts to a C8 through four distinct root neighbors, so
that graph must also be C4-free.

A C4-free graph on at most six vertices has at most seven edges.
Pad to six vertices; if maximum degree d is at most two this is
immediate. For d in {3,4,5}, take a vertex of that degree. Its
neighbors induce a matching and each nonneighbor can meet at most
one of them. Thus the edge count is at most
d + floor(d/2) + (5−d) + binomial(5−d,2), which is at most seven.
Eight distinct root neighbors therefore require at least seven
outside vertices: a heavy shore with size at most fourteen cannot
complete a clean degree-eight ordinary root.

For a light normal root the earlier width-seven marked-edge theorem
applies. For light exceptional roots, the direct replay enumerates all
possible restorations and choices of neighbor on e; any restoration
that is simple and triangle-free forces a C4, C8 or C16 avoiding e.
Of the 54 ordinary exceptional states, 15 cannot restore the root
without parallel edges, 18 would create a triangle, and each of the
remaining 21 forces a dyadic cycle avoiding every choice of marked
root edge.

#### Replay

Run `bash replay.sh` in the companion archive. The generator and
closure runs are literal finite checks. The earlier width-seven banks
are separately derived inputs. No Lean verification is claimed.

### Annex 12: Twelve-site theorem and the order-15 generation shortcut

Scope. Let H be a finite simple graph with distinct bivalent vertices s,t,
all other degrees at least three, and H−s triangle-free. Suppose a carving of
width at most eight, rooted at s, has at most twelve vertices in the inward
side of every size-eight cut. Then H−s contains a simple C4, C8 or C16.
No bound is put on the order of H, the number of cuts, or the placement of t.

Marked variant. Let G be a finite simple triangle-free graph of minimum
degree at least three and e a prescribed edge. Under the same width and
size condition with the carving rooted at one endpoint of e, G has a C4,
C8 or C16 avoiding e. These are computer-assisted results, not a Lean
certification or a solution to unrestricted #64.

1. Exact heavy and small-light states
-------------------------------------
A light part has boundary at most seven; a heavy part has boundary eight.
The full degree (internal degree plus external sockets) is retained during
physical gluing. Minimize counterexample edges on the same carving and
retain the mark if any. Edges with two endpoints of full degree >=4 can
be deleted, except for the marked edge, which is never inside a tested
part. Thus the no-high-high filter is safe. Simple physical joins reject
duplicate edges and newly created C3/C4/C8/C16.

The earlier order-ten analysis has minimum exceptional light orders 15
for ordinary parts and 12 for parts containing t. Every proper light
child of a heavy part of order at most 12 has at most 11 vertices, and
its own proper heavy sides have at most 10. Hence this light child is
normal (admits a physical width-seven rebracketing with identical
internal edges and socket incidences) and appears in the width-seven bank.
Heavy children have strictly smaller order. Exact top joins, with nested
heavy children allowed, therefore cover every permitted heavy part up
through 12.

  New order   ordinary heavy    one-defect heavy
  11           368               9,669
  12           687              19,160
  Total       1,639             36,793 (all orders through 12)

We also constructed the complete *light* banks at orders 12, 13 and 14,
using the exact preceding bounded banks. The counts and the global
closure are detailed below.

A normal light sibling with one of the new ordinary heavy children
produced 948 ordinary and 49,617 one-defect exact types surviving the
frozen-sibling repair test. Full-vertex width-seven repair retained 40
ordinary and 2,571 one-defect types as possible exceptions. The 34
new ordinary heavy-heavy light outputs all repaired. For a new
one-defect heavy child, the normal-ordinary sibling test left 73,076
types after frozen-sibling repair, of which 2,799 were retained after
the full-vertex test; all 6,664 compatible new one-defect heavy-heavy
outputs repaired. Joins with ordinary exceptional siblings are
included in the terminal-stage transfer. Any candidate above the
full-vertex DP cap was retained, never discarded on order alone.

Saturation without t-heavy parts closed at 54 ordinary and 4,353
one-defect light states. Allowing t-heavy parts fixed at 4,365 one-defect
light states, with positive boundaries five, six and seven. These transfers
exhaust physical socket matchings, deduplicate only by exact graph
isomorphism with socket multiplicities, and stop only at an empty
frontier.

2. Why small exceptional light children do not yet break top generation
------------------------------------------------------------------------
For a heavy part of order 13 or greater, proper light children can now
be exceptional; it is no longer correct to assume they rebracket
individually. To check whether they are actually indispensable, generate
every candidate output using one such child and a smaller sibling.
Two exceptional children cannot occur in these orders because any light
exception has at least 12 vertices.

For each candidate try every physical split by subset DP. A proposed
proper child is accepted with width bound seven if its boundary is
light and width bound eight if its boundary is heavy. The width of a
subset is tested with the literal sockets on the original part; no
port attachments or graph edges are changed. Thus an accepted split
uses only normal light or proper heavy children. Repeating this test
inductively across sizes shows whether the exceptional-child transition
is needed to generate any heavy state.

At orders 12, 13 and 14 there are respectively 4,136, 6,063 and
10,391 exact one-defect light types; exactly 1, 2 and 21 fail
width-seven rebracketing. Their ordinary counterparts number 107,
69 and 186, and all repair. The nonnormal light children lead to
4, 16 and 149 candidate heavy-parent types at orders 13, 14 and 15.
Every one of the 169 candidate types has an alternative top split
whose light children are normal. Heavy children on that split have
width at most eight, and are strictly smaller; the prior step in
the induction supplies their normal-light tree. Thus through order
15, heavy-bank generation can still omit exceptional light
children without losing any heavy state. This does NOT eliminate
nested heavy cuts, which are necessary starting at order nine,
and does NOT prove a fifteen-vertex graph theorem.

3. Root tests
-------------
The exceptional defect bank never reaches a two-socket part. A normal
H−s restores s in width seven, where the earlier theorem applies. For
ordinary G−r, a normal light part likewise reduces to the earlier
marked-edge result. The exceptional ordinary roots are checked
literally on restoration and for each possible marked neighbor.
An eight-socket root would need eight distinct independent neighbors.
Choose two outside neighbors of each, using minimum degree three.
The resulting eight pairs must be different (else C4) and form a
C4-free graph (else the lifted C8). Six outside vertices can support
at most seven edges in a C4-free graph, so a clean eight-socket root
needs a shore of at least 15 vertices. This excludes a heavy root in
the theorem's scope.

The 54 ordinary exceptional roots are the same physical types as
before: 15 produce parallel edges on restoration, 18 produce a
triangle, and each of the remaining 21 has a C4, C8 or C16 avoiding
every possible prescribed root edge.

4. Replay and remaining limit
-----------------------------
The companion replay regenerates the banks, checks the exact
small-light dependency tests, and checks the final closure. The
width-seven starting banks and the earlier through-ten result are
separate prior proofs. Unrestricted width eight and unrestricted
Erdős #64 remain open.

### Annex 13: Exact finite interface and separation of pair-only spectra

This is a verified method checkpoint, not a new cut-side bound or a solution
of Erdős #64. The proved graph theorem still has the ten-vertex inward-side
cap for size-eight cuts. The interface lemma below has no fragment-order cap.

1. Exact compositional interface
--------------------------------
A part has distinct labeled sockets, each hosted at a vertex. The signature
keeps the partition of sockets by host and the bit saying whether each host's
full degree is >=4. Keep ordinary and one-defect states in separate sorts.

For every matching M on a subset of the sockets, record the set of achievable
TOTAL internal lengths of a family of mutually vertex-disjoint simple paths
following that pairing. A path of length zero can connect two sockets at the
same host. It occupies that host. For a matching of k paths, retain only total
lengths 0 through 16-2k. Do not record each path's length separately.

To join two clean parts on an injective matching of their sockets, choose two
path-family records using exactly the same active subset of joining edges.
Compress every path to an edge between its two socket labels, and add the
active joining edges on these abstract labels. Components are paths and
cycles. A cycle witness uses a single cycle component and no path components;
its length equals the two family totals plus the number of active joins.
Reject lengths 2, 3, 4, 8 and 16 (2 checks parallel edges), and reject any
new edge joining two high hosts. A parent path-family witness uses only
path components; read the induced pairing of the surviving endpoint
labels and add the same length totals. Empty child families are allowed.

This gives both directions, not only a one-sided bound: restricting an
actual cycle/path family to the children supplies the records, and choosing
witnesses for the child records and adding the seams supplies literal
vertex-disjoint paths or a simple cycle. Each child already enforces
vertex-disjointness even where distinct socket labels share a host, and
opposite shores have disjoint vertex sets. A single completed cycle is
tested separately; path-family production may ignore cyclic components.

The length budgets are closed under the operation. In a parent witness
with k paths and f used joins, a child contributing k_A paths has at most
2k+f endpoints. If the two children's length sums are x and y,
x+y+f<=16-2k, hence x<=16-(2k+f)<=16-2k_A. The other child is analogous.
For a single completed cycle f is even, k_A=k_B=f/2, and x+y+f<=16
already gives both child cutoffs. Thus omitted records cannot hide a
short witness or alter any recorded parent family.

For eight sockets there are 28, 210, 420 and 105 nonempty matching
shapes of sizes 1 through 4. Allowing 15, 13, 11 and 9 lengths
respectively gives 8,715 bits for the path-family component, plus the
host partition, high bits and defect sort. The exact transition state
space is finite, independent of the underlying number of vertices.
This is not an assertion that its full width-eight saturation is small
or has completed.

2. Pair-only signatures provably fail
------------------------------------
Ports a,b,c0,c1 are hosted at points A,B,C,C of a path A--C--B, with
each segment of length five. Compare the path with the same graph
having an internally disjoint length-ten A-to-B bypass. The latter
has a single internal C20. Both parts have identical single-pair
length sets through 14: A-B=10, A-C=B-C=5, C-C=0. The bypass gives
alternate A-C and B-C lengths of 15, which exceed the single-pair
budget. The socket partitions and high bits also agree.

In only the bypass part, a length-ten path A-B can be realized
disjointly from a zero-length C-C path. Attach one outside length-zero
path between a and c0 and one length-two path between b and c1, using
four joining edges. The path part completes to exactly cycles 7 and 9.
The bypass part also completes to a C16 (plus other cycles). This
is an interface counterexample on internally clean fragments, not
a minimum-degree-three counterexample to the conjecture.

3. Contextual dominance and actual compression
-----------------------------------------------
The replacement order can let the weaker host partition refine
the stronger partition, let each high bit decrease, and require
each weaker length set to be included in the stronger one on matched
socket labels. Keep the defect sort unchanged. The necessity
direction: every completion and path-family witness of the weak
profile is also available in the strong profile. Thus replacing a
strong state by a reachable weak state preserves existence of a
clean completion. It preserves compatible roots: distinct strong
hosts stay distinct in the weak partition, and high-high rejections
cannot be created by lowering bits. This dominance is stable when
joining a common context. Do not use a replacement if the proof
needs to preserve a separate order/cut-side size constraint without
tracking it.

In the actual ten-site banks, exact equivalence alone did not compress
a single state: 584/584 ordinary heavy states, 7,964/7,964 one-defect
heavy states, 54/54 ordinary exceptional light states, and 4,293/4,293
one-defect exceptional light states had distinct exact profiles.
There were no dominance drops among the 584 ordinary heavy states
with partition and high colors required equal. The relaxed order
did drop 3, retaining 581. This is a sound reduction but not yet a
practical shortcut to unrestricted width-eight closure.

4. Replay
---------
The attached ZIP contains the exact transfer, randomized and planted
controls, a standalone four-socket witness, the width-four closure
control, and the earlier physical banks for benchmarking. The
abstract transition was compared to literal graph reconstruction over
3,162 seams: 2,100 draws from the ordinary graph banks, 112 full or
cut planted cycles, and 950 generated sparse controls. For every clean
seam the full produced signature agreed; both implementations agreed
on rejections as well. All four forbidden cycle lengths and parallel
edges were exercised. The width-four exact closure fixed in six
rounds at three ordinary and ten defect signatures; the only
two-socket defect signature has coincident hosts. This is a control
for the algorithm, not a new width-four result. No Lean claim.

Next: optimize profile pair transfers without inserting a false
pair-only compression, or prove stronger domain-specific dominance.
Do not expect mere exact-equality deduplication to reduce the currently
known physical banks.

### Annex 14: Sharp thresholds for the short-cycle conclusions

The power-of-two cycle conjecture is not solved. This separate, verified
result says exactly when C4 and C8 stop being sufficient in two of the
carving-width statements used in the investigation.

1. Ordinary and marked-edge graphs: threshold six
-------------------------------------------------
Every finite simple triangle-free graph G of minimum degree at least three
and carving width at most five has a C4 or C8 avoiding any prescribed edge.
At width six this fails, even without the requirement to avoid an edge.
There is a 30-vertex cubic graph of carving width exactly six with neither
a C4 nor a C8, but with a C16.

For the lower bound, root the carving at one endpoint r of the marked
edge. Minimize the edges of a hypothetical counterexample while retaining
that edge. Any other edge between two vertices of degree at least four
could be deleted, preserving both minimum degree and the original carving
width bound. The sole possible retained high-high edge meets r, so no such
edge is internal to any part. G−r has no triangle, C4 or C8 because it
does not contain the mark. Seed physical states with one vertex of full
degree 3, 4, or 5. At each binary split enumerate all possible pairings
of socket incidences between the children, retaining cut size at most five.
Reject a parallel edge, a newly formed triangle, C4 or C8, and a new
high-high edge. Do not reject a C16. Compact only by exact graph isomorphism
preserving socket multiplicities, with hashing only as a filter.

The ordinary bank reaches a fixed point with nine states: one of boundary
three, two of boundary four and six of boundary five. Six have repeated
socket hosts and cannot restore a simple root; the other three produce
a triangle upon restoration. This excludes a marked-edge counterexample
and, in particular, any ordinary graph at width at most five with neither
a C4 nor a C8.

For the width-six witness, use N=5 blocks, each a 6-cycle with local edges
04, 05, 12, 13, 24, 35. Between block i and i+1 modulo N add the directed
(not oriented in the resulting graph) connections from types 2 to 0,
3 to 1, and 5 to 4. The block tree
((0,(4,2)),(1,(3,5))) and all successive whole-block unions give a
carving of width six, checked against all physical cuts. Number vertices
6i+j. Direct cycle enumeration verifies there is no C3, C4 or C8.
A literal C16 is
0,4,2,1,27,29,24,20,19,15,17,12,8,7,3,5,0.

The same ring construction gives a clean-through-eight family at all
N>=5. The replay checks N=5..9. A cycle of length at most eight in a ring
with N>=9 cannot wind all the way around. If it spans d seams on a
proper interval it crosses each at least twice, so it fits within five
successive blocks, a window already checked in the N=9 ring.

2. Two-terminal graphs: threshold five
--------------------------------------
Let s,t be distinct bivalent vertices of a simple graph H, and let all
other vertices have degree at least three. If H−s is triangle-free and
the carving width of H is at most four, then H−s has a C4 or C8. At width
five this fails. There is a 22-vertex H, itself triangle-free, such that
H−s has no C4 or C8, and has a C16. Its carving width is exactly five.

Use the same edge-minimality and physical gluing, with the extra
one-defect sort generated from a single bivalent vertex t. Only one child
of a join may contain t. At width four, the exact closure stabilizes at
three ordinary and ten one-defect states. Its only boundary-two
one-defect state is the singleton t with both sockets at that vertex.
Restoring s there would require parallel edges. This rules out the
two-terminal counterexample through width four.

At width five the seventh ordinary/defect expansion first finds a
boundary-two state with distinct socket hosts. Two rows are returned.
For each, a separate literal subset-cut DP produces a width-five binary
carving, and the supplied graph checker rechecks every cut after
reattaching s. Both restored graphs have 20 degree-three and two
degree-two vertices; s=21 in the zero-based labeling. H−s has no
C3, C4 or C8. The two answers have these C16s in H−s:
- t=17: 0,1,3,4,18,17,16,10,9,11,13,12,15,14,7,2,0.
- t=12: 0,1,19,18,20,11,10,12,8,14,13,15,6,3,4,2,0.
These are not claims of minimum graph order. They establish the least
carving width, together with the width-four exclusion.

Replay: run bash replay.sh in the archive. It regenerates the low-width
physical closures, checks the marked roots, reconstructs and literally
checks the width-five trees and all explicit cycles, and checks the
ordinary ring. No Lean certification is claimed.

Practical consequence: a width-eight proof cannot omit the C16 channel.
C16 is already indispensable two widths earlier in the ordinary case,
and three widths earlier in the two-terminal case. The previous
ten-vertex inward-side theorem (which includes C16) is unaffected.

## Replay archive manifest

| Archive | SHA-256 |
|---|---|
| `Erdos64_Width_Seven_Replay.zip` | `0f8aa9bc95bd17b931138574d73f1eacb410c0c4030985b738e7d5c2eb945892` |
| `Erdos64_Mabel_Research_Packet.zip` | `61f42235a92fad02cf26a2329c5eb5811f89a46ddc953d6e7139fa5b05c97aee` |
| `Erdos64_Terminal_Route_Replay.zip` | `2817b6f6d6f919f85e9235c27d4b3c1e3ac41a17a1df849d11b4308aecb2cfff` |
| `Erdos64_Width_Seven_Two_Terminal_Replay.zip` | `451d8959c0e8c320441bec67fc65f6da6afc15ecdb6fcd7ead4466d7d65b4d95` |
| `Erdos64_Width_Eight_Tiny_Branches_Replay.zip` | `3f9710ca3ed8ff0a70a99f54be527cec98fa1fedd0b743c0d398e7504f6e083b` |
| `Erdos64_Width_Eight_Tiny_Branches_Continuation.zip` | `ca9f490988093f6745ba93304a1b7f861fccaf4463e28258d188b96c998d56bb` |
| `Erdos64_Width_Eight_Four_Vertex_Replay.zip` | `3c1f2d50284b97d53d1f98fd9677e351b427db4de1c7649e04b991e244df1893` |
| `Erdos64_Width_Eight_Five_Vertex_Replay.zip` | `bad55648bb362edde5be8293cf4021960a6b1c5f4f8fae706e6d91e31dc082a1` |
| `Erdos64_Width_Eight_Six_Vertex_Replay.zip` | `6d42f2700e99d93994b44a89484ad2931e11a17efab97cbb6a3f374d582877cb` |
| `Erdos64_Width_Eight_Through_Eight_Replay.zip` | `160817d96cef4993ed1eb02f49eb806a5f19495ecd246963975c4558f369a6f6` |
| `Erdos64_Width_Eight_Ten_Vertex_Replay.zip` | `9096435217c186bb26355f774f4e499eb8f601f85e2f14004071be51e787fe9b` |
| `Erdos64_Exact_Interface_Replay.zip` | `82bd966509ec746bdf17c8df7ce5a04957c738379778a32f4fc0e1d807fb08f1` |
| `Erdos64_Sharp_C16_Thresholds_Replay.zip` | `df2c434605e41640429075259395c80746b6d4ee59c6326488262b42294a53c2` |
| `Erdos64_Twelve_Site_And_Light_Side_Replay.zip` | `7487785133284f2cff84865113422439452445f55f230fe8a3e80085f1f7253c` |
