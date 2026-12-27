# Marked triples and concatenated spokes

**27 December 2026. Written proof.** This argument is for a hypothetical *unrestricted* counterexample of minimum order and then minimum size. It does not need any threshold for a qualifying core or any statement at a defect minimum.

With the notation below the conclusions are
\[
 n\le 8h+4a+x+15t,\qquad
 17 n\le 151h+68a+17x-15y\le151q,
 \qquad e\le\frac{285}{151}n.
\]
The first inequality holds for any choice of distinct owners of distinct path and cycle components that avoid \(L_0\). In it, \(t\) counts high vertices left over. The second inequality uses the positive-remainder witness selection from Alice's proposal.

## Setting

Let \(H\) be the high vertices (degree at least four), \(h=|H|\), and \(L_i\) the remaining, cubic, vertices with \(i\) high neighbors. The high vertices are independent by edge minimality, and \(L_3\) is empty by order minimality. Put
\[
 a=|L_0|,\quad b=|L_2|,\quad D=G[L_1\cup L_2],\quad S=|V(D)|=n-h-a,\quad
 z=|E_G(V(D),L_0)|\le3a.
\]
Each component of \(D\) is a path (including isolated vertices) or a cycle. If there are \(P\) path components, the sum of two minus degree in \(D\) gives \(2P=b+z\). The high vertices have \(S+b\) incidences with \(D\). Counting all degrees gives
\[
 q=2n-e=h+(a+x)/2,\qquad x=2h-b.
\]

For a fixed power of two \(l\ge2\), take a collection of paths of length \(l\) with ends in a proper subset \(R\subsetneq V(G)\), interiors outside \(R\) and pairwise disjoint interiors. We allow a proposed path with equal ends and otherwise distinct vertices if \(l\ge4\), since that is already a forbidden simple cycle. For \(l=2\) we require distinct ends. Two paths with the same two ends give a simple cycle of length \(2l\). A simple cycle of length \(2^k\) in the projected graph on \(R\) lifts to a simple physical cycle of length \(l2^k\). Consequently the projected graph is simple and dyadic-free. It is 2-degenerate by order minimality, since any nonempty subgraph of minimum degree three would be a smaller counterexample. In particular the collection has at most \(2|R|\) members. Applying this with \(l=2\) and \(R=H\) to all \(L_2\) gives \(x\ge0\).

## A partial assignment of owners

Choose any family of \(m\) distinct components of \(D\) that have no edges to \(L_0\), and give each a distinct owner in \(H\) with at most two neighbors outside its component. Call the other high vertices free and put \(t=h-m\). No component has two owners. A component need not be chosen. These choices will be supplied below.

Mark an incidence from a vertex of \(D\) to a high vertex when the high vertex is free or is the owner of that very component. Let \(T\) count unmarked incidences, \(B\) count vertices of \(D\) with at least one mark, and \(d\) count vertices of \(D\) with two marks. Thus
\[
 T\le2m,\qquad S+b=B+d+T.\tag{1}
\]
These inequalities do not presume a bound on the number of incidences at free vertices.

Write \(m_p,m_c\) for the numbers of chosen path and cycle components, so \(m_p+m_c=m\). Then
\[
 d\le m_p+4t.\tag{2}
\]
Indeed, at most \(2t\) doubly marked sites have both neighbors free by the length-two projection on free vertices. All other doubly marked sites have the owner and a free neighbor. There are at most two such sites per chosen path and none on a cycle. For each chosen path with two such sites, take the four-edge route from one free neighbor through its site, the owner, and the other site to the other free neighbor. Distinct chosen paths have distinct owners. This is a length-four projection on the free vertices, so at most \(2t\) paths need a second site counted.

## Marked triples

In every component take a maximum packing of vertex-disjoint consecutive triples whose two outer sites are marked. Write \(M\) for the total number and \(C'\) for the number of cycle components with at least one such triple. These triples are chosen independently of Alice's packing. We have
\[
 2B-S\le 3M+2P+2C'.\tag{3}
\]
In a path with no eligible triple, each consecutive four sites contain at most two marked sites (no two at distance two). A remaining group of at most three sites has at most two marks. Hence twice the marks minus the order is at most two. If the maximum packing has size \(k\), greedily select the eligible triple with earliest right endpoint, record that right endpoint and ignore all triples intersecting the selected triple. All newly ignored triples contain that endpoint. The procedure selects disjoint triples and hits every original triple with at most \(k\) recorded vertices. Deleting those vertices, the surviving at most \(k+1\) subpaths therefore contribute at most \(2(k+1)\), and the deletions add at most \(k\). On a cycle with no eligible triple, the set of marked sites is disjoint from its translate by two, so the contribution is nonpositive. Otherwise delete a whole eligible triple, contributing at most three. The remaining path has packing size at most \(k-1\), proving (3) also for cycles, including triangles.

There are two further bounds
\[
 C'\le m_c+2t,\qquad M\le m+4t.\tag{4}
\]
For the first, a triple in an unchosen cycle has two free ends after adjoining the two marked high neighbors. Charge one per such cycle to a length-four projection on the free vertices.

For the second, choose one marked high neighbor per endpoint of each packed triple. The ends cannot both be the owner, since that gives a four-cycle. Let \(f\) triples join free vertices and \(k_v\) triples join the owner \(v\) to a free vertex. They form four-edge paths, all with disjoint interiors. Define \(U=\{v:k_v\ge2\}\). Project the \(f\) paths and all \(k_v\) paths for \(v\in U\) onto the free vertices together with \(U\). This gives
\[
 f+\sum_{v\in U} k_v\le2(t+|U|).
\]
At each \(v\in U\) concatenate **two** of its four-edge paths. This gives an eight-edge path with seven distinct interior vertices, including \(v\), between free vertices. If the two ends coincided it would give a simple eight-cycle. Paths from distinct owners have disjoint interiors by the packing and distinctness of the owners. No free vertex is internal. This is a separate projection of length eight on the free vertices, so \(|U|\le2t\). Adding the at most \(m-|U|\) remaining triples gives \(M\le m+2t+|U|\le m+4t\). No mixed-length cycle is being lifted.

Combining (1)–(4),
\[
 \begin{aligned}
 S&=2T+2d+(2B-S)-2b\\
  &\le4m+2m_p+8t+3m+12t+b+z+2m_c+4t-2b\\
  &=9m+24t-b+z,\\
 n&\le8h+4a+x+15t.\tag{5}
 \end{aligned}
\]

## Supplying the assignment and closing the estimate

Use the following inputs from Alice's witness argument. In each component of order \(s\), pack \(\lfloor s/3\rfloor\) consecutive disjoint triples. Among components with positive remainder modulo three, each that touches \(L_0\) can reserve an unused endpoint adjacent to \(L_0\) and assign it to one such neighbor. If a vertex in \(L_0\) receives two or three assignments add a triple through that vertex and two of the assigned endpoints. The remainder assigned to any vertex is at most three plus three times the number of triples added there. If \(J\) positive-remainder components avoid \(L_0\), and \(p\) is the total number of triples after additions, then
\[
 n\le h+4a+3p+2J.
\]
Each of these \(J\) components is an entire component of \(G-H\). When \(H\ne\varnothing\), deleting the component leaves a nonempty graph. Minimality requires a high witness with at most two contacts left outside. It has at least two contacts inside. A repeated witness has degree exactly four and two contacts in each of two assigned components. Let \(w\) be the number of repeated witnesses. Retain one assigned component per distinct witness, giving \(m=J-w\) distinct owner-component pairs as in (5).

For each repeated witness and each assigned component containing an \(L_1\) contact of this witness, make one such contact a non-endpoint of the original packing. For a cycle a rotation leaving the chosen site uncovered always suffices. For a path indexed starting at one use the following exact construction. With \(s=3k+1\), possible single holes have index \(1\pmod3\). For a chosen site of residue one use that hole. A site of residue two can be the middle of a triple starting with site one modulo three (hole last). A site of residue zero can be the middle of a triple starting with site two modulo three (hole first). For \(s=3k+2\) apply this to the first \(3k+1\) sites, leaving the last site unused. This is also valid when \(k=0\).

In the four-edge projection from these triples, choose the high neighbor outside the repeated witnesses at each \(L_2\) endpoint. Such a choice exists since all incidences at a repeated witness are on its own assigned components, and these components are assigned to only one witness. If \(E,F\) denote the two- and four-edge projections onto \(H\), each repeated witness \(v\) satisfies \(\deg_E(v)+2\deg_F(v)\le4\). Per assigned component two \(L_2\) contacts contribute two units, one of each kind contributes one, and two \(L_1\) contacts contribute at most two. Thus \(b+2p\le6(h-w)+4w\) by projecting off the repeated witnesses. Put \(y=2h-p\ge0\). It follows that
\[
 2w\le x+2y,\qquad n\le9h+4a+x-y-2t.
\]
Multiply the latter inequality by 15 and add twice (5). This gives
\[
 17n\le151h+68a+17x-15y\le151q.
\]
When \(H=\varnothing\) the graph is cubic and the bound is immediate. All conclusions remain conditional on the existence of a counterexample. They give no elimination at cubic density.
