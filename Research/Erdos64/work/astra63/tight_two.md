# Tight incidence with two free branches

**Finite theorem, 27 December UTC.** Write M for the least order of a nonempty simple dyadic-free graph of minimum degree two or more with at most two bivalents. Allow infinity. In this note degree means degree in the chosen incidence relation unless specified. The [one-defect](terminal_comparison.md) and unrestricted minima need not equal M.

Take disjoint branch and middle sets A,B in any finite simple dyadic-free graph with any selected crossing edges. Put \(a=|A|,\ c=|B|\). All middle degrees are two or three, all branch degrees at least two. Suppose
\[
 \min\{a,\lfloor(2c+2)/3\rfloor\}<M,\qquad
                   m_2+2m_3=2a-4.                                      \tag{1}
\]
The second equality is the upper limit in the [two-free-branch test](clarence_review.md#two-free-vertices-down-to-five) for \(a\ge5\). A branch of degree at least four is called high.

* With **no high branch**, \(a\le10\). This part uses a small finite incidence check.
* With **one high branch**, at least one of its neighbors is bivalent. In particular one high branch with all its neighbors cubic is impossible at **every** size. The proof uses distance at most two among binary labels and the physical exclusion of eight-cycles.
* With **two high branches**, of degrees d and e and with no shared middle, \(a\le de+2\).

The last two arguments are written proofs without a finite search dependency. The [checker](check_tight_two.py) includes an independent finite control for the four-coordinate step of the second. These results have no Lean certification in this note.

## Consequence at an actual two-defect minimum

If M is finite, take a graph attaining M with the fewest edges second. Let b be the fewest edges whose deletion would leave a bipartite graph. Then \(b\ge3\), as in [the earlier cut calculation](incidence_packing.md). **If \(b=3\), in every maximum cut each side contains at least two high sites. At least four vertices have degree exactly four.** If each side has exactly two high sites, all four have degree four and \(M\le36\).

For clarity we prove the application below. Its only external order bound is the computer-assisted [general \(M\ge24\)](extended_terminals.md#statements). It does not use any reported extension to 32. No statement that b must be small follows here.

## Controlled binary labels

For each bivalent branch add one private formal row, without a physical edge for any eventual lift. Every ordinary branch now has a triple. Write P for all real and formal rows, l for the number of formal rows, and H for the high branches. In the binary space with coordinates P, divide by the span of the ordinary triple vectors. Call the quotient W and write \(y_i\) for the image of the unit vector of row i.

Here is the comparison used throughout. Select ordinary triples all-or-nothing and choose any subset of the incidences at each high branch. Suppose their parity vector on P has small support. Each odd real row can be made even by dropping one selected incidence there, and an odd formal row counts one missing incidence at its ordinary branch. The resulting even real rows contain zero or two selected contacts. Project each pair to an edge on the chosen branches. Distinct real rows cannot give a duplicate by square exclusion. Every simple cycle in this graph lifts to one of twice its length by using a different real middle for each edge. Ordinary branches are paid three units before their losses. A high branch selected at least three times also starts with three or more units.

If there are at most two losses and all selected branches start with at least three, total deficit after the losses is at most two. A leaf can be pruned and the graph remains nonempty with at most one bivalent. If there is one loss and one additional high branch selected once or twice, the same conclusion holds as long as some other initially full branch is present. For a selection of weight one at that high branch, omit it after pairing. This costs its neighbor at most one incidence. For weight two, charge its unit of initial deficit. In either case the remaining nonempty graph has deficit at most two before pruning. More generally with zero losses, two exceptional active branches can both be free if they have no common middle. No edge can have both endpoints exceptional. Delete their possible leaves, losing at most one unit per deletion, then prune any new leaf as above. A constrained branch survives the first step since there is an edge. The final order k satisfies \(k\le a\) and \(3k-2\le2c\), contradicting (1). All prunings retain actual subgraphs so the same exact lift works.

It follows that the ordinary triples are independent. It also follows that the \(y_i\) for **all** rows, including the formal ones, are distinct and nonzero. A zero or repeated label would give a nonempty ordinary selection of parity weight one or two. Both facts use the comparison with ordinary branches only. Thus
\[
 |P|=c+l=a+4+\sum_{p\in H}(d_p-3),\quad
 \dim W=4+\sum_{p\in H}(d_p-2).                                    \tag{2}
\]
The first identity follows by counting incidences in (1). When there is one high branch or two with no common middle, the labels of all their neighbors are jointly independent. A dependence would be a zero-parity selection with precisely those high sites allowed free. These neighbor labels will be used as binary coordinate vectors.

## No high branch

Here \(\dim W=4\), so \(a+4\le15\). In case \(a=11\), the labels are exactly all nonzero four-bit vectors. Each ordinary triple becomes a line \(\{x,y,x+y\}\) in the resulting binary projective space. There are 35 lines. No four chosen lines pass through a point, since every row has degree at most three. Four lines in cyclic order with four distinct consecutive intersections would give a physical eight-cycle. A formal row cannot be such an intersection because it belongs to one triple only.

The [two checks](check_tight_two.py) show there cannot be eleven lines with these properties. Two of eleven must intersect by counting the 33 incidences on 15 points. An invertible linear transformation can send the common point to 1 and one further point of each line to 2 and 4, since the three vectors are independent. Thus start with 123 and 145 in binary integer notation. One check grows the bipartite graph by whole lines, rejecting a new line if two of its points have a simple path of six edges already. The other lists the 3,150 forbidden four-line sets by intersections alone, then branches on including or excluding each other line. In both checks a rejected partial set stays rejected under additions, and a branch stops if the number of remaining lines cannot bring it up to eleven. See the [receipt](check_tight_two.txt). This excludes \(a=11\).

## One high branch

Let p have degree \(d\ge4\) and suppose its d middle neighbors are all cubic. Identify their independent labels with the standard basis \(e_1,\ldots,e_d\) of a subspace U of W. Write \(t_i\) for the middle with label \(e_i\).

**There is no further label in U.** Such a label would equal a sum of high coordinates and hence give a selection with just one parity loss and only p possibly exceptional. Since the row is outside the high neighborhood, a nonempty ordinary selection is required. The controlled comparison applies. By (2), \(W/U\) has dimension two. The remaining labels thus lie in three nonzero cosets, called groups.

**In each group the labels have binary diameter at most two** in the U coordinates after any translation. Indeed two labels in that group sum to a vector in U. If it has weight at least three, select the indicated incidences of p, and ordinary triples to leave just those two rows odd. Every selected branch starts full, and two losses are impossible.

Each ordinary triple sums to zero. It cannot contain two \(t_i\)'s by square exclusion at p. A triple through \(t_i\) joins two rows of one group, differing by \(e_i\). Draw an edge of direction i between those rows. Every direction occurs twice in total since \(t_i\) is cubic and has the incidence to p. Any other triple uses one row of each group. Call this a transverse triple.

In a binary set of diameter at most two, a graph of unit-distance edges is contained in a star or a square, ignoring isolated points. Indeed disjoint edges must be parallel. Translate one to \(0,e_i\). A point within distance two of both has at most one nonzero coordinate outside i. An edge in another direction would have to touch \(0\) or \(e_i\). A disjoint parallel edge therefore completes the four points of a square, and no other point lies within distance two of all four. Without disjoint edges a family of pairwise intersecting edges is a star, since the cube has no triangle.

A star has at most three edges by the middle degree cap. All four edges of a square are impossible because their four distinct triples would give a physical eight-cycle on those four rows and four ordinary branches. Consequently \(2d\le9\), so **\(d=4\)** and the three edge counts are 3,3,2. A three-edge group is a star with three different directions or a three-edge path of directions i,j,i with no extra points. A two-edge group either has a center with two directions or consists of two parallel edges.

Two centers in different groups cannot share two directions i,j. Each such center supplies a path of four physical edges between \(t_i,t_j\) through its two indicated triples. A center is a real row since it has degree at least two. These two paths would form a physical eight-cycle, with no common triple between the groups.

* Both three-edge groups cannot be stars. Two three-subsets of four directions have at least two in common.
* If one is a path i,j,i and one a star, the star must use j and the remaining two directions k,l. The last group needs k,l and hence also has a center on both. This is impossible.
* Thus both three-edge groups are paths. Their repeated directions differ since each direction occurs only twice. Every vertex of each path has an incident direction and the only vertices with just one direction have the repeated one. Any transverse triple would therefore meet these groups at rows u,v admitting **different** incident directions i,j respectively. These rows are real because they would be in at least two triples. There is a physical cycle
\[
       p,\ t_i,\ A_i,\ u,\ A_*,\ v,\ A_j,\ t_j,\ p ,
\]
where the three indicated ordinary branches give the two chosen edges and the transverse triple. All eight vertices are distinct. No transverse triple exists.

Every ordinary branch is now one of the eight marked edges, so \(a=9\). Formula (2) gives exactly 14 rows. But there are the four \(t_i\), four rows on each of the two paths, and at least three in the last group. This totals at least 15, a contradiction.

## Two high branches

Let p and q have degrees d and e and have no common neighbor. Their neighbor labels give a full basis of W. View every other label as a pair of binary words in the p and q blocks. Each word has weight one or two. Indeed, if at most one of the words has such a weight, selecting the indicated coordinate incidences gives a one-loss comparison with at most one exceptional branch. The required ordinary selection is nonempty as the row is outside both high neighborhoods. Likewise, for any two such labels **at least one** word of their difference has weight one or two. Otherwise the two-loss comparison applies.

Adjoin a parity bit to each word. A label becomes an edge on \(d+1\) symbols paired with an edge on \(e+1\) symbols. For every two distinct labels, in at least one block the two edges intersect in exactly one point. There are at most de pairs with this property, as follows.

On the two-subsets of an n-set, \(n\ge5\), take the real symmetric matrix
\[
                     B=I+\frac1{n-3}A ,
\]
where A indicates disjointness. This is positive semidefinite. If J has all entries one and F is the symbol-by-edge incidence matrix, then
\[
                (n-3) B=(n-2)I+J-F^{\mathsf T}F .
\]
On the constants B has row sum \(n/2\). On their orthogonal complement use \(FF^{\mathsf T}=(n-2)I+J\) and the fact that F maps zero-sum vectors to zero-sum vectors. This proves positivity. Realize B by unit Gram vectors. Their normalized sum has squared inner product \(1/(n-1)\) with each. Now tensor the two systems for \(n=d+1,e+1\). The vectors of the listed pairs are orthonormal by the intersection property. Each has squared inner product \(1/(de)\) with the tensor of the two normalized sums. Bessel's inequality proves the claim. There are \(a-2\) labels outside the two neighborhoods by (2), giving \(a\le de+2\).

## Application to a maximum cut at M

The least graph with fewest edges second has exactly two bivalents. A lone one can be removed at smaller order, and with none an edge can be removed at the same order. High vertices are independent by edge deletion. Use a maximum cut with sides of orders a and c. Assume there are at most three monochromatic edges. Every vertex has a crossing neighbor by the single-vertex flip. The sum of deficits of the crossing graph is at most \(2+2\cdot3=8\). The [one-free test](incidence_packing.md) in both directions gives \(|a-c|\le3\), so both sides have at least eleven sites by \(M\ge24\).

In each orientation apply the two-free bound, available by [the five-site choice](clarence_review.md#two-free-vertices-down-to-five), since both branch sets are smaller than M. For the orientation with a branches and c middles let the latter's deficit be z. Their contribution is \(2c-z\), since every middle has positive degree. The two inequalities together require total deficit at least eight. Thus there are exactly three monochromatic edges, all six incidence losses contribute fully, and both inequalities are equalities.

Every branch has degree at least two after **any** trimming of middles to three. Deleting a branch of degree at most one would lose at most one unit of charge, violating the two-free bound on \(a-1\ge5\) branches. In particular no crossing degree can be one. No high vertex has a monochromatic edge, as that would waste a unit of deficit. Its neighbors are cubic in the crossing graph and no two high vertices have a common neighbor. Indeed a neighbor has degree at most three in the original graph by independence, and could be trimmed to degree at most one if initially bivalent or incident to two high vertices.

Now trim all high middles. Each high branch keeps every incidence, and all its middle neighbors are still cubic. The zero-high and one-high exclusions above show there are at least two high sites on each side.

Here is the exact two-free analogue of [the simultaneous star argument](capacity_stars.md). Write h for the number of high branches and g for the number of middles of degree at least five. We claim \(g\le h-2\). For a final trim of all middles, every ordinary cubic branch has a single selection bit and every ordinary bivalent has none. Use independent bits at each high incidence, omitting the quadratic tests at two high branches. They have no common middle. Let D be the high-branch degree sum and u the number of cubic ordinary branches after trimming. The number \(D+u\) of bits minus c equals \(2h-4\) by (1). A nontrivial linear dependence among the c middle equations would leave more than \(2h-4\) dimensions for the remaining \(h-2\) quadratics. The nonzero solution from Chevalley–Warning gives the forbidden two-free comparison.

Trim just the degree-four middles and temporarily delete the g larger middles. Each deleted middle has neighbors now bivalent and their families are disjoint. Assign bits to the \(c-g\) retained middles, requiring even sum at the \(u-3g\) currently cubic branches and zero at every high-branch neighbor. This leaves dimension at least
\[
                          c-g-(u-3g)-D=2(g-h+2).
\]
If \(g>h-2\), take a nonzero assignment. At each deleted middle select three neighbors agreeing on the sum of their two remaining bits, possible among at least five neighbors. Give the restored middle that common bit. This is a nonzero dependence for the final trim, impossible. This proves the claim.

Summing the two orientations gives at least four high sites of degree exactly four. If there are just two high sites on each side, all four have degree four. The two-high inequality gives \(a,c\le4\cdot4+2\), hence \(M\le36\).

## Scope

The conclusion concerns an order minimum in the **two-defect class** and a specific cut parameter b. The local results apply whenever (1) and their own incidence assumptions hold. This is not an argument that an unrestricted order minimum, a qualifying core or an arbitrary cap must have such a cut. The [code controls](tight_code_limits.md) explain why a version using only abstract binary distances misses part of the obstruction.
