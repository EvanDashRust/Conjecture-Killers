# A signed rail cannot pay many disjoint arms to a small label set

2 January 2027 UTC. The [clock bin proof](shared_clock_chords.md) and [donor test](shared_clock_donors.md) use a light star to control short contacts. For a set of individual landing sites we can let the arms have arbitrary lengths up to the price budget divided by a polylogarithm. A single protected **rail edge** is enough. This is a signed-price test. It requires real comparisons in the graph **including** the landing sites.

## 1. Result

Let G be a finite simple graph on n sites, with vertex-disjoint oriented paths \(R_i\) from \(a_i\) to \(b_i\), each of length through M, allowing a singleton. Take any b disjoint intervals of their sites, with N sites in all. Let Y be a set of u sites off all the paths. Fix \(g\ge2000\). Use one arm at each of some different interval sites. Each arm is a genuine path from its site to a site of Y with price at most L, all other sites off the displayed paths and Y. The arms have disjoint open parts. The last sites can repeat.

Suppose at each ordered terminal pair \(a_i,b_j\), including the same name when these are different sites, the set S of prices of **all** simple paths between them in G through the cap satisfies
\[
                              2(S-S)\cap[1,g]=\varnothing.       \tag{1}
\]
It suffices to take the cap
\[
                       2M+C_g (L+1)\ln^{12}(2n)                 \tag{2}
\]
at a sufficiently large constant depending only on g. Singletons yield no nontrivial same-name test. Then
\[
            \boxed{\qquad \#\{\text{arms}\}\le
                         3000\,(N/g+b+u).\qquad}                \tag{3}
\]
In particular the cap of [the full interval test](shared_full_clock.md#1-data-and-conclusion), at \(M^6\) with M polynomial, allows the arm price \(M^5\) at all large orders. Opposite orientations do not need the same divisor or any shared support for their price tests. A packing with a matching of possible conflicts costs a factor at most two after keeping one per pair.

## 2. Bins and the price at one label

Divide each interval into bins of at most \(h=\lfloor g/20\rfloor\) consecutive sites, using \(\le21 N/g+b\) bins. One bin sends at most three arms to the same y. Otherwise let the four starts be \(x_1<x_2<x_3<x_4\) in rail coordinates, with prices \(p_i\). Each pair i,j with \(i<j\) allows the change
\[
                            q_{ij}=p_i+p_j-(x_j-x_i)
\]
on the whole rail by going through y instead. These are simple routes at one ordered pair. Thus
\[
                   q_{12}+q_{34}-q_{13}-q_{24}
                                = 2(x_3-x_2)\in 2(S-S),
\]
contrary to (1). This cancellation does not use an upper bound in terms of g on any arm price.

Keep one representative at each adjacent bin and label pair in the simple bipartite graph of those incidences. If that graph has fewer than 40 times its order in edges, the claimed bound follows. Otherwise take the [compact induced subgraph H](shared_clock_chords.md#3-a-compact-robust-graph-on-bins) of minimum degree above ten with diameter \(O(\ln^2(2n))\) after any two vertex losses. It exists by the induced density calculation there, since the vertices are different bins and labels and their total number is at most n.

## 3. An extra marker on two different arms

In each retained bin use the actual rail between the extreme contacts. Join each contact to its corresponding label by the chosen arm. Suppress bivalents, absorbing each extreme contact into its own arm, giving a weighted graph K. There are paths of at least nine surviving contacts per bin. Each resulting link has length at most \(L+2h\) and its own physical realization, disjoint off junctions from the other realizations. K is simple. There is just one represented edge for an adjacent bin-label pair and no chords inside a bin.

K is 3-connected with diameter \(O_g(\ln^2(2n))\) in **numbers of links** after any two vertex losses. Indeed treat each Y site as a singleton bin in [the split support proof](shared_clock_chords.md#4-splitting-back-into-actual-contacts). A surviving interval of t sites in a bin with d losses has at least \(t+2-d\) incidences to other bins. At most \(2-d\) are lost to the other affected bins, since the bin had only one link into each. All untouched bins remain connected by H. The same order bound on diameter holds after at most two mixed losses of vertices and edges, by splitting a shortest-path tree after the vertex losses and using connectivity of K after such mixed losses.

Choose x,y the first hit on a represented rail and the last hit on another represented rail, using distinct rails if possible and otherwise that same rail. If only one rail is represented it contains more than ten represented bins. Even if multiple intervals of one rail are used, the two hits are at extreme contacts of **different** bins, within two different arm links of K. Subdivide these two edges back at x,y and add a formal marker xy, giving T. In particular a path from x to y avoiding the marker has the original two terminal flanks available. The first and last convention removes all other hits from those flanks.

T is 3-connected and still has the same diameter bound in links after two losses. With no subdivision site lost, use K after the original losses and the surviving subdivided edges. Each inserted site stays attached unless both its neighboring K sites are lost. Even then it attaches via the marker since the other edge had a different pair of ends. With a subdivision site lost, treat its edge as missing in K, and similarly for two such losses. Then use mixed connectivity and the diameter bound. Any remaining inserted site still has an original neighbor. This proves the assertion even when the two subdivided edges share a label.

## 4. A small witness retaining one nonseam edge

Choose one rail link e of K inside a bin. Its price is positive and at most h. Its ends are distinct from x,y, and at least two other edge-disjoint routes are available between them in \(T-xy-e\) because K is 3-edge-connected. We give a short witness preserving this assertion.

Write \(d=O_g(\ln^2(2n))\) for a common upper bound on all the foregoing diameters in links. Choose a path between the two ends of e in \(K-e\) through d links, and for each of those links f choose one such path also avoiding f through d links, using \(K-e-f\). Retain their union and e, with the two subdivisions if needed. None of these bypasses uses the marker. The union has \(O(d^2)\) links, and after removing e and any one other link the ends of e still connect. Indeed if the first route is broken apply the corresponding other route. Losing a subdivided half is covered by losing that whole edge.

Let S now denote the sites of this witness and both x,y. We give the short support construction explicitly. Choose three distinct roots in S. In T join every site of S to every other root by one path of at most d links. For each internal site of this path retain a second path avoiding it, and for each other internal site of that second path a third avoiding both, all through d links. Thus after any two losses any surviving site in S reaches every surviving root. Since a root survives, all retained S sites remain mutually connected in this support. Adjoin the witness and marker. Its total number of links is \(O_g(d^5)\).

At cutvertices discard sides not containing S away from the cut. At separating pairs retain the side containing all other S sites, adding a bypass if needed, as in [the compact support proof](radial_angle_compact.md#5-the-genuine-edges-at-protected-sites-form-a-linear-forest). One can keep every existing link between S sites with its actual price, including the marker. Indeed all required links already have both ends retained. The resulting simple 3-connected torso has a separate true realization for every nonmarker edge. Their total price is at most \(O_g((L+1)d^5)\). The whole cut witness is still present. Thus there is no three-edge cut through e and the marker. The [four-path identity](../../astra63/two_differences.md) puts twice the price of e in the sum of two terminal differences. The common original terminal flanks have total price at most \(2M\) and meet the lifted paths only at x,y. Each test fits (2), and \(0<2w_e\le g\) contradicts (1).

This proves (3). The extra marker matters here. The rail link need not be an internal band edge of a previously chosen marker on K. Adding a new marker at the extreme hits leaves the entire original K as a subdivision on opening it. Thus the protected edge survives even at arbitrarily large arm prices. No price cap involving the order of every open part reached by the arms is required.
