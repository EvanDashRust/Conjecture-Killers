# Excluding a bounded circumference without an order bound

This is a separate **finite computer-assisted** result toward [the one-defect reduction](terminal_comparison.md). It does not use the embedded-host hypotheses, a growing sequence, an assumed comparison through any unverified order, or an earlier census of graphs. All graphs are finite, simple and undirected. A dyadic is \(4,8,16,\ldots\), and paths and cycles are simple with lengths in edges.

**Result for the completed range.** Every nonempty graph of minimum degree at least two with at most one bivalent and circumference at most 38 has a dyadic cycle. Equivalently the circumference of any graph avoiding dyadics in this degree class is at least 39. The conclusion applies in particular at minimum degree three. There is no maximum degree assumption. The enumeration uses a longest cycle as its initial subgraph. Its largest stored order is not an order cutoff for the statement.

## A separate input checked through maximum 19

Take a connected piece with distinct poles x,y, a nonempty open interior, and every nonpole of degree at least three. Suppose adding xy if absent gives a 2-connected graph. Call this an ordinary link. If it has no cycles of lengths four, eight or sixteen, its maximum x,y path length is at least 20. Leaves are allowed at the poles.

Here is the reduction to the first 18 numerical rows. Minimize the order of a contrary link. If the completion has a separating pair, keep a component missing both original poles with its two contacts and all edges incident with the component. Such a component exists since any surviving poles are together by the cap edge. Each contact occurs by 2-connectivity. Completing the new piece by its pole edge gives a 2-connected graph by the one-deletion test. Every component of a remainder has to reach a surviving contact or it would be stranded in the old completion too. No artificial edge occurs in the new physical piece. The original poles have two disjoint links to these contacts, allowing trivial links, by Menger in the old completion. They avoid the kept interior by stopping at first contact, and cannot use xy since x and y are separate starts. Every new pole path therefore extends, proving the required smaller violation. There are too few sites in a triangle for a full-degree nonpole. The minimal completion is consequently 3-connected.

Delete xy even if physical, which leaves all nonpole degrees unchanged and still leaves x,y of degree at least two. Search the possible maximum simple x,y path lengths \(2\le b\le19\) in this graph. Use [the existing independent search](short_independent.cpp) with minimum two, adding length sixteen to its forbidden cycles, as in [the replay](replay_circumference.py). Unlike [the paired-price calculation](blue_pairs.md), we impose no upper bound on the pole degrees. Start at a physical longest x,y path, keeping its virtual cap. A missing incidence at a deficient site in a target gives either a chord or a tripod: a new component has at least three attachments by 3-connectivity of the target completion. The partial completion stays 2-connected. Each new pair passage through the tripod lies on a terminal path by two disjoint links in the old completion. The search tests all old simple paths with a compulsory jump across the new ear, as well as all new cycle lengths four, eight and sixteen. It aborts on meeting all degrees or exhausting storage. Each row closed. For \(b\le9\) the program also checks ear masks by physical insertion and direct traversal. The original comparisons that use a larger distance lower bound at b above ten do not enter this run.

## The minimal counterexample inside this circumference range

If the new statement fails, minimize order **within the displayed circumference range**, then edges. All reductions in this paragraph use subgraphs, so preserve the upper bound. The resulting H is connected. A cutvertex would give a component off it missing the possible bivalent. Restore the cutvertex with its edges to that component. Only the restored site can be low. If it is a leaf, prune it, leaving only its neighbor possibly bivalent. This contradicts minimality. Thus H is 2-connected. If there is no defect, H is cubic, since otherwise deleting one edge at a higher-degree vertex leaves at most one defect. If there is a bivalent q, its two neighbors are cubic by deleting q. No edge has both ends of degree above three, by edge deletion. We have made no reduction to cubic graphs in the case with q.

Let C be a longest cycle of length c in H and G our current 2-connected subgraph containing C. For any two different sites x,y of G a simple x,y path in G has length at least \(\lceil c/2\rceil\) **for some choice of the path**. Indeed use disjoint first-hit links from x,y to C and its longer arc. Thus a new ear (interior off G, distinct ends in G) has length at most \(\lfloor c/2\rfloor\). This works also after arbitrarily many augmentations. Every component outside G has at least two distinct feet by 2-connectivity.

If a component U has just two feet x,y, take U with the two feet and all edges incident to U. Its completion is 2-connected by the one-deletion argument. If U does not contain q (including no q anywhere), this is an ordinary link so supplies a passage of length at least 20, entirely in U off the feet. That contradicts the ear bound for \(c\le39\). Therefore only a component containing the actual q can have just two feet. In that event **the other side** \(H-U\), with poles x,y, is an ordinary link as well. It contains G, has a nonempty open interior, and its completion is 2-connected by the same argument. So any ear through U has length at most \(c-20\). A simple x,y path through q in the U side exists by two disjoint arms from q to the feet in its completion, trimming at first hits. It uses no added cap. This path through q may differ from a route chosen through a particular missing edge at x. We only need it to add a new incidence at x.

## Extension search

[The main program](circumference_search.cpp) starts with C and adds chords, tripods and the possible one exceptional ear. These operations preserve 2-connectivity. At an unfilled site v of degree two, unless v itself is q, choose a missing incidence in H. An old other end gives a chord. In a component off G with three or more feet, connect the new edge to one edge from each of two other feet by a tree through the component, then trim. Including the three contact edges gives three positive arms meeting at one new branch point. This includes coincident inside endpoints. The remaining case has the exceptional ear just proved. These are exhaustive options and need not be unique.

For each pair i,j of feet the possible lengths l are computed by deleting from \([1,\lfloor c/2\rfloor]\) every value for which an old simple i,j path of length d has \(d+l>c\) or \(d+l\) dyadic. A unit choice is also deleted if already adjacent or forbidden by the root convention below. Every new cycle on a tripod uses precisely two arms, so the three pair sums are checked against these same masks. Given the two lengths \(A=x+y,B=x+z\) try every \(1\le x<\min(A,B)\) and test \(A+B-2x\) for the third pair. No tripod is accepted by looking only at a chosen fundamental cycle.

The depth-first row search visits old paths without repeated sites. It can stop a continuation once no **unvisited** eligible target with a nonempty length mask remains. No previously visited endpoint could be the end of a longer simple path on that extension. Setting aside forbidden sites as possible **targets** never prevents visits to them internally. Small rows check the mask before the separate root restriction by physically inserting each ear and looking for a violating cycle through its first edge. The two-site walk immediately reversing a single edge does not count.

There are three cases.

* In row a, q lies on C. Rotate it to site zero and fix it. Every missing incidence at another site requires a chord or tripod.
* In row b, q is not on C. The field `outside` allows the defect to remain outside the current G. The set `possible` records sites already in G where it could be designated later. Newly added tripod sites are allowed while the outside flag remains. If the exceptional ear is taken, the only possible sites are its internal vertices and the flag is cleared. On choosing a deficient site from the possible set, also allow fixing it as q. A fixed q cannot receive any further incidence and must have cubic neighbors in the target. This defers guessing a position on the exceptional ear without allowing a second such ear.
* In row c no defect occurs. Use the cubic degree bound. This case has no exceptional ear.

Always reject a known high-high edge. A current degree-three site next to a high site, or next to the fixed q, cannot increase further. No prospective q adjacent to a current high site can be the defect. In b, if the outside option is gone and there is no admissible site, reject. These tests are necessary in the minimal H. The choice of a deficient site is arbitrary. Counting options stops early at a site that cannot beat the current best, and a first singleton suffices for a pivot. A truncated list is never selected. Reaching all required degrees aborts, as does any storage or requested diagnostic limit.

### Root convention for b and c

If C has a chord in H, take a chord of minimum cyclic span. Rotate and reflect C to start at zero with the opposite end at this span at most \(\lfloor c/2\rfloor\). Later chords of C cannot have smaller span. All other feet remain unrestricted. In the absence of a chord, some off-C component has at least three feet. Otherwise there can be at most one component, containing q, with only two feet. This cannot give every cycle site its required third incidence. Start with a tripod from any such component. Its three cyclic gaps may be put in nondecreasing order by a rotation and possible reflection, since the dihedral action on three positions realizes every permutation. All compatible positive arm triples are tried. No chord within C is then allowed. This normalization is used only when q is absent from C. It makes no ordering assumption on further tripods.

At any partial embedding into a target there is therefore at least one daughter still admitting a partial embedding with the same defect status or its legal refinement. Each step adds edges or makes the single designation. This proves completeness even though **no bound on the order of H** was assumed. Storage failure is fatal rather than a negative answer.

## Replay and counts

The [receipt](circumference_search.txt) contains 18 ordinary-link rows and 96 circumference rows, through 38 inclusive. The powers in this range need no search since C itself would be dyadic. A qualifying nonempty finite graph has a cycle by its minimum degree. The 18 prerequisite rows visited **455,702** nodes, at largest stored order 60. The 96 circumference rows visited **518,565,808** nodes. Their largest stored order was 91 and the largest recursive depth 15, with no node limit. The two sets of rows use different storage and counters.

| Case | Nodes including roots | Largest stored order | Depth |
|---|---:|---:|---:|
| a | 212,955,629 | 77 | 13 |
| b | 287,839,828 | 91 | 15 |
| c | 17,770,351 | 59 | 10 |

The first row format is lower bound, maximum terminal price, nodes, leaves, chords, tripods, depth, order, status. The second is circumference, case, calls, immediate stops, chords, tripods, exceptional ears, designations, order, depth, rows of path prices, literal ear tests, status. In each row the node count is one plus the number of moves made. In the circumference rows through 14 there were 300,387 comparisons with literal ear insertion.

From this directory use Python 3 and a C++20 compiler. A short replay, the full replay, and the independent move-list and mask controls are as follows. Adjust the process count as appropriate. The full search can take hours.

~~~sh
python -B replay_circumference.py --through 14 > quick.txt
python -B replay_circumference.py --through 38 --jobs 4 > full.txt
diff -u circumference_search.txt full.txt
g++ -std=c++20 -O3 check_circumference.cpp -o check_circumference
./check_circumference > checks.txt
diff -u check_circumference.txt checks.txt
~~~

The [driver](replay_circumference.py) hashes the sources with normalized line endings. It runs each circumference case in a fresh process. It also accepts a particular range and case and a separate prerequisite run. For the recorded computation I used Zig 0.14.1 as the C++ driver with native optimization, corresponding to the additional flags `--zig --cxx /path/to/zig --native`. The larger cases were scheduled individually with the same executable, optional status reports at intervals of two million calls and a zero diagnostic limit. The assembled rows have the same order as the driver output. A separate replay through 21 without native CPU optimization, including the whole prerequisite calculation, agreed with all 66 lines of that prefix.

[Additional controls](check_circumference.cpp) compare 411 full move lists and their truncations against direct loops, with 2,620 path-price rows and 2,898,906 literal ear insertions on families reaching 99 sites. These exercise both bit widths, including indices 63 and 64. A further 91,390 tests check orientation of triples in the root convention. [Control receipt](check_circumference.txt). These tests share the graph primitives with the primary search. They are not a second exhaustive solver.

**Scope.** This is a written reduction with exhaustive finite C++ calculations. It has no Lean verification. The graph order was unrestricted, but the proof of the exceptional two-foot reduction uses \(c\le39\), and the reported conclusion only uses the rows through 38. Neither a girth hypothesis nor a bound on the ratio of order to circumference enters. This does not rule out an arbitrary finite [one-defect minimum](terminal_comparison.md).
