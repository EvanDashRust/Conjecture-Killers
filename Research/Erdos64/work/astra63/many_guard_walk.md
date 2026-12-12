# A stationary double ray through nominated sides of finite patches

Let \((B,o)\) be a unimodular random rooted connected locally
finite simple graph with finite expected degree. Include in
the law an invariant family of pairwise vertex-disjoint finite
connected patches, each of order at most \(H\). For each
patch \(P\), suppose \(B-V(P)\) has at least three infinite
components, called its infinite sides, and nominate an
unordered pair of distinct infinite sides equivariantly.
Assume that the family is nonempty with positive probability.
Condition on nonemptiness throughout.

**Lemma.** Contract each patch to one vertex, keeping every
other vertex separate. In the resulting decorated quotient
there is a stationary reversible law on oriented simple
double rays. At time zero there is positive probability of
visiting a patch from one nominated side and leaving into
the other. Such visits have positive limiting frequency
almost surely. One may prescribe a particular physical
edge into each nominated side, by an equivariant choice,
and require those two edges at the counted visits.

The path uses actual quotient adjacencies. Keeping the
individual physical links and taking a simple internal
passage in each patch gives a physical simple double ray.
The physical cost per quotient step is at most \(H\).
The law before switching to this quotient clock also has
finite mean physical cost per step. No dyadic hypothesis
or finite comparison is used.

## The quotient and its branches

Use the minimum of independent continuous vertex labels to
select one representative in each patch, and let each
remaining vertex represent itself. Retain the labels with
the environment to distinguish the vertices. Let \(Q\) be the simple quotient, dropping
loops and treating all edges between a pair of parts as a
single adjacency. Record the full connected graph of each
part, all original edges between adjacent parts and their
actual endpoints. Use the law conditional on \(o\) being a
representative, rooting \(Q\) at its part. This event has
probability at least \(1/H\). The resulting law is unimodular
by applying any quotient transport between representatives
in the original law. Its expected degree is finite. Indeed
let each original vertex send to its representative its number
of incident physical edges crossing to other parts. This has
finite mean and bounds the quotient degree at each receiving
representative.

For the vertex \(x\) of \(Q\) corresponding to \(P\), the
components of \(Q-x\) are precisely the contractions of the
components of \(B-V(P)\). Connectedness of other patches
prevents crossing between those components, and finiteness of
the parts preserves infinitude of a component. Keep the two
nominations at \(x\), including any prescribed physical links.

Form the incidence tree \(T\) of \(Q\), with each maximal
2-connected block represented by its center joined to all its
corners, and each bridge left as an ordinary edge. Blocks may
be infinite. Use the [incidence and visibility arguments](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction)
under this quotient law. In particular \(Q\) cannot have
a unique infinite block. On that invariant event all components
off it would be finite by sending unit mass from each outside
vertex to its sole attachment. Deleting any one vertex would
then leave only one infinite component, since the block stays
connected on deleting any of its vertices and the attachments
at a vertex are finite in number. This contradicts existence
of a patch.

Thus either every center has finite degree or there are at
least two infinite blocks. In the latter case each infinite
center has infinitely many live corners, meaning neighbors
on infinite sides of that center in \(T\), by the nearest-live
transport. Let \(K\) be the subtree on vertices with at least
two infinite sides in \(T\). For a quotient vertex \(x\),
the components of \(T-x\) correspond to those of \(Q-x\),
since each incident block stays connected after deletion of
\(x\). The correspondence preserves infinitude. Hence all
patch vertices belong to \(K\), each having at least three
infinite sides. In both cases \(K\) is connected and has
minimum degree two. Indeed paths between its vertices stay
in it. A neighbor toward an infinite side is either an
infinite center, already in \(K\), or has finite degree
and another infinite side besides the direction back.
Consequently \(k(x)=\deg_K(x)\) at a quotient vertex in
\(K\) counts exactly the infinite sides of \(Q-x\). Put
\(k(x)=0\) outside \(K\).

## The stationary law before expansion

Use [the finite-mean kernels](infinite_recurrence.md#reversible-finite-mean-kernels)
on the live corners of the core blocks, including finite
blocks. If all blocks are finite the tour kernel alone
suffices. The proof uses only unimodularity and finite
expected degree in \(Q\). Each matrix \(P_C\) at a center
\(C\) is symmetric, stochastic, positive on distinct live
corners and zero on the diagonal. In particular
\[
 \mathbb E_Q\sum_{C:\,o_Q\in L_C}
     \sum_{y\in L_C}P_C(o_Q,y)d_C(o_Q,y)<\infty,
\]
where \(o_Q\) is the quotient root, \(L_C\) denotes the
live corners, and \(d_C\) denotes intrinsic block distance
in quotient edges.

A turn out of a quotient vertex \(x\) of \(K\) either follows
a core bridge, with weight \(p(x,y)=1\), or crosses a core
block \(C\) to another live corner \(y\), with weight
\(p(x,y)=P_C(x,y)\). Use zero otherwise. Give the starting
oriented turn the law
\[
    \mathbb E_* f(Q,V_0,V_1)
       =\frac{1}{\lambda}\mathbb E_Q
             \sum_y p(o_Q,y)f(Q,o_Q,y),
        \qquad \lambda=\mathbb E_Q k(o_Q).
\]
The normalizing constant is finite, and positive by visibility
of the patch vertices. At each arrival choose uniformly among
the other \(k(x)-1\) infinite sides and take the next exit
using the same weights within that side. By [symmetry and mass
transport](infinite_recurrence.md#the-stationary-law-on-physical-turns)
this gives a stationary reversible two-sided walk. Including
the centers it crosses, it is a double ray in the tree \(K\).

At each turn in a block, sample an actual simple quotient
path from entrance to exit. Use a law with full support and
bounded mean excess over the distance. For example sample
\(j\ge0\) with probability \(2^{-j-1}\). If paths of length
\(d_C(x,y)+j\) exist choose uniformly among them, otherwise
choose uniformly among the shortest. These are finite sets
by local finiteness. Use the bridge itself at a bridge turn.
On each quotient edge of the chosen path sample uniformly
one original physical link over it. Make these decorations
conditionally independent given the turns, and retain them
in the state of each turn. The decorated process remains
stationary and reversible since the choices are symmetric
under reversal. Its mean length in quotient edges per
turn is finite by the displayed kernel bound and the
finite mean of \(j\).

Concatenating these quotient paths gives a simple double
ray in \(Q\). Along the incidence double ray two consecutive
turns share only the connecting corner and nonconsecutive
ones share no vertices, by the tree property. This applies
even to paths using other live corners internally.

## Positive probability and frequency

Conditional on the environment rooted at a patch vertex
\(x\) as the current turn start, the incoming and outgoing sides are a uniform ordered pair
of different infinite sides by reversibility and the
transition rule. The nominated pair therefore has conditional
probability \(2/(k(x)(k(x)-1))\). The two chosen sides
remain the sides of the actual entering and leaving quotient
edges after path expansion.

If particular physical links are prescribed, they still
have positive conditional probability. Indeed, for an
incident block \(C\) containing the prescribed adjacency
\(xu\), a path out of \(x\) to any chosen different live
corner \(y\) can start with \(xu\). Follow it by a simple
\(u,y\) path in \(C-x\), possibly trivial. For arrival
reverse this argument. The turn path law has full support
and the specified physical edge has positive probability
among the links over the adjacency. At bridges only this
last choice is needed. Since the turn root has positive
probability of being a patch, the event of a successful
passage at a turn boundary has positive probability.

In fact this event has positive limiting frequency in
almost every realization of the stationary walk. We include
the argument to avoid an ergodicity assumption. Let \(A\)
be the event of no successful passage at any turn boundary.
It is invariant under shift and reversal. By recurrence
in both directions it is almost surely determined by
either half of the walk alone, since any success recurs
in both directions. Given the entire environment and the
present decorated oriented turn, past and future are
conditionally independent. Thus the conditional probability
of \(A\) equals its square and agrees almost surely with
the indicator. This value agrees on successive turns
by stationarity and on reversed turns by reversibility.

The agreement extends from a typical initial turn to every
turn in that realization, with every allowed finite path
and link choice. Indeed any finite word of transitions
and reversals preserves the initial marginal, and each
particular admissible sequence has positive probability
given its starting state. These operations reach every
oriented core turn by connectivity. To switch at one end
to a turn in the same block, one can first take a turn
on a different side and reverse it. This also permits
resampling any path and link choices. If the common value
were one, a successful passage would have zero probability
at every reachable transition, contrary to the choices
at any one patch. Hence \(A\) is null. By the pointwise
ergodic theorem, on the invariant event of zero limiting
frequency the success indicator has integral zero and thus
there is almost surely no success anywhere on that event.
This proves the assertion.

## Quotient and physical clocks

Let \(\ell_t\) be the number of quotient edges of turn \(t\).
For the stationary quotient law, bias the decorated turn
law by \(\ell_0/\mathbb E_*\ell_0\) and choose the root
uniformly among the \(\ell_0\) successive quotient positions
of that turn, including its start and excluding its end.
Equivalently for any bounded observable on the concatenated
ray average its sum over the positions of this half-open
interval and divide by \(\mathbb E_*\ell_0\). Shifting by
one quotient step cancels the endpoint terms by stationarity
of the turn law. Reversal replaces the half-open convention
by the other one, giving the same average by the same
cancellation. This yields a stationary reversible simple
double ray in \(Q\) with the full original adjacency data.
The probability of success at a turn boundary at quotient
time zero equals its turn probability divided by
\(\mathbb E_*\ell_0\). The limiting frequency per quotient
step is positive as well, since the ratio of total
quotient duration to number of turns has an almost surely
finite positive limit by the ergodic theorem. Biasing by
the positive finite duration preserves this almost-sure
assertion.

Finally, at each visited quotient vertex join its actual
entering and leaving sockets inside the corresponding part
by any simple internal path, trivial at coincident sockets.
These choices are independent in the sense of physical
compatibility, since distinct quotient vertices have disjoint
parts. One may retain the freedom to choose a passage later,
or choose uniformly among all such paths independently
given the ray and links. The latter law is stationary and
reversible on the quotient clock. Each internal passage
together with the next physical link costs between one
and \(H\) edges. Thus the physical mean cost is also finite
on the turn clock, bounded by \(H\mathbb E_*\ell_0\).
The resulting physical path is simple in both directions.
At a nominated passage the two tails lie in the indicated
components of \(B-V(P)\), since the quotient ray never
returns to the contracted patch.
