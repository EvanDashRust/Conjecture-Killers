# A multiplicative margin for ordinary two-terminal detours

**Written theorem, with the proof dependencies below.** Let N
be the [one-defect minimum](terminal_comparison.md), possibly
infinite. There is an absolute \(\epsilon>0\) such that every
connected, finite, simple, dyadic-free graph of order less than
N with two distinct terminals of degree at least two and all
other degrees at least three satisfies
\[
                         b\ge (2+\epsilon)d .
\]
Here d is the least number of edges of a terminal path and b
the maximum for a simple terminal path. There is no upper
degree bound and no connectivity hypothesis on a completion.
A dyadic means a **simple** cycle of length \(2^j,\ j\ge2\).
The proof uses previous computer-assisted results. The new
steps are written mathematical arguments. See the restart
note for review status.

The order qualifier matters. This does not prove that N is
infinite. In fact if N is finite the conclusion follows from
the additive three-edge estimate by taking \(\epsilon=3/N\).
The substantive assertion excludes ratios approaching two
along unbounded tests, even when arbitrary one-defect
comparisons succeed. The proof gives no numerical cutoff
for a least counterexample to Erdős 64.

## Dependencies and the two failures to exclude

Call a 2-connected graph in this class a block. Each terminal
has degree **two** by the order test. All nonterminal degrees
are at least three. We allow connected graphs of the same
degree pattern as full poles. The inputs used below are:

* [Additive three-edge estimate](full_third.md),
  [one spare](spare_detour.md), [one unit](spare_unit.md),
  [site deficit](site_deficit.md), [weighted crossings](weighted_crossing.md).
* [Disjoint steps](geodesic_poles.md), including their
  three-contact equality estimate, and [the transport bound
  (B)](pole_transport.md) with its integer errors. These give
  control of the part of the separator chain outside the
  ordinary private transits.
* [Bounded additive excess](bounded_slack.md), which rules out
  growing blocks with \(b-2d=O(1)\). Its proof uses (B).
* [Factorization of the two turns](gauge_turn.md), a second
  consequence of (B). This will control passages in a split
  with long connecting routes.
* [Scale selection](scale_selection.md) and [stationary
  cancellation](binary_stationary.md), using the slightly
  more general data specified there. The stationary theorem
  does not presuppose a detour margin above two.

It suffices to prove the theorem for blocks. In a full pole,
every branch off the terminal chain would have only its
attachment possibly deficient, contrary to N after stripping
it if it is a leaf. Each nonbridge block of the chain has
bivalent ends by N. With k such blocks there are at most
\(k-1\) bridges. Both extrema add across the chain. Failure of
a uniform margin in the full class would give a sequence
with \(d\to\infty,\ b-2d=o(d)\) by the additive theorem.
Since each block contributes at least three to \(b-2d\) and
each bridge minus one, \(k=o(d)\). The block distances sum
to \(d-o(d)\) and their excesses sum to \(o(d)\), forcing
a contrary sequence of blocks. In particular the bounded
additive exclusion for blocks also excludes full poles of
bounded additive excess and unbounded maximum.

Suppose there is such a sequence of blocks with ratio tending
to two. Then N is infinite. Use the bounded additive exclusion
and the second case of scale selection with \(T_0=2.95\).
Write B for the selected root maximum and
\(\lambda=2+\delta\to2\) with \(\delta>0\). Its adjusted
excess \(b-\lambda d\) is \(T_0\). Every block with maximum
at most B has adjusted excess at least \(T_0\). Every
sequence of such blocks with growing maximum and bounded
adjusted excess has maximum \((1+o(1))B\).

## A single pair of growing transits

Consider **any** such sequence of blocks with growing maximum
and bounded adjusted excess, passing to subsequences freely.
Write \(d,b\) for its own lengths and \(w=b-\lambda d\).
Use the decomposition of [Section 1](bounded_slack.md#1-decomposing-into-pairs)
with the changes below. An ordinary private transit is either
a bare edge or a chain of full nonbridge blocks and single
bridges, with up to two leaf leads. It can occur in an
actual terminal passage. All its nonbridge blocks have
maximum at most B. Write m and M for its extrema. With k
nonbridge blocks of adjusted excesses \(w_i\),
\[
     M-\lambda m+1\ge\sum_{i=1}^k(w_i-1-\delta)-\delta.
                                                               \tag{1}
\]
Indeed at most \(k+1\) bridges intervene. The lower bound
is positive and grows linearly in k for \(k\ge1\), and a
bare edge has value \(-\delta\).

If deletion of the terminals disconnects the block, the
two transits from one terminal to the other have minima
at least d and maxima at most b, which suffices. In the
disjoint-mark case of the pruned core the [end calculation
after (B)](pole_transport.md) applies using (1). For clarity,
that calculation works for every bounded w here. The
small-error term is \(-\delta\sum(A+D)\) and the bare
transits cost at worst \(-\delta\) each, where A,D are
the matching and moving costs of the steps. Their combined
loss is bounded by \(\delta(L+4)\) in the notation of (B).
The bound for L by a constant times one plus the nonbare
count and the total nonnegative errors absorbs this for
all sufficiently late indices. We do not use the special
count of four pieces in the minimal case. Thus there are
boundedly many steps and private transits, each transit
has bounded adjusted excess, all local step maxima are
bounded, and the two minima in a pair differ by \(O(1)\).
These are sequence bounds, not uniform over all descendants.

For common marks let \(m_i,M_i\) denote arm extrema and
\(\sigma_i=M_i-\lambda m_i+1\). A path of h edges between
opposite marks i and j satisfies
\[
 z_{ij}\le h\le \lambda z_{ij}+w+2-\sigma_i-\sigma_j,
 \qquad z_{ij}=d-m_i-m_j .                                     \tag{2}
\]
All z values are bounded below since all surpluses are
bounded below. A diagonal z lies between a bounded negative
quantity and zero. With just one common mark x, use i,j
for the other marks, \(p=z_{ix},r=z_{xj},m=z_{ij}\).
Then \(m=p+r-z_{xx}\). The two routes in orders x,i,j and
x,j,i of the [common mark argument](critical_common.md)
have total length at most \(\lambda m+O(1)\) by applying (2)
to their ends. Their final legs have total at least \(2m\)
and their initial legs at least \(p+r=m-O(1)\). Hence m and
all z values are bounded. With two common marks x,y the
same conclusion follows from
\(z_{xy}+z_{yx}=z_{xx}+z_{yy}\). Thus (2) bounds the
surpluses and all core passage prices, allowing coincident
marks, and gives bounded differences of the two arm minima
on each side.

This proves the same conclusions in all cases. Select a
subsequence fixing the bounded counts and which individual
maxima diverge, bounding the others. Since d diverges, some
private transit must grow. Its mate also grows by the bounds
on adjusted excesses and minimum differences. By (1) each
growing transit contains a growing block of bounded adjusted
excess. Picking **either** member of every growing pair, the
passages in all chosen blocks extend independently to one
simple terminal path by the connectivity and ordering in
[the decomposition](bounded_slack.md#1-decomposing-into-pairs).
In particular the sum of their maxima is at most B. Since
each growing block has maximum \((1+o(1))B\), there is just
one growing pair and **one growing block in each member**.

## The split and its prices

Use the normalization of [Section 3](bounded_slack.md#3-one-divergent-pair-including-possible-shared-vertices)
at this pair. Strip any leading and trailing leaf
edges, leaving two disjoint full poles \(Y_i\), each a chain
with a unique growing block \(X_i\). The two remaining sides
S,T at the parent terminals s,t are connected. Each join
of S to a \(Y_i\) is a shared vertex (\(\alpha_i=0\)) or a
single edge (\(\alpha_i=1\)), and similarly at T. Move
a shared vertex of side degree one entirely into its
pole and use that last edge as the join. The two contacts
x,y in S can coincide, including at s. At a repeated contact
at most one join can be shared. The incidences are precisely
the ones in Section 3. In particular the zero join is never
at s, and the sides have no other edges to the pair or to
one another.

For each i, let \(A_i\) be the sumset consisting of

* the two menus of simple connectors from the parent terminals
  to the respective contacts, including the two join lengths,
  and
* the menus of every block and single bridge in \(Y_i\)
  other than \(X_i\).

A connector between equal endpoints is trivial before the
join. All choices on traversing \(X_i\) lift, **independently**
of all these choices, with the indicated added price. Each
route uses a single chain of pieces with consecutive
pieces meeting only at the gluing sites. Another contact on
the same side may lie on a connector but is not used again.
Let \(C\) consist of the corresponding sums for both \(Y_i\)
together using the two x-to-y paths on the sides instead of
terminal connectors, and all the joins. Each such closure
works with arbitrary sibling paths, by the same argument
going around the two sides. In particular a repeated host
costs zero and is visited only once.

All these added prices are bounded along our subsequence.
This follows for minima from the decomposition and for
maxima by lifting the growing block, using bounded adjusted
excesses for the parent and for that block. Indeed
\(b-\lambda d\ge b(X_i)-\lambda d(X_i)+\max A_i-\lambda\min A_i\).
A contact-to-contact path on a side costs at most the sum of
the two connector maxima before adding the joins, by reaching
it from the side terminal at first contact. Thus \(\max C\)
is at most twice the split width \(H=\max_i\max A_i\).

For a move from parent X to \(X_i\) write
\[
                 e_i=\max A_i-2\min A_i+2.
\]
This is the sum of the two side charges
\(c_i(S)=M_i(S)-2m_i(S)+1\), using connector extrema
**including** the join, and the sum of \(b-2d\) over the
remaining blocks and bridges of \(Y_i\). These side charges
are nonnegative and \(m_i(S)\ge1\) by Section 3. Each
nonbridge contributes at least three, each bridge minus
one, and there are at most as many bridges as remaining
nonbridges. Thus \(e_i\ge0\), controlling all the individual
charges and the counts of remaining blocks.

## Factoring a connector through ordinary poles

We need the following uniform rule. In each \(A_i\) there is
a translate \(c+G\) of a sum of menus of ordinary full poles,
each translated by one, with
\[
                         |c|=O(1+e_1+e_2).                     \tag{3}
\]
The empty sum is allowed. Moreover if both e values are
bounded, H is bounded in terms of that bound alone.

Each remaining block of \(Y_i\) works directly, using a
correction of minus one per pole and adding the actual
bridges. Each nonbridge maximum is bounded for bounded e
by the bounded additive exclusion. For singleton sides or
repeated contacts the connector is trivial or comes from
a full pole with at most one additional leaf edge, besides
its join, as verified in Section 3. Again (3) and the width
bound follow. We check the three-distinct case carefully.

Use the incidence tree of vertices and blocks of S, bridges
included, and the minimal subtree connecting s,x,y. Every
block is represented. Otherwise a branch at a vertex with
no named vertex beyond it would have only that attachment
possibly low. If the attachment is a leaf, strip it to get
at most one bivalent. If its degree is at least two use the
branch as is. Both contradict N. This also shows that every
internal vertex of a chain block off the route in the tree
has full degree within that block.

The median of the three vertices in the tree is either
a vertex (possibly a contact), or a nonbridge block J
having three different incident vertices a,u,v toward
s,x,y respectively. In the first case there are three
chains from the median to the marked vertices, some possibly
trivial. In the second there are three such chains from
a,u,v respectively. Every nonbridge of the chains is a
full pole between its two route sites. A chain with k
nonbridge blocks has at most \(k+1\) bridges since two
successive bridges would leave an interior vertex of
degree two outside the named set. Its maximum minus twice
its minimum is therefore at least \(2k-1\).

If J occurs, a has degree two in J. This holds when \(a=s\).
Otherwise, if its degree were higher, delete the entire
chain from a toward s except a in the original parent X.
All other edges incident with vertices deleted are within
that chain, since neither of the side contacts lies on it.
The remaining graph would have only the parent terminal t
bivalent, impossible by N. In J the two sockets u,v each
have degree at least two, and all other sites except a
have degree at least three. Thus the [two-turn
factorization](gauge_turn.md) applies. Both turn excesses
are nonnegative and at most \(O(1+e_1+e_2)\), by adding
the two chain estimates on the respective routes. Likewise
the number of blocks in the three chains and each of
their nonbridge excesses are \(O(1+e_1+e_2)\).

For the chosen route add the factors of all its nonbridge
chain blocks, paying minus one each, and add the actual
bridges, join and the translate from J if present. These
are actual independent paths in series. This proves (3).
When e is bounded all chain maxima are bounded and so are
the two turn maxima in J by the width consequence of
the factorization and the bounded additive exclusion.
This proves the uniform width rule. All uses here of a
uniform bound for a bounded excess follow by contradiction
via sequences. They require no enumeration of the graphs of
bounded path length.

## Passing to stationary cancellation

The construction can be iterated at both \(X_i\) since
their maxima diverge and their adjusted excesses are
bounded. By successive subselection and a diagonal choice
every fixed finite depth is present eventually and all
fixed added menus, closure menus and translate data in
(3) stabilize. For (3) only the finite sets of prices
and the corrections need to stabilize. Each fixed set
still has a finite graph realization by its occurrence.

At each split compare each of \(Y_1,Y_2\) with each of S,T
as in [the four comparisons](bounded_slack.md#3-one-divergent-pair-including-possible-shared-vertices).
Attach both ends of the same pole to a side using exactly
its two join types, by identifications or edges. There is
at most one identification at a repeated host. The large
distance prevents new parallel edges, and every degree
is restored except at the side terminal, of degree two.
Thus a power is realized, traversing that pole and the
side between its contacts. Opposite comparisons cannot
use the same power, since adding their two actual passages
closes a simple cycle in X. Each comparison price lies in
\([d-O(H),b+O(H)]\), by the connector estimates and
the actual lift of the same pole passage to X. For the
root, two different powers therefore occur, necessarily
\(P,2P\) with \(P/d\to1\). For every fixed node these
are eventually the only possibilities since its maximum
is asymptotic to B and its minimum to \(B/2\). Lifting
the comparisons to that node gives a path at bounded
offset \(O(H)\) from each power.

Stabilize, on each node, the indicators of every fixed
integer offset from these two prices, using the sign
\(r=p-\text{price}\). This supplies both colors locally.
The inclusion and sibling exclusion in the [general
form of the stationary argument](binary_stationary.md#slightly-more-general-data)
follow exactly by the lifts and closures. Its test (T)
applies since \(N=\infty\), the large blocks are full
poles, and we may first fix any finite list of poles
before using the two powers. Small corrections and uniform
width control were proved above. Also, along any fixed
descent of n steps,
\[
  T_0\ \ge\ w_{\rm bottom}+
       \sum_{\rm moves}(e_i-2-\delta\min A_i).
\]
Since \(w_{\rm bottom}\ge T_0\), taking the sequence limit
gives \(\sum e_i\le2n\) for each such descent.

Finally any nonsingleton side offers consecutive options
on at least one move by [the unit theorem](spare_unit.md).
This includes the repeated-contact cases by the same
stripping argument, and permits side cutvertices. Any
additional nonbridge block of a wire does the same.
If there is no such option, both sides are singletons
and both children are whole wires, with no bridges.
All joins then have length one and these are exactly
the singleton splits of [the binary argument](binary_poles.md#the-constant-case-costs-at-most-two-levels).
Three full successive levels of them are impossible, using
the same two actual powers at their nodes. Hence every
full three levels offer a consecutive move.

All hypotheses of the stationary cancellation obstruction
hold, giving the contradiction. Together with the block
reduction this proves the asserted margin subject to the
cited inputs. In particular it supplies the multiplicative
input in [the half-speed slot argument](half_slots.md).
It supplies no universal permission to replace a general
graph by an ordinary two-terminal graph.
