# Several scales on the same physical edge

All graphs in the finite results are simple and undirected.
Use [the witness convention](vertex_rank.md), including the
one-defect minimum \(N\) and the same operations at a common
vertex. Dyadics are powers of two at least four, and all
cycles below are simple.

**Theorem.** Fix integers \(m\ge1\) and \(L\ge3\). There are
\(a>0\) and \(b<\infty\) such that the following holds
in a 2-connected dyadic-free graph \(G\) of order \(n>b+1\)
with at most \(an\) bivalents. One of these families has at
least \(an\) vertex-disjoint members of order at most \(b\).

1. Unions of \(m\) cycles through a common edge, with
   lengths \(l_1\ge L,\ l_{j+1}\ge L l_j\).
2. 2-connected subgraphs with exactly two contacts, all
   other degrees at least three inside, failing the
   [path test](rank_packing.md) between the contacts.
3. The connected subgraphs giving a witness by the
   [single-vertex operation](vertex_rank.md).

In particular a graph attaining finite \(N\), if sufficiently
large in terms of \(m,L\), must have the first packing.
The other two alternatives would give a smaller witness,
using the [computer-assisted comparison](two_link_sites.md#the-density-bound-on-each-cycle)
for family 2. The first family has rank at least \(m\)
in each member, as each new cycle has more edges than
all the preceding cycles together. The union is 2-connected
because of the common edge. It is possible to prescribe
any fixed rate of growth in the successive lower bounds,
as long as the next lower bound is finite given the previous
lengths. There is **no upper bound on the ratios** in this
assertion independent of the output size bound.

## Infinite blocks in the limit

The following suffices and will be proved without the
computer-assisted path test implication. Let \(G_i\) be
a sequence as in the theorem with orders tending to infinity,
\(o(n)\) bivalents, and sets of \(o(n)\) vertices meeting
all members of families 2 and 3 up to an order tending to
infinity. Start with *any* additional set \(X_i\) of
\(o(n)\) vertices. Pass to a subsequence, enlarge \(X_i\)
to \(Y_i\) by the slowly growing degree threshold, and
form a marked uniform-root limit of \(G_i-Y_i\) as in
[the core construction](apex_limit.md#choosing-the-thresholds).

**Claim.** The limiting component has positive probability
of containing an infinite 2-connected subgraph.

Indeed, the tightness, mark packing, apex exclusion and
unimodularity in the construction do not use the rank
bound or positive density of marks. Suppose, contrary to
the claim, that the blocks are almost surely finite. By
the family 3 hitting condition all local comparisons in
[the vertex theorem](vertex_rank.md#the-reduction-to-an-infinite-core)
hold. Hence the unbounded finite-block conclusion there
gives zero mark probability. The sum of original degrees
at \(Y_i\) is therefore \(o(n)\). Otherwise the packing
argument, on a further subsequence, gives positive mark
probability. It follows that original degrees are uniformly
integrable by their uniform integrability off \(Y_i\).
In particular any fixed-radius neighborhood of \(Y_i\)
in \(G_i\) has size \(o(n)\). We now have local convergence
of the original unmarked graphs to the same physical
limit, of minimum degree at least three and finite blocks.
We will contradict this by an incidence decomposition.

## Cutting off the merging process

For \(3\le B\le S\) let \(P_{B,S}\) be the event that
the root belongs to a 2-connected subgraph of order
between \(B\) and \(S\). This is a bounded-radius event.
The expectations of root degree times its indicator
converge for fixed \(B,S\) by uniform integrability.
In the limit
\[
      \tau_B=\mathbb E\big[\deg(o)\,
            {\bf1}_{\bigcup_{S\ge B}P_{B,S}}\big]\to0 .
\]
Indeed only finitely many blocks meet a vertex of finite
degree, and each is finite. Any 2-connected subgraph
containing the vertex lies in a block, since unions
along an edge preserve 2-connectivity, even for
increasing unions.

Take an integer cutoff \(A=A_i\to\infty\) so slowly
that the expectations in the finite graphs for
\(3\le B\le S\le A^2\) all differ from their limits by
\(o(1)\), uniformly. Begin with ordinary edges and
[merge every incidence cycle](rank_packing.md#merging-and-then-breaking-up-the-large-pieces)
of length below \(A\), one at a time while such a cycle
exists. If a new piece would have order greater than
\(A\), **delete all its edges** instead and continue.
Keep all physical vertices. Each proposed piece is
2-connected as in that proof, and has order at most
\(A^2\) since every old part has order at most \(A\).
Thus the deleted edges number \(u=o(n)\) by the estimate
for \(P_{A,A^2}\). The remaining partition has incidence
girth at least \(A\), and for every fixed \(B\ge3\)
\[
  \limsup_i n^{-1}\!\!\!
        \sum_{\substack{P\text{ retained piece}\\ |V(P)|\ge B}}
              2|E(P)|\le \tau_B .                         \tag{1}
\]
Indeed each incidence counted uses a distinct physical
edge end at a vertex satisfying \(P_{B,A^2}\). Thus any
\(o(n)\) pieces have a total of \(o(n)\) edges and corners,
by separating bounded orders from larger ones.

## Counting branches and traversals

Let \(v\) count vertices of degree at least three in
the incidence graph after removing joints private to
one piece. We have \(v=o(n)\). Otherwise pass to
\(v\ge2\rho n\) for some fixed \(\rho>0\). Use the
[bounded-degree finish](bounded_edge_finish.md) with
tolerance \(\delta=\rho\gamma/8\), independent of
maximum degree **and piece order**. By (1), delete
every piece of order above some fixed \(B\) with
arbitrarily small linear loss in physical edges.
Then delete all remaining ordinary edges and whole
pieces touching vertices above a sufficiently large
fixed degree bound, again at arbitrarily small linear
loss by uniform integrability and fixed \(B\).

Each lost edge affects at most two physical degrees and
the total loss of incidence edges is at most twice the
number of lost edges, including whole-piece deletions.
A joint made private can remove just one more contact.
Also, a surviving piece with fewer than two contacts
must have a private vertex touched by some deletion,
by 2-connectivity of \(G_i\) and order greater than \(B\)
of the host. Each such private vertex pays only once.
Thus at least \(\rho n\) branches survive with the two
defect counts below \(\delta n\) by making the losses
small enough. Girth still tends to infinity, contradicting
the bounded-degree finish.

Return to the partition before these last two deletions.
Call a piece eligible when it has exactly two contacts,
and its private vertices all have degree at least three
and were untouched by the \(u\) deletions. Other pieces
number \(o(n)\), by the branch and defect counts and
the private-vertex charge. Hence they have \(o(n)\)
edges in total. Write \(h\) for the number of eligible
pieces and \(e\) for the number of ordinary edges.
Then \(e\le h+o(n)\). Indeed apart from branching joints
and deficient physical vertices, an ordinary endpoint
has just one ordinary edge and must be a contact of a
piece. The exceptions cost \(o(n)\) incidences by
uniform integrability. Counting both ends gives the
bound. Thus \(h\ge\kappa n\) eventually for some
\(\kappa>0\), since \(o(n)\) pieces have \(o(n)\)
edges and the original edge count is at least \(n\).

Fix \(B\) so large that pieces larger than \(B\) use
at most \(\kappa n/10\) edges eventually. Among eligible
pieces of order at most \(B\), discard those meeting
the family 2 hitting set. They number \(o(n)\) by
uniform integrability and have bounded size. Each of
the \(h'\) remaining pieces passes the required path
test since its contacts are unchanged in \(G_i\).
There are at most \(w\le h+\kappa n/10+o(n)\) edges
of \(G_i\) outside the remaining pieces, and
\(h'\ge h-\kappa n/10-o(n)\).

Apply [physical parity](rank_packing.md#branching-and-physical-parity)
with these \(h'\) pieces. Here is the additive error
check. On each simple cycle traversing \(j>0\) such
pieces, the number of outside edges is at least
\(2j-4B^3\) by the independent path interval in that
proof. In any edge-disjoint cycle decomposition at most
\(u\) traversing cycles use deletions. All others have
physical length at least \(A/2\) by compressing each
maximal run inside any retained piece to two spokes.
Thus their number too is \(o(n)\). A uniform even
edge set in \(G_i\) selects each edge with probability
one half and traverses each tested piece with probability
at least one half by the contact parity toggle.
Consequently
\[
                         w/2\ge h'-o(n),
\]
contradicting the two estimates and \(h\ge\kappa n\).
This proves the claim about infinite blocks.

## Extracting the finite witnesses

If the theorem fails, use bounds \(b=i\), \(a=i^{-3}\)
and take the vertex unions of maximal packings of each
of the three families. These are hitting sets of order
\(o(n)\). Apply the claim with \(X_i\) the first hitting
set. Thus with positive probability the component of
the limiting root contains an infinite locally finite
2-connected block.

In such a block **each edge** lies on arbitrarily long
cycles. Subdivide it once, and join the new vertex to
an arbitrarily distant vertex by two internally disjoint
paths. To see that the finite version of Menger suffices,
start with a path and, for each internal vertex, add one
finite path avoiding it, possible by 2-connectivity.
The resulting finite union has no one-vertex separator
between the ends. The two paths supplied there give a
cycle using the subdivided edge. Undo the subdivision.
Local finiteness supplies vertices at unbounded distance.

Successively choose the \(m\) cycles as required.
Their finite union lies in some ball of finite radius
about the root. By countable union some fixed radius
and order bound work with positive probability. This
is impossible by local convergence since after deleting
\(Y_i\supseteq X_i\) even a single such bounded union
is excluded eventually. This proves the theorem.
