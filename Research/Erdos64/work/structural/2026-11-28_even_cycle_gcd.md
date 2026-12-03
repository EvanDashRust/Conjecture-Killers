# The gcd of the even cycle lengths of a finite simple graph of minimum degree three is 2 or 4

This is an intermediate result for the Erdős–Gyárfás problem. The result gives no bound on the shortest even cycle and does not assert that any even cycle has power-of-two length. Both gcd values occur, in K_{3,3} and K_4 respectively.

Every finite graph of minimum degree three has an even cycle: a longest path's endpoint has three neighbors on the path, two in the same parity class of positions, giving an even cycle through the endpoint. It suffices to work in a connected component. To prove the assertion, suppose every even length is divisible by g, where g is an odd prime or g=8. Write q=g/gcd(g,2), so q≥3.

## 1. Two short integer combinations

In a subdivision of K_{3,3}, suppose the three spokes from the first row vertex have length one. Write a_i,b_i for the six path lengths from the other row vertices to columns i∈{1,2,3}. If distinct i,j,k satisfy a_i≡a_j and b_i≡b_k modulo two, the following even simple cycle lengths give an integer combination equal to two:

    (2+a_i+a_j)+(2+b_i+b_k)−(2+a_i+a_j+b_i+b_k)=2.

Such a choice exists if either row has constant parity. If neither does, choose i in the intersection of their two majority-parity pairs. Unless the two pairs coincide, their other elements j,k are distinct. In the remaining case both rows have the same minority column i. Let j,k be the other columns. Two even Hamiltonian cycles and two even quadrilaterals then give

    (2+a_i+a_j+b_i+b_k)+(2+a_i+a_k+b_i+b_j)
      −(a_i+a_j+b_i+b_j)−(a_i+a_k+b_i+b_k)=4.

Next suppose a wheel has four spokes, three of length one and a fourth of arbitrary length t. Let A,B,C be the three successive rim arc lengths between unit spokes. If two of them, say A,B, are even then

    (2+A)+(2+B)−(2+A+B)=2.

If exactly two are odd, say A,B, then

    (2+A+B)+(2+C)−(A+B+C)=4.

If all three are odd, suppose the fourth spoke splits A into lengths x,y. Reverse order if needed so t+y is odd. Then

    (2+B+C)−(1+B+C+y+t)+(1+y+t)=2.

Every summand displayed is the length of an even simple cycle of that subdivision. Thus neither configuration occurs when the common divisor is g. The finite parity and linear algebra checks in `2026-11-28_all_odd_wheel.py` independently verify 2/4 identities for all 96 labeled signatures.

## 2. A 3-connected torso with one represented edge

Suppose K is a simple 3-connected graph, all of whose edges are genuine except possibly one marked edge e represented by a physical path of positive length internally disjoint from K. Then K is cubic under our supposition. Indeed, at a vertex v of degree at least four choose neighbors x,y,z whose three incident spokes are genuine. H=K−v is 2-connected. Take a cycle C through x and y. If z is outside C, a two-fan joins z to distinct s,t on C, with interiors outside C. If a closed s–t rim arc contains x and y, the arc and the fan give a cycle through x,y,z. Otherwise the two open s–t arcs contain x and y separately. These arcs and the fan are three internally disjoint s–t paths containing x,y,z respectively. Adding the three unit edges from v gives the forbidden K_{3,3} subdivision.

It remains to treat a cycle in H through x,y,z. Let w be a fourth neighbor of v. If w is on this cycle, take the four spokes. If w is outside, choose a two-fan from w to the cycle. An attachment outside {x,y,z} gives a fourth spoke to a new rim vertex. If both attachments belong to {x,y,z}, replace their closed rim arc avoiding the third specified vertex by the fan through w. The new rim contains all four neighbors. In every case the virtual edge, if in the construction, is substituted by its physical path. If vw was virtual, the configuration still has the three chosen unit spokes. If some other edge was virtual, the fourth neighbor edge vw is then genuine, so a subdivision on the rim or anywhere in the fourth spoke is permitted. This proves the claim without a terminal separation theorem.

## 3. The series classes and the density bound

In a 2-connected multigraph a series class consists of the edges with one fixed membership pattern in the simple circuits (a parallel pair is allowed as a two-edge circuit). Suppression of a maximal degree-two path replaces it by one edge and preserves the other classes in the circuit description. Assume the graph is not a polygon. Contracting all but one edge in every series class gives a 2-connected multigraph with no one- or two-edge cut, with simple circuits corresponding to the old graph's circuits after series compression. This standard operation erases the contracted edge from any circuit using it and preserves all other circuits: when e,f are in series, a cycle containing f traverses e as well; a cycle in the contracted graph not meeting the contracted vertex lifts unchanged and any circuit through it lifts by gluing its passage through one or both ends. The contracted graph has no series pair by the circuit correspondence and has no bridges. No loops are introduced because a series pair which is also parallel would itself be a full polygon block.

In the compressed graph, through a given representative edge e choose two endpoint-to-endpoint paths P,Q avoiding e and having disjoint edge sets; they exist by three-edge-connectivity. Their union decomposes into edge-disjoint circuits. The indicator of P+e plus that of Q+e minus these circuit indicators is exactly twice the unit vector at e. Replicate this vector identity along the original series classes. Thus if all cycle lengths in the original graph are divisible by g, g divides twice the size of every class. In particular every class has at least q edges.

For reference, the following elementary count works in any 2-connected multigraph D of minimum degree at least three. If m is its number of series classes and E its edge count then 3m−E≥6. If D is cubic on b vertices there is the additional bound m≥b+1. At a two-edge cut, complete each shore by one auxiliary edge between its two boundary endpoints, allowing a parallel edge. In a 2-connected graph these endpoints are distinct unless the shore is a single vertex; the latter is incompatible with minimum degree three. Each completion is 2-connected: a cut vertex would separate two parts of its shore even after joining the boundary endpoints, which would also separate the original. Minimum degrees are unchanged. If the completions have class counts m_1,m_2, the original count is m_1+m_2−1. Local circuits avoiding the auxiliary edge are unchanged; all other circuits arise from joining a circuit through either auxiliary edge to one through the other. Exactly the two auxiliary classes fuse across the cut. Indeed a local edge not in the auxiliary class belongs to a local circuit avoiding the auxiliary edge: if every circuit through that edge contained the auxiliary edge, deleting the auxiliary edge would make it a bridge, giving a two-edge cut with the auxiliary edge and hence placing both in the same class. Distinct local classes remain distinct by splicing an auxiliary-edge circuit with any available opposite circuit. Both total edge count and total vertex count are additive across the completions. The two inequalities now follow by induction. For a three-edge-connected base, m=E, 2E≥6, and in the cubic case E=3b/2≥b+1.

Apply this to the multigraph D obtained by suppressing degree-two vertices in a nonpolygon 2-connected simple B whose cycle lengths are all divisible by g. The B classes are the expansions of those of D; writing n=|V(B)|, h=|E(B)|, we have h≥q m. Since |E(D)|+number of degree-two vertices=h, B has at least 3m−|E(D)|≥6 vertices of degree two. In the subcubic case let b be its number of cubic vertices. Then h≥q(b+1), n=h−b/2, and hence 5h≤6n−3. This last inequality also holds for a polygon of length at least three. Furthermore a connected simple subcubic bipartite graph with all cycle lengths divisible by g satisfies 4h≤5n−4. Delete all bridges: nontrivial components are 2-connected, cyclic polygons have at least six vertices, and nonpolygon components have n≥(5/2)b+3≥8. Each component has 5n−4h≥4 (from the last density estimate when n≥8, directly on polygons and singletons). Adding the bridges proves the bound.

## 4. A cubic torso

Write n for the order of a simple 3-connected cubic torso K. We treat three physical realizations:

* K itself.
* K with one edge e subdivided exactly once.
* All of K except e=xy, together with x–y paths of both parities internally outside K.

K_4 has a physical four-cycle avoiding any marked edge. Otherwise a triangle in K contracts to a simple 3-connected cubic graph: the outgoing neighbors of a triangle are distinct unless a two-vertex separation or K_4 occurs; contraction preserves 3-edge-connectivity, and a simple 3-edge-connected cubic graph is 3-vertex-connected. Consequently the complement of the triangle is 2-connected.

A genuine triangle is impossible in any of the three realizations. Number its three external spokes, with lengths p_A,p_B,p_C (only the marked edge could make one longer than one), terminating at the distinct complement vertices A,B,C. Choose B with p_B=1. The complement, with e represented inside it if needed, has a simple A–B–C path by a two-fan from B to A,C. For its three subpaths define t_{ij}=p_i+|P_{ij}|+p_j. If t is odd, then t≡−1 mod g, since t+1 is even; if t is even then t≡−2 since t+2 is even. The identity t_AC=t_AB+t_BC−2 now forces g to divide 2 if both summands are odd and 4 otherwise. This is impossible.

In case three, exclude a virtual triangle xuy. The graph K−{x,u,y} is simple and 2-connected with three degree-two vertices and all others cubic. It cannot be bipartite, since the connected bound 4h≤5n−4 would force its order at most two. Thus any two of its vertices can be joined by paths of both parities, by joining the terminals to an odd cycle with disjoint links. If the two terminals lie on that cycle, its arcs suffice. With E the length of an even external x–y path, close that path and xuy using a common even return through the triangle complement. This forces E≡2 mod g. Close xu and the external x–y path followed by yu using a common odd return through the complement. This gives E≡0 mod g, again impossible.

Use a maximum cut of K in cases one and three. In case two use a signed maximum cut: ordinary edges prefer opposite colors and e prefers equal colors. In every case the graph H of satisfied edges is connected, since a component could otherwise be flipped to improve the cut. It has no bridge: the corresponding vertex cut of K has at least three edges; a flip on one side would gain at least two unsatisfied edges at the cost of the bridge. Hence H is a 2-connected subcubic graph. Write h=|E(H)| and b=2(h−n).

In cases one and three the triangle-free cubic cut theorem of Bondy–Locke yields h≥6n/5. In case three choose one odd external path of length O. If e is in H, add d subdivisions to it with 1+d≡O mod g. If g is odd take d≤g−1=q−1; if g=8 take d∈{0,2,4,6}. If e is absent put d=0; do likewise in case one. Every cycle of the modified H has length divisible by g since the physical odd substitution in an originally even H cycle preserves its parity. H is not a polygon because h>n. The class bound gives h+d≥q(b+1). For odd g this implies h≥qb+1>3b. For g=8, n≥6 gives b≥2n/5>2 and b is even, so h≥4b−2>3b. Both contradict h≥6n/5, equivalently h≤3b.

In case two the physical once-subdivided graph is triangle-free. Its maximum cut is exactly h+1 by optimally coloring the subdivision vertex. Bondy–Locke gives 5h≥6n−1. Subdivide e in H if satisfied; all cycles become physically even, giving 5h≤6n−3+1 by the subcubic block bound. Contradiction.

## 5. End extraction for arbitrary minimum degree

In a finite connected simple graph of minimum degree at least three choose an end block (or the whole graph if 2-connected). A bridge cannot be an end block, since its noncut end would then have degree one. Thus the block is 2-connected. All its vertices have degree at least three with the possible exception of its cut-vertex. If that vertex has degree two, suppress it into one marked edge e_0 recording an actual path of length two. Write D for the resulting 2-connected multigraph, whose degrees counted with multiplicities are at least three. There is at most one parallel pair, one of its edges being e_0. D has at least four vertices: on at most three vertices no such multigraph can have minimum degree three.

If the simple underlying graph of D is 3-connected take it as K. Keep an ordinary edge in place of any parallel copy. This gives cubic case one or two after Section 2. Otherwise take a two-vertex cut x,y and component S of D−{x,y} with the least possible number of vertices, requiring neither endpoint of e_0 to lie in S if e_0 exists. Such a choice exists because both endpoints cannot lie in distinct components of any cut. Form K from S∪{x,y}, taking exactly the edges incident to S and adding xy once. The torso is 2-connected since D is 2-connected and any exterior x–y passage can be replaced by xy. A further two-cut would leave a component disjoint from the surviving boundary vertices, since xy is an edge. This component lies strictly inside S because S is connected and deleting x,y does not disconnect it. It would contradict minimality in D. K has at least four vertices because a sole interior vertex would have at most two real neighbors. Hence K is simple and 3-connected.

Take another component T of D−{x,y}; let J contain x,y,T and the edges incident to T, interpreted physically with the subdivision of e_0 if needed. J+xy is 2-connected. Its block-cut structure before adding xy is a path from x to y, as any cut vertex must separate the two terminals into exactly two components. A genuine block along this path has at most three degree-two vertices: its two boundaries and the original subdivision vertex if it occurs. If J were bipartite then the block would have cycle lengths divisible by g and at least six degree-two vertices by Section 3, including the polygon case since a bipartite cycle divisible by g here has length at least six. If there is no genuine block, J is only an x–y path, despite containing a genuine degree-at-least-three vertex from T. Thus J has an odd cycle. In a rooted graph with J+xy 2-connected this gives paths of both parities from x to y (equivalently follow the block chain, using either parity through its nonbipartite block). Therefore K is of type three after Section 2. The contradiction in Section 4 finishes the proof.

The triangle-free subcubic cut theorem is stated in Xuding Zhu, “Bipartite density of triangle-free subcubic graphs,” https://www.math.nsysu.edu.tw/~zhu/papers/simpleproof2008-6-26.pdf . A stronger previously known statement for actual 3-connected graphs of order at least six is due to Gao, Li, Ma and Xie, https://arxiv.org/abs/2210.03959 .

The configurations of Section 1 alone do not force an actual power of two. Giving the six free biclique paths length five yields only 12,20,22. Giving all four rim arcs of a unit-spoke wheel length five yields only 7,12,17,20.
