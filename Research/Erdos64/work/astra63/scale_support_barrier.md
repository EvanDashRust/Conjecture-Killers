# Large affine families at many powers can all miss the circuits

This is a finite obstruction to a proposed inference from the [even-support theorem](dyadic_support.md). The examples are simple 3-connected cubic graphs of arbitrarily high prescribed girth. The support guarantees hold simultaneously on nested induced regions at all large dyadic scales and globally at a logarithmic number of scales. Even the global guarantees survive arbitrary small edge deletions. Every witness at the indicated scales has many genuine disjoint cycles.

At many of the same scales the [bipartite double cover](scale_cover_barrier.md) has simple dyadic cycles robust even to a polynomial number of prescribed deletions. The examples have an explicitly retained physical dyadic cycle at a smaller scale. They do not disprove Erdős–Gyárfás or simulate a minimum at which every smaller dyadic has been excluded.

## Statement

Write \(L(F)\) for the binary cycle space restricted to supports of even cardinality, \(d(F)\) for its dimension, and \(\rho(F)\) for the rank there of the binary edge-intersection form. All lengths and weights in this note count actual edges. For subgraphs we extend vectors by zeros. Put
\[
                     \gamma=\log_9 8<1.
\]
For any requested girth \(g_0\) there are constants \(P_0,C\) depending only on that request, and for every dyadic \(P_*\ge P_0\) there is a 3-connected cubic graph \(G\) of order \(n\) such that the following hold.

1. The girth is at least \(g_0\). The largest power of two at most the cycle rank of \(G\) is \(P_*\).
2. For each power of two \(P_0\le P\le P_*\) there is a connected induced subgraph \(J_P\). These subgraphs are nested with \(J_{P_*}=G\) and
\[
 \frac{19}{8}P<|V(J_P)|\le\frac52 P,\quad
 |\partial_E J_P|\le2160,\quad
 \rho(J_P)>\frac{29}{25}P,\quad
 \operatorname{circ}(J_P)\le C P^\gamma .
                                                                    \tag{1}
\]
Here \(\partial_E\) counts crossing edges. In particular the largest power at most the cycle rank in each region is again \(P\).
3. Impose up to \(P/16\) consistent affine binary tests on \(L(J_P)\), including arbitrary intersection parities. There are at least \(2^{P/10}-1\) nonempty passing supports of sizes \(P,2P\) in the region. For homogeneous tests the number of nonempty passing witnesses is odd. Each such support has at least \(P^{1-\gamma}/C\) vertex-disjoint cycle components. The witnesses at these two sizes span the region's entire even-cardinality space. In fact they span every subspace obtained by up to \(P/16-1\) homogeneous tests after restricting to that subspace.
4. There is also a **global** conclusion. Set \(c=\operatorname{circ}(G)\). For any \(P\) in the range with \(P>c\), delete \(j\le P/32\) arbitrary edges anywhere to get \(F\). On \(L(F)\) prescribe any \(s\) consistent affine binary tests with
\[
                          s\le P/(5c).
\]
There are at least \(2^{P/10}-1\) different nonempty solutions in \(F\) of sizes \(P,2P\). Every solution, including any obtained by other means at these two sizes, has at least \(P/c\) disjoint cycle components. For \(P\ge5c\) the witnesses span \(L(F)\). The same result permits deletions of vertices by charging their incident edges.

For example, fix any \(\eta\) with \(\gamma<\eta<1\) and take all dyadic \(P\in[P_*^\eta,P_*]\) as \(P_*\) grows. There are \((1-\eta)\log_2 P_*+O(1)\) such scales. The number of global affine tests permitted at **each** scale and the minimum number of components of any witness there both grow at least as a positive power of \(n\). In particular one may prescribe the same attainable signature on the same bounded list of arbitrary edge sets throughout this range. Neither the two tested sizes nor any larger size can give a single simple cycle once they exceed \(c\).

## A large-girth part with large intersection rank

First build a cubic 3-connected bipartite graph \(H\) with an explicit girth cycle of dyadic length \(g\ge g_0\). We require small nullity of its binary Laplacian. Start with two copies of \(\mathbb Z_m\) as left and right parts for \(m=257\). Give left index \(i\) the three right neighbors \(i-1,i,i+1\). Every two of these three matching classes give a Hamiltonian cycle because each nonzero difference of shifts is coprime to \(m\). This proves connectivity after any two edge deletions. Indices \(0,1\) in each part give a square.

We use the elementary fact that a simple cubic graph on at least four sites connected after any two edge deletions is 3-connected. A cut vertex would have a side attached by at most one edge. At a separating pair each component needs at least three edges to those two sites. Thus there are two components, the pair itself is nonadjacent, and each component has just three attachments. Each component must see both sites, so adding to it the site receiving two of those attachments gives an edge cut of size two.

Over \(\mathbb F_2\) the Laplacian of this initial graph has nullity one. Its diagonal blocks are identities and its off-diagonal blocks are \(B=I+S+S^{-1}\) for the cyclic shift S. Elimination gives \(I+B^2=S^2+S^{-2}\), whose kernel is the constants because \(m\) is odd.

Use the following finite operation repeatedly. Choose a spanning tree in the current graph of cycle rank \(r\), put voltage zero on its edges and the \(r\) coordinate units on the other edges. Take the cover with vertices \((v,x)\) for \(x\in\mathbb F_2^r\), adding the voltage across an edge. This is a simple connected cubic bipartite graph. Tree paths change no coordinate and the fundamental cycles generate all sheet changes.

* The girth doubles. A shortest cycle downstairs has nonzero voltage, since a nonempty even edge set must contain a nontree edge. Two traversals lift to a simple cycle, as the sheets on the two laps differ by a fixed nonzero vector. Conversely a simple cycle upstairs projects to a cyclically nonbacktracking closed walk. A repeated vertex in the cyclic list splits the walk into two nonempty closed portions, each containing a cycle by nonbacktracking within that portion. Otherwise the projection is a simple cycle and cannot have voltage zero.
* The cover survives any two edge deletions. Take two distinct edges downstairs containing all projected deletions. We may choose the tree to avoid both, since the base survives that deletion. Indeed the voltage of closed walks is exactly the coordinate map on the binary cycle space. Changing trees is an invertible linear change on these coordinates, together with shifting the origins of vertex fibers. Explicitly first make the voltages of the new tree zero by using vertex potentials, then use its fundamental cycle voltages as a basis. Removing the two entire edge fibers leaves four connected components indexed by the two erased coordinates. They are connected by a square of classes before erasure, with at least \(2^{r-2}\) links for each adjacency. Throughout \(r\ge4\), so deleting the specified two edges upstairs still leaves the classes linked. This proves 3-connectivity by the preceding cubic fact.
* The binary Laplacian nullity divided by order cannot increase. The cover factors by taking the voltage coordinates one at a time. In a two-sheet step the new Laplacian has block form
\[
                      \begin{pmatrix}A&B\\ B&A\end{pmatrix},
\]
where \(A+B\) is the old Laplacian. On its kernel the map \((x,y)\mapsto x+y\) takes values in the old kernel, and the kernel of that map consists of \((x,x)\) with \(x\) in the old kernel. Nullity therefore increases by at most a factor two at each step.

Stop when the girth is at least \(\max(8,g_0)\). Write \(N_H=|V(H)|\). The nullity is at most \(N_H/514\). The successive lifts of the original square give a specified \(g\)-cycle. Delete one site outside that cycle to get \(Q\) on \(b=N_H-1\) sites, with three different external ports, namely its neighbors. Such a site exists already initially and remains available since order more than doubles. No graph of the enormous orders in this construction needs to be enumerated.

Here is the rank computation. In a connected graph the radical of the intersection form on the full binary cycle space is its intersection with the cut space. Writing the incidence matrix as D, the map \(x\mapsto D^\mathsf T x\) sends the binary Laplacian kernel \(\ker(DD^\mathsf T)\) onto that intersection, with constant kernel. Thus for H the rank is at least \(N_H/2+2-N_H/514\). Since H is bipartite, all cycle-space words have even weight. Removing a vertex of degree three and preserving connectivity drops the cycle-space dimension by two. Restricting a bilinear form to a codimension-two subspace drops its rank by at most four, by deleting rows and columns in an adapted basis. Hence
\[
             \rho(Q)\ge N_H/2-2-N_H/514
                           \ \ge\ (49/100)b.                       \tag{2}
\]
This bound concerns the true internal edges of \(Q\) only.

## Three-port substitution and the short cycles relative to the order

At a cubic site substitute a cubic 3-connected graph with one vertex removed, assigning the three old incidences bijectively to the three ports of the inserted part. Substituting at all sites preserves simplicity and 3-connectivity. With both deletions in one part, each remaining component there reaches a surviving port by 3-connectivity before the one vertex was removed. All other parts stay joined by connectivity of the old graph with that site absent. With at most one deletion in each part, every part stays connected, and at most two old links are lost. A 3-connected cubic graph remains connected after losing those links. This last fact also follows directly because an edge cut of size at most two would have at least three sites on each shore by minimum degree, and removing the exit sites on one shore would separate the graph.

For the repeated substitution take \(P\) to be the Petersen graph with one vertex removed. Recall the elementary facts used here. The Petersen graph can be represented by the two-element subsets of a five-element set with disjointness as adjacency. A pair of deleted sites is, up to permutation, either \(12,34\) or \(12,13\). In the first case a connected spanning tree of the survivors is given by edges
\[
   13\!-\!24,\ 13\!-\!25,\ 13\!-\!45,\ 24\!-\!15,\
   24\!-\!35,\ 25\!-\!14,\ 45\!-\!23.
\]
In the second case one may use
\[
   14\!-\!23,\ 14\!-\!25,\ 14\!-\!35,\ 23\!-\!15,\
   23\!-\!45,\ 25\!-\!34,\ 35\!-\!24.
\]
Thus it is 3-connected. It is also the two pentagons with respective cyclic steps one and two on the indices modulo five, joined at corresponding indices. For example take outer sites \(\{i,i+2\}\) and inner sites \(\{i+3,i+4\}\) in the subset model, with all indices modulo five. A Hamiltonian cycle would use two or four joining edges. With two, the two indices would have to be adjacent in both pentagons. With four, let zero be the missing index. At zero both cycle edges in each pentagon must be used. This forces the edge \(2,3\) on the step-one pentagon and the edge \(1,4\) on the step-two pentagon, giving two separate cycles. Thus the graph is non-Hamiltonian, so any traversal of \(P\) between different ports uses at most eight of its nine vertices.

Build a three-port part \(Q_j\) recursively. Put \(Q_0=Q\), and to obtain \(Q_{j+1}\) replace every site of \(P\) by \(Q_j\), using one outside incidence at each old port. Equivalently, substitute \(P\) at all sites of a cubic graph repeatedly, then substitute \(Q\) once at each final site. Thus \(|V(Q_j)|=b9^j\). Any passage through \(Q_j\) between distinct ports uses at most \(b8^j\) sites. A subpart has three exterior incidences, so a traversing path completed by its two end incidences can visit each used subpart just once. Its projection in \(P\) is a simple traversal, proving the bound by induction. Likewise any cycle internal to \(Q_j\) has length at most \(9b8^{j-1}\) when \(j\ge1\). It is either already internal to a subpart or visits at most nine of them once each.

For each power \(P'\) in the statement let
\[
             h(P')=\max\{j\ge0:\ b9^j\le P'/32\}.
\]
Take \(P_0\ge288b\) so there is at least one substitution of the nine-site part throughout. At \(P_*\), let \(K\) be the largest integer congruent to two modulo four at most \(5P_*/(2b9^{h(P_*)})\). This upper limit lies in \([80,720)\). Start with the bipartite cubic circulant used above with \(m=K/2\), again odd. Inflate each site by \(Q_{h(P_*)}\). The resulting \(G\) is 3-connected and cubic, and
\[
                         19P_*/8<n\le5P_*/2
\]
by the rounding loss of less than four whole parts. Its girth is \(g\). Inside a bottom part \(Q\) the specified \(g\)-cycle survives. Any cycle visiting more than one bottom part traverses at least three, by simplicity of the underlying cubic graph. Each internal transit has at least \(g-2\) edges, since adding the deleted site in H closes that route using two edges. With one joining edge per transit the cycle has length at least \(3(g-1)\).

Order the bottom parts so that at every level each larger part is an interval and prefixes of whole parts are connected. To do this first order the \(K\) top parts with connected prefixes in the underlying graph. Recursively order the nine children of each part with connected prefixes, starting at the child of a prescribed incoming port, if there is one. Assign to each later child an incoming port on an edge to an earlier child, and pass the prescribed incoming port on to the first child. Use the same procedure for the top graph. This ensures that a prefix stopping inside a later part has an actual link back to the completed earlier parts.

For \(P'<P_*\) take \(J_{P'}\) induced on the first
\[
                   t=\left\lfloor\frac{5P'}{2b9^{h(P')}}\right\rfloor
\]
whole parts at level \(h(P')\). At \(P_*\) use all \(K\) parts. These prefixes exist by divisibility of part sizes and the order lower bound for \(G\). They are nested by the increasing order bounds and connected. The edge boundary is at most \(3t\le2160\). The bottom copies of \(Q\) contribute an orthogonal direct sum of subspaces to \(L(J_{P'})\), so (2) bounds the rank below by \((49/100)|V(J_{P'})|>(29/25)P'\). The cycle rank is at most \(|V(J_{P'})|/2+1<2P'\) by subcubicity.

A cycle reaching more than one of the level parts uses each at most once, again by the three exits. With the internal cycle bound above,
\[
 \operatorname{circ}(J_{P'})\le t b8^{h(P')}
         \le(5/2) P'(8/9)^{h(P')}
         \le(5/2)(288b)^{1-\gamma}(P')^\gamma .
\]
This proves (1), with \(C=(5/2)(288b)^{1-\gamma}\). Increase \(P_0\) so \(CP^\gamma<P\) throughout the range.

## The affine guarantees

We spell out the parity input to [the affine argument](dyadic_support.md#prescribing-intersections-and-generating-every-even-length-word). On even-cardinality binary words the indicator of weight divisible by \(P\) is
\[
                        \sum_{j=0}^{P/2-1}e_{2j},
\]
where \(e_i\) denotes the elementary symmetric polynomial of degree i on the edge coordinates. This follows by expanding \((1+x)^w\) in characteristic two on a word of weight w. The sum on any translate of a nondegenerate \((P-2)\)-space is one modulo two. Only the product of all \(P-2\) free bits in the top term contributes, and its coefficient is the sum of maximal minors of the row basis, equal to its Gram determinant.

In \(L(J_P)\) any \(s\le P/16\) consistent affine tests leave a direction space of dimension at least \(d(J_P)-s\) and alternating rank at least \(\rho(J_P)-2s\ge P-2\). Thus it contains a nondegenerate \((P-2)\)-space by splitting off pairs of pairing one. Every translate in the affine fiber supplies an odd number of divisible words. No word has weight above \(5P/2\) by subcubicity. For the count keep the unrounded bound \(d(J_P)\ge\rho(J_P)>(49/100)(19/8)P\), so \(d(J_P)-P/16>(881/800)P\) with the lower margin \(881/800-1>1/10\). This gives
\[
        2^{d(J_P)-s-P+2}-1\ge2^{P/10}-1.
\]
The total number before removing zero is even by the degree bound, giving odd parity for the homogeneous case. Imposing one additional nonzero linear functional to equal one proves each spanning assertion, since no proper subspace can contain all such solutions. All nonempty even supports split uniquely into vertex-disjoint cycles, each of length at most the circumference.

For the global assertion keep the same \(P\) and let \(F\) be the graph after j edge deletions. Every word in \(L(F)\) is a sum of even simple cycles and pairs of odd simple cycles by the elementary cycle decomposition. These generators have weight at most \(2c\) in \(G\). Any attainable vector of s affine test values has a representative \(a\in L(F)\) of weight at most \(2cs\), by selecting a basis from the generator images in the s-dimensional output space. Under the stated bound this is at most \(2P/5\).

Inside \(L(J_P)\) require zero on the deleted edges and zero on the s test forms. One may first extend the forms linearly from \(L(F)\) to the full edge space. Since \(c\ge g\ge8\), the combined budget gives \(j+s\le P/32+P/40\le P/16\). The resulting direction space still has dimension at least \(d(J_P)-P/16\) and alternating rank at least \(P-2\). Translate it by \(a\) in the full graph. Each word now has size at most \(2P/5+5P/2<3P\), and all affine tests hold. The same count applies. This proves the global conclusion.

## Scope

The obstruction allows many prescribed intersections, sparse deletions, high girth and power tests across many scales in one graph, even requiring witnesses spanning the full even-cardinality space at each scale. Its mechanism is the gap between the amount of cycle-space rank in many separate parts and the number of those parts a single cycle can traverse. A proof using all scales can still use the powers between \(g\) and \(P_0\), or a property that precludes the three-edge cuts here. In particular nothing here rules out a descent to a smaller part using the full tests of a minimum.

## Reproducible controls

Run the [standard-library checker](check_scale_barrier.py) with assertions enabled using Python 3.10 or later.

~~~sh
python -B check_scale_barrier.py
~~~

The [receipt](check_scale_barrier.txt) checks small binary covers directly, including 3-connectivity, girth and Laplacian nullity, all three traversal maxima in the Petersen part, a nested 324-vertex control and the rank of its internal copies. In a separate 3,420-vertex model with girth-eight bottom parts, it constructs and lifts 376 actual walks using the [tree rule](scale_cover_barrier.md#cycles-linked-along-a-tree). It uses every tree on a subset of a four-vertex complete graph with at least two sites and both transit choices at each cell. The numerical examples use smaller starting circulants for direct inspection. The arithmetic tests include the larger scales symbolically. These checks are separate from the construction proof.
