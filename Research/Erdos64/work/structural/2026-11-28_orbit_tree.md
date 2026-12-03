# Cubic graphs with a tree as the orbit quotient of a finite 2-group

**Theorem.** Let a finite group P of power-of-two order act by automorphisms on a finite connected simple cubic graph G. Create a simple quotient Q with one vertex per vertex orbit of P, ignoring internal edges, and with two distinct orbits adjacent if some edge joins them. If Q is a tree, G has a simple cycle of length a power of two. Neither the order of Q nor the order of G is bounded. There is no freeness or faithfulness assumption.

## Cycles from two-group orbit relations

A P-invariant 2-regular subgraph whose projected orbit pattern is connected and whose every component meets a particular orbit on which P is transitive has all components of equal size. Indeed P acts transitively on those components, so their number is a power of two. If their total number of vertices is also a power of two, every component is a simple dyadic cycle. In the path patterns below each component meets every included orbit: from a vertex one may successively follow chosen relations to every other orbit in the path.

Assume from now on that G has no dyadic cycle. A vertex orbit induces maximum degree at most one. Its induced degree is constant by transitivity. Degree two already gives a transitive 2-factor on a set of power-of-two size. If it is three, the whole connected graph is that orbit. For an orbit of undirected edges in this orbit, its valency is 2·(size of edge orbit)/(size of vertex orbit), an integer power of two. Among edge-orbits of valencies summing to three one can select valencies summing to two. This again gives the prohibited 2-factor.

Consider distinct vertex orbits A,B with some joining edges. Their bipartite joining relation is biregular. Suppose both valencies are at least two. For an edge xy with x∈A and y∈B, choose another neighbor x′≠x of y in A, and g∈P with gx=x′. If gy≠y, the consecutive g-translates of the path x–y–gx contain a simple dyadic cycle. Specifically the g-orbit lengths of x and y are powers of two at least two. Start at the phase with shorter orbit length m and traverse m translated periods: the phases lie in distinct P-orbits and neither repeats in fewer than m translates. The resulting simple cycle has length 2m. Hence every g taking x to x′ fixes y. Composing any such g on the right with elements of P_x shows P_x≤P_y. The symmetric argument shows P_y≤P_x. Thus each joining edge has equal endpoint stabilizers and generates a P-invariant perfect matching between A and B. Both valencies are at least two, so two of these edge-orbits give a 2-regular subgraph on 2|A| vertices, all of whose components meet A. This is impossible. Consequently at least one valency is one. Since each orbit size is a power of two and the graph is cubic, the joining relation between equally sized orbits is a perfect matching, and between unequal sizes it is a union of two-leaf stars with centers in the smaller orbit and leaves in the orbit of twice that size.

## A weighted tree lemma

Consider a finite tree with at least one internal vertex, each internal vertex of degree three. Every edge joining internal vertices has length two. Every pendant edge has length one or two. **Some two distinct leaves have weighted distance a power of two, of size at least two.**

Root the tree at an internal vertex. Each of its three outward branches has a profile, the set of distances from the root to leaves in the branch. The profile of a single twig of length one or two is {1} or {2}. Merging branches with profiles A,B at a child of the current root produces the profile 2+(A∪B). If all leaf pairs avoid dyadic distances, then A and B must be compatible, meaning that A+B contains no positive integer power of two. In this definition 1 also counts as a power, but all sums are at least 2.

Define A₀={1}, A₁={2}. With pointwise arithmetic on finite sets, for k≥1 put

```
A_{2k}   = {4i−1 : 1≤i≤k} ∪ 2A_k,
A_{2k+1} = {4i+1 : 1≤i≤k} ∪ (2A_{k+1}−2).
```

The odd-index identity also holds at k=0. All elements of every A_n are positive; A_n has all elements at least two for n≥1. Let f(n) be half the largest power of two dividing n, rounded down, so f(n)=0 for odd n, f(2k)=1 for odd k, and f(2k)=2f(k) for even k. We prove two identities:

1. For n≥1 and 0≤j≤n, A_n and A_j are compatible if and only if j=f(n). A₀ is incompatible with itself.
2. For n≥1, 2+(A_n∪A_{f(n)})=A_{n+1}.

For the first identity, first observe that each A_i with i≥1 contains a power of two. For an even index reduce by halving. For odd i=2k+1 its even elements are 2(A_{k+1}−1), and each A_j, j≥1, contains a member of {2,3,5}: use 2 for j=1, 3 for even j, and 5 for odd j≥3.

We claim that for all positive i,j, A_i+A_j−2 contains a power of two. If i=1 or j=1 this is the preceding observation. If both indices are even, 3+3−2=4 works. If both are odd and at least three, 5+5−2=8 works. In the mixed case write the indices as 2k and 2l+1. Restricting to their even elements supplies 2(A_k+A_{l+1}−2), which gives the claim by induction on i+j.

Two positive odd indices cannot be compatible: their even elements sum to 2(A_{k+1}+A_{l+1}−2) and the claim applies. Two positive even indices are compatible exactly when their half-indices are: two of their odd elements sum to 2 modulo 4 and at least 6, and the sums of two even elements are exactly twice the sums at the half-indices. A positive even index and an odd index at least 3 are incompatible since 3+5=8. A₀ is compatible with each positive odd index: odd elements there are 1 modulo 4 and at least 5, and all its even elements are at least 2. It is incompatible with every positive even index since 1+3=4. A₀+A₀ contains 2. Finally A₁ is compatible with A_{2k} exactly when A₀ is compatible with A_k, by halving the even sums 2+2A_k. Thus it is compatible exactly for odd k. Together these cases prove the claimed characterization by induction when both indices are even.

For the second identity start at n=1, where adjoining the twigs gives {3,4}=A₂. If n=2k+1 is odd, f(n)=0. Adding 2 to its odd part and to A₀ yields the full odd part {3,7,...,4k+3} of A_{2k+2}. Its even part after adding 2 is 2A_{k+1}, as required. If n=2k, the odd part of A_{f(n)} is contained in that of A_n: f(n) is even or equals 1. Adding 2 therefore yields exactly the odd part {5,9,...,4k+1} of A_{2k+1}. On dividing the even parts by 2, A_n contributes A_k and A_{f(n)} contributes A_{f(k)}. For even k this follows from f(2k)=2f(k); for odd k it is the identity (A₁∩2ℕ)/2={1}=A₀. The divided even part of 2+(A_n∪A_{f(n)}) is thus 1+(A_k∪A_{f(k)})=A_{k+1}−1 by induction, as required.

In any tree avoiding dyadic leaf distances every rooted branch has profile A_n by structural induction using these identities. The three root branches would have to be pairwise compatible. No A_n is compatible with itself. In a triple of distinct indices the largest n would have to be compatible with two smaller indices, while only f(n) is possible. This proves the weighted tree lemma.

## From the tree to simple cycles in G

Choose a component T of the subgraph of Q induced by all vertex orbits of maximum size M. It is a tree, possibly one vertex. Enlarge it to a weighted tree by giving each edge of T length two. For every orbit U∈T with an internal matching attach one pendant twig of length one. For every incident quotient edge from U to a smaller orbit attach one pendant twig of length two. By maximality and the joining-relation description, each such smaller orbit has size M/2, and U has a single neighbor per vertex in it. Each vertex inherited from T now has degree exactly three, as all three incident physical edges have been counted once. The situation M=1 cannot arise here, since it would give a finite cubic tree.

The lemma supplies two leaves at dyadic distance at least two. Their twigs have the same length by parity. Write k for the distance in *unweighted* T between their attachment vertices.

* For two one-unit twigs the attachments are distinct: a vertex orbit has at most one internal matching. Take all matching relations along the T-path and both endpoint internal matchings. This is a simple 2-regular subgraph on M(k+1) vertices. The twig distance is 2k+2, so its total vertex count is a power of two.
* For two two-unit twigs the two smaller orbits are distinct. For different attachment vertices a shared smaller orbit would give a quotient cycle, forbidden in the tree Q. For the same attachment vertex the distinct twigs already mean distinct quotient edges and hence distinct smaller orbits. Take all intervening perfect matchings and the two complete star relations to the smaller orbits. This is 2-regular, since each smaller-orbit vertex has two neighbors in its selected star and each maximal-orbit vertex has precisely two selected incidences. This also holds for k=0, when the central maximal orbit has one edge to each of the two distinct smaller orbits. Its total vertex count is M(k+1)+2(M/2)=M(k+2), a power of two because the twig distance is 2k+4.

All components in each case project onto the entire path and have equal size by P-transitivity. Thus each is a simple dyadic cycle, contradicting the assumption. The argument uses only finite orbit sizes and stabilizer inclusions, so also applies to non-faithful actions.
