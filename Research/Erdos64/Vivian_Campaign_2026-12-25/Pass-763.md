# Pass 763 — Five, six, seven, eight and nine-edge geodesic escape: complete local proofs

1 January 2027 UTC. **New computer-assisted local theorem.** The four-edge geodesic escape of [Pass 759](Pass-759.md) extends through **nine physical edges**, at arbitrary degree and without any ambient order bound. This is a finite rooted-profile argument, not a graph-order census. I credit the independent contact-pair/DFS insight received at 12:58 UTC for exposing the appropriate finite-height decomposition. Its preliminary high-degree-only threshold is superseded here by an empty root profile roster for each of five lengths. No radius-six exclusion or full solution is claimed.

## 1. Statement

Let \(k\in\{5,6,7,8,9\}\). Let \(Q=p_0,p_1,\ldots,p_d\), \(d\ge k\), be a geodesic in a finite simple graph G with no dyadic cycle. Set \(x=p_0\). For any connected component C of \(G-V(Q)\) adjacent to x, suppose that all C-sites within distance \(k-1\) of x in G have degree at least three in G. Then there is a simple physical path of exactly k edges starting at x and otherwise wholly within C.

In particular a full-degree endpoint of a genuine geodesic has such an escape, once the stars in the stated neighborhood off the geodesic are full. This is stronger than a minimum-degree hypothesis on the entire graph: Q-sites need not be full, and the last site of the escape need not be full.

For a shorter Q the same conclusion follows if desired by appending a private dummy tail to its far endpoint to reach k labels. This creates no cycle, preserves the geodesic and does not change C or its stars; no degree premise is imposed on the dummy Q-labels. We use actual original Q sites whenever available.

## 2. Exact DFS induction

Suppose no k-edge escape into the chosen C exists. Run ordinary undirected DFS from x through C, omitting all Q sites other than x. Since C is connected and sees x, the DFS tree of this single component has one root child at x. Every root-to-site DFS path is simple and off Q after its initial vertex, so the depth is at most \(k-1\). All C-sites are therefore full. Every non-tree edge connects an ancestor to a descendant; otherwise DFS would have explored the second subtree during the first. There can be no edge between two incomparable child subtrees.

For a DFS vertex at depth t, label its actual ancestors \(u_1,\ldots,u_t\) along the root path. Use coordinate \(-j\) for \(u_j\), coordinate 0 for x, and coordinate i for \(p_i\), \(1\le i\le k\). There is a real unit-edge spine on the coordinates \(-t,-t+1,\ldots,0,\ldots,k\). Every contact of a site in a child subtree W to outside W is to this spine's label set, regardless of degree:

* an off-Q neighbor outside W must be an ancestor, by DFS;
* if a site of depth at most \(k-1\) sees \(p_i\), walking from x along its actual DFS ancestors and then that incidence has length at most k. Hence \(i\le k\) by geodesicity.

Record a profile at depth t as the exact exterior neighbor set of the child root, plus the unordered family of profiles below that root at depth \(t+1\). It includes every ancestor contact, even redundant ones, not merely a spanning tree or a degree-reduced sample. Once all levels are specified, the profile encodes the actual induced child subtree with every edge to its named boundary labels. Edges between older spine labels other than consecutive spine edges may be omitted for the necessary tests: adding them cannot turn an invalid support into a legal embedding.

The independent DFS-contact lemma gives one general finiteness proof for k=5 and 6: merge the exterior labels of a subtree to a free center (first handle a multiply served site giving price two), use the radius-five theorem since the subtree is within \(k-1-t\le5\) of the merged center, and open a genuine dyadic-price path between actual boundary labels. Sibling subtrees have disjoint interiors, so identical endpoint-pair/price tickets are impossible. A rooted path bound inside W gives price at most \(2(k-1-t)\). This gives an absolute branching cap with no maximum-degree assumption. Refinements include forbidding any ticket whose physical price plus the spine gap is dyadic, and imposing \(j+\text{price}\le k\) when an endpoint is the off-Q ancestor of depth j (start along that ancestor prefix and stop before the other label). Rather than use the resulting huge caps, the actual profile induction below makes the needed multiplicity test directly, extending beyond the radius-five license.

### Exact bottom-up recurrence

At parent depth \(k-2\) the child can have no child of its own; thus enumerate every exterior contact subset, requiring inclusion of the DFS parent and full degree. The only prefilters on contact masks are literal elementary necessary conditions:
1. two exterior labels at spine gap g with \(g+2\) dyadic would form a physical forbidden cycle through the child root;
2. two contacts on Q with gap exceeding two would shorten its geodesic via the child root.

Given all valid profiles at parent depth \(t+1\), enumerate **every compatible family** of them on the extended spine, where the new root has coordinate \(-t-1\). Test two identical copies of each profile in advance. Every such duplicate test is invalid in the completed runs, so an actual sibling family contains at most one copy of each profile. This is checked by constructing its physical two-copy graph, not by an assumed non-repetition or by a combinatorial hash. Enumerate all subsets of the resulting finite profile list by increasing index, pruning only when the union graph itself fails a necessary test.

For every compatible family and every exterior contact mask of the new root which includes its parent, retain it when the root has full degree and the actual constructed support passes the tests. Root degree is the number of listed exterior contacts plus the number of descendant contact incidences to this exact root coordinate. This includes non-tree back edges from any depth, not just child-parent edges. All older descendants were already full by induction and retain their stars. The complete resulting profiles form the next roster at depth t.

Inductively any actual putative obstruction appears in this roster: select its true DFS child family, which individually appears at the next level, keep all actual contacts, and order siblings by roster index. No incompatible duplicate can occur. Every pruning disallows an actual physical subgraph of the purported obstruction, as detailed next. Thus an empty roster at t=0 excludes every possible off-Q component with an x incidence, not just small graph examples.

### Necessary graph tests

Each test constructs the actual unit-edge spine and all the private physical profile vertices and edges. It refuses:
* a square (two distinct vertices with two common neighbors);
* any actual Q shortcut, by BFS between each pair of Q labels;
* an actual k-edge simple path from x avoiding Q other than x;
* any dyadic cycle of length 8,16,... up to the number of vertices of the constructed graph, tested by simple-path DFS with the least vertex as start.

The path escape test considers the genuine negative-coordinate ancestor vertices as possible off-Q path sites, not merely the newly constructed subtree interior. Square and longer-cycle tests refer to actual vertices, not a metric shortcut or code-level hash. A duplicate sibling graph is tested in the same way. In particular absence of a tested duplicate holds for the exact physical support, regardless of extra edges omitted among older spine labels.

If any depth produces too many profiles or incompatible duplicate handling fails, the replay throws rather than claiming proof. No such guard fired for k=5,6,7,8,9.

## 3. Complete finite results

All runs below completed on hosted native Dot JS, with **no root profile at parent depth zero**. The intermediate counts are listed in bottom-up order, deepest parent depth first. Maximum support order is the maximum number of sites in an individual surviving off-Q profile, excluding the fixed spine; it is an output, never a cutoff.

| Escape length k | Surviving profiles by successive parent depths | Largest surviving individual profile | Actual graph-validity tests | Final root profiles |
|---:|---|---:|---:|---:|
|5|6,7,3,0|3|190|0|
|6|12,14,13,6,0|4|879|0|
|7|27,55,46,21,7,0|5|7,237|0|
|8|51,170,231,158,57,14,0|7|92,741|0|
|9|69,353,703,708,391,99,23,0|8|912,559|0|

For k=5 and 6, the deepest levels are particularly small; the independent contact-pair bound guarantees finiteness but dramatically overestimates the surviving family sizes. The actual-graph duplicate/family checks are the reason this is practicable without a whole-graph order cutoff.

[Self-authored exact verifier](check_pass_763.js), [full receipt](check_pass_763.txt). To replay:
~~~sh
node check_pass_763.js 5 6 7 8 9
~~~
The lengths may also be checked one at a time. The source is the same computation as the native hosted runs, with a Node entry point and compact count output. The full nine-edge run has more checks than the earlier four lengths combined. All five passed. The small-profile theorem is by the DFS induction and actual graph tests above, not an independent Lean kernel proof. No claim is made that the guard-limited algorithm terminates for arbitrary k; other lengths have not been certified here.

## 4. Consequences and next mathematical target

For a genuine minimum-degree-three counterexample the off-geodesic full-star hypothesis holds at every ordinary endpoint. Given a geodesic of length \(d\ge18\), apply the new nine-edge theorem at both ends. If the escapes meet, their internally disjoint prefixes to a first common site give a route of length at most 18 between the endpoints. For \(d>18\) this is impossible. At \(d=18\), the meeting would yield an actual 36-cycle, which is not dyadic; **we do not exclude this equality case**. Thus for d≥19 the graph has an actual simple path of length at least \(d+18\). For k=8, d=16 equality is excluded by C32, so both eight-edge arms coexist already at d≥16. This improves the earlier four-edge version without forcing any universal path-length ceiling or claiming expansion at every layer.

In a marked contact region, the far-end theorem is available at distance d≥k from the served set, since all sites within k−1 of the far endpoint are then nonserved. At smaller distance some off-Q sites may be marked of internal degree two, and a distinct profile computation or an analytic extension is needed. The next important step is to apply the exact same ancestor-state idea with actual marks and shortest-from-all-marks levels, rather than assuming those stars are full. This could simultaneously strengthen the compact-contact price theorem of Pass 761 and the two-ended marked theorem of Pass 762.

The unrestricted problem is still open. The thirteen normalized radius-six endpoint supports in Pass 760 remain to be excluded, as do the smaller outer rows. This pass is a new positive local theorem through length nine, not merely a necessary high-degree restriction. Native Dot computation only. Credit to the independent finite-height contact-pair insight for motivating the DFS boundary setup; the empty local profile rosters and actual-graph induction are the additional result here.
