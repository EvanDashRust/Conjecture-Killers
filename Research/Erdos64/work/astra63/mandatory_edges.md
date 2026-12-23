# A determinant obstruction for the ordered incidence problem

This is a finite partial result about the last test in
[ordered incidences](mesh_incidence.md), independent of the
ineffective size hypotheses leading to that test.

Let F be a finite simple graph with a Hamilton cycle C, and E
a nonempty set of mandatory edges of C. Suppose C is the **only
simple cycle** containing all of E. The word "only" includes
cycles on proper subsets of the vertices. Remove E to get F₀.
Initially color the vertices incident to E. Then the following
zero forcing rule colors every vertex of F₀.

    A colored vertex with a unique uncolored neighbor colors
    that neighbor.

There is a one-end refinement. Fix any mandatory edge st. Leave
s initially uncolored unless another mandatory edge requires it,
and do not allow s to perform a force. Again every site is
eventually colored if E is a matching. The matching version is
enough below.

## Proof

Work over the field of two elements. Put unit symmetric weights
on all ordinary edges and variables z_e on the mandatory edges
except st, also symmetrically. For st keep only the entry from
s to t, with its own variable. Put arbitrary constants on the
diagonal. The coefficient of the product of all mandatory
variables in the determinant is one. Indeed the directed cycle
in a contributing permutation through st must contain every
other mandatory edge after parity cancellation. A different
permutation cycle of length at least three carrying a mandatory
edge can be reversed, choosing the first such cycle in any
fixed edge order. It pairs terms of equal weight. A two-cycle
using a mandatory edge would use its variable twice. Therefore
a surviving term must use the entire specified C, oriented
through st, with no remaining vertices. Its contribution is one.
This also proves the assertion if F has additional edges with
arbitrary symmetric weights, provided the weights on C stay one
off E.

Equivalently remove row s and column t, and extract the product
for E minus st from the resulting determinant. If zero forcing
stalls, take the indicator vector of the uncolored sites as a
column vector, omitting t. Its support avoids all endpoints of
the remaining mandatory edges. A colored vertex different from s
has zero or at least two uncolored neighbors. At each such row
choose nonzero weights on edges into the uncolored set summing
to zero. To allow an odd number ≥3, work in the field of four
elements, where the three nonzero elements sum to zero, using
pairs of ones for any excess. A crossing edge has just one
colored endpoint so these symmetric choices are consistent.
Other ordinary edges get weight one. Choose diagonal entries
at uncolored sites to make the row sums against that vector
zero. The vector then kills the minor for **all** z, contradicting
the nonzero coefficient (now the product of the nonzero weights
of ordinary edges of C). This argument proves the original rule
as well, without changing the initial colors. For the refinement
the column of s is available, the row is omitted and t remains
colored. All these statements concern a formal polynomial
identity over the enlarged field.

## Ordered incidences

Take a nonempty simple graph with a cyclic vertex order and
linear orders on the incidence lists, minimum degree at least
three. Replace each vertex by a path through its list, join the
end of each list to the start of the next by a mandatory edge,
and add a matching between the two occurrences of each edge.
A possible duplication of a mandatory edge can be avoided by
subdividing **each mandatory edge once** and requiring both
edges of the subdivision. Alternatively for the following
binary test use distinct variables for parallel edges. Their
coefficients are justified directly below.

If the ordered incidence exclusion holds, the spine cycle is
the only cycle using all mandatory edges. Indeed a different
such cycle leaves each list by an even number of selected
matching edges, as both boundary edges are retained. Along the
list it must omit exactly the intervals from the first selected
tip to the second, the third to the fourth, and so on. This
gives precisely the connected test in the incidence problem.
Conversely the test lifts to an actual simple cycle.

Call an edge double extreme if it is first or last at both
ends. **At least two double extremes are necessary** for the
exclusion, also in every subgraph of minimum degree three with
its inherited orders. Otherwise give all ordinary edges unit
weight, and initially color the two extreme positions on each
list. With no double extreme, every colored site has both its
inward neighbor and its matching neighbor uncolored, so no
force starts. With just one, leave one tip s of this edge
uncolored and omit its row, using its incident mandatory edge
as st. All colored sites still have their inward neighbor and
matching neighbor uncolored. If the one double extreme itself
parallels the mandatory st, the matched tip t has s as an
ordinary uncolored neighbor. In this case take the matrix with
the ordinary symmetric entries added to the mandatory entries
before taking the minor. After removing row s and column t,
the ordinary entry from t to s is retained. A two-cycle using
a mandatory edge and a distinct parallel ordinary edge cannot
contribute a surviving term. If it avoids st but uses another
mandatory variable once, the two orientations cancel in the
determinant. If it uses st, all other mandatory edges would
need to occur elsewhere and cancel. There are at least three
distinct mandatory edges. Thus the nonzero coefficient argument
applies directly. In this stalled instance the binary field
already suffices.

The exclusion is hereditary by deleting unused lists and unused
edges. Therefore any ordered subgraph of minimum degree at least
three with at most one double extreme supplies an allowable
rerouting. This does not give an average degree bound. Ordering
all incident edges by the same global list always supplies both
a first and a last double extreme on every nontrivial restriction.
The determinant test alone leaves that obstruction.

## A separate parity rule for choices at hubs

Here is another exact finite statement useful for routing segments.
Let h≥2 hubs be distinct, with h−1 required disjoint segments,
each with two ends. Each end has a choice of **two different**
hubs. A solution assigns every end to one of its choices, using
each segment once and all hubs in a single path between prescribed
first and last hubs, with degree two at all other hubs.

The number of solutions is even. Give every segment a direction.
Count bijections of its initial ends to all hubs except the last,
and independently of its final ends to all hubs except the first.
The directed assignments produce the required directed path
plus possibly disjoint cycles. Summing over directions, assignments
with cycles contribute evenly, since each extra component can be
oriented in two ways, including a loop on a segment with distinct
ends. Connected assignments contribute once. For fixed directions
the parity of the first bijection count is a determinant of a
binary incidence matrix with one hub row deleted. Each segment
column has ones at the two options for its initial end before
deletion. The parity is independent of the deleted row, since
the rows sum to zero. By multilinearity, replacing a retained row by
the missing row preserves the determinant, even if zero. The same holds
for the final ends. Reversing all segment directions exchanges
the two matrices, up to the choices of deleted rows. Equal
products cancel in pairs, proving the rule.

In particular a known connected routing with these precise
two-choice hypotheses has a second routing. Physical realization
requires the chosen accesses to avoid the other segments, hubs
and each other internally. This does not supply such accesses
or impose a cost or parity on the second routing.

## Reduction to one global edge order

In fact, for the question of a **bounded average degree** in the
bipartite incidence obstruction, it is enough to treat just two
forms of the local edge orders. In the first they are all
restrictions of one global edge order. In the second they are
restrictions on one bipartition class and in reverse on the other.
The original cyclic vertex order remains arbitrary.

To see this, peel a purported obstruction. Delete any vertex of
degree at most two and its remaining edges if possible. If not,
delete a double extreme edge. All restrictions are still obstructions,
so the process ends. At most twice the original order many edges
are lost to vertex deletions. Classify each edge deleted singly
by first or last at each of its two ends in the designated
bipartition at deletion. Keep a largest class. Its deletion
order induces precisely the specified local order or its reverse
at every vertex, with a fixed choice on each side. Reverse the
global list if needed. From v vertices and e edges this retains
at least (e−2v)/4 edges. Thus unbounded average degree survives.
An unbounded-degree argument still has to deal with the two
global-order cases.

The reduction does not follow directly from the recent
[cycle-through-a-matching preprint](https://arxiv.org/abs/2612.20768v1).
Its connectivity parameter is the matching size and it seeks
existence. The graph here already has the prescribed spanning
cycle, has degree at most three apart from the harmless
subdivision convention, and requires a *second* cycle even
for an arbitrarily large prescribed matching.

## Checks

Run `python3 mandatory_edges_check.py` with the Python standard
library. The K₄ loop compares physical depth-first enumeration
with the incidence test on all 1,296 orders. The few-extreme loop
checks all 256 instances via cycle-space enumeration, eight also
by physical search. The hub loop checks 746 small instances.
These checks do not test the general zero-forcing theorem directly.
The proofs received a separate mathematical reading.
