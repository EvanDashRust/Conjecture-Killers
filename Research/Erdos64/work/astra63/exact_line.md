# Constant turns on the stationary core

Work in the [decorated core limit](apex_limit.md), with its
positive probability of a projected mark and its ordinary
dyadic exclusion, also after joining the marks to one common
apex. A turn through a center chooses distinct core corners
of its physical block. Suppose that **all** simple paths
in that block between the chosen corners have the same
length, for **every** such turn. We show this is impossible.

Besides the comparisons in the core construction, we use
two further finite comparisons below, on a parallel part of
a block with its attached finite groups. Each time, a simple
graph of minimum degree at least two with at most one bivalent
must contain a dyadic cycle. As usual it suffices for the
compared graphs to have order below the
[one-defect minimum](terminal_comparison.md). The required
comparisons at two contacts are explicit additional hypotheses
if only one-contact comparisons have been assumed. No bound
on the common turn lengths or the arm costs is needed.

## The line and its physical clock

Every core center has just two core neighbors. Indeed, for
three such corners \(x,y,z\), a two-fan from \(y\) to
\(\{x,z\}\) in the block gives a simple path through
\(y\) between the other two. Its length is the sum of
the fixed lengths for the other two pairs. Repeating with
\(x\) in the middle is impossible.

Suppress these centers in the core tree, retaining each
physical block as a cell between its two corners. The
remaining edges represent ordinary bridges. Read the
stationary nonbacktracking walk, first sampling at physical
core vertices by conditioning time zero to be such a vertex
and taking first returns. This law is stationary since initial
positions at physical times partition according to their
previous physical visit, either one or two steps earlier.
It is reversible. At a branch point the next direction is
uniform among those other than the incoming direction.

Give a bridge one unit of time and a cell its common physical
length \(d\), following an actual simple path through the
cell. Choices can be fixed by independent continuous labels
on the decorated tree, using an unoriented choice of path
for each core cell and reading it in the direction of travel.
Concatenation gives a simple double ray, since successive
pieces only share their joints and the core is a tree.
The mean time per step of the suppressed tree walk is
finite. In fact cell length is bounded by the degree in
the full incidence tree of its center. By stationarity
the expectation of that bound on a center visit under
the directed core law is at most
\[
              \frac{2}{\lambda}\mathbb E_T \deg_T(o_T),
\]
using core degree two at centers and the normalization
in [the core law](apex_limit.md#stationarity-on-the-core-with-all-attachments).
Conditioning on physical times costs only a fixed finite
factor.

Use the stationary physical time law obtained by weighting
steps by duration and choosing a uniform position in the
half-open time interval of the step. Equivalently average
each test over the sum of its translates at the positions
of a step, dividing by mean duration. Shifting by one cancels
boundary terms by step stationarity. This law is still
reversible on the underlying labeled walk. Indeed reversing
steps changes half-open intervals to the other half-open
convention, leaving the average unchanged. At a step start
the duration bias cancels, so conditional on the environment
and the incoming history the next direction is still uniform.
The same holds at any fixed time by stationarity, also in
reverse. Use \(q\) for the probability that time zero is a
physical core vertex of core degree at least three.

## Parallel parts and the unused branch

Here is a decomposition using only the fixed-length property.
Each edge of a 2-connected cell lies on a simple terminal
path by disjoint links to its ends, allowing trivial links.
In a 2-connected part with its own two terminals and constant
path length, use two internally disjoint terminal paths.
Neither length one nor length two is possible by simplicity
and square exclusion. The two interiors are disconnected
after deleting the terminals. Otherwise a path between
them with interior off both paths gives two simple crossed
terminal paths, with total length strictly exceeding twice
the common length.

Thus the part is a parallel union of at least two branches,
one for each component between the terminals. A direct
edge cannot occur. In each branch the blocks and bridges
form a serial chain, since all edges lie on terminal paths.
Each block itself has the fixed-length property between its
chain ends by fixing the other sections. Recurse within the
blocks. This process terminates. In every parallel part,
each branch contains at least two sites of degree two in
its interior along any chosen route. For a branch made of
bridges only, this follows from length at least three.
Otherwise apply the assertion in any of its smaller blocks.
The interior sites so obtained stay bivalent in the original
cell, since only terminals of the parts are shared.

Use the [finite groups](apex_limit.md#power-costs-at-the-actual-physical-joints)
at all interior sites, including their mark edges to the
apex. Every bivalent interior site belongs to its own group
containing a mark. All vertices of each group outside its
base have degree at least three with mark edges counted.
The groups are private except for their common apex.

First comparison. Take a parallel part with all these
groups at its interior sites and the apex. The
apex has degree at least four by the two branches, all
nonterminals have degree at least three, and each terminal
has degree at least two. If either terminal had higher
degree this physical graph would contain a dyadic cycle.
Thus both terminals have degree exactly two. Consequently
the parallel part is binary and each branch has degree
one at each terminal. This argument applies inside nested
parts as well.

For any parallel part traversed by the chosen route, call
the two terminals \(p,r\) in order of travel. The unused
branch supplies a power-cost arm at \(p\) **avoiding**
\(r\), meeting the chosen double ray only at \(p\).
Indeed retain that branch, its groups at all interior
sites, and the apex. Delete \(r\), leaving \(p\) of
degree one, the apex of degree at least two, and at most
one other site of degree below three, the former neighbor
of \(r\), which retains degree at least two.

Second comparison. If \(p\)'s sole neighbor sees the apex,
use that two-edge arm. Otherwise fuse \(p\) with the apex.
There is no loop or parallel edge, the fused degree is at
least three and all other degrees satisfy the one-defect
test. A forced dyadic cycle must open to a path from \(p\)
to the apex, since otherwise it was already a physical cycle.
This gives the arm. Interchanging \(p,r\) gives an arm at
the other end by the same proof. Both costs are powers of
two at least two. We do not assume the two arms are disjoint
inside the unused branch.

## Counting positions

Along the physical double ray place the following marks,
now meaning selected power-cost arms. Each attachment cost
is an exact physical length.

* Mark every joint between two bridges whose group contains
  an original mark, using its power-cost arm. In particular
  this includes all such joints of core degree two.
* Within a cell mark all bivalent interior sites on the chosen
  route via their groups. Also mark the left terminal of
  every traversed parallel part via its unused branch.

Distinct left terminals really are distinct because the
chosen branch in each parallel part starts and ends with
a bridge of that branch. Unused branches of traversed parts
have disjoint interiors, and the arms avoid their opposite
terminals. No group at a selected bivalent of the route
is used inside an unused branch.

In a cell of length \(d\), let \(V\) be the number of
bivalent interior sites on the chosen route and \(R\) the
number of parallel parts traversed, including the outer one.
We have
\[
                 V\ge2,\qquad d-1\le V+2R-2.
\]
Indeed every interior site which is not bivalent is a
terminal of a proper traversed parallel part. This follows
from the serial decomposition, since two consecutive bridges
meeting outside any such terminal give a bivalent. The two
outer terminals are not interior sites. Thus the count
\(V+R\) in the half-open cell satisfies
\[
                         2(V+R)\ge d+3 .
\]
In particular only the left-terminal arms are needed. There
is no overlap of selected arms even at an innermost parallel
pair.

Let \(p\) be the stationary probability of a selected mark,
\(c\) the probability of starting a cell and \(b\) the
probability of starting a bridge, in physical time. Let
\(r_0\) be the probability of a bridge start immediately
preceded by a bridge, and \(h\) the probability that this
joint receives no mark. Then
\[
          b\le c+r_0,\qquad h\le\min(r_0,q),\qquad
          2p\ge (1-b)+3c+2(r_0-h)\ge 1-q+2c .
\]
Here the cell contribution follows by summing over half-open
steps. Bridge starts preceded by a cell have probability
at most \(c\) by step stationarity. Thus \(2p>1-q\)
if \(c>0\). If \(c=0\), all steps are bridges, and
\(p=1-h\) with \(h\le q\), giving the strict inequality
unless \(q=h=1\). That last case contradicts positive
probability of a projected mark, since no center is then
visited and every physical joint with a projected mark
was included.

## The opposite inequality

Truncate the selected marks to costs at most a fixed \(C\),
with resulting probability \(p_C\). For a mark at physical
time \(i\) write its cost as \(a_i\). Define events
\(R_j,L_j\) by the existence of such a mark with
\(i+a_i=j\), respectively \(i-a_i=j\). Each contributing
index is unique. A coincidence in either projection would
give a segment of length the difference of the costs,
closing by the two private arms to twice the larger cost,
a forbidden dyadic cycle. Hence
\(\Pr(R_0)=\Pr(L_0)=p_C\) by stationarity. If \(D>C\)
is a power of two then \(R_0,L_{-2D}\) are disjoint,
since their two marks in order would close to \(2D\)
using a positive segment.

For the event \(R_0\), the transition at physical time
\(-D\) is forced whenever that position is a branch
point. Indeed fix the environment, the labels and the
prefix arriving there. Two continuations in different
directions giving this event would each reach the apex
in exactly \(D\) edges, by the segment to the contributing
mark and its arm. These approaches are disjoint except
at the branch point and apex. Each lies in its own forward
component of the incidence tree, including the finite
groups and any unused branch within a traversed or newly
entered cell. Thus their union would be a physical simple
cycle of length \(2D\). The same forced-transition argument
applies in reverse to \(L_0\) at time \(D\). Although marks
were assigned in the forward orientation, this last argument
requires only that the arm belongs to the chosen side of
the branch point. The contributing mark occurs strictly
after the branch point in the direction being tested,
and its arm is either at its group or inside one adjacent
cell off the chosen route. In the latter case that cell,
including if just traversed, belongs to the same chosen
side.

Apply the [entropy calculation](apex_line.md#forced-transitions-and-doubling)
to any finite list of powers \(D>C\). Explicitly, condition
the entire law on \(R_0\) and reveal the environment,
incoming state at the earliest listed time and successive
physical transitions up to zero. The relative entropy in
bits is at most \(\log_2(1/p_C)\) by conditioning and
projection. The chain rule, or successive conditional
likelihood ratios, charges at least one bit whenever a
listed time is a branch point, since a forced choice
originally has probability at most one half. Unlisted
and deterministic transitions give nonnegative contributions.
Therefore, writing \(Q_j\) for a branch point at time \(j\),
\[
 \sum_D\Pr(R_0\cap Q_{-D})\le p_C\log_2(1/p_C)\le1 .
\]
This is immediate if \(p_C=0\). In the reverse argument
stationarity gives
\(\sum_D\Pr(L_{-2D}\cap Q_{-D})\le1\).
For each listed \(D\) the disjoint events \(R_0,L_{-2D}\)
have total probability \(2p_C\), at most
\[
      1-q+\Pr(R_0\cap Q_{-D})+\Pr(L_{-2D}\cap Q_{-D}).
\]
Average over arbitrarily many powers, then let \(C\) increase.
This gives \(2p\le1-q\), the contradiction.

The argument concerns the case of constant turns only.
It uses physical paths through the finite cells and never
counts the spokes of an incidence star as ordinary edges.
