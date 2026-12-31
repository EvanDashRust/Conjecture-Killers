# Sharp average degree at high girth, without a degree bound

31 December 2026 UTC. Written reduction using [short links at robust ends](short_link_divisor.md) and the computer-assisted [marked tree exclusion](apex_strand_tree.md). The latter finite computation is an input to this proof. There is no assumed order comparison at the Erdős–Gyárfás minimum. The result does not treat arbitrary small girth.

## 1. Statement

For every fixed \(\epsilon>0\) there is a finite g such that every finite simple graph G with no dyadic cycle, of girth at least g, satisfies
\[
                          2|E(G)|\le(3+\epsilon)|G|.            \tag{1}
\]
There is **no maximum degree condition**. In fact (1) holds if \(G-a\) has girth at least g for some single vertex a, while dyadic avoidance is required in the entire G. Girth of a forest is infinite, and dyadics are powers of two at least four.

The coefficient 3 is sharp: take \(\Delta\)-regular graphs of arbitrarily high girth and replace every edge by a path of length three. As in [the bounded-degree sharpness construction](sharp_girth_density.md#1-result), cycles then have length divisible by three and the average degree is \(3\Delta/(\Delta+1)\), tending to three. The lower examples have many bivalent sites, so sharpness here concerns **average degree**.

## 2. Minimum density in a class allowing one apex

Suppose a contrary sequence exists, with girth after deletion of one site tending to infinity. Pass to separate problems at girth bounds \(g_i\to\infty\). Choose an irrational \(\lambda\) strictly between \(3/2\) and \((3+\epsilon)/2\). Fix \(\alpha>0\) with \(\lambda-\alpha>3/2\), and put
\[
                         f(s)=\lambda-\frac{\alpha}{1+\log s}.
\]
Use a fixed integer \(s_0\ge10\) large enough that \((s-4)f(s)>3s/2\) at every \(s\ge s_0\).

For each problem minimize order \(n\ge s_0\), then edge count, in the following class:
* H is finite, simple, dyadic-free, and \(H-a\) has girth at least \(g_i\) for some a;
* \(e(H)\ge(n-4)f(n)\), writing e for the number of edges.

A contrary graph suffices. Its order tends to infinity, since for bounded orders deletion of a leaves a forest and the [tree bound](apex_strand_tree.md#1-the-two-assertions) applies to the marks adjacent to a. The same reasoning gives \(n\to\infty\) at the selected minima. Fix a witness a in H. Edge minimization gives
\[
                  (n-4)f(n)\le e(H)<(n-4)f(n)+1=O(n).
\]
For every nonempty U of \(s\le n/2\) sites, count all edges with at least one end in U **once**, writing this number as b(U). By comparison with \(H-U\),
\[
                          b(U)>s f(n)>3s/2.                    \tag{2}
\]
Any subgraph inherits the one-apex girth property: if a is absent it even has the girth bound before deleting any site.

H has vertex expansion at least \(1/t\) with \(t=n^{1/1000}\) for large n. Indeed, let h count the exterior neighbors B of U. If \(s<s_0\) then \(h\ge1\), or the same forest-plus-apex bound contradicts (2). If \(s\ge s_0\) and \(h\le s/2\), then \(s+h\le3n/4\). Comparing \(H-U\) and \(H[U\cup B]\), two proper subgraphs covering all edges, gives
\[
 (s+h-4)f(s+h)+(n-s-4)f(n-s)>(n-4)f(n).
\]
Thus \((h-4) f(n)>(s+h-4)(f(n)-f(3n/4))\), and \(h\gtrsim_\alpha s/(1+\log n)^2\). The other case is immediate.

## 3. The robust sites and the open sides between them

Apply [the common odd divisor theorem](short_link_divisor.md) with the prescribed site a, obtaining an induced J of expansion at least \(1/(2t)\), with \(Z=V(H)-V(J)\) of size at most \(t^{83}\) and \(a\in Z\). A single odd prime p divides every length at most 20 of a link there. In particular no two robust sites are adjacent. The graph J has girth at least \(g_i\).

Take all maximal nonempty connected sides W of order at most half of J with at most two distinct outside neighbors in J. Each has order at most \(4t\) by expansion. By [the small-side argument](pocket_torso.md#2-separate-all-small-sides-at-once) they are disjoint and nonadjacent, and the remaining sites R are exactly the robust ones. To recall this, for overlapping incomparable sides the intersection has at least two outside neighbors, one in each difference. Submodularity of the vertex boundary gives at most two for the connected union, still small. For adjacent disjoint sides the edge between them saves at least one exterior neighbor from each in the union. A site outside these sides survives any two other deletions in the giant, since the other components would be small sides; conversely deleting a side's exterior neighbors separates it from the giant. Thus each W has one or two neighbors in R.

We next prove that only \(O(n^{.91})\) of these sides have size at least \(s_0\). In particular they have \(o(n)\) sites in total. Small sides may still touch Z through very many different incidences before the next cleaning step.

## 4. Folding a side, including its heavily reused neighbors

Use the following projection observation, also used in [the wider-degree comparison](even_expander.md#4-wider-degrees-under-dyadic-avoidance). On any set A of actual sites take paths of one fixed power-of-two length at least two between distinct A sites with disjoint interiors outside A. There are \(O(|A|)\) paths. Indeed equal pairs would close a dyadic by doubling. The simple graph of pairs has no dyadic by lifting at this common multiplier, so use the [average-degree theorem of Liu and Montgomery](https://arxiv.org/abs/2010.15802). This use is only a fixed absolute constant and does not require a sharper density theorem on the projection.

For each W of size \(s\ge s_0\) let B be its one or two neighbors in R. Use \(d_H\) for degree in **H**. In one comparison merge all contacts in Z together with a chosen subset of B, retaining the other B sites separately. Call the chosen B sites promoted. Choose them by the first applicable rule.

1. If every member of B has degree at most \(n^{.3}\), promote none.
2. Otherwise, if there are two members of degree above \(n^{.2}\), promote both.
3. Otherwise promote just the member of degree above \(n^{.3}\). Any other has degree at most \(n^{.2}\).

Specifically keep W and all edges from H touching it, with their outside ends, and no edges among those ends. Identify just the indicated ends to one apex, omitting the apex altogether if none occurs. The resulting order lies in \([s,s+3]\), strictly below n. On dropping the apex, the graph is a subgraph of \(H-a\), hence passes the high-girth test. If there are no duplicate edges and no dyadic, this is a smaller member of the class: by (2) it has more than \(s f(n)\) edges, greater than its threshold even at order \(s+3\). It follows that each such W supplies a path of some power length from two through \(4t+2\) between **different** merged contacts. A duplicate gives two; otherwise a forced dyadic has to use the apex, opening between different actual contacts since the original H is dyadic-free. This path may use either or both unpromoted members of B internally. No other outside contact can occur in its interior.

In each of the three classes take as the common projection label set A the whole of Z, together with all robust sites of degree in H above \(n^{.2}\) for class 2 and above \(n^{.3}\) for class 3. Class 1 uses just Z. Thus no unpromoted B site is a projection label in its class. Distinct W are disjoint, and the only possible open intersections are at unpromoted members of B. Each such site occurs for at most its degree in different W. Greedy coloring to avoid these intersections costs \(O(n^{.3})\) colors in class 1 and \(O(n^{.2})\) colors in class 3. Class 2 needs one color. In each color apply the projection bound at every power separately. The counts, using the edge bound of §2 for the degrees, are at most
\[
 \begin{array}{c|c|c|c}
   \text{class}& |A|\ \text{up to a constant} &\text{colors}&
                   \text{number of W up to }O(\log n)\\\hline
   1& n^{.083}&O(n^{.3})& n^{.383}\\
   2& n^{.8}&1& n^{.8}\\
   3& n^{.7}&O(n^{.2})& n^{.9}.
 \end{array}
\]
Thus the total is \(O(n^{.91})\). Requiring a power path strictly internal to W in this projection would have missed the cost of the unpromoted contacts.

There are linearly many robust sites. Otherwise pass to \(|R|=o(n)\). The sides of order below \(s_0\) cover \(n-o(n)\) sites since the others have summed order \(O(t n^{.91})\). On each of the former sides of order s, (2) and integer rounding give \(b(W)\ge(\lambda+c)s\) for a fixed \(c>0\) eventually. Indeed \(s\lambda\) is not an integer for any of the finitely many s in this range, and \(f(n)\to\lambda\). No edge is counted by two sides since they are nonadjacent in the induced J. Summing contradicts \(e(H)<(n-4)f(n)+1\).

## 5. Marked strands

Call a site of J red if it has a neighbor in Z in the original H. Take, for each length \(2,4,8,16\), a maximal family of paths of that length with distinct ends in Z and mutually disjoint interiors outside Z. The projection observation gives \(O(|Z|)\) per family. Mark as **dirty** their internal sites, a set T of cardinality \(O(|Z|)\). Thus the following hold.

* A vertex of \(J-T\) has at most one neighbor in Z, by the test at length two.
* No two different red vertices are joined by a simple path in \(J-T\) of length \(2,6,14\). Appending the two actual edges to Z gives a dyadic if the Z sites agree, and otherwise violates maximality at the corresponding power.

This simulates the three required distance exclusions of a single common apex but never merges vertices on a physical cycle.

Make a simple graph K on the robust sites R, two of them joined when some maximal side has exactly these neighbors. There are no direct robust edges to add. This graph has minimum degree at least three. Otherwise delete the at most two K neighbors of a site v of smaller degree in J. All other surviving robust sites must still lie in the giant with v. There is at least one such other site by the linear count. But a path to it would need a first step to another robust site through one side, impossible.

Choose one side for each edge. Give a set \(D_0\) of exceptions in R by including \(R\cap T\) and both endpoints of every K edge whose chosen side meets T or has order at least \(s_0\). Thus \(|D_0|=O(n^{.91})\). Delete these latter edges to get \(K'\) on R, retaining all vertices including \(D_0\). Every vertex outside \(D_0\) still has degree at least three. For each retained edge the chosen W, with the two endpoints and just the edges incident to W in J, is a tree: it is connected and has fewer than \(s_0+2\) sites, while \(g_i\to\infty\). The tree has one path between the two endpoints and only pendant trees off that path. In fact each endpoint has just one incidence into W, since W was connected before their attachment. These trees are disjoint off their indicated endpoints. Thus \(K'\) also has girth tending to infinity by lifting any short cycle with at most \(s_0+1\) edges per link.

Use any nonempty contiguous interval of the strictly internal path sites of one chosen tree and include all its pendants in full. This gives a vertex set U of some size s with exactly \(s+1\) edges touching it in J, by the tree count and the two onward edges. The only remaining H edges touching U are exactly one per red site. Consequently (2) gives
\[
                          2\#\{\text{red sites in }U\}-s\ge-1.
\]
Indeed \(s+1+\#\{\text{red}\}>3s/2\) is strict. Thus the [strand length test](apex_strand_tree.md#3-contiguous-intervals-on-a-strand) applies, bounding each path length by **20**. Each such path is a link of §3 using its entire small side W. Its length is therefore divisible by the single common odd prime p.

## 6. A clean depth-five binary tree despite arbitrarily high degrees

We require the following elementary consequence of high girth in \(K'\). For \(j=0,\ldots,9\) take a maximal family of paths of length at most ten between different sites of \(D_j\) with mutually disjoint interiors missing \(D_j\). Use each edge directly between sites of \(D_j\) at most once. Adjoin the interiors to \(D_j\) to obtain \(D_{j+1}\).

The projected graph on \(D_j\) is simple by the girth bound and its girth tends to infinity by the at most tenfold lift. Thus its edge count is \(O(1+|D_j|^{1+1/200})\). Indeed a nonempty graph on v vertices with e edges has a subgraph of minimum degree at least \(e/v\), by pruning. Once girth exceeds 400 a breadth-first tree of depth 200 there gives the bound, with bounded average handled directly. It follows by ten iterations that \(|D_{10}|=o(n)\), since
\[
                           0.91(1+1/200)^{10}<1.
\]
We did not bound the size of a ball about a dirty vertex.

Choose \(u\in R-D_{10}\). There is no path of length at most ten between distinct \(D_0\) sites going through u. Otherwise truncate such a path successively at the nearest \(D_j\) hit on either side of u. At each stage the current subpath has no interior site from \(D_j\), and must meet some selected interior by maximality, including if it was itself selected. Its length therefore strictly decreases at the next stage since u never belonged to a \(D_j\). This cannot hold ten times.

At most one neighbor direction at u leads to a \(D_0\) site within five steps. Two different directions would give the excluded path, since the radius-five neighborhood is a tree by large girth. Thus choose two other neighbors, and then two onward neighbors at each encountered site through depth four. All sites used up through depth five avoid \(D_0\), so the degrees suffice. This gives a full binary subtree of height five. Use each of its chosen tree sides from J. The resulting subdivided tree with its pendants misses T and satisfies both the common prime requirement and all marked-site requirements in [the finite binary tree exclusion](apex_strand_tree.md#4-combining-branches). That exclusion is the contradiction proving (1).
