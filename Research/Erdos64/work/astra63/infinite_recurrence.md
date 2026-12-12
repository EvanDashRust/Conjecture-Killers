# Stationary turns through infinite blocks

This extends [recurrence on the core](apex_recurrence.md)
to infinite blocks with infinitely many live corners. The
walk is rooted on physical vertices, even when the incidence
tree has centers of infinite degree. There is **no restriction
on the number of ends of a block**.

Let \((F,o)\) be a unimodular random rooted connected locally
finite simple graph with \(\mathbb E\deg_F(o)<\infty\).
Include any given marks in the law. For the cycle conclusion
assume there is no simple cycle of length a power of two at
least four, even after joining all marks to one new apex.
As usual the apex is absent from \(F\). Use the
[local comparisons](apex_limit.md#hypotheses-and-conclusion)
only when applying the power-arm assertion below.

## Live corners and the scope of the reduction

A block is a maximal 2-connected subgraph on at least three
vertices, possibly infinite. Use the incidence tree \(T\)
of all physical vertices and block centers, with bridges
represented by ordinary edges. These usual block facts also
hold here. Indeed a cycle extends to a maximal block by
taking unions of chains. Distinct blocks meet in at most one
vertex, since sharing two would make their union 2-connected.
Every edge off the blocks is a bridge. An incidence cycle
would bypass a bridge or make its distinct blocks one
2-connected union, by deleting one vertex and following
the remaining cyclic list. This proves the tree property.
The construction is measurable. For example, any finite
collection of edges in a block belongs to a finite
2-connected subgraph therein. To see this start with a
cycle in the block and include a specified outside vertex
by a two-fan to the current finite subgraph. The fan follows
by finite Menger, since one can first take any path to
the subgraph and include paths avoiding each single vertex
of that path other than its start, including avoidance of
its endpoint. This gives a finite graph with no one-vertex
separator for the fan. Add the specified edges once their
ends are present. Thus common block membership of edges
can be tested by searching finite balls.

At a center \(B\) call a corner \(x\) live if the component
of \(T-B\) through \(x\) is infinite. This includes any
branch containing another infinite block. An equivariant
set null at the physical root is almost surely empty.
Otherwise every vertex sends one unit split among its
nearest members, a finite choice by local finiteness,
contradicting mass transport. This applies also after
adding random decorations by an equivariant probability
kernel, since the transport identity follows by integrating
over them.

In each infinite block with at least one live corner,
have every corner send one unit split among the nearest
live corners in the intrinsic block distance. Expected
outflow is at most \(\mathbb E\deg_F(o)\). Thus no vertex
can receive infinite mass, almost surely. Two consequences
hold simultaneously for every such block \(B\).

1. Its live set is infinite.
2. For every finite \(A\subseteq V(B)\), every infinite
   component of \(B-A\) contains a live corner. Otherwise
   a shortest path from any site there to any of its
   nearest live corners passes through \(A\). The target
   must be among the nearest live corners of that passage
   site in \(A\), hence in a fixed finite union of finite
   sets. One of these targets would receive infinite mass.

In particular one may condition on having **at least two
infinite blocks**. Each then has infinitely many live corners,
since another infinite block lies on some infinite side.
If instead there is a unique infinite block, every component
off that block is almost surely finite. Indeed each physical
vertex outside it can send one unit to its unique attachment
on the block, so no such attachment can receive infinitely
many vertices. Each attachment has finite degree. This
single-block case is outside the recurrence proved here.

Work henceforth on the event of at least two infinite blocks,
if it has positive probability. Conditioning on this invariant
event preserves unimodularity and finite mean degree.
Let \(K\) be the subtree of \(T\) on the vertices having at
least two infinite sides after deletion. All infinite centers
are in \(K\). The path between any two of its vertices
is in \(K\), and a neighbor on an infinite side belongs
to \(K\). For the latter claim, the neighbor is either an
infinite center or has finite degree and has another infinite
side in addition to the one back toward the starting vertex.
Thus every vertex of \(K\) has core degree at least two and
the core corners of any core block are exactly its live ones.
Every component off \(K\) attaches by one edge and is finite.
A physical core vertex has finite core degree.

The finite groups of [the core construction](apex_limit.md#power-costs-at-the-actual-physical-joints)
are defined without change. At a physical core vertex take
that vertex and all branches off \(K\) there. At a nonlive
corner of a core block take the branch on the corner side of
its edge to the center. Use just the physical vertices in
each group. They are finite, partition the physical vertices
and have only the base as possible external contact.
If the finite comparisons apply and physical degrees
counting one edge at each mark are at least three, each
nontrivial group contains a mark, by (3) of the core
construction. Each group with a mark supplies a power
arm at its base by the same fusion argument.

## Reversible finite-mean kernels

For each core block \(B\) let \(L_B\) be its live set,
and \(d_B(x,y)\) the shortest length inside the block.
We need an equivariant symmetric stochastic matrix \(P_B\)
on \(L_B\), strictly positive off the diagonal and zero on
it, with
\[
 \mathbb E\sum_{B:\,o\in L_B}
    \sum_{y\in L_B} P_B(o,y)d_B(o,y)<\infty .              \tag{1}
\]
Only blocks in the core enter these sums.

In finite blocks of order \(s\) and live count \(k\ge2\)
use [the tour kernel](apex_recurrence.md#a-walk-with-finite-mean-physical-duration).
With probability \(1/s\) choose a uniform different live
corner, otherwise choose the preceding or following live
corner with equal probabilities in first-visit order on
a doubled spanning tree tour. Average over equivariantly
random choices of tour. The sum over all live corners of
the mean lengths is at most \(k+2(s-1)\le3s\).
By sending the cost at each live corner uniformly to the
\(s\) corners of its block, the expected total cost at the
root in (1) for finite blocks is at most \(3\mathbb E\deg_F(o)\).

### A matching in each infinite block

For an infinite block \(B\), choose a subset of its physical
edges with odd degree exactly on \(L_B\). Each finite set
of vertex parity constraints over \(\mathbb F_2\) is
solvable. Take the symmetric difference of paths from the
constrained live vertices to one common unconstrained
vertex. Compactness gives a simultaneous solution, since
all constraints are on finite sets of edges.

Use the probability law that is uniform on the extendible
patterns on each finite set of edges. The patterns form a
nonempty affine space. Restriction to fewer coordinates is
surjective between the respective pattern spaces and all
its fibers have the same size, so these laws are consistent.
Extendibility is measurable by the same compactness test
on all finite sets of constraints. The law is equivariant.

Independently at each vertex of \(B\), pair the chosen
incidences there uniformly, leaving just one unpaired at
each live corner and none elsewhere. These choices for all
infinite blocks can be taken conditionally independently
given the physical graph with its marks. The edge sets
decompose into trails by following the pairings. More
precisely, the graph on chosen edges adjacent by a pairing
has maximum degree two, with unpaired incidences giving
the ends of path components. A finite path, including
a singleton edge, pairs two **distinct** live corners,
since each live corner has just one unpaired incidence.
Finite cycles and double rays have no unpaired incidences.

One-sided infinite trails have probability zero. On each
such trail send one half from each endpoint of each used
edge to the unique initial corner of the trail. Expected
outflow at the root is bounded by half its expected physical
degree, since edges in different blocks are disjoint.
Existence of any such trail would give infinite inflow
somewhere, impossible as above.

Thus almost surely there is a perfect matching \(M_B\)
on the live corners of every infinite block. Also,
\[
     \mathbb E\sum_{B:\,o\in L_B}d_B(o,M_Bo)
                              \le \mathbb E\deg_F(o).
                                                               \tag{2}
\]
Here and through the matching construction sums run only
over infinite blocks. For each edge on a finite path
component, send from each of its physical endpoints one
quarter to each of the two matched corners. The expected
outflow is at most half the expected degree, and the inflow
is at least half the summed distances.

### Giving every turn positive probability

Conditional on the graph, independently of the matchings
activate each unordered pair of different live corners
\(x,y\) of each infinite block with probability
\[
       \frac{2^{-j-2}}{|B_B(x,j)|\,|B_B(y,j)|},
    \qquad j=d_B(x,y),
\]
where \(B_B(x,j)\) is the intrinsic closed ball in \(B\).
Use independent activations. At each corner in a block the
sum of probabilities is at most \(1/4\), and the sum of
distance times probability is at most \(1/2\), by grouping
by \(j\). Keep within each block just the activated pairs
meeting no other activated pair there. Exchange their
ends, giving an involution \(\sigma_B\) fixing all other
live corners.

The new matching \(M'_B=\sigma_B M_B\sigma_B\) can pair
any prescribed \(x\) to any prescribed \(y\ne x\) with
positive conditional probability. If already paired,
keep both fixed. Otherwise exchange \(M_B x\) and \(y\)
only, fixing \(x\) and \(M_B y\). These requirements
on the four corners have positive probability, since all
other activations incident there can be forbidden with
positive probability by summability.

The triangle inequality through \(\sigma_B o\) and
\(M_B\sigma_B o\) gives
\[
 \mathbb E\sum_{B:\,o\in L_B} d_B(o,M'_B o)
   \le \mathbb E\sum_{B:\,o\in L_B}
          \bigl(2d_B(o,\sigma_B o)+d_B(o,M_B o)\bigr)
   <\infty.
\]
Indeed the expected sum of any nonnegative corner cost
is unchanged by evaluating it after an equivariant
permutation of each live set. Send from each corner to
its image the cost at that image, and use mass transport.
Apply this for the two permutations \(\sigma_B\) and
\(M_B\sigma_B\). The last bound follows from (2), finite
mean physical degree, and the activation estimate.

Set \(P_B(x,y)\) equal to the conditional probability of
\(M'_B x=y\) given the original marked physical graph,
averaging out all auxiliary choices. The resulting kernel
is symmetric, stochastic, positive precisely off the
diagonal, and satisfies (1). We sample transitions from
this averaged kernel, without conditioning the walk on
a single auxiliary matching.

## The stationary law on physical turns

A connection at a physical core vertex \(x\) means one
incident edge of \(K\), to another physical vertex across
a bridge, or to a center. An oriented turn out of \(x\)
uses such a connection and specifies its physical exit
\(y\). Give it weight \(p(x,y)=1\) for an ordinary bridge
and \(p(x,y)=P_B(x,y)\) for a turn through \(B\).
Use zero weight on all other ordered pairs. The type is
unique because \(T\) is a tree. These weights
are symmetric and sum at \(x\) to its finite core degree
\(k(x)\). Put \(k=0\) off the physical core. By visibility
of nonempty equivariant vertex sets,
\(0<\lambda=\mathbb E k(o)\le\mathbb E\deg_F(o)<\infty\).

Use the turn law
\[
      \mathbb E_\to f(F,V_0,V_1)
       =\lambda^{-1}\mathbb E\sum_y p(o,y) f(F,o,y).
\]
It is reversal symmetric by physical mass transport. At the
arrival vertex choose a uniform connection other than the
incoming one, and then the exit according to its weights.
Given the current root on arrival, the incoming connection
is uniform, so this leaves the same uniform marginal for
the outgoing connection and gives the same turn law.
The two-sided stationary walk has reversible windows, by
symmetry of each turn weight and the factors
\(1/(k(x)-1)\) at internal physical vertices. Inserting
the actual centers yields a nonbacktracking double ray
in \(K\). Although a center can have infinite degree,
every particular next turn allowed by nonbacktracking
has positive conditional probability.

Give each turn duration \(a_t\) equal to its shortest
physical length in the block, or one at a bridge.
The mean duration is finite by (1) and the mean-degree
bound. Choices of actual physical paths in different
turns of the walk concatenate independently. Two
nonconsecutive turns cannot share a corner, and consecutive
ones share only their common end, by the incidence tree.

## The resulting residue obstruction

Let \(g\) be the gcd of all differences between lengths
of simple physical paths realizing the same core turn,
over the whole realization. Set \(g=0\) when no turn
offers a nonzero difference. Almost surely on \(g>0\)
the following holds for **all** oriented core turns.
Choose a physical realization of length \(l\) and two
positions \(x_i,x_j\) measured in edges from its start.
Allow arms of lengths \(c_i,c_j\) from those positions
to the apex, each meeting the chosen path only at its
own base. Before reaching the apex the arms may use this
block and the finite groups of its corners, or the endpoint
groups for a bridge. The arms may overlap one another and
their positions may coincide. Then
\[
                   c_i+c_j+x_j-x_i                            \tag{3}
\]
is not congruent modulo \(g\) to arbitrarily large powers
of two. In particular, writing \(q\) for the largest power
of two dividing \(g\), every arm of power-of-two cost on
such a path has cost at most \(q/4\).

Here are details of the transfer of [the finite-center
argument](apex_recurrence.md#seeing-the-gcd-of-the-full-environment).
For each positive \(d\) the event that all turns of the
walk have differences divisible by \(d\) is determined
almost surely by either half of the walk. A violating turn
would recur as a violation in both directions by stationarity
and recurrence. Given the current oriented turn and the full
environment, the past and future are independent, so the
conditional probability is zero or one and agrees almost
surely with the indicator. It agrees on successive turns
by stationarity and on reversed turns by reversibility.
The agreement extends to all admissible successors because
each has positive conditional probability. It extends
simultaneously to every oriented turn by iteration.
Indeed a null event of the rooted turn law is avoided
after every finite word of transitions and reversals, and
each specified possible sequence has positive probability.
Turns sharing a physical end can be linked using these
operations. Even if both use the same center, insert a
turn on a different connection there and reverse it.
Connectivity of \(K\) then reaches every turn. Thus the
walk sees the full gcd almost surely, by intersecting
over \(d\). The same reasoning transfers any assertion
at almost every rooted turn to all turns in almost every
environment.

By the pointwise ergodic theorem the cumulative minimum
duration \(S_n=\sum_{t=0}^{n-1}a_t\) satisfies
\(S_n/n\to\mu\in[1,\infty)\). Each increment observed
above a turn minimum occurs with positive limiting frequency
among future turns, by applying the theorem to its availability
indicator. Indeed the event of zero limiting frequency is
invariant and the indicator has integral zero there. Take
countably many shifts and increments. On \(g>0\) a finite
list of observed increments has gcd \(g\). Reserving
disjoint positive-density pools of occurrences of each
in times \(1,\ldots,n-1\) shows that every sufficiently
large multiple of \(g\) up to \(\delta n\) is available,
for some \(\delta>0\) and all large \(n\). Use the
[nonnegative combinations argument](apex_recurrence.md#repetition-and-independently-available-increments).

For each \(d\) start with a uniform independent residue
modulo \(d\) and add \(a_t\) to it each step. The extension
is stationary because these updates are permutations.
Apply the frequency assertion to the joint event of a
specified residue and an oriented turn admitting given
\(l,x_i,x_j,c_i,c_j\) as above. The events are countable,
including for infinite blocks, and measurable by finite
path witnesses with the block and group data. Thus whenever
a pattern is available at time zero, matching later times
\(n\) with \(S_n\equiv0\bmod g\) have positive limiting
density, taking \(d=g\).

At a well-separated pair of occurrences use the first
arm at time zero and follow the rest of its chosen path.
Use the intervening turns at minimum duration, followed
by the prefix ending at the second arm at time \(n\),
and return by that arm. The length is
\[
            S_n+(l-a_0)+c_i+c_j+x_j-x_i .
\]
This is a simple cycle. The block and group restriction
keeps either arm off every other traversed turn, except
possibly at its base, by the incidence tree and the
condition on its own path. In particular the two remote
arm interiors are disjoint. The intervening choices are
still free. The term \(l-a_0\) is divisible by \(g\).

If a sufficiently large dyadic \(D\) matched residue (3),
take a matching \(n\) between \(D/(\mu+2\delta/3)\) and
\(D/(\mu+\delta/3)\), possible by positive limiting density.
The remaining increment is a multiple of \(g\) tending to
infinity and at most \(\delta n\), so a dyadic is attained.
This proves the exclusion. Use the same arm twice to see
that \(2c\) cannot be a power of two divisible by \(q\),
by periodicity of powers of two modulo the odd part of
\(g\). This proves the claimed bound.

Finally, component events null under the turn law are
null under the original rooted law, since on such an
event the set of physical core vertices would have root
probability zero despite being nonempty. Thus the
obstruction holds throughout the realization under the
original law as well. When the finite comparisons apply
and degree is at least three counting one edge at each mark,
each mark supplies a power arm of the required kind. In
a group at a live physical vertex use any incident turn.
For a nonlive corner of a core block put it on a path
between two live corners by 2-connectivity, using the
finite two-fan argument above also in infinite blocks.
In particular the existence of a mark forces \(q\ge4\)
on \(g>0\).

Here \(g=0\) is impossible. Take three distinct live
corners \(a,b,c\) in an infinite block. A simple path from
\(a\) to \(c\) through \(b\) exists by a two-fan at \(b\),
and one from \(b\) to \(c\) through \(a\) by a two-fan
at \(a\). Constant lengths on each pair would give both
\(d_B(a,c)=d_B(a,b)+d_B(b,c)\) and
\(d_B(b,c)=d_B(a,b)+d_B(a,c)\), a contradiction.

Consequently with the finite comparisons of
[the vertex packing theorem](vertex_rank.md) and degree at
least three counting marks, **marks almost surely cannot
occur on the event of at least two infinite blocks**.
Indeed on the event that marks occur, take the power
\(q\ge4\) above. The hypotheses of [the infinite turn
argument](infinite_turn.md) then hold at every infinite
block. The boundary property follows from the nearest-live
transport above. All turns agree modulo \(q\) for each
fixed pair, and all the power arms in that argument are
covered by (3). This is impossible.
