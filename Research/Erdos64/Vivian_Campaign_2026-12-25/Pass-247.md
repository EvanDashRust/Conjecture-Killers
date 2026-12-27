# Pass 247 — Complete triangle/pentagon overlap partition and mixed-cluster exclusions

**New structural decomposition.** In a simple cubic graph avoiding (C_4,C_8,C_{16}), if every vertex belongs to a triangle or pentagon, the union of all such cycles has vertex-disjoint connected components of **exactly seven possible physical types**, each at most eight vertices. These give a genuine partition, not a selected sparse subfamily. All remaining edges lead between distinct pieces. The complete finite closure and an independent position-injection audit are preserved below.

**New exclusions for mixed pieces.** We extend the principal's pentagon-coverage theorem to allow practically any additionally rich piece of appropriate ports, and in particular a seven-vertex mixed triangle/pentagon cluster. We also prove a different compatible-turn exclusion involving all four triangle-overlap cluster types and the overlapping-pentagon cluster, with certain isolated triangles allowed. Finally, a scale-two replacement covers a smaller minimum-host regime of triangle-related modules. None of these assertions says that every vertex of an unrestricted least graph is on a triangle or pentagon, or that the remaining mixtures of the seven types have been solved.

The principal branch [pentagon_factor.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6a60078b9d2e20409aa03588967f04aa7bb6eba8/Research/Erdos64/work/astra63/pentagon_factor.md) proves the spanning pentagon-factor case. Its subsequent [pentagon_coverage.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5fa87be62c2186ceeb1549a2bbb48374ac1550/Research/Erdos64/work/astra63/pentagon_coverage.md) proves that every triangle-free cubic graph in which every vertex belongs to a pentagon contains a dyadic. The actual overlap pieces and the spaced-turn path argument there are used here by reference and explicitly credited. The present work incorporates triangles, expands the module partition, and proves additional mixed cases. The earlier [Pass 63 pure pentagon clusters, §§381–384](Volume-II-02.md) gave the corresponding P/X overlap statement in the triangle-free singleton region.

## 1. Exact seven-state closure

Let H be cubic and simple, with no square or octagon (and for the search it is harmless additionally to exclude any longer dyadic within the enumerated supports). Consider the edge union of all actual triangles and pentagons. Let a cluster be a connected component of that union, ignoring vertices outside it. We can construct every cluster by starting with a single triangle or pentagon and repeatedly adding a triangle/pentagon intersecting the current support and contributing some new edge. This follows from the definition of connected component, regardless of the order of additions. If the next cycle shares a vertex with the support, all its other sites are either old distinct vertices or new vertices; since the host is cubic, every partial union is a simple subcubic graph. In particular the degrees and forbidden-cycle conditions never disappear upon adding edges.

Use the following complete finite expansion. Given a labelled subcubic graph K of order n:
* For each cycle length 3 and 5, start at an old vertex. Enumerate every simple cyclic walk of that length that meets K, permitting an existing unused vertex or a fresh vertex at each position. Fresh vertices receive consecutive new names as they appear.
* Union its edges with K. Reject if no edge is added, an actual degree exceeds three, or an actual simple cycle of length 4,8,16,32 occurs. Up through the entire closed bank and every one-step enlargement n<=12, so this tests every possible dyadic in those unions.
* Keep one representative per actual graph isomorphism (degree invariants followed by explicit adjacency/nonadjacency bijection verification). Repeat to closure.

The initial triangle and pentagon have two states. Expansion closes at exactly the following seven states (IDs used throughout this report). Edges are unordered, and port vertices are the degree-two sites; all others have degree three.

| ID | order | physical edges | port sites |
|---|---:|---|---|
| T / 0 | 3 | 01,12,20 | 0,1,2 |
| P / 1 | 5 | 01,12,23,34,40 | 0,1,2,3,4 |
| R2 / 2 | 6 | 01,12,20,13,34,45,50 | 2,3,4,5 |
| X / 3 | 7 | 01,12,23,34,40,25,56,60 | 1,3,4,5,6 |
| R4 / 4 | 7 | 01,12,20,13,34,45,50,46,63 | 2,5,6 |
| R5 / 5 | 7 | 01,12,20,13,34,45,50,26,64 | 3,5,6 |
| R6 / 6 | 8 | 01,12,20,13,34,45,50,56,67,73 | 2,4,6,7 |

This is a finite closed production relation, not a cutoff inference. In the closure, T can extend to R2, P to R2 or X, R2 to R4/R5/R6, X to R5/R6, and R4/R5/R6 have no further legal expansions. (The exact table distinguishes the added cycle length.) Every graph in the bank was generated from a real initial cycle and has no forbidden dyadic; the independent closure audit shows every legal augmentation is among the seven. It follows inductively that every cluster of any such H is one of these types. All clusters are vertex-disjoint by definition. Within every representative any two ports have graph distance at most three. An additional actual edge joining two of its ports internally either duplicates an edge, completes a triangle already belonging to this cluster, or is a square. Thus all remaining edges are seams between distinct clusters, with exactly one seam at each displayed port.

Consequently if every vertex of H lies on a triangle or pentagon, the physical quotient is loopless, and its modules have degrees 3,4,5 with the respective port menus below. If H is 3-edge-connected then so is its quotient (each quotient cut is an actual cut in H). A loopless 3-edge-connected quotient of maximum degree at most five is 2-vertex-connected in the sense needed here: deleting one module cannot split it into multiple nonempty components, each of which would require at least three connections back to the deleted vertex.

We do not claim the closure makes every assembly a counterexample-excluding assembly. The remaining quotient-level arithmetic is the essential problem.

## 2. Exact physical turn menus

The menu of two ports lists the numbers of internal edges plus one outgoing seam (augmented length), so independent turns along a vertex-simple quotient cycle sum directly. A path of augmented length a is a simple internal path of length a-1. Below all pairs are physical vertex IDs as in the table above.

* T: every pair {2,3}.
* P: adjacent pairs {2,5}, diagonal pairs {3,4}.
* X: 13,14,15,16 are {3,4,6,7}; 34,56 are {2,5,6}; 35,46 are {3,5,6}; 36,45 are {4,5,7}. These agree with the principal X=theta(2,3,3) table up to its socket naming. (The table in the principal proof is *internal*, without the augmentation.)
* R2: 23,25 are [3,6]; 24 is {4,5}; 34,45 are {2,5,6}; 35 is [3,5].
* R4: 25,56 are [3,7]; 26 is [4,7].
* R5: every pair is [3,7].
* R6: 24 is {4,5,7,8}; 26,27 are [4,8]; 46,47 are {3,4,6,7,8}; 67 is {2,5,6,7}.

Intervals here mean all integers in the stated range. Exact DFS, with explicit simple-path certificates per length, independently computes the menus in [replay](ClusterCoverage247.js) and [receipt](ClusterCoverage247Results.json). They do not assume independent paths through a module that is visited twice. All applications below either visit each module only once or use a 3-port replacement (where a simple cycle can visit at most once).

## 3. Rich pieces can be added to the principal P/X class

**Theorem.** Suppose a nonempty simple graph contains vertex-disjoint physical module pieces of the principal P and X types and possibly additional rich pieces R, with each module carrying at least the indicated set of distinct ports, one seam per port going to another module in the collection. Each R has at least three ports, and every pair of them has available simple internal path lengths 2,3,4,5,6 (augmented interval [3,7]). There is then a simple dyadic cycle. Additional edges can be ignored. In particular this applies to a cubic graph partitioned into the P, X, R5 overlap clusters above, with arbitrary interconnection. The argument extends the principal path proof, not merely an experiment on those pieces.

Recall the exact P/X proof of [pentagon coverage](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5fa87be62c2186ceeb1549a2bbb48374ac1550/Research/Erdos64/work/astra63/pentagon_coverage.md). Use its notation for turn types: P good G, P bad T, X good A/B, X other C/D. Their augmented menus and doubling slacks (maximum minus twice minimum) are
G {2,5}, slack 1; T {3,4}, slack -2; A {2,5,6}, slack 2; B {3,4,6,7}, slack 1; C {3,5,6}, slack 0; D {4,5,7}, slack -1. A rich turn has menu [3,7], slack 1. No seam can be internal to an R module, since its length-three internal path and that seam give a square. Two parallel seams involving a rich module give a square or octagon: [3,7] plus any one of the six P/X turn menus or another rich menu contains 8 (the replay verifies each). Thus every R terminal has its incident seams going to distinct quotient neighbors.

As in the principal proof take a longest simple quotient path in which all internal X turns are A/B, and any two P-diagonal internal turns T are at least four indices apart. At an R there is no turn restriction. Break ties by the fewest internal T turns. Good exits at an endpoint are G at a P, A/B at an X, or any exit at an R. As in the principal proof, every good exit returns to the path, since otherwise the path could be extended.

The only additional ingredient is the following rich-suffix arithmetic. On any quotient circuit containing an R turn, the entire total interval of prices is attained: [3,7] has width four, and every other retained turn menu has gap at most three, so the intervals absorb their translates. If the circuit has h sites, t T turns, and at most one non-good X turn at the closing pivot, its doubling slack is at least

    h - 3t - 2,

where the loss two can be dropped if the pivot is a P supplying an extra T. This follows by adding the individual slacks above; X C costs one below the ordinary unit bound, D costs two. Any such interval with slack at least -2 hits a power: if l is its lower endpoint, the first power at or above positive integer l is at most 2l-2 unless l is already a power, which of course is a hit.

**Good suffix containing R.** Let r count the old T turns strictly inside a suffix cycle closed at an earlier pivot by a good terminal exit. Only the pivot can supply an additional T, C or D.
* With r=0, t=0 or1; the bound gives a hit for h>=3 (one may not simultaneously have extra T and C/D).
* With r=1, t=1 gives slack >=h-5>=-2. If the pivot adds T, t=2 and there is no C/D, giving slack h-6, sufficient for h>=4.
* With r>=2, spacing gives h>=4(r-1)+3=4r-1. If t=r+1, the slack is at least r-4>=-2 without C/D; otherwise t=r and the margin allowing C/D is at least r-3>=-1.

The sole exception is h=3 with r=1 and an additional pivot T, so both internal and pivot sites are P, and the endpoint must be R. The actual prices there are [9,15], as they must also be in the pure small-check enumeration.

**R cannot be terminal.** A rich endpoint has at least two good exits besides its incoming seam. These lead to distinct earlier sites other than its predecessor (parallelisms at R already force a dyadic). The earlier of two pivots gives a suffix with at least four sites, so the rich-suffix lemma yields a dyadic. Hence in an assumed dyadic-free graph the longest path ends at P or X.

**The P/X terminal proof remains valid in the enlarged graph.** Every good suffix of either terminal type must avoid R entirely: a rich suffix could not be the exception, which required a rich terminal. Consequently the principal X-terminal argument still rules out terminal X. It only uses the good suffixes and middle circuits they contain. For terminal P, the two good exits and possible parallel predecessor test, the claim that the earlier good pivot p lies at or after the last old T index s, the clearance m-s>=4, the conclusion that the suffix from p has at most one X, and the single exceptional close-pivot case, are exactly the principal proof. These arguments use only those rich-free good suffixes and their middle circuits, and the tie-breaking rotation reverses a terminal segment with no old T turns. Allowing an R earlier on the path does not alter its positions or turn admissibility, so that rotation still contradicts the tie-break as before. A good or legal bad extension into an unvisited R would be just as admissible as one into any other unvisited module.

For completeness check that a bad terminal exit at P also cannot close a suffix containing R. If its pivot i is before s, let r>=1 old T turns occur strictly inside that suffix. The principal spacing and clearance give h>=4r+2, and r+1<=t<=r+2. When t=r+1 the slack bound is >=r-3>=-2 (allow pivot C/D). When t=r+2 there is no pivot C/D, and h-3t>=r-4. The only exceptional arithmetic case is r=1,h=6,t=3. As in the principal proof i=s-1 and m-s=4. The pivot, old T site s, and terminal v are P. The earlier good pivot is p>=s and m-p>=3, so p<=s+1; all other sites of this suffix are in the rich-free suffix from p onward. Thus the exceptional arithmetic case contains no R after all. The principal X/P price check then gives 16. If i>=s (or s does not exist), no old T occurs strictly inside the bad-exit suffix. A rich such suffix would have one or two T turns; one always works by the slack bound, and two works for h>=4. For h=3 and two T the pivot and terminal are P and the other site (the predecessor of v) is P by the earlier good-exit analysis, so there is no R. This exhausts the possibility of a rich bad-exit suffix.

All remaining middle circuits and diagonal-pair tests of the P terminal proof now lie in the union of its four rich-free return suffixes. They are the principal P/X argument verbatim, including the close-pivot X exception and the two diagonal pairs. Thus the contradiction remains. No theorem about arbitrary graphs with a "rich" vertex alone is asserted; the partition and seam hypotheses are required.

Independent finite arithmetic checks the parallel R case on every displayed P/X/R turn and all 18,188,200 rich-containing good-suffix price-count cases through length 40. There is exactly the stated one exceptional combination. That count supplements the general spacing/slack proof; it is not used to cut off an unknown graph order.

This establishes, for example, the genuine mixed triangle/pentagon class obtained when the only overlap components in §1 are P, X or R5. R5 contains a triangle and three overlapping pentagons, and all its ports have the rich menu. No global quotient connectivity restriction is added.

## 4. A different mixed-overlap theorem from the wide-turn and local-colour criteria

We can handle the R2, R4, R6 overlap modules by a different argument. Suppose an actual loopless quotient partition contains only the following types: X, R2, R4, R5, R6 and possibly singleton triangles T. There are no isolated pentagons P in this particular statement. Assume the quotient is 2-vertex-connected (as above, 3-edge-connectivity of the original covered cubic graph is sufficient). If triangles are present, require every seam incident to a T module to lead to X, R4 or R5; in particular T is independent. This restriction is on actual seam endpoints, not on abstract lengths.

Give the ports the following local colour classes; every permitted turn is between different classes. Use port-index labels 0,1,... in the port order of the table in §1:
* T: all three singleton classes.
* X: singleton {0}, the short-arm interior port; and {1,2,3,4} the outer class. Thus only the X B turn, augmented [3,4,6,7], is used.
* R2: {0,2} and {1,3}, grouping the two narrow turn pairs. Allowed menus [3,4,5,6] and [2,5,6].
* R4: {0,2} and {1}. Allowed menu [3,7].
* R5: all singleton classes, allowed [3,7].
* R6: {0,1},{2},{3}. This deliberately excludes [4,5,7,8] between ports 0 and 1; allowed menus [4,8], [3,4,6,7,8], [2,5,6,7].

These are genuine local partitions with at least two nonempty classes. The unique-perfect-matching gadget of [Pass 245 §2.1](Pass-245.md) applies: a port-class split cannot disconnect a 2-vertex-connected quotient, so no specified internal matching bridge exists; Kotzig gives an alternate matching, which forces a vertex-simple compatible quotient circuit. This lemma allows arbitrary local class sizes (here X has a class of size four).

With no T visited, the circuit's menu multiset lies in the following seven-wide-type family:

    [3,4,5,6], [2,5,6], [3,4,5,6,7], [4,5,6,7,8],
    [3,4,6,7,8], [2,5,6,7], [3,4,6,7].

Their maximum successive gap is three. The universal absorbing seed criterion from [Pass 246](Pass-246.md) uses an interval of width at least two and doubling slack >=0. The complete sorted-multiset hereditary check stops at six choices; unseeded counts for k=1,2,3,4,5,6 are 4,6,2,1,1,0. Every unseeded sum of length >=2 already contains a dyadic. Once a seed occurs every other wide menu can be absorbed. Thus **every** compatible circuit, of any length >=2, gives a dyadic; parallel two-edge circuits are not a problem.

If t>=1 singleton triangles occur on the chosen circuit, let z be the number of visits to X/R4/R5. Every triangle has two such neighbors along the circuit (even in a parallel two-edge circuit these are distinct incidences), and any visit to such a nontriangle piece touches at most two triangles, so z>=t. Each of those allowed X/R4/R5 prices has slack at least one. The remaining nontriangle prices are wide. One triangle menu [2,3] plus one of its actual neighbors' menus [3,4,6,7] or [3,4,5,6,7] gives the **full interval [5,10]**; it is already wide and width five. Absorb the remaining t-1 triangles and remaining wide menus (all gaps <=3). Their remaining strict positive slack ≥z-1 pays for the t-1 narrow triangles, so the final complete interval still has nonnegative doubling slack. Hence it contains a power of two. This proves the asserted mixed actual partition case with no isolated pure pentagon. The seam restriction on T is a concrete sufficient condition, not required by all possible arithmetic; relaxing it is a remaining direction.

## 5. An exact minimum-host comparison for T, R4 and R5

In a globally least dyadic-free graph of the unrestricted minimum-degree-three class, a partition using only T, R4 and R5 is impossible, for a simpler reason independent of quotient connectivity. Replace every T by a single vertex with its three seams, and every R4 or R5 by an ordinary triangle with one seam per corner. Strictly fewer sites result. Quotient loops were excluded in §1. The two-port augmented menus of the replacement singleton are just {1}; those of replacement triangles are {2,3}. The original T allows augmented 2, and both R4/R5 allow augmented 4 and 6 on every port pair. Any logical simple cycle visits a replacement triangle in at most one segment, since it has only three external seams; if it is itself the internal triangle it is not dyadic. Thus every logical simple dyadic lifts at exactly twice its length. If the new graph has parallel seam edges between replacement singletons, the corresponding original T modules give an actual square: two seams and unit arcs at both triangles. No loops can occur. If seam endpoints are elsewhere, distinct seams attach to distinct replacement corners. Thus under dyadic exclusion the donor is simple, cubic and strictly smaller, contradicting global leastness. This is a smaller-graph theorem, not a currently unconditional proof for all T/R4/R5 assemblies absent the global comparison. The factor-two cap search confirms the indicated local replacements; no such smaller all-port comparison is found for P, X, R2 or R6 under its exact connected-exterior price test. That absence is only a finite uniform replacement obstruction.

## 6. Verification

[Replay](ClusterCoverage247.js) and [receipt](ClusterCoverage247Results.json) preserve the exact seven-state production and the independent audit. The second enumeration does not share the first cycle-augmentation recursion: it chooses a mask of positions representing distinct old vertices, enumerates all position injections and fresh labels without the first search's orientation pruning, checks subcubic degree and literal simple dyadics, and classifies the result by exact physical isomorphism. Across 43,418 independent position injections, 184 distinct degree-legal new physical edge sets and 32 dyadic-free augmentations, this confirms the first search's entire closure relation. Port distances and all turn-length paths are recomputed. The additional rich and wide arithmetic controls are independent of the structural proof. The first and second searches allow all extra edges that are part of a new intersecting short cycle, including cycles lying entirely on existing sites; they do not silently require that every addition introduce a vertex.

150 physical fixtures validate lifting and menu choices in the new classes: 60 P/X/rich mixed quotients (including 24 where an exhaustively optimized longest path has a rich terminal with a longer good suffix giving the dyadic), 60 3-edge-connected-style mixed overlap quotients (with the unique-matching circuit check), and 30 mixed independent triangle quotients. Every constructed output is an exact simple physical dyadic, validated by adjacency and vertex distinctness. These are finite illustrations, not an exhaustive host scan or a substitute for the written theorem.

**Remaining obstruction.** The cluster partition holds for triangle/pentagon coverage; no theorem supplies that coverage in every least graph. Even among the seven covered types, a general proof of arbitrary mixtures including both isolated pentagons and singleton triangles (or R2/R4/R6), and mixtures with singleton triangles not satisfying the seam restriction, is not supplied here. The principal pentagon-only coverage theorem is credited separately; its graph geometry and our extensions are written proofs, not Lean graph theorems. The unrestricted Erdős #64 remains open.
