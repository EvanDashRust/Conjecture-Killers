# Separating terminal occurrences by the marked edges

1 January 2027 UTC. A finite forest lemma that removes the last-edge restriction of [the flag lemma](routing_forest.md). This is the routing used for [growth at unrestricted relative scales](mixed_growth.md). The graph in this lemma is finite, undirected and simple. No price, connectivity or degree hypothesis is needed.

## 1. Feasibility and minimality

Let F be any set of edges and D any protected set of vertices. At each \(v\in D\) allow a set of nonnegative numbers of **end incidences**, with zero the only option where end use is forbidden. For example one can require one at each prescribed start and allow any number from zero through a cap with the cap's parity at each of some other sites. Choose a subset of actual edges and designate some incidences at D as ends, meeting these requirements. Split each designated end incidence to its own new leaf, still carrying its actual vertex identity. Retain the unsplit vertex for its other incidences, if any. The two ends of a real edge can both be designated, giving a single edge between leaves. Discard unused isolated vertices. Use these requirements in the split graph W.

* Every vertex other than the new leaves has even degree.
* Call every leaf and every unsplit D vertex **protected**. Each connected component of \(W-F\) contains at most one protected vertex, counting the leaves separately even at a common actual identity.

Equivalently **every connection between two different protected occurrences has to use F**. Internally vertex-disjoint paths with distinct ends in D, missing D internally, each containing F, always supply feasibility for their endpoint counts. Actual endpoints may be repeated between paths provided no edge is shared.

Whenever feasible, minimize the number m of selected edges. Then **W is a forest**. Simply erase any simple cycle. No leaf incidence is lost, every residual degree is still even off the leaves, and edge removal preserves separation. This works also for strictly positive edge lengths.

Let t count end incidences. Every nontrivial component has at least two leaves. The sum of degrees at vertices of degree at least four is at most \(2t\) by the forest degree sum and \(d\le 2(d-2)\) there. The number of maximal segments between branch vertices or leaves is \(O(t)\). Further breaks may be made at the \(|D|\) protected sites at cost \(O(t+|D|)\). Returning to actual vertex identities, there are \(m-O(t+|D|)\) distinct interior sites of these segments if the graph has m edges. In particular **the positions on which we later make cuts are real unshared vertices** outside D.

We can pair the nonleaf incidences arbitrarily into transitions. The paths between leaves in this decomposition share no edges and are simple in W. They may visit a D identity before ending at that identity. To get a proper path in the original graph, from a required start x stop at the first D identity different from x and start at the last occurrence of x before it. The resulting route contains F by separation, since both visits are protected. Its interior has no D identity, all other vertices are actual unsplit sites, and the route is simple. This construction is used when the prescribed count at x is one, so its opposite leaf has different identity. No route through both a leaf and its unsplit copy is used as a physical cycle.

## 2. The exchange operation

Use disjoint subpaths called rails of the degree-two portions outside D, with no other end occurrences on them. A new path joins two rail sites through F. It has no other site of W or D, **including the restored leaf identities**, and uses no old selected edge. One may also use a pair of new arms, from two rail sites to a common label, each containing F and each with no other contact with W or D. The label may itself be on W or in D. Keep it out of the rail pieces on which cuts are made. New paths used simultaneously are disjoint off the specified joints. No other label is visited.

Remove disjoint sections of the rails. Suppose the new paths pair their exposed rail tips, each tip used once, with no other rail visits except at the specified labels for arm pairs. This is a permissible competitor, regardless of the order of the pairing. End leaves stay fixed. The degrees remain even at nonleaves. A label used as a join receives two **unsplit** incidences, including when all its previous uses were terminal ends. To check separation, delete F. Every new path has been broken between its two attachments. A new arm pair is broken on **each** side of the common label. Consequently no new connection appears between two old sites, even if the label was already occupied. A newly used unsplit D site is isolated from all old sites in this deletion. No new interior site elsewhere is in D. This proves feasibility and hence
\[
                  \text{removed length}\le\text{inserted length}.        \tag{1}
\]
The proof requires an F edge on each arm, **at any location**. It makes no claim about simple cycles of the rearranged transition system. If a label is on the very rail at which one arm starts, the arm alone can replace the section to that label when the whole section lies on that rail.

### Two counts

For b such rails, matching new paths through F between different rails of length at most a, \(a\ge1\), number \(O(ab)\). Greedily keep paths whose tips on each rail are separated by more than \(2a\), losing at most \(8a+2\) per choice, and project to the b rails. A multigraph circuit including a parallel pair would replace one section of length greater than \(2a\) per visited rail by a path of length at most a per crossing, violating (1). Thus the projection is a forest. A same-rail path has span at most a individually.

For arms from distinct rail sites through F of length at most a to h labels, private except at their ends, the count is \(O(a(b+h))\). Require distinct starts outside the labels. First split rails at any of the h labels in them. Thin the starts to the same spacing and use the bipartite projection against actual labels. On a circuit each visited rail costs two arms, and the removed section is strictly longer than their total length. This is again (1), so we have a forest. The optional visit rule at D imposes no condition on which original path supplied the label or the two rail sites.

One further use is that two disjoint new paths joining the **same two distinct rails**, with four different tips, have sum of lengths at least the sum of the two rail gaps. This follows by removing just those gaps. In particular one gap exceeding \(2a\) is impossible.

## 3. Extracting ordinary paths from a second routing

Let a larger supporting graph K include the old protected sites. Consider a new minimum routing with all end sites **different**, in K as vertex names, and with all sites of K in its domain protected, even the isolated ones. The new routing avoids the edges of K. Take r of its paths between paired leaves of length at most a, oriented from different prescribed starts. Truncate each to a proper K path as in §1, including the last restart if needed. Their starts remain distinct. Every retained passage between two different K sites uses F. These are real paths, still edge-disjoint, but may intersect off K.

The following gives the extraction used below. Suppose the previous support has rail sites B containing the prescribed ends. Use upper bounds at length \(4a\) of

* J on a matching of proper K paths between different B sites through F,
* J on private arms from distinct B sites through F to sites of K, with no other K visit,
* \(q h+J\) on private arms from different B sites through F to h sites off K with no other K visit and no interior visit to any of these h sites.

Use the bounds on paths avoiding K edges, all in the given common domain. Starts may be required disjoint from final labels in the second test by random two-coloring, losing a factor four. Then \(r=O((q+1)J)\).

Indeed, as in [the prefix argument](flex.md#4-why-too-many-short-paths-are-still-impossible), pack a maximal family with disjoint open interiors using each index once. Allow a truncated route or a pair of prefixes from two indices meeting just at a common interior site. A pair is guaranteed to use F by separation in the new split graph. Its two distinct starting identities are protected occurrences and the join off K was an actual unsplit vertex. The first two bounds give \(O(J)\) selected paths in total.

Each unused route hits an open portion of this selection. The prefixes to first hits are mutually disjoint except at their hits, since an earlier intersection gives another two-prefix route. Take one per distinct hit site. Pair consecutive hits along each selected open portion, with at most one loss per portion. The two prefixes plus the joining segment form a real simple path through F. Indeed if all of this path missed F, then two distinct protected starts would be connected in the new split graph minus F. Every site of the joining segment, including its ends, is off K and unsplit. Thus the resulting matching gives \(O(J)\) different hit sites. For each such hit at most one prefix can lack F, again by separation. Apply the last bound to all remaining prefixes, proving the estimate. No position of the F edge on a prefix was prescribed.

For the **initial** bank on a rim C one can use a limiting form. The paid terminal sites are distinct and at most one per path is selected as its start, even when a path serves two. If there were a linear number in M of paths of length \(o(H)\) in the split routing, truncate as above at C or an additional protected set of \(o(M)\) exterior sites. In the maximal selection the [arm theorem](arms.md) and [exterior test](../astra63/off_rim_price_tail.md#1-setting) cost \(o(M)\). The matched distinct hits again cost \(o(M)\) by the arm theorem. All but \(o(M)\) unused arrivals are now private arms through F to \(o(M)\) sites off C, contradicting the exterior test. In particular a prescribed linear list of required starts forces \(m\gtrsim MH\). This use requires a diverging price on F and the full short-arm pricing hypotheses in each application.
