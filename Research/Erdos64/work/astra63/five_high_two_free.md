# Five high branches forbid a middle of degree at least five

29 December 2026 UTC. Finite classification at the [two-defect order minimum M](tight_two.md#application-to-a-maximum-cut-at-m). Use a maximum cut with exactly three monochromatic edges.

**Theorem.** If the crossing graph has five high branches on one side, every high vertex of the other side has degree four. This is independent of the degrees at the five high branches. In particular, in [the four-even case](even_star_spread.md#when-e-is-four) **both** sides now have at least six high vertices. Indeed the [four-branch theorem](four_switched_cut.md) gives at least five on each side, and when there are only four even high vertices in total there must be a degree at least five on either side.

Thus if just four even high sites occur, the comparison narrows to
\[
            76\le M\le298,\qquad M\text{ even},\qquad
            6\le h_A,h_B\le16,\qquad\Delta\le5.
\]
For the new lower bound write \(m=M/2\) for the common part order. In B the four bivalents, its \(h_B\) high vertices and the \(5h_A-E_A\) distinct cubic neighbors of the highs on A are disjoint. Here \(E_A\) counts even high vertices on A. Thus \(m\ge4+h_B+5h_A-E_A\). Use this and its reflection with \(E_A+E_B=4\) and \(h_A,h_B\ge6\). The upper bounds use [the two-free spread calculation](even_star_spread.md). No classification of graphs through that range is asserted.

This is a computer-assisted restriction on a specific maximum cut, not a new equivalence of comparison classes.

## The six-dimensional kernel

Suppose a middle z of degree at least five has five distinguished neighbors \(I_0,\ldots,I_4\). Use [the deleted-middle construction](four_high_two_free.md#deleting-one-high-middle) at \(t=5\). Here the high coordinates map onto the row quotient by the same final-trim argument with three equal bits among the five. The kernel C has dimension four. Use lifts \(s_i\) in the five high blocks of the two-row sums at \(I_i\). We add these lifts as binary vectors. As before each block is an even subset of its symbols, using a dummy bit. A two-element subset is called an edge. The number of edge blocks is called the score.

* Every nonzero member of C and every lift of a pair difference \(s_i+s_j\) has score at least three.
* Every lift of a sum of four distinct \(s_i\)'s has score at least one. Otherwise complete the row parities with surviving cubic triples, use the two remaining incidences at all four specified neighbors, and pair two of them through z. Only the other two are left bivalent, violating the legal two-defect comparison. As always, one never pairs four incidences through one physical middle.

Put
\[
  K=C+\langle s_0+s_1,s_0+s_2\rangle,\qquad
  \alpha=s_0+s_1+s_2+s_3,\qquad
  \beta=s_0+s_1+s_2+s_4.
\]
K has dimension six and every nonzero word in it has score at least three. Call a translate \(w+K\) weak if all words in it have score at least one. The two translates by \(\alpha,\beta\) are weak, with all their scores at least three off C, since adding a pair from the first three indices leaves another pair. Moreover
\[
                       \operatorname{score}(\alpha+\beta+c)\ge3
                                    \qquad(c\in C).                \tag{1}
\]
We will show that no such two translates exist.

## At least two projections of small rank

In a block let V be the image of K. As in [the four-block argument](four_switched_cut.md#the-four-kernel-projections), edges in V form a disjoint union of cliques. The edge span has dimension the sum of the orders of these cliques minus one per clique. Call the block of type T when V consists of the even subsets of three symbols, Q for four symbols and R for five symbols.

For each block take a binary polynomial of degree at most two on K, zero at zero and one at every direction giving an edge. We can ensure the following weights (numbers of ones on the 64 inputs):
\[
               48\quad(T,Q),\qquad 40\quad(R),\qquad
                        \le32\quad\text{otherwise}.
\]
Use weight divided by two modulo two on each even subset, a quadratic since \(\binom{2j}2\equiv j\bmod2\). This gives the displayed values on T,Q,R. On even subsets of six or seven symbols it gives respectively 32 or 28 ones after pullback. A two-symbol clique gives a balanced bit. With zero image take the zero polynomial. If the edge span is proper, extend the polynomial on the span by an independent linear bit, making it balanced. For multiple cliques spanning V, sum their polynomials. The biases (zeros minus ones, divided by the total) multiply. Two negative biases give at most half ones, and a two-symbol clique makes the result balanced. The only case left in dimension at most six is three triangles. For the first two map their two-bit values to their sum in one triangle before testing, then take the third separately. This still tests each edge and has positive bias.

For clarity, for any binary quadratic q on six bits, the character sum
\[
                \sum_x(-1)^{q(x)+l(x)}
\]
at a linear form l has magnitude zero or \(2^{6-r/2}\), with r the rank of its polar form. Square the sum and substitute \(x+y\) for the second variable. Summing first over x gives zero unless y is in the polar radical, where the remaining sign uses the linear restriction of \(q+q(0)+l\). This proves the formula, including evenness of r for an alternating form. In particular if \(q(0)=0\), weight above 40 requires weight 48 and polar rank two. A constant-one function is excluded.

Take the five polynomials just constructed, and let w be their ordinary integer sum. At every nonzero input \(w\ge3\). If its total over K were at most 200, at most eleven of the 63 inputs would have w equal to four. The binary sum would have weight at least 52, impossible. Thus if there are at most one of types T,Q then there is exactly one, and the other four are R. The total is then 208. At most 19 nonzero directions have w four, so the binary sum has weight at least 44 and hence exactly 48. There are 15 directions with w four, and two with w five.

Adjoin this binary sum as a sixth polynomial. All six have polar rank at most four. Their integer sum is now four at every nonzero input except the two indicated, where it is six. Choose a linear form l separating those two points. The signed sum of the integer values against \((-1)^l\) is \(-4\): the two extra contributions cancel. But every one of the six binary polynomials contributes a multiple of eight by the character-sum formula, a contradiction. This proves the assertion.

## Listing the kernel shapes

Call a T or Q block small in this enumeration. Its nonedge directions form a four-dimensional subspace, with quotient coordinate in the binary plane F. In that subspace the remaining four blocks give the [four-block problem](four_switched_cut.md#the-four-kernel-projections), so each restricted image is a triangle or the even subsets of four symbols. For two small blocks their nonedge subspaces therefore intersect in a plane, on which each other block maps to a triangle. Those two four-dimensional subspaces together span K. In any remaining block the two restricted images share the indicated triangle. Their sum is again T or Q, or else R, the even subsets on the union of the triangle and two extra symbols. This exhausts the types.

For any prescribed small quotient coordinate \(f:K\to F\), after renaming symbols its image map is \(\tau f\), with \(\tau\) identifying F linearly with the triangle, or this value plus a toggle of the four-set in Q. As in the four-block normalization, the toggle is a linear form specified by any one of the 15 nonzero linear forms on \(\ker f\). Its four extensions differ by forms through f and are equivalent by relabeling. Thus each small block has sixteen possibilities including T.

### At least three small blocks

Any three of their quotient coordinates give coordinates \(u,v,w\in F\) on K, since no nonzero word can miss three blocks. If the five are all small, take the fourth coordinate to be \(u+v+w\) after changing bases. Each coefficient map is invertible by the same three-block test. Normalize the fifth to \(u+Lv+L^2w\) for an order-three map L permuting the nonzero symbols. Indeed its three coefficient maps are invertible with all pair differences invertible, so after normalizing the first to the identity, the other two are the distinct fixed-point-free permutations on the three nonzero symbols. Simultaneous conjugation permits fixing their order.

Now suppose at least one remaining block is R. On each of the three axes it maps bijectively to a triangle, since the other two small blocks already miss. On each two-axis sum the union of the two triangles has at most four symbols by the small-block restriction. The three triangles together use all five symbols. Thus their pairwise intersections have exactly two symbols and their common intersection has two as well, by inclusion and exclusion.

On the nonzero symbols of two axes an R block misses precisely on a perfect matching. In symbols identifying either axis with its own triangle, this matches the common edge to itself and swaps the other two edges according to the two common vertices. In particular the product of the signs of these three matchings around the three axes is negative. A small fourth block would give matchings defined by equality of the two invertible coordinate images, with positive sign product. The two remaining blocks must have disjoint matchings on each axis pair, since the third original axis is already inactive. Disjoint permutations of three symbols have equal sign. Thus exactly four small blocks is impossible.

With three small blocks and two R blocks, make the first R identifications standard by choosing all axis bases. The second R acts through three permutations. Their signs must all agree by the disjointness rule. Swapping its two common symbols if necessary, take all three permutations to be rotations \(L^{b_i}\). If the matching in the first block is the transposition S fixing the common edge, in the second it is \(L^{-b_j}SL^{b_i}\). Disjointness says \(b_i+b_j\ne0\bmod3\) on each pair. There are eight possibilities: all nonzero entries agree, with at most one zero.

### Exactly two small blocks

Take their two quotient coordinates u,v and complete with a third coordinate w on their common kernel, again all in F. On that common kernel each R projection gives a triangle, which we relabel to \(\tau(w)\). Its restrictions to \(u=0\) and \(v=0\) are distinct even four-symbol spaces with that triangle in common. Thus its complete expression is
\[
                 \tau(w+A_j u+B_j v)+l_j(u)X+m_j(v)Y
\]
where X and Y are the triangle's three symbols with the respective extra symbol adjoined, and \(l_j,m_j\) are nonzero linear forms. There are three R blocks indexed by j. For any fixed nonzero u with \(v=0\), each block misses just at \(w=A_j u\), irrespective of the toggle. Hence the three values \(A_j u\) are distinct, and similarly for \(B_jv\).

We may add the sum of the three \(A_j\)'s on u and the sum of the three \(B_j\)'s on v to the coordinate w. For each nonzero u this translates its three images to the three nonzero values, and likewise at v. The maps are now invertible. Choose the u and v bases so that \(A_0=B_0=1\). We obtain \(A_j=L^j,\ B_j=L^{\pm j}\) after ordering the blocks. The checker takes each sign and every choice of the six nonzero forms, retaining only kernels of score at least three away from zero. This leaves 18 cases before choosing the two small-block decorations.

## Tests on translates

For a candidate w write \(T(w)\subseteq K\) for the directions where the score of \(w+c\) is below three. Use the five masks of nonedges over the 64 directions, one per block. Weakness says the five masks have no common point. The union of all triple intersections is \(T(w)\). Adding a word of K to w translates all masks together.

The [finite check](check_five_high.cpp) makes the following tests on every weak tuple of masks whose \(T(w)\) has affine dimension at most four.

1. The dimension is exactly four. No tuple occurs with five small blocks.
2. For each fixed K and each linear direction space of the affine span there is at most **one** tuple up to common translation.
3. At each R block the mask size is 24. At each T block it is 16. At Q it is either 16 or 32.
4. In a kernel with three small blocks, on the resulting four-dimensional direction space there is a direction c for which
\[
 \#\{\text{R blocks where }c\text{ gives an edge}\}
       +\#\{\text{small blocks with zero image of }c\}<3 .
\]

For \(\alpha,\beta\) above both affine spans must be exactly C. Thus their masks coincide after translating one by a member of C, which leaves (1) intact. In an R block a mask of size 24 means no outside symbols occur: otherwise at most five of the sixteen even inside choices could give edges. Two inside shifts with the same mask are identical. Indeed the six nonedges, zero and the five four-sets, have no nonzero translation symmetry. Thus \(\alpha+\beta\) vanishes in both or all three R blocks after alignment.

With three R blocks this already contradicts (1) at zero. With two R blocks the other three coordinates must all be edges in the aligned difference. We verify the only way this can happen.

* In T a mask of size 16 requires zero or one outside symbol. On zero outside symbols, precisely the empty inside word misses. On one outside symbol it is the full triangle that misses. Thus equal masks with an edge difference require two different outside singleton names and identical inside words.
* In Q a mask of size 16 means both words are inside, so their difference is zero or the full four-set. A mask of size 32 means both have one outside symbol. The inside words must coincide: within the odd four-symbol words the four singletons have no nonzero even translation symmetry, as a two-set takes some singleton to a triple and the full set takes every singleton to a triple.

Consequently each of the three small blocks gives two outside symbols in the aligned difference. After adding a direction c, that block is an edge exactly when the projection of c there is zero. This contradicts (1) by test 4.

## Replay

Compile the [checker](check_five_high.cpp) as optimized C++20 and run without arguments. It constructs the shapes above, allowing arbitrary renaming of symbols in each block. For a local mask it suffices to try all even shifts with zero, one or two outside symbols, plus the all-missing mask, since three outside symbols already preclude an edge. The recursion chooses the smallest next mask among translations preserving the preceding masks, keeping one representative per orbit. A partial triple overlap of more than 16 directions or affine rank above four cannot shrink on adding blocks. The linear direction space at a final mask is the intersection of all kernels of forms constant on its triple overlap. The search halts on any violation of the listed tests.

The [receipt](check_five_high.txt) covers 4,608 shapes with two small blocks, 32,768 with three, and 1,048,576 with five. There are respectively 5,184, 9,216 and zero surviving mask orbits of rank four. These are local masks and do not by themselves have to be realized by any graph. The finite exhaustion and the written reduction have no proof-assistant verification.

A [second C++20 implementation](check_five_high_pooled.cpp) tests the same assertions by pooling the masks of all 16 decorations at each small projection. A mask carries a 16-bit list of admitting decorations. Two normalized mask tuples with the same direction space conflict only if their lists intersect in every coordinate. For affine dimension it grows the binary span directly instead of intersecting kernels. It checks all 216 permutations for the second R block with three small projections, before scoring. Thus the last common-symbol interchange is not used there and 16 arrangements survive that step rather than eight. After accounting for this factor of two, the [pooled result](check_five_high_pooled.txt) gives the same weighted counts of mask orbits. The methods share the written kernel classification.
