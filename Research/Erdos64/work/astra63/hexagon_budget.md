# Counting the short representatives by physical six-cycles

**Finite improvement.** In the [balanced five-edge case](five_profiles.md) the part size u cannot be between 25 and 31 inclusive. Together with the earlier gap this leaves \(u\le24\) or \(48\le u\le57\). We use a count of physical six-cycles, two small graph checks and binary character sums. All graphs and comparison bounds are as in that note. The proof here for \(25\le u\le31\) needs the classification of three-port graphs only through order 21.

Choose either orientation and let Y be its set of \(y=u+6\) distinct nonzero row labels in the six-dimensional binary space. Let L be the number of unordered triples of distinct members of Y summing to zero. Any such triple has its unique representation by a set S of columns. For \(u\le31\),
\[
             3|S|-3\le2u,\qquad |S|\text{ odd},\qquad |S|\le21.
\]
By [the three-port search](apex_order.md), the mixed-row check of [the earlier line calculation](four_deletions.md) and [the exclusion of the 15-column configuration](five_profiles.md), the only possible sizes are 1, 3 and 7. A three-column representative gives a physical six-cycle, also called a hexagon. In the seven-column case the projection has one of the two shapes A and B, of port distances \((2,2,3)\) and \((2,2,2)\), respectively.

## Local facts for the seven-column shapes

Let T count actual hexagons, and let \(n_A,n_B\) count the corresponding seven-column representatives. Write \(t(v)\) for the number of hexagons through a physical column v. We have
\[
                         L\le u+T+n_A+n_B .
\]
Every physical hexagon gives a triangle representative in this orientation. The three unused row incidences on its columns are at different rows off the cycle by square exclusion, and their labels sum to zero. Every A contains two projected triangles, each giving a hexagon called an anchor. The B shape has one triangle, and also a unique center at the other end of three projected two-edge paths from its triangle vertices.

The [small calculation](pair_patterns.cpp) gives the following local rules. Column and row numbers are from the A0 and B templates in the [Python checker](check_five_profiles.py). We use A with the triangle at 1,2,3. Its two projected triangles are equivalent by reflection exchanging \(1,5\), \(2,6\) and \(3,4\), fixing 0.

1. Each hexagon anchors at most two A representatives. In two distinct A copies with this triangle fixed, the two possible overlays have column 2 and its leaf row 10 in common. Thus all A copies at the hexagon have the same rooted triangle port. The [two-partner test](five_profiles.md#at-most-five-short-triples-at-a-virtual-row) bounds their number by two. That local test requires the common column and its incident leaf to be fixed in the copies. It makes no degree-one assumption on the row elsewhere in the system.
2. On the anchor triangle 1,2,3 of A, one has \(t(2)=1\), \(t(1)\le2\) and \(t(3)\le2\). Any additional hexagon through these columns shares either columns 0,1 with one new column touching rows \(0,3\) or \(2,3\), or columns 3,4 with one new column touching \(5,7\), \(4,8\) or \(5,8\). In the first list row 3 has only one more incidence. In the second list rows 5 and 8 each have only one more. The two disjoint options \(5,7\) and \(4,8\) would create an eight-cycle through columns 3 and 4 and the two new columns. A particular footprint and new column determine just one additional hexagon by square exclusion.
3. Every B center has \(t(v)=0\), and distinct B representatives have distinct centers. The center has column number 5. These assertions are the additional-hexagon test at B and the two-B test at a common center.

The [receipt](pair_patterns.txt) includes independent counts matching all ten rooted pairs of the first calculation. For the present tests enumerate partial identifications of the two column sets including the prescribed common triangle or center, or any nonempty common column set for an additional hexagon. Matched columns must induce isomorphic graphs because all their incidences are known. For each row of the second copy, compute its set of neighbors among the matched columns. It may be an unused row of the first copy with exactly the same matched neighbors if the combined degree is at most three. A row with no such neighbor may instead be new. At most one leaf row can coincide as a leaf in both shapes, since two labels determine a triple. Discard unions whose triples are dependent or have a sum of weight one or two. For the rest walk the incidence graph, keeping separate column and row masks, to exclude cycles after 2, 4 or 8 column steps. The union has at most thirteen columns. The tests only need necessary conditions for simultaneous placement. The search at a common B center has 1,431,012 candidate unions, of which 5,634 pass the linear check and none pass both checks.

## Vertices on four hexagons

In a simple bipartite subcubic graph without squares or eight-cycles, \(t(v)\le4\). The same statement holds for a row vertex. To see the equality structure, call the neighbors of v its branches. For each branch take up to two children, its other neighbors. The child sets are disjoint by square exclusion. Group those children sharing a further neighbor away from the branches. Each group has size at most three and uses at most one child in each branch. Each pair in a group gives a hexagon through v. A child can belong to more than one group.

Two disjoint pairs between the same two branches would give an eight-cycle. Also, if a child belongs to two different groups of size at least two, all the other children in those groups belong to one branch. Otherwise there is an eight-cycle via v and the two other branches, through the shared child and the two different group neighbors. A group of size three therefore accounts for exactly three hexagons and precludes any other one through v. In the remaining case each pair of branches contributes a single edge or a two-edge star on its children, if anything, and no child is used in two different branch pairs. With six children available there are at most four edges. Four require two disjoint two-edge stars, the two centers in one common branch and their leaves in the other two branches.

Call three internally disjoint paths of length three with the same two distinct ends a theta. Its ends are the hubs, one a row and one a column. Each hub has the size-three group just described. The theta at a hub is unique, and the hub lies on just the three hexagons of that theta. A repeated turn at a vertex, meaning two hexagons using the same pair of incident edges, gives a theta with the vertex internal to an arm. Indeed in the two-edge star just described the center child and the opposite branch are joined by the two three-edge paths via the leaves and a third via v. Conversely such an internal vertex has a repeated turn.

Each internal vertex of an arm can participate in another hexagon only by using the middle edge of that arm and its exterior edge, since the adjacent hub is saturated with its three hexagons. If it lies on four hexagons the two thetas share this middle edge, with the same two internal vertices. These observations show that thetas can share vertices only in such middle pairs. In particular each column with \(t(v)=4\) is an internal column of exactly two thetas, and every shared arm middle has one such column.

Let h be the number of thetas and J the number of shared arm middles. There are \(4h-J\) different columns in the thetas, of which the h hubs and J shared middles are cubic. Hence
\[
         2J\le3h,\qquad h+J\le u-6,\qquad J\le3(u-6)/5 .
\]
Use a graph on the h thetas with an edge at each shared middle. This graph is simple and contains no square. Two column hubs joined in it share a physical row of the shared middle. Different edges use different such rows, so parallel edges or a square would give a physical square or eight-cycle. If \(u=26\), equality \(J=12\) requires a cubic graph on eight hubs. This is impossible without a square. With no triangle the radius-two tree at a vertex already has ten sites. At a triangle the three external neighbors are distinct and independent by square exclusion, and must all use the two remaining vertices, again making a square. Thus \(J\le11\) at \(u=26\).

## Splitting a unit among the hexagons at a column

At every column with \(t(v)>0\), give \(1/t(v)\) to each of its hexagons. Each B can take a separate whole unit at its unused center. A hexagon anchoring an A receives at least \(1+1/2+1/2=2\), enough for itself and half the cost of each of its at most two A copies. Any other hexagon would receive at least one if each share were at least one third. A column on four hexagons falls short of that benchmark by a total of one third. Therefore
\[
                      T+n_A+n_B\le u+J/3 .                        \tag{1}
\]

For the endpoint \(u=25\) we need the stronger integer bound \(T+n_A+n_B\le u\). The following argument works for \(u\le25\). A hexagon belonging to a theta cannot anchor an A since each column on that hexagon belongs to at least two of the theta's hexagons. It also cannot belong to a second theta by uniqueness at the hubs and the shared-middle description.

First the graph on thetas has girth at least nine when the physical 16-cycle is excluded. Traversing an edge between hubs of the same type costs two via a middle site, or changing hub type costs three via both middle sites. Thus cycles of 3, 4, 6, 7, 8 edges with respectively 2, 0, 4, 2, 0 changes give physical lengths 8 or 16. All used middle pairs are distinct. On a shortest five-cycle take no changes on the links but change type at two of the vertices using the whole unused third arm at each, for length \(10+6=16\). These arms are disjoint since a shared unused arm would give a chord or a parallel edge. The result is a simple cycle because the only overlaps between different thetas are shared middles.

Now \(4h-J\le u\le25\) and \(2J\le3h\) imply \(h\le10\). A graph on at most ten sites with girth at least nine has at most as many edges as sites. Indeed any cycle would be chordless and any sole vertex outside it could have at most one neighbor on it. Thus \(3h\le25\), \(h\le8\) and the graph is a forest.

Of the \(3h-2J\) unshared arms let z have no additional hexagon through the arm middle. The other \(l=3h-2J-z\) arms have exactly one additional hexagon each. Their middle columns are cubic, so \(4h-J-z\le u-6\). Each of the z unused middles contributes a spare third of a unit to theta hexagons, which never have A charges. We improve (1) to \(u+(J-z)/3\). Unless \(J-z\ge3\) this suffices by integrality. In the remaining case the forest has \(h\le7\) and \(c=h-J\) equal to one or two, with \(h\le6\) if \(c=2\). These inequalities follow from \(4h-J-z\le19\) and \(J-z\ge3\), which give \(h+c\le8\).

An additional hexagon uses at most one unshared arm middle from each tree of this forest. Two in the same theta would have middle rows adjacent to the same column hub and at distance two along the additional hexagon, giving a square. For two different thetas at distance d in the tree, one obtains a path between their column hubs of length four or six via the two middle rows and one of the arcs of the additional hexagon. The additional hexagon cannot use a hub or a shared middle. The path in the tree yields a second, internally disjoint path by the hub choices above. Use the following lengths.

| d | Via the hexagon | Via the tree |
|---:|---:|---:|
| 1 | 6 | 2 |
| 2 | 4 | 4 |
| 3 | 6 | 10 |
| 4 | 6 | 10 |
| 5 | 6 | 10 |
| 6 | 4 | 12 |

At d = 3 change type on one link and once by the third arm of an internal theta. There are two internal thetas. At most one can have its third arm on the additional hexagon, since that hexagon contains at most three disjoint middle edges and two are at the endpoints. At d = 4 change on two links. All other tree paths use just the column hubs. This proves the claim by physical squares, octagons or 16-cycles.

Each of the additional hexagons thus uses one or two such middles and has another column, next to a middle row along the hexagon, outside all its used middles. If there are two, the middle rows cannot both lead to the other middle column as this would make a square. The exterior edge of a middle row used by this hexagon is on exactly one hexagon. The indicated other column must have \(t\le2\). Indeed three different turns use each edge twice, and a repeated turn puts the vertex in a theta. In the latter case a hexagon at that vertex is either a theta hexagon or must use its arm middle, contrary to the choice of column. Four turns counted with multiplicities are excluded by the same theta description. This additional hexagon has a column of multiplicity three at its middle, so cannot be an A anchor. It therefore contributes at least \(1/6\) spare beyond the unit for itself.

There are at least \(l/c\) such hexagons. The excess above u in (1) is now bounded by
\[
                       (J-z)/3-l/(6c)<1 .
\]
For \(c=1\) this is \((h-4-z)/6\). For \(c=2\) it is \((h-4-z)/4\). The stated ranges of h prove strict inequality. This proves the integer bound for \(u\le25\).

## The lower count from characters

For each nonzero binary linear functional write m for the number of labels in Y with value one, a and b for the numbers on the six virtual and six bivalent real labels respectively, and \(X=y-2m\). Here m is local to this calculation. The selected incidence count \(3m-2a-b\) is even and at most \(2u\) since every column contributes zero or two. Binary character orthogonality, or directly summing each sign over the 64 functionals, gives
\[
        \sum X=-y,\qquad \sum X^2=64y-y^2,\qquad
        384 L=y^3+\sum X^3
\]
where the sums omit the zero functional. In the last identity three labels adding to zero must be distinct since none is zero.

For \(32\le y\le37\), put \(p=y-2\lfloor(2u+18)/3\rfloor\), a lower bound on X. Take \(q=p\) except at \(y=32,33\), where \(q=p+2\). In these two cases \(X=p\) forces \((a,b)=(6,5),(6,6)\), respectively. It happens at most once, since two such evaluations differ in at most two of the twelve boundary positions, impossible by the [boundary-code argument](four_projection.md). Let \(r=0\) at even y and \(-1\) at odd y. Then
\((X-q)(X-r)(X-r-2)\ge0\) by parity, except for the one possible value p charged explicitly. Substituting the first two moments gives the following integer lower bounds. The upper bounds use (1).

| u | y | Lower L | Upper L |
|---:|---:|---:|---:|
| 26 | 32 | 56 | 55 |
| 27 | 33 | 60 | 58 |
| 28 | 34 | 68 | 60 |
| 29 | 35 | 75 | 62 |
| 30 | 36 | 82 | 64 |
| 31 | 37 | 96 | 67 |

For \(u=25,y=31\) we need \(L\ge51\), contradicting the stronger upper bound 50. Here is a small integer certificate. Write \(s=m-a\) for the number of selected real labels, and \(k=a+b\). By [the hyperplane projection](four_projection.md)
\[
  k\ge3,\quad \max(1,b)\le s\le u-6+b,\quad s\equiv k\pmod2,
  \quad 3s-k\le2(u-a).
\]
For \(k=3\) one has \(s\in\{1,3,7\}\). For \(k=4\) one has \(s\le14\) by the four-port calculation. On these 277 triples \((a,b,s)\), \(10X^3\) is at least the scalar product of
\[
 (1,a,b,ab,\tbinom a2,\tbinom b2,X,X^2,aX,bX,
 \tbinom a3,\tbinom b3,\tbinom a2 b,\tbinom b2 a)
\]
with
~~~
4301 -2203 -1523 600 916 382 -425 -58 143 70 -272 -48 -154 -96
~~~
as checked by [integer arithmetic](check_hexagon_budget.py). The multipliers were found by numerical optimization. Their verification uses no optimizer or floating point. Over all 63 nonzero functionals the first ten coordinates sum to
\[
 (63,192,192,576,240,240,-y,64y-y^2,-192,-192).
\]
Each label is selected 32 times and any two different ones simultaneously 16 times. For a fixed label in Y the sum of X on functionals selecting it is \(-32\) by orthogonality. The last four coordinates have sums at most 160, 160, 720, 720, since three different labels are simultaneously selected by at most eight functionals. Their coefficients are negative. Including the principal term \(10y^3\) gives \(3840 L\ge192346>3840\cdot50\), as required.

## Replay

After [the earlier local tests](five_profiles.md) and [the four-port search](four_projection.md), run with C++20 and Python assertions.

~~~sh
g++ -std=c++20 -O3 pair_patterns.cpp -o pair_patterns
./pair_patterns > pairs.txt
diff -u pair_patterns.txt pairs.txt
python -B check_hexagon_budget.py
~~~

[Pair receipt](pair_patterns.txt) and [arithmetic receipt](check_hexagon_budget.txt). The latter also checks the small theta parameter ranges. The graph deductions are written proofs using these finite checks, with no new Lean verification.

## Limit of a purely local strengthening

A [small control](check_prism_control.py) takes the A0 template and adds the three columns
\[
              (0,9,12),\quad(0,3,13),\quad(5,8,14).
\]
Remove the five row leaves. The physical graph is a pentagonal prism with each edge of the two pentagonal rails subdivided once. Each part has ten sites, five bivalent. There are five physical hexagons and five A representatives, each hexagon anchoring two. Thus the count \(T+n_A+n_B=u\) can hold locally. It would be invalid to get a strict saving just from subcubicity, the short-representative shapes and square, octagon and 16-cycle exclusion. This graph has ten deficient sites, outside the near-cubic target with at most two.

In the local quotient of dimension five there is exactly one nonzero label neither present nor a sum of two old labels. Thus an attempt to force every new label out of the old span using just pair sums has a genuine exception. The [receipt](check_prism_control.txt), produced by `python -B check_prism_control.py`, checks all column subsets, the quotient and the 135 possible socket pairs with parity-compatible exterior lengths through six. Each such exterior return would close a physical dyadic. For the remaining small range, a possible next step is to account for the cost of extending this configuration in both orientations, including the exceptional label.
