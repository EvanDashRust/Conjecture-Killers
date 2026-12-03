# The tree of two-edge cuts in a minimum syndrome support

Let $U$ be a nonempty selection of cubic columns. Suppose its binary
row syndrome is exactly $\{a,b\}$, each exceptional row meeting one or
three selected columns and all other rows meeting zero or two. Assume
no nonempty proper subset has syndrome of size at most two. Form $J$
on $U$ by turning each nonempty ordinary row into an edge. Call each
incidence of $a,b$ a token. In a square-free physical incidence graph
the ordinary edges are simple.

For a proper nonempty $S\subset U$, put $q=|\delta_J S|$ and let $r$
be the number of exceptional rows with an odd token count in $S$.
The two complementary syndromes have weights $q+r$ and $q+2-r$.
Thus $q\ge2$, and $q=2$ forces exactly one odd count. In particular
every vertex has at most one token, so all token locations are distinct.

Two vertices are in the same class when no cut of size two separates
them. The quotient is a bridgeless cactus: any two distinct classes can
be separated by a two-cut consisting of whole classes, whereas two
intersecting, distinct cycles with at least two common sites would
yield three edge-disjoint routes between two sites (use a subpath of
one cycle off the other). Thus every edge is on a unique cycle. If a
quotient cycle has length $k$, removing its edges gives $k$ components,
each with two-edge boundary and hence odd token count. At $k=3$ this
contradicts the even total. At $k\ge4$ the union of two consecutive
components also has boundary two but even token count. Hence all cycles
are doubled links and the resulting simple quotient is a tree. Its
edge bipartitions are exactly the two-cuts.

## Pairing the tokens

Append a leaf at every token and suppress degree-two nodes. All internal
degrees are even: at a class node each incident tree branch has odd
token count, and including the local token leaves accounts for the even
total. Pair incident tree edges at every internal node. The result
partitions all edges into simple leaf-to-leaf paths. With one token of
one color there is necessarily exactly one mixed path. With three of
each color, prescribe the path between any two $a$ leaves; its removal
leaves even internal degrees, and only one $a$ can still be paired.
Turning every resulting pair into an edge on $U$ saturates the cubic
degrees. Each two-cut gets exactly one new crossing edge, so the cap
is 3-edge-connected. Its vertices are distinct and it is simple:
parallel edges in a cubic 3-edge-connected multigraph imply it has
just two vertices; in the physical square-free situation a support
of order two and syndrome two would require two common neighbors.
Removing the unique mixed edge leaves a graph uniformly represented
by two-edge physical paths, since each of $a,b$ supports at most one
homogeneous pair and all row intermediates are distinct.

The unique mixed edge $e=uv$ can be chosen to cross at least one fifth
of all the two-cuts. For a tree with at most six leaves and even internal
degrees, the suppressed shapes are a path, a star of degree four or six,
or two adjacent degree-four nodes each with three leaves. At a star,
choose one uniform leaf of each color and pair the others homogeneously.
In the double star with monochromatic triples do likewise. In the
remaining double star the color counts of the two triples are $(1,2)$
and $(2,1)$. Use the five equally likely choices of the mixed pair:
the two minority leaves via the trunk, or either minority with either
opposite leaf at its own center. Each choice allows two homogeneous paths
completing the edge partition. Every arm and the trunk are covered with
probability at least $1/5$. This applies independently of the number
of cuts along each subdivided segment. Equal weights on the trunk and
the four majority arms show the constant is best for arbitrary
nonnegative segment weights.

## Paths along the mixed edge's chain

Let $L$ cuts be crossed by the mixed edge. In the cap minus $e$, these
are nested two-cuts separating $u,v$. Their edge pairs are disjoint.
In the full cubic cap, two edge-disjoint routes besides $e$ can be
selected by edge Menger. Cubicity makes their internal vertices
disjoint. Denote these $u$–$v$ rails by $P,Q$. Each crosses every
cut in the chain once. The region between consecutive cuts is connected:
its full-cap boundary has four incidences, whereas two nonempty
components would each need at least three. In each of the $r=L-1$
regions choose a shortest link between the two local rail segments.
These ordered rungs have pairwise disjoint vertex sets and meet the
rails only at their ends. For each rung subset $I$, switching both
complementary rails exactly at $I$ yields two simple terminal paths
whose total length is

$$ |P|+|Q|+2\sum_{i\in I}|R_i|. $$

Thus maximum minus minimum terminal length is at least $\sum_i|R_i|$.
There are at least $1+\lceil r/2\rceil$ distinct terminal lengths.
At each successive rung of length $c$, after the rail-prefix translations,
the two finite attainable length sets change from $A,B$ to
$A\cup(B+c), B\cup(A+c)$. Their total cardinality increases: unequal
sizes both reach the old larger size, and equal sizes could both remain
unchanged only if $A=B+c$ and $B=A+c$, impossible since $c>0$. Each
final prefix set extends along a fixed remaining rail segment.

For a bounded local increment, between two consecutive cuts contract
the entire prefix and the entire suffix into adjacent virtual vertices
$L_0,R_0$, keeping every off-chain branch in that middle region intact.
The only edge between the virtual vertices is $e$. This contracted
cubic multigraph remains 3-edge-connected because cuts lift. The middle
has at least one site, hence by cubic parity at least two. The resulting
cap $K$ is therefore simple, cubic and 3-connected. The physical bead
is $K-\{L_0,R_0\}$. Merely using a compressed factor that still has
other virtual vertices would not justify transferring its path lengths.
The two-end dipoles from singleton token classes are not middle beads.

Here is the checked local gap argument. Call the two left tips $x_0,x_1$,
the right tips $y_0,y_1$. Unless $K=K_4$, some right tip $y$ differs
from both left tips: otherwise the four sites $L_0,R_0,x_0,x_1$ have
at most two edges to the rest. Put $T_i$ equal to the $x_i$–$y$ path
lengths inside the bead. Apply Theorem 3 of
[Chiba, Ota and Yamashita](https://arxiv.org/pdf/2008.09783#page=3)
to $K-R_0$ rooted at $L_0,y$, with the other right tip exceptional.
This gives a difference one or two in $T_0\cup T_1$. When $x_0x_1$
is absent, smooth $L_0$ there. The resulting 2-connected graph, of order
at least four, is cubic except for the two right tips. Applying the same
theorem with roots $x_i,y$ gives a difference one or two in
$T_i\cup(1+T_{1-i})$: when a path uses the new edge it must use it
first. Unless an individual $T_i$ has such a gap, the oriented difference
set $T_1-T_0$ contains two different values of absolute value at most
three; no single integer has it and both its shifts by one of nonzero
absolute value at most two. If $x_0x_1$ is present, either individual
gap already works or the two oriented differences $1,-1$ are available.
Indeed $K-\{R_0,x_{1-i}\}$ is connected and $L_0$ is a leaf there,
so there is an $x_i$–$y$ path avoiding the other left tip. Prepend
the left-tip edge. The $K_4$ bead has its two tips in common with the
opposite side: choosing the right tip selects either sign in the row
comparison $\{0\},\{1\}$.

On a first bead fix any entering tip $x$. Root the analogous $K-L_0$
graph at $x,R_0$, allowing the other left tip as the exception. The result
is either a fixed-exit gap of one or two, or two exit choices with signed
difference $\delta$ of absolute value one or two. For $K_4$ the same
claim follows directly. Glue a second bead, choosing a right exit as
above. A fixed-tip gap in either bead immediately works, using the
connectivity of the other bead. Otherwise choose its oriented difference
$\eta\ne-\delta$: the total gap is between one and five. In the $K_4$
case the choice of exit supplies the needed sign. A third bead allows
an arbitrary prescribed final exit by keeping the path across that
bead fixed; any selected tips there are connected, with zero allowed
if they coincide.

## The global-width implication fails

Take the truncated tetrahedron on sites $(i,j)$ for distinct
$i,j\in\{0,1,2,3\}$, with triangles on equal first coordinate and
joins $(i,j)(j,i)$. Delete $e=(0,1)(1,0)$ to obtain $J$, with one
token of each color at its ends. Use a private physical row for each
edge of $J$. The syndrome is minimal because the cap is 3-edge-connected
and a two-cut of $J$ separates the ends of $e$. The four two-cuts isolate
either end or either of the two triangles of first coordinate 0 and 1.
The five class factors are two end dipoles, two copies of $K_4$ and
a central eight-site graph. For this latter graph, eliminating its six
actual sites in lexicographic order, then its two virtual sites, is a
width-three elimination order. All factors separately admit width-three
decompositions. But contracting the six joins in the full cap gives the
octahedron $K_{2,2,2}$, a 4-connected graph of order six. It has no
decomposition with bags of size at most five and adhesion at most three,
and this class is minor-closed. Thus the full cap does not admit one.
This example tests the factor inference, and makes no claim of physical
dyadic avoidance.

A 28-site variant also avoids the first three dyadics in the doubled
physical incidence graph. Replace each vertex of $K_4$ by the seven-site
three-pole `FANTO`, assigning its ports $0,1,2$ in ascending order of
the adjacent original vertices. Delete the join between modules zero and
one. The full cap has no $C_4,C_8$: inside a pole there are only cycles
of lengths $3,5,6,7$, and a winding cycle uses at least three joins and
at least two internal edges per visited module. Thus the doubled normal
edges and the two token leaves give no $C_4,C_8,C_{16}$. The cap admits
the same octahedron minor because each pole has a cycle
$0,5,1,3,4,2,6,0$ through its three ports and hence a rooted triangle
minor. The corresponding five factors have orders $2,8,16,8,2$ and all
have width at most three. The standalone script
`syndrome_width_witness.py` verifies the two-cut lists and explicit
elimination orders for both examples.
