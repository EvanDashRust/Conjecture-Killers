# Equality in the even six-space bound for graphs

30 December 2026 UTC. This extends the [rank-six test](rank_six.md). In particular it identifies all possible bipartite cores at equality.

## Statement

A finite simple bipartite graph of cycle rank at least six with at most 21 edges contains a square or an octagon unless, after removing isolates, it consists of two poles joined by **seven internally disjoint paths of length three**. That exception has only six-cycles. Subgraphs can be used, without any assumption on their inducedness. The same conclusion scales to any common positive integral price by physical subdivision, with the two target lengths scaled accordingly.

At rank at least seven the bipartite hypothesis can be removed if triangles are allowed as a third outcome. Section 5 proves this, and §6 gives four necessary forms if there is no even set of four or eight edges.

We first restrict the possible coordinate forms of a six-space at equality. This proof concerns the space itself, without a presupposed choice of graph.

## 1. Radical

Write L for a six-dimensional space of even words of length 21, with no weight four or eight. Use \(q,B,R\) and the Gauss sum notation from [the bound](rank_six.md#1-sharp-bound). There is no zero coordinate by the length-20 test. A three-dimensional singular subspace U now forces equality in the count of its seven nonempty weights. All seven weights are twelve, every coordinate is nonzero on U, and each nonzero form on U occurs exactly three times by character inversion. A four-dimensional singular subspace is impossible since \(15\cdot12>8\cdot21\).

If the rank of B is at most two, take an isotropic five-space for B, on which q is linear. This gives the forbidden four-dimensional singular subspace. If the rank is four, the radical R has dimension two. Choose a complementary nondegenerate four-space D.

If q vanishes on R, any singular vector in D can be adjoined to R. The three forms on R that are nonzero each occur six times, by the weight-twelve condition on its three nonzero vectors. Hence three of the 21 forms vanish on R. Each such form must be one at every nonzero singular vector of D. This is impossible. If there are two independent orthogonal singular vectors in D their sum is a third. Otherwise D has exactly five nonzero singular vectors and they sum to zero. To verify the latter assertion, the square of its Gauss sum is sixteen, so the number of nonzero singular vectors is five or nine. If no pair is orthogonal, their pairwise B-values are one. The binary matrix with diagonal zero and all off-diagonal entries one has rank one less than its odd order. The rank cannot exceed four, forcing five vectors which span D, with their sum orthogonal to all of D.

If q is nonzero on R, take its basis z,e with \(q(z)=0,\ q(e)=1\). Every nonzero singular vector belongs to a three-dimensional singular subspace. Indeed extend its image modulo R to a two-dimensional isotropic space for B there, include R, and take the kernel of q in the resulting four-space. Thus all nonempty singular weights equal twelve. There are 32 singular vectors, one per choice of a vector in D and a z-bit. Every coordinate not restricting to \(q|_R\) is one at most sixteen times on those vectors, by cancellation in the signed sum with q over R. Every coordinate restricting to \(q|_R\) is one at most twenty times, by the magnitude-four Gauss sum on D. At least twelve coordinates take value one on z. The count
\[
                        31\cdot12=12\cdot16+9\cdot20
\]
therefore gives equality, and the nine coordinates zero at z all take value one at e.

For any nonzero \(x\in D\), both \(x+q(x)e\) and its translate by z have weight twelve. They consequently have weight six on the nine positions zero at z. Writing \(f_1,\ldots,f_9\) for the nine corresponding restrictions to D gives
\[
                        \sum_{i=1}^9(-1)^{f_i(x)}
                                      =-3(-1)^{q(x)}\quad(x\ne0).
\]
Inverting characters, each multiplicity is \((12\pm12)/16\), using the same Gauss sum. These cannot be integer counts adding up to nine. This rules out the radical.

## 2. Nondegenerate case with 28 singular vectors

Each coordinate now has form \(B(y_i,\cdot)\) for a nonzero \(y_i\in L\). Let \(m_y\) be the number with \(y_i=y\). Put
\[
                   D(x)=\sum_i(-1)^{B(y_i,x)}=21-2|x|.
\]
We reuse D for this function only in the nondegenerate case. Write S for the singular set. For \(y\ne0\),
\[
          \widehat S(y)=\sum_{x\in S}(-1)^{B(y,x)}
                      =\tfrac12(-1)^{q(y)}H(0)
\]
by translating the quadratic sum by y. First let \(H(0)=-8\), so \(|S|=28\). Coordinates with singular \(y_i\) are active sixteen times on S, the others twelve times. If p of the 21 are nonsingular, write \(|x|=12+4t_x\) for \(x\in S-\{0\}\). Then
\[
                     \sum_{x\in S-\{0\}}t_x=3-p.
\]
Take the multiset M of three vectors consisting of these \(t_x\) copies of x and the p nonsingular \(y_i\). For any nonzero singular y let \(N_y\) count its B-neighbors in M, i.e. members with pairing one. We claim
\[
                         2(m_y+t_y)=N_y .
\]
Indeed sum \(D(x)(-1)^{B(y,x)}\) over S. By the values of D on S the sum is \(36-8\sum t_x(-1)^{B(y,x)}\). By the coordinate definition it is
\[
        \sum_i\widehat S(y+y_i)=32m_y-4D(y)
                        +8\sum_{i:q(y_i)=1}(-1)^{B(y,y_i)}.
\]
Substitution gives the claim. Thus \(m_y\le1\) at every singular vector. The sum of M pairs to zero with all singular vectors. These span L, since no nonzero y has \(\widehat S(y)=28\). Hence M sums to zero. Its three nonzero vectors are distinct, so the nonsingular \(y_i\) also have multiplicity one. **All 21 forms are distinct** in this case.

## 3. Nondegenerate case with 36 singular vectors

Now \(H(0)=8\) and \(|S|=36\). Each coordinate is active at most twenty times on S. Equality in \(35\cdot12=21\cdot20\) forces every nonzero singular weight to be twelve and every \(y_i\) nonsingular. For any nonsingular y, summing \(D(x)(-1)^{B(y,x)}\) over S gives 36 from the weights, and \(32m_y+4D(y)\) from the coordinates. Thus
\[
                              |y|=6+4m_y.
\]

Model L as the even subsets of eight points modulo complementation, with quadratic value half the set size modulo two, and B the intersection parity. This model is nondegenerate and has 36 singular vectors. All nondegenerate spaces with this dimension and positive Gauss sum are isometric. Indeed a nonzero singular vector a exists by the Gauss count. Choose b paired to it by one and add a to b if necessary to make b singular. Split off this plane. The sum factors over the orthogonal decomposition and the split plane has sum two. Continue with the positive orthogonal complement. Thus each such space is an orthogonal sum of three identical planes.

The nonsingular vectors are represented uniquely by pairs of points. Write \(m_{ij}\) for the multiplicity of pair ij and \(d_i=\sum_{j\ne i}m_{ij}\). At the vector ij the actual weight is \(d_i+d_j-2m_{ij}\), by counting pairs meeting ij once. Consequently
\[
                  d_i+d_j=6+6m_{ij},\qquad \sum_i d_i=42.
\]
All degrees are congruent modulo six, to either zero or three. If zero, write \(d_i=6a_i\), so \(\sum a_i=7\) and \(m_{ij}=a_i+a_j-1\). Exactly one \(a_i\) is zero and the others one. This gives 21 distinct forms. If three, write \(d_i=3+6a_i\). Then \(\sum a_i=3,\ m_{ij}=a_i+a_j\). The positive parts of the partition of three are either \(1,1,1\), or \(2,1\), or 3. The respective numbers of distinct forms are 18, 13 and 7.

## 4. Full cycle spaces

In the graph of the statement the length-20 bound forces exactly 21 edges. Its rank is exactly six, since otherwise deleting a nonbridge leaves rank at least six. There are no bridges by the same argument. A word of weight four or eight would give a square or octagon by partition, so consider the remaining case.

Coordinates are identical along any path with bivalent interior. Suppress such paths, retaining one representative per pure cycle component. In a component with branching, cycle rank h and minimum degree three give at most \(3h-3\) edges. Pure cycle components cost one edge per rank. Thus at most fifteen distinct forms are possible, excluding the cases with 18 or 21.

For the partition \(2,1\), name its two distinguished points i,j and the other six points k. Put \(x_k=ik\) and \(v=ij\) in the pair model. The \(x_k\) are independent, \(v=\sum x_k\), and the thirteen forms are
\[
                       x_k,\quad x_k+v,\quad v .
\]
Omit one edge for each form \(x_k\). The rest is a spanning forest since the omitted forms are a basis of the dual space. In this forest contract all edges except one representative of v and one of each \(x_k+v\). The six fundamental paths remain paths under these contractions. The k-th uses precisely the six edges other than the representative of \(x_k+v\), by evaluation at the k-th unit vector. A seven-edge forest cannot have this property. All seven edges must lie in one tree because all paths share v. Each of the six omitted representatives must be pendant, and deleting one cannot leave a path with five of them remaining.

Finally for partition 3 the seven distinct forms have multiplicity three each. Their only dependence is their sum. Contracting all but one edge of each class preserves the full cycle space, since every nonzero word uses a retained edge and the contracted edges therefore form a forest. In the contracted graph every pair of retained edges is a digon. All seven edges consequently join the same two sites.

In the original graph take the two contracted trees of these sites, allowing singletons. Every original edge has nonzero form, so there is no other nontrivial tree. A tree edge separates some of the seven attachments in its tree from the others. Its form is the sum of the representatives in one part, by parity on the cut. Since the sole dependence among representatives uses all seven, and the tree edge has the form of a single representative, the partition is one against six. In each tree choose a vertex such that every branch off it contains at most three attachments, by moving to any branch containing a majority until none does. Every branch therefore carries one attachment and is a path, since any pendant subtree without an attachment would give a zero form. The two chosen sites are the required poles. The seven internally disjoint paths between them each have a single form throughout and hence exactly three edges.

## 5. Nonbipartite graphs at the next rank

**Every finite simple graph with at most 21 edges and cycle rank at least seven has a triangle, a square or an octagon.** In particular girth at least five forces an octagon. In a graph avoiding both squares and octagons, the word of weight eight need not exist at equality, but a triangle is forced.

Assume otherwise. By the length-20 test, the rank is exactly seven, there are exactly 21 edges and none is a bridge. The even-cardinality words of the full cycle space form a six-space L. Indeed if all words have even cardinality, deleting a nonbridge leaves an even space of rank six on twenty edges. We have no word of weight four or eight by girth and the octagon exclusion. Apply §§1–3 to L.

As in §4, suppress degree-two chains and count one edge for each pure cycle component. The number of distinct forms on L is at most the resulting number of edges. If there is a branching component this number is at most \(18-\sum_v(\deg(v)-3)\), summing over sites of degree at least three. This follows from the degree sum on each branched component, with at most \(3h-3\) edges before the surplus deduction at rank h. There must be branching, since seven pure cycles of girth at least five would require at least 35 edges.

Thus the types with 21 distinct forms are excluded. In the pair model of §3 let b be the number of zero parts \(a_i=0\), so \(b=5,6,7\). At every physical vertex the sum of incident pair forms vanishes in the model. This means the eight point-incidence counts are either all even or all odd. Each zero part k belongs to exactly three pair labels counting multiplicity. These three physical edges have odd-degree sites precisely at the vertices of all-odd type. There must be at least two such vertices, since three edges cannot form a nonempty even set here. Each has degree at least b, as the pair labels never join two zero parts.

Hence the distinct form count is at most \(18-2(b-3)\). For \(b=5,6\) this is smaller than the required 18 and 13 respectively. For \(b=7\) there are exactly two all-odd sites, since the sum of \(\deg(v)-2\) over positive-degree vertices is at most twelve. Each of the seven classes of three edges must now consist of a path of length three between these two sites. Indeed a path exists by parity and the remaining edges would be even. The paths are edge-disjoint. If two share an interior site then the two routes from that site to one of the poles have total length at most three, and yield a cycle of length at most three. Hence all paths are internally disjoint. Their union has rank six, the final contradiction.

## 6. The equality case with triangles and no weight-eight support

Suppose a finite simple graph has at most 21 edges and rank at least seven, with no even support of weight four or eight. This last assumption holds under square and octagon exclusion if there is also no edge-disjoint triangle and pentagon. Then, apart from isolates, the graph has exactly 21 edges and rank seven. It has one of the following forms.

1. Seven length-three paths between the same two sites, with just one interior identification, between the first interior vertex of one and the second of another.
2. Seven edge-disjoint triangles.
3. A nine-cycle with six of its edges each in an additional triangle, using six fresh third sites.
4. Five edge-disjoint triangles and six remaining edges. There are three nine-cycles, each using one edge of each triangle and four remaining edges. Each triangle edge occurs in one of these three cycles and each remaining edge in two.

These are necessary forms. To prove the claim repeat §5 without the girth assumption. If there is no branching, the seven pure cycles use three edges each. Otherwise all the arguments through the definition of the all-odd type still apply. If an all-odd site occurs, there must be at least two by parity. As before this forces the seven paths. Their union has only one vertex fewer than in the internally disjoint case since its connected rank is seven. The identified positions must be opposite by simplicity.

Suppose there is no all-odd site. Each of the b zero parts gives an even set of three edges, hence a triangle. These triangles are edge-disjoint. For \(b=7\) this proves the second form. For \(b=6\) the special pair of points has parts 2 and 1. Take the nine edges whose pair label contains the point with part 1. For \(b=5\) take the analogous nine-edge set at each of the three points with part 1. Each such set is even by the all-even incidence at every vertex. It contains one edge of each of the b triangles, and hence at most four other edges.

Each nine-edge set must be a simple nine-cycle. A decomposition into shorter cycles could only have lengths \(3+6\) or \(3+3+3\) since four is excluded. A triangle in that decomposition using one of the b selected triangle edges would give weight four by adding its corresponding triangle. A six-cycle would use at least two of those selected edges and give weight eight by adding two corresponding triangles. This proves the assertion. With six triangles the nine-cycle and the triangles cover the graph, giving the third form because rank seven prevents any additional identification. With five triangles the pair model gives exactly the stated counts in the fourth form.
