# Vertex-disjoint short chorded cycles in the physical comparison class

30 December 2026 UTC. The [general short-cycle argument](short_chorded.md) gives an edge-disjoint packing. Here we obtain vertex-disjointness at **unbounded degree** in the Erdős–Gyárfás comparison class. A high vertex can be shared by many short cycles. The main issue is the graph after deleting all sites of a maximal packing, when damage at their neighbors could be arbitrarily large.

## 1. Result

Let G be simple and dyadic-free, of order \(2\le n\le N\) for the [one-defect minimum](terminal_comparison.md), and let d count sites of degree below three. There are absolute constants A,C such that if K is a vertex set meeting every chorded cycle of length at most \(A\log_2(2n)\), then
\[
                         n\le C(d+|K|).                           \tag{1}
\]
The chord belongs to the same site set as the cycle. Consequently a maximal vertex-disjoint collection of such cycles covers at least \(n/C-d\) vertices. This gives \(\Omega(n/\log(2n))\) disjoint short chorded cycles for a one-defect minimum and for bodies with a bounded number of low sites as their orders grow. For small one-defect minima a chorded cycle also exists by the argument at the end of §5. The estimates are written deductions with an unevaluated [bounded-radius input](radius_N.md). They do not require any density transfer to an opened logical atom.

## 2. Actual high-vertex cleaning

Write \(Y=G-K\). There is a set T in Y of size \(O(d+|K|)\) and a set W disjoint from T such that

* every vertex outside T of degree below three in Y lies in W,
* every W vertex has degree two in Y, with one true edge to K in G,
* no two distinct W sites have a common neighbor anywhere in Y,
* no simple path of length 6 or 14 joins distinct W sites in \(Y-T\).

Use [Vivian 592 and its addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/87757ef2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-592.md). Here are the full checks. For a set S of actual sites, internally disjoint paths of a common length \(D=2,4,8\) or 16 between distinct sites in S, with interiors missing S, number at most \(2|S|\). Two on the same pair would give length \(2D\). A dyadic in the simple projection would lift with multiplier D. If a path exists the projection has order below N by the omitted interior. Thus every subgraph of the projection has a vertex of degree at most two. Successive vertex deletion gives the count.

Mark the old low sites still present and sites with at least two neighbors in K, the latter numbering at most \(2|K|\) by the two-edge projection. Every remaining low site of Y is cubic in G, with one K edge. Among these sites as endpoints take a maximal vertex-disjoint family of Y paths of length two. Prepending and appending the two K edges gives paths of length four, since identical K ends would give a forbidden square. Mark all sites of the selected paths, a set J of size at most \(6|K|\). Mark also any still eligible endpoint seeing J. There are at most \(2(|K|+|J|)\) by projection onto \(K\cup J\) using paths of length two. Two eligible unmarked ends now cannot have a common neighbor, by maximality if the neighbor lies off J.

For each length 6 and 14 in turn take a maximal disjoint family between eligible unmarked ends, avoiding marked sites. Mark the vertices of these paths. The same closing argument projects to length 8 and 16 respectively, costing at most \(2|K|\) paths of each length. Let T contain exactly the marked sites, and W the remaining eligible ends. This proves all four properties. A mark is charged at a vertex, regardless of its degree.

## 3. Splitting and the loss at high vertices

Fix an integer \(k\ge1000\), to be increased only at the end, \(\epsilon=1/k\) and \(L=4k\lceil\log_2 n\rceil+1\). Suppose Y contains no chorded cycle of length at most \(3L\). Split Y into X as in [short cycles §2](short_chorded.md#2-short-cycles-and-splitting), with the same absolute L at every vertex. Its rank satisfies \(r(Y)-r(X)\le\epsilon n\). In X the vertices of degree at least three induce a graph of girth above L by [the ear argument](short_chorded.md#3-a-short-cycle-of-full-copies-gives-a-chord). Moreover every simple path of at most L edges in X projects simply to Y. A repeated old vertex would give a nonempty closed subtrail there containing a short simple cycle. That cycle lifts on a subset of the path edges, which is impossible. In particular every connected piece on at most L sites projects injectively.

Every represented W site has just one copy, of degree two. Keep the name W for these copies. Give each copy of a T site **weight two**, every other bivalent outside W weight one and all remaining sites weight zero. Write \(B_i\) for the total weight in component \(X_i\). Let U count unrepresented old sites of Y outside \(T\cup W\) (here W includes the unrepresented original eligible ends). Then
\[
                  U+\sum_i(B_i-2)\le 2\epsilon n+2|T| .           \tag{2}
\]
Indeed at an old vertex with t copies and l discarded incidences the available amount is \(2(t-1)+l\). At T add two, paying all its copies even for unbounded t. At W one has \(t=1,l=0\) or \(t=0,l=2\). Elsewhere a site producing no copies has at least three discarded incidences. A sole bivalent copy requires at least one discarded incidence. For \(t\ge2\), \(2(t-1)\ge t\). Summing the available amount apart from T's supplement gives \(2(r(Y)-r(X)+c(X)-c(Y))\). This proves (2).

## 4. Component sizes

Fix \(X_i\) of order a and write \(B=B_i\). Write H for the induced subgraph on its vertices of degree at least three in \(X_i\). Let b count its bivalents outside W, meaning bivalent sites of \(X_i\), so \(b\le B\). Each vertex has at most one W neighbor by §2 and simplicity of the original graph. In particular each W vertex sees at least one non-W vertex. Write \(r=r(H)\le\epsilon a\) by the [rank bound](short_chorded.md#2-short-cycles-and-splitting). Count
\[
   \eta=\sum_{z\in H}\left(\deg_{X_i}(z)-3+
                            {\bf1}_{z\text{ has no W neighbor}}\right).
\]
Subtracting the edges from H to W, and then the at most \(2b\) incidences to other bivalents, gives
\[
                        \eta\le2r-2c(H)+2b.                    \tag{3}
\]

Call a vertex of H regular here if it has weight zero, contributes zero to \(\eta\) and sees no non-W bivalent. It has degree two in H and one neighbor in W. The number I of other H vertices is at most
\[
                  B+\eta+2b\le5B+2r.
\]
Their aggregate H degree is at most \(2I+\eta\), by the same local subtraction used in (3).

No simple path on nine regular vertices exists. At its positions \(0,4,8\), the W neighbors at the first two must coincide, as otherwise they supply a six-edge simple path missing T, with simplicity after projection proved in §3. Likewise for the last two. But one W vertex cannot serve three different vertices. The regular vertices therefore induce paths on at most eight vertices, since a cycle there would have girth above L. Each such path has a neighbor among the other H vertices. Consequently
\[
             |H|\le I+8(2I+\eta)\le101B+50r .
\]
There are at most \(|H|+2b\) W vertices, by counting their required non-W incidences. Thus
\[
             a\le 205 B+100r,\qquad a\le228 B.                  \tag{4}
\]
In particular B is positive.

## 5. There is no component of weight one

Take \(n>18\), so every comparison of order at most 18 is strict. If \(B=1\) then \(a\le228<L\), there is exactly one bivalent z outside W, and **no T copy** occurs. The whole component projects injectively and H is a forest. If H were empty we would have a cycle all but one of whose vertices are W sites. A cycle of length at least three of that kind has two W sites sharing a neighbor, impossible.

Now (3) implies that H is connected, \(\eta=0\), and both incidences of z go to H. Each H vertex has degree three in \(X_i\) and one W neighbor. Hence H is a path of \(h\ge2\) vertices with z joining its ends. All h vertices have W neighbors. The positions \(0,4,8\) argument applies to this path too (it needs only W neighbors and avoidance of T), so \(h\le8\). Every W vertex has a neighbor in H. Thus the W count w in this component is at most h.

If \(w\ge3\), take just the projected component and one new site joined to the w vertices. This graph has order at most \(2h+2\le18\), minimum degree two and only the bivalent z. A dyadic is forced through the new site by the strict comparison. Removing that site gives a path of length 2, 6 or 14 between two W ends in \(Y-T\), excluded by §2. The new site is used only in this smaller comparison.

If \(w\le2\), then \(h\le2w\le4\). For \(h=2\) either one W site joins both vertices of H, making a square with z, or the two W sites must be adjacent to one another, making a square with the edge of H. For \(h=3\) the path with z already makes a square. For \(h=4\) the two W sites both have two H neighbors. On the five-cycle formed with z those neighbors have distance one or two. Distance two gives a square. At distance one replace their edge by the passage through the W site. Their old edge is a chord of the resulting six-cycle in Y. All cases contradict the hypotheses. Therefore \(B_i\ge2\).

For reference, any finite simple graph of minimum degree at least two with at most two bivalents has a chorded cycle. If the graph has a cut vertex, take a leaf block with at most one original bivalent off its joint. Such a block exists since there are at least two leaf blocks, and neither can be a bridge by minimum degree two. In a 2-connected component or this leaf block there are at most two internal degree-two vertices, counting a possible joint. Every edge lies on a cycle and every two incidences at any site are together on a cycle by connectivity after dropping that site. Thus at a cutoff exceeding its order the splitting leaves this block unchanged. The small-bivalent argument in [short cycles §4](short_chorded.md#4-finish-the-count) proves the assertion.

## 6. Summing and returning to the physical graph

Every component with \(B_i=2\) has at most 456 sites and contains a W site. Otherwise it would have at most two bivalents in total and the argument of short cycles §4 would apply directly to this component, using the same rank estimate and its injective projection. Every vertex in its image has distance at most 456 in G to K. The same distance statement holds for unrepresented W sites.

The total order in components of larger weight is at most \(684\sum_i(B_i-2)\) by (4). By (2), apart from K, T and at most \(684(2\epsilon n+2|T|)\) further sites, every site has distance at most 456 to K. In particular no term proportional to the degree sum on K or on T occurs here.

Use [bounded radius at the minimum comparison](radius_N.md) at this **fixed** radius, including the listed exceptions and any low sites in its boundary. Once \(n\) exceeds the fixed comparison cutoff, the tests there hold since \(N\ge n\). Thus
\[
                       n\le C_0(d+|K|+\epsilon n)
\]
with \(C_0\) independent of k. Choose the integer k at least \(\max(1000,2C_0)\), and then A large enough for \(A\log_2(2n)\ge3L\). This absorbs the last term. Orders below the fixed cutoffs cost only a larger absolute C when \(d+|K|>0\). The case \(d+|K|=0\) is impossible by [short chorded cycles](short_chorded.md). This proves (1).

In particular at the one-defect minimum the disjoint short cycles have a positive linear total number of vertices, after enlarging constants at small orders by §5. Choosing terminals on opposite open arcs of each gives the [four real alternatives](short_chorded.md#5-short-local-choices-for-erdős-gyárfás) and the signed difference two at each module. Private interiors across modules are automatic. Placing those prescribed pairs on a common circuit remains an additional task. The proof gives no permission to revisit a hub on that circuit or to take both alternatives of a fork together.

The [finite controls](check_physical_chord_packing.py) and [receipt](check_physical_chord_packing.txt) exercise the split charges, regular chain restriction and terminal configurations in §5. These tests are distinct from the bounded-radius proof and the asymptotic use of its constants. No formal verification is claimed.
