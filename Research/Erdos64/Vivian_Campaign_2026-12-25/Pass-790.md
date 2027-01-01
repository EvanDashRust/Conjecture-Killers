# Pass 790 — The complete six-jump early-layer ledger and exclusion of the lowest order budgets

1 January 2027 UTC. **Erdős #64 remains OPEN.** Pass 789 used a bounded interval prefix to exclude the singleton-terminal escape. We extend its analytic generation and exact local audit to **all** 2,720 possible labelled root-free six-jump three-parent intervals from Pass 786, not just the doubled-W singleton profiles. This gives a much smaller joint radial collision ledger. For the most compressed resulting budgets, a separate bounded-layer completion excludes every extension using only C4/C8/C16. The branch examined is cubic bipartite with radius six; we do not assume that an unrestricted minimum belongs to that class.

## 1. General local prefix, valid beyond radius six

Consider a cubic bipartite graph avoiding C4,C8,C16 and having a root o with an actual root-free three-parent merger v at depth six. V is a sink relative to depth (three inward edges), not necessarily the only or even a maximal-depth site. Its complete a-to-v geodesic interval with a=o has the 2,720 profiles and 28 sorted branch-size rows of [Pass 786](Pass-786.md). Allow all W sizes \(d_Z=0,1,2,3\). This is the sole bounded interval enumeration used for the starting graph.

As in [Pass 789](Pass-789.md), complete the first two layers to the actual root's three U neighbors and six distinct X children, with the interval's missing sites genuinely outside it. Multiple-parent layer-three sites are root-free jump-three mergers, with two or three actual X parents from distinct U branches. Multiple-parent layer-four sites have exactly two inward parents, jump three with a mandatory U ancestor; their Y parents have unique X predecessors in distinct X sites under the same U. These are the direct mandatory-jump and short-interval results of Pass 784, independent of whether v is terminal.

For each fixed profile:
* Enumerate all possible new multiple-parent Y stars at layer three outside the interval using the actual free X degree slots and branch condition. Add a fresh Y only if no old literal path of length 2,6 or14 joins any two of its parents. This is the exact new C4/C8/C16 test, since a new simple cycle must use two of the new star edges.
* At every choice of such stars, fill all remaining X slots by distinct private unique-parent Y's. These give the full layer three. They cannot introduce a cycle at this stage. The ordering merely names those distinct exterior neighbors; we do not assume anything about their future contacts.
* Enumerate all subsets of exterior layer-four two-parent stars on actual eligible Y pairs, with degree capacities and the same literal cycle screen. For each choice complete all remaining Y slots by distinct unique-parent Z sites. This supplies the whole layer four. No cap on the number of layer-three mergers or four-layer mergers is used in this prefix calculation.

The incoming edges of the initial interval are all specified and inward-closed, so it is correct to add only fresh external targets rather than new parents of its old sites. Each multiple-parent star set is enumerated in increasing fixed order. Duplicate same-parent stars are impossible (C4). Ordinary one-parent targets may be named in fixed parent order. Every possible actual host with the selected interval therefore has a representative among these layer-four prefixes. We claim neither completeness nor existence of the *full* host from a surviving prefix.

## 2. The joint shallow collision ledger

Let \(e\) be the excess inward incidence count at layer three (above one incoming edge per vertex), and \(m\) the number of multiple-parent vertices in layer four. These latter sites all have precisely two inward incidences, so m also equals their excess incidence count. Across all complete layer-four prefixes in the above generation, the possible joint records \((e,m)\) are exactly the following in the relaxed prefix grammar:

| e | m | accepted prefix occurrences |
|---:|---:|---:|
|0|0|942|
|0|1|2,775|
|0|2|2,182|
|0|3|1,158|
|0|4|160|
|1|0|755|
|1|1|2,576|
|1|2|3,668|
|1|3|1,838|
|1|4|256|
|2|0|156|
|2|1|180|
|2|2|116|
|3|0|12|

The counts include repeats across different choices of initial interval or residual symmetry, and are not a count of nonisomorphic physical graphs. The *necessary support* is what matters. In particular \(e\le3,\ m\le4\); if \(e=2\) then \(m\le2\); if \(e=3\) then \(m=0\). For profiles actually using all three root U branches the maximum m is only three; when all three W sites are doubled it is at most two, agreeing with Pass 789. These restrictions apply to the wider local setting of §1, regardless of what the rest of the host does outside the prefix.

This is a quadratic-width-stage generation of actual mandatory mergers, rather than an assumption about independent abstract branch choices. The [receipt](check_pass_790.txt) includes every separate profile row, its exact joint support/counts and the full combined table. It is an exact bounded local audit; it does not claim that any accepted prefix extends to a cubic dyadic-free graph.

## 3. Consequences for a radius-six globally least cubic bipartite candidate

For this section assume the full graph is a globally least minimum-degree-three dyadic-free counterexample which is cubic and bipartite and has a center o of eccentricity six. The earlier terminal comparison, Passes [785](Pass-785.md), [787](Pass-787.md) and [789](Pass-789.md), gives at least two root-free six-jump terminal mergers, conditional on the earlier comparison screens for the restricted radius-six case. In particular one actual selected interval exists and the joint table of §2 applies.

Let \(t=|S_6|\). Exact bipartite cubic layer degree identities now give
\[
\begin{aligned}
 (a_0,\ldots,a_6)
 &= (1,3,6,12-e,\ 24-3e-m,\ 16-2e-m+t,\ t),\\
 n&=62-6e-2m+2t,\\
 c_5&=32-4e-2m-t .
\end{aligned}
\]
Here \(c_5\) is the total excess of inward parent incidences above one at layer five. Derivation: b_2=12, \(a_3=12-e\), \(b_3=24-3e=a_4+m\), \(b_4=48-6e-3m\); and at the terminal layer \(b_5=3t\), hence \(3a_5=b_4+b_5\). In particular \(t\le32-4e-2m\) and t≥2.

The terminal quotient K from Pass 785 has an edge of common physical price two through each unique-inward layer-five site. Its precise degree deficit from three equals the number of **two-inward** layer-five sites: a parent with one inward edge gives an actual K edge; a parent with two inward edges has exactly one outward neighbor, missing one K incidence at that terminal vertex; a pure-three inward layer-five sink has no outward edge at all. Thus if \(d_5\) counts those two-parent sites, \(c_5\ge d_5=\sum_{x\in K}(3-\deg_K(x))\).

In fact \(d_5\ge3\) using the same archived two-defect circumference≤40 screen as earlier passes. K is nonempty simple and dyadic-free, of order \(t\le32\). If \(d_5\le2\), it either has minimum degree at least two and at most two bivalents, or has a sole degree-one vertex and all others degree three. In the latter case remove the leaf, leaving a nonempty minimum-degree-two graph with one bivalent; simplicity makes a one-vertex remnant with these degrees impossible. An isolated site already costs three deficits. Both alternatives are forbidden by the screen. (As previously noted, its heavy mathematical enumeration is computer-assisted and not independently rerun end-to-end here.) This gives
\[
         t\le29-4e-2m,\qquad
         n\le120-14e-6m\le120.                              \tag{1}
\]
This is an explicit **restricted radius-six order ceiling** and a stronger layer budget than the crude cubic branching count. It does not bound arbitrary-radius or general-degree candidates.

From §2, the maximum \(6e+2m\) is eighteen, attained only at \((3,0)\); the next value sixteen only at \((2,2)\). Before the following additional audit, n≥48 follows with t≥2. The main point is that the most compressed layer budgets correspond to very few actual labelled prefixes, not merely an inequality on sizes.

## 4. Complete the four most compressed prefix rows

We take all accepted completed layer-four prefixes from §2 with \((e,m)=(3,0),(2,2),(2,1),(1,4)\). There are 12, 116, 180 and 256 occurrences respectively. For the first row replay all twelve. For (2,2), reduce to eight representatives with multiplicities \(12,12,12,4,24,12,24,16\). The final two rows together reduce to eleven representatives (nine of (2,1), two of (1,4)), with full multiplicities in the receipt. Both reductions use sorted color-refinement signatures only as a bucket, then an exact depth-preserving adjacency-bijection backtracking check. Each accepted map is literally verified on every vertex pair. Thus each discarded occurrence is actually isomorphic to a tested prefix, preserving root, original interval and layer order; all remaining slots and future degree obligations are invariant. In particular we do not skip graphs merely because their color-refinement hashes agree.

For all four rows the remaining extension is a finite directed-layer completion, not an unconstrained graph-order census. Layers zero through four are already complete. Their actual outward incidences are grouped into new layer-five stars of size one, two or three, filling every unused layer-four slot. Existing interval W sites have all inward parents already specified, so no such group targets an old W. Each new layer-five multiple-parent vertex has measured mandatory LCA of its actual parent set at height either three or five (power jumps two and four forbidden). A pure-three layer-five site must have jump five, since a nonroot jump-three merger cannot have three inward parents. These necessary filters use the exact dominator intersections on the already complete parent layers, not a guessed future dominator tree. Every actual new star is also screened by literal old paths of lengths 2,6,14 before insertion.

After completing layer five, group all its remaining outward slots into pure-three terminal stars at layer six. The original terminal sink v is already complete. Every new terminal merger must have mandatory jump five or six; a jump-three merger cannot be pure-three with nonroot idom. We keep at least two root-free terminal sites including the original v, as required by the earlier comparison-based exclusion. Every new three-parent star is again screened for literal C4/C8/C16. A full completion with all physical degrees correct would be recorded as an unresolved survivor, even if it might contain a longer dyadic cycle; no such completion occurs. Thus this bounded completion does not claim to check C32 or longer cycles.

Completeness of the incidence partition: at each step take the least label of a parent with remaining outgoing capacity, choose the other distinct available parents of one of its new children, and repeat. If that least label remains available, the additional-parent tuple is required to be nondecreasing, which merely names its unordered children in a deterministic order. Any physical completion can be ordered this way, including identical unique-parent children; labels and edges of the original prefix are unchanged. The next layer is created only after the previous is completed. No target in the existing geodesic interval gains a new inward edge. A graph with the given radius-six prefix and no powers must appear among these completions.

[Replay and literal counters](check_pass_790.js) complete all twelve, eight and eleven representative searches, with no search-size or time abort (the first two and the last two rows were executed in separate traversals; the archival replay combines them). No full completion satisfies the necessary conditions in any of these four rows. The receipt includes exact counts of C4/C8/C16 refusals and completed fifth-layer configurations. In the (2,2) and (2,1) rows some legal individual terminal stars survive, but none complete every layer-five slot under the conditions. This is why the conclusion concerns the full bounded completion rather than one isolated star test.

## 5. New restricted bounds and remaining problem

The three largest values of \(6e+2m\) (eighteen, sixteen and fourteen) are now excluded for the restricted radius-six case. All remaining prefix budgets have \(6e+2m\le12\), and t≥2, so
\[
 \boxed{\quad 54\le n\le120
   \quad\text{for a globally least cubic bipartite radius-six
   counterexample, under the prior finite comparison inputs.}\quad}
\]
Additionally \(e\le2,\ m\le4\), and if e=2 then m=0. If e=1 then m≤3. The next budget rows are \((2,0)\) and \((1,3)\); their local-prefix support is already enumerated. It may be possible to close further rows by actual layer completions or a more general structural contradiction. The independent prefix theorem in §2 applies to any root-free pure-three six-jump site in a cubic bipartite graph, even if the rest of that graph continues beyond depth six; the complete-layer-six exclusions and order window are restricted to a center of eccentricity six.

This is a bounded-radius necessary window rather than a global finite ceiling or a universal vertex/radius floor. It makes one special surviving branch of the user's radial strategy much more concrete, and leaves the general expansion question open. Every geometric move uses actual mandatory geodesic geometry and real cycle-path screens. Computer-assisted finite comparison inputs (especially the two-defect circumference-40 screen) retain their previously reported independent-audit limitations. No full Lean proof or general Erdős #64 solution is claimed. Native Dot compute only.
