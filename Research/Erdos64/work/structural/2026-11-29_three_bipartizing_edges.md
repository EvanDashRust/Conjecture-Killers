# A least cubic counterexample requires at least four bipartizing edges

Suppose a finite simple cubic graph G becomes bipartite on removing at most
three edges. It contains a dyadic cycle, or else there exists a strictly
smaller finite simple graph of minimum degree three all of whose dyadic cycles
give dyadic cycles in G. In particular G cannot be a least counterexample
among all minimum-degree-three graphs.

Choose a maximum cut. Its monochromatic edges form a matching, since flipping
a vertex incident to two monochromatic edges improves the cut. If k_X,k_Y
count internal edges on the two sides, then 3(|X|−|Y|)=2(k_X−k_Y). For
k_X+k_Y≤3, the possibilities up to symmetry are (0,0), (1,1), (0,3).
Use only the crossing bipartite graph B in the proof below.

Write A for the ordinary X-by-Y biadjacency matrix over F₂. Selecting branch
sites S⊆X corresponds to a binary column z on X. The vector Aᵀz gives
the parity at every prospective middle y. If it vanishes, each middle has
zero or two selected neighbors and all selected incidences can be joined
in pairs. If it is e_y, discard one selected incidence at y before routing
the remaining zero or two. Each resulting edge consists of two physical
edges with its own private middle. A parallel pair gives an immediate
physical C4. Every ordinary simple cycle in the resulting graph doubles
to a simple physical cycle. When at most one selected branch has degree
two, and the rest have degree three, complete by identifying the exceptional
sites of two disjoint copies. Every simple cycle stays inside one copy.
With at most m branch sites in a graph on 2m or more vertices, the completion
has size at most 2m−1.

We also use the parity-polynomial cut lemma from
work/parity/BipartitePolynomialDescent.txt. For branch part X and middles
of degree 2 or 3, put D=#degree2+2#degree3 on the middle side. If
D≥2|X|−1 it gives a genuine doubled kernel with at most one deficient
site (after pruning a possible single leaf). Its indicator proof applies
without requiring the branch side to have minimum degree three. In particular
it covers equal size parts with one degree-two vertex in each part, or
parts of sizes m,m+1 with three degree-two sites all in the larger part.

## Two deficient vertices on each side

For k_X=k_Y=1, both sides have size m. Each has two different degree-two
vertices, numbered 1,2 on its own side. Write hX,hY for column vectors
indexed by their respective sides. First suppose A invertible. If a unit
solution Aᵀz=e_y vanishes at both boundary X sites, it routes with just
one deficiency. The symmetric statement applies with sides interchanged.
Otherwise color y by the pair of its two boundary coordinates in A^(-T)e_y;
all these colors are nonzero in F₂². Color X by the symmetric construction
using A^(-1)e_x. At each regular X the three neighbor colors sum to zero
and hence are the three distinct nonzero colors. At deficient X number i
the neighbor sum is e_i, so the two neighbors have the other two colors.
These assertions also hold with X and Y interchanged.

Number the three colors 1=e₁, 2=e₂, 3=e₁+e₂. Let d_i be the number of
deficient X sites of color i. Counting edges from X color i to all Y gives

    3|X_i|−m = d_i − 1_(i=1) − 1_(i=2).

For m≡2 mod 3 this is impossible: each right side is at least −1, and
being 1 modulo 3 would make all three positive, although they sum to zero.
For m≡0 the right sides all vanish, so the two deficient X sites have
colors 1,2. Select X colors 1 and 3. Each regular Y links one of each,
as does the second deficient Y (missing color 2). Discard the sole selected
incidence at the first deficient Y (missing color 1), whose selected
neighbor has color 3. Precisely one deficient X was selected, of color 1.
Thus the resulting bipartite ordinary doubled kernel has a single
degree-two site of each color. For m≡1 the two deficient X sites must
both have color 3. Select colors 1,2 and discard the single selected
incidence at each deficient Y. They go to opposite colors. Again the
ordinary doubled kernel has one degree-two site on each side. Apply the
cut lemma once more.

If A is singular, a nonzero kernel vector hX for Aᵀ selecting at most
one boundary site already gives an ordinary kernel with at most one
deficiency. Apply the same test on Y. On failure, each kernel has dimension
one: all its nonzero vectors evaluate to (1,1) at the corresponding two
boundary sites. Let hX,hY be their generators. Choose b on Y and a on X
with

    A b = e_x1+e_x2,   Aᵀ a = e_y1+e_y2.

They exist by orthogonality to the one-dimensional left kernels. If
hY(y)=0, there is a solution of Aᵀz=e_y and its two boundary coordinates
sum to b(y). If b(y)=0 one may add hX to make them both zero and use
the ordinary one-deficiency route. Thus on failure b(y)=1 whenever
hY(y)=0. Dually, a(x)=1 whenever hX(x)=0. The colors (hY,b) and (hX,a)
are therefore nonzero everywhere. Regular sites see rainbow triples;
both deficient sites on each side miss γ=(0,1). The deficient X sites
themselves have hX=1 and hence cannot be γ. With d_i as before, the
identical count gives 3|X_i|−m=d_i−2·1_(i=γ). In particular m≡2
modulo 3 and there is one deficient X site in each of the other two
colors. Select those two colors, which is exactly hX. Every Y, including
both deficient Y, joins one selected vertex of each color. The two
deficiencies on X are in opposite parts of this bipartite doubled kernel.
Apply the cut lemma.

In every hard case, all surviving vertices have degree two or three,
and the two indicated deficiencies are at distinct sites. Their classes
have equal sizes by equality of the two degree sums. Any identified
middle edge occurring twice had already yielded a physical C4.

## Six deficient vertices on one side

For k_X=0,k_Y=3 put |X|=m, |Y|=m+2. Every X is regular, and exactly six
Y are deficient. A nonzero kernel vector for Aᵀ or any unit in its image
already gives a successful ordinary kernel. Otherwise its rank is m,
ker A is two-dimensional, and evaluating a basis of that kernel on each
y produces a nonzero binary pair (a zero would put e_y in im Aᵀ).
Every X sees all three colors. If d_i counts deficient Y of color i,
then 3|Y_i|=m+d_i and the three d_i sum to six. Select the two colors
with the fewest deficiencies as branch vertices on Y, routing through X.
The resulting kernel is bipartite on these two color classes. Their
deficiency counts are (0,0) or (0,3) for m≡0, are (2,2) for m≡1, and
are (1,1) for m≡2 modulo 3. The two-deficient-per-side argument and the
cut lemma cover all cases. This second-stage kernel occupies a subset
of one original part, so the final smaller minimum-degree-three instance
still has smaller order than G. In the (0,0) case a further doubling is
unnecessary. In the case with no internal edges use ordinary bipartite
descent.

## Residual links in every maximum cut

A related bipartite subcubic case has m X sites, one of degree two, and
m+1 Y sites, four of degree two. If ker Aᵀ is nonzero it supplies an
ordinary doubled kernel with at most the X deficiency. Otherwise ker A
has dimension one; let z generate it, and choose w with A w=e_x0 for the
exceptional X site x0 (surjectivity). A y with z(y)=w(y)=0 would give
a solvable unit route Aᵀ v=e_y vanishing at x0, by pairing with w.
Hence all colors (z(y),w(y)) are nonzero on failure. Regular X see rainbow,
and x0 misses γ=(0,1). Let d_i count the four degree-two sites of Y by
color. For α,β≠γ one has 3|Y_i|−d_i=m; for γ the right hand side is
m−1. Select α,β as branches; every x gives a link between these classes.
Their deficiency counts are (0,0) or (0,3) at m≡0, (2,2) at m≡1,
and (1,1) at m≡2, already treated above. This extension was derived by
the parent investigator and is recorded here for reuse.

## Lifts using internal cut edges

There is a separate general weighted reduction. Contract every monochromatic
edge to a cell, interpreting it as the original two vertices with two
crossing ports each; the other cells are single three-port vertices.
Select one bit per X cell, and impose even total selected incidences at
every Y cell. There are |X|−k_X variables and |Y|−k_Y equations.
Their difference is (|Y|−|X|)/2, so taking the smaller original side
as X gives at least as many variables as equations. A nonzero homogeneous
solution exists unless the matrix is square invertible, in which case
choose a unit syndrome. Keep every selected internal X edge as a physical
length-1 link. At a Y singleton route 0 or 2 selected incidences. At a
Y dimer with even total parity, the endpoints both have even selected
degree and route separately, or each has exactly one and the actual dimer
edge joins the two incidences into one length-3 link. At the exceptional
cell with odd parity, discard one incidence at its odd endpoint and route
the rest normally. This gives an embedded cubic kernel, allowing loops
and parallel links, with at most one deficiency and physical lengths
1,2,3. It uses at most half the original vertices as branches.
