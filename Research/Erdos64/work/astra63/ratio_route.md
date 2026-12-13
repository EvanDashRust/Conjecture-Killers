# Positive density of changes on a terminal path

Use the setting and bounds of
[large congruent pieces](large_congruent.md). In particular
all private groups have bounded order, and joining the flags
to a common apex creates no dyadic. Paths and cycles are
simple. A dyadic is a power of two at least four.

Use the rooted reduced SPQR decompositions there. Write
\(m(X)\) for the maximum number of minimal varying pieces
traversed completely on one terminal path of a piece \(X\).
A minimal varying piece is varying in actual through lengths
and has no varying proper descendants. An exact piece has
\(m=0\). We use the [full traversal theorem](zigzag_choices.md#an-unbounded-number-of-changes-on-a-full-terminal-path)
that pieces with bounded \(m\) have bounded order. Other
inputs are the exact-piece and run bounds in the large-piece
argument and the [bounded-slot test](nonbare_path.md).

**Claim.** Uniformly over the varying pieces, there is a
terminal path traversing \(m(X)\) minimal varying pieces
of total length \(O(m(X))\), including all connections.

This excludes large congruent pieces. Indeed as the
orders grow, \(m\) tends to infinity. The traversed minimal
varying pieces have bounded decorated order and supply
independent changes and private arms. Their positive density
gives a dyadic as recalled below.

## Choosing paths and counting their edges

At a minimal varying piece choose any terminal path.
At every other varying node choose a skeleton route
maximizing the sum of the counts of its traversed children.
Realize this sum using the chosen paths in those children,
and expand exact links arbitrarily. The sum is exactly
\(m\) since every terminal path projects to a skeleton
route and the child interiors are private. In particular
\(m\) cannot increase on descent to **any** child, since
a route through that child exists. We choose paths in
all children, including those off the selected route.
We specify a tie choice below.

Start at a varying node of count \(m\) and keep only the
varying children traversed by the choices, recursively.
The resulting tree has \(m\) leaves, precisely the minimal
varying pieces traversed. Nonleaves are called unary or
branching according as they have one or at least two
retained children. Let \(k\) count retained children at
a node.

The path length contributed at this node outside the
retained child paths is \(O(1+k)\), uniformly. At a leaf
use bounded order. In a series node consecutive exact
links have uniformly bounded total order. Indeed a long
run of such links, each of bounded order, has linear
intrinsic diameter and just two contacts, contrary to
the [diameter test](large_congruent.md#degrees-and-the-short-diameter-test).
The parallel case is immediate.

In a rigid node use the
[band decomposition](clean_strands.md#decomposition-and-clean-pieces).
The parent ends have degree two in the open skeleton
by the pole bound. The route crosses each seam between
bands once, since the crossing number is odd and the
seam has just two edges. Within any one band every
internal link is nonbare by its weight congruence.
Thus each consecutive run of exact internal links on
the route has bounded length by the
[nonbare path bound](nonbare_path.md), using the uniform
bound on exact orders. It suffices to bound the number
of bands by \(O(1+k)\).

Call a band selected if the route uses a varying link
in it or a varying seam or terminal link incident to
it. There are at most \(2k\) such bands. In a run of
unselected bands, away from the two ends of the run,
there cannot be a varying link internal to a band.
Indeed take a skeleton route using it and keep its
passage in that band and its two adjacent seams.
Join to the original route by arbitrary paths within
the two neighboring bands between the prescribed
contacts, allowing trivial paths. Each band is connected
and there is just one passage per band, so this replaces
only exact links on the original route and adds a
positive count. Likewise a varying link on a seam between
two unselected bands can be used by resetting the two
passages in its incident bands. This contradicts
maximality in each case. Hence apart from end bands we
have a run of bands and seams with only exact links.
Such runs have bounded length by the
[one-node argument](large_congruent.md#bounded-expansions-at-one-node).
In detail each band with only exact internal links
has bounded order by that argument, since all its
internal skeleton paths have bounded length by the
nonbare path bound and only four incidences can be
missing at its two interfaces. Apply the same bounded
path test with the decorations and the apex. A long
consecutive run of these bands with bounded seam links
would then have linear diameter with at most four
contacts. This proves the asserted overhead bound.

## Where an unchosen child can be large

At a unary node let \(f\) be the one retained child.
Its count equals the count of the node. There is at
most one further varying child \(b\), called the bypass
when present. No skeleton route uses \(f,b\) together,
since the two counts would add. A series node has no
bypass, and parallel nodes are binary. At a rigid node
the parent edge and \(f,b\) form a three-edge cut,
including possibly all three edges at a cubic parent
end, by the [three-edge argument](zigzag_choices.md#the-branching-nodes-at-a-fixed-count).
A second such cut would give a two-edge cut by symmetric
difference. All other children are exact.

Label the two ends of \(f\) as inputs and the two poles
of the node as outputs. The selected passage outside
\(f\) gives two disjoint matching strands from inputs
to outputs. At a unary node with a bypass we make the
choice so that one can also go from **either** input
to the other output by using the whole bypass and
only subpaths of these strands. Indeed in a parallel
node the strands are trivial. At a proper three-cut
the shores are 2-connected and each has three distinct
sites, where the parent edge, \(f\) and \(b\) meet it.
Choose in each shore a simple path between its input
and output through the bypass end, by 2-connectivity.
When the cut isolates one common site, use a trivial
strand there and the same prescription on the other
shore, the capped skeleton minus that site. Every choice
here through \(f\) maximizes the count, as the other
links on it are exact. To change sides use the initial
part of one strand, traverse \(b\), and use the final
part of the opposite strand.

Along a nested chain of retained descendants, even where
there are branching nodes, take the chosen path of the
outermost piece. It contains the chosen path of each
inner piece as an interval, up to reversal. Reading
the two ends of these nested intervals from inside out
gives two disjoint strands. Between any two levels add
the lengths on both strands to measure their total cost.
At any indicated bypass we can instead change sides as
just described.

We shall use only every other bypass of any list in
one such chain. This leaves an intervening nonseries
node. Its outer poles are disjoint from the outer poles
of the preceding used node by the [pole degree argument](prefix_changes.md#at-a-parallel-or-rigid-node).
Indeed a persisting pole already of degree at least
two in the inner nonseries piece gains another incidence
in the outer one. Thus both strands progress strictly
between successive allowed crossings, even if some
intermediate steps are stationary. Either choice of
sides gives a simple path. Each crossing uses a private
bypass between the two strands, and all traveled portions
of each strand progress outwards. A stationary step costs
zero and stays at the same vertex. Two successive allowed
crossings can be used together or both skipped, leaving
the same final side. All these paired choices are
independent. The connecting portions **between** pairs
can therefore be fixed.

## A density test and the small bypasses

Fix a common integer \(H\ge2\) bounding decorated orders of
the minimal varying pieces, hence bounding through lengths.
In every such piece there is a pair of terminal lengths
differing by \(h\) and a route having an off-route power
arm to the apex of cost \(c\), where
\[
                     1\le h,c\le H,\qquad
                     2^{\nu_2(h)}\mid 2c .
\]
This is the [varying slot test](nonbare_path.md#what-a-varying-slot-must-offer).
The required internal bivalents exist by the pole bound.
These are three choices, with no requirement that the
armed route give one of the two lengths. The arm can
start at a pole but misses the rest of the chosen
path. It uses only the piece and interior decorations
until the apex.

A sequence of simple paths of lengths \(O(t)\) traversing
\(t\to\infty\) such pieces independently is impossible.
Here and below, independent traversals are of pieces
with disjoint interiors and edges, each meeting the
rest of the path only at its two poles. They can be
consecutive or separated. Use
[recurrence of a varying choice](nonbare_path.md#recurrence-of-a-varying-choice).
For completeness, retain linearly many occurrences of
a single type \((h,c)\), using its arm on odd occurrences
and its shorter change option on even ones. The new path
still has length \(O(t)\). Keep arm bases of a most
frequent position residue modulo \(h\). Their positions
\(F_i\) are distinct with positive density in their span.
For \(i<j\), there are at least \(j-i\) independent
changes between them, so cycles of all lengths
\[
            F_j-F_i+2c+hu,\qquad 0\le u\le j-i
\]
exist. The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
forces a dyadic. Indeed the dyadics equal to \(2c\)
modulo \(h\) recur with bounded multiplicative gaps,
by periodicity modulo the odd part of \(h\).

Let \(U\) be the number of unary nodes and \(N\) the number
with a bypass in the retained tree. The
[run bound](large_congruent.md#runs-and-branching) gives
\[
                         U\le A(m+N)
\]
for a fixed \(A\ge1\). Indeed in consecutive unary nodes
without a bypass all children off the route are exact, so
each such run has bounded length. There are \(O(m+N)\)
runs by the branching and leaf counts.

For any fixed integer \(L_0\), the number of bypasses
with count below \(L_0\) satisfies
\[
                    N_{<L_0}\le U/(2A)+O_{L_0}(m).
\]
In fact on any maximal chain of unary nodes these bypasses
have vanishing density as the chain length tends to
infinity. Otherwise change sides at every other one of
them. The two strands have total length at most a constant
times the chain length by the overhead bound. Each used
bypass has bounded order by the full traversal theorem.
Use its chosen route with at least one minimal varying
piece. The resulting path contradicts the density test.
Now use the fraction \(1/(2A)\) on long unary chains and
bound shorter ones individually, as there are \(O(m)\)
maximal unary chains.

Write \(d\) for the full length of the chosen path.
Summing the overhead bound over the tree gives
\(d\le O(m+U)\). Thus
\[
                 d\le C(L_0)m+C_* N_{\ge L_0} ,             \tag{1}
\]
where \(C_*\) does **not** depend on \(L_0\).

## A group of bypasses of comparable counts

For contradiction suppose the ratios of chosen length
to count are unbounded. In each decomposition take a
varying subpiece maximizing the ratio over **all** varying
nodes there. Use it as root and write
\[
                     R=d/m\longrightarrow\infty .
\]
All the chosen paths in bypasses too have ratio at most
\(R\). Assume \(R\ge H\).

Fix a power of two \(L\ge 2H^2\). Call a bypass of count
in \([L,2L)\) a bypass at this scale. The following
constants are independent of \(L,R\). There are
\(K>1,\ \delta>0\) such that, with \(p=\lceil KR\rceil\),
any \(4p\) such bypasses in a nested chain require
**more than \(\delta p L\)** total strand length, counting
from the inputs of the innermost indicated node to the
outputs of the outermost.

Suppose instead this total \(G\) satisfies \(G\le\delta pL\).
Use every other indicated bypass, and group the resulting
\(2p\) crossings into consecutive pairs. The reference path
makes all \(2p\) crossings. Each crossing traverses the
chosen route of its bypass with possible modifications
only in its traversed minimal varying pieces. Its length
apart from the strands lies between \(L\) and \(4RL\).
Indeed each minimal piece contributes at least one and
changing every such piece costs at most \(H\) extra per
piece. This gives the upper bound from \(m(b)<2L\)
and the ratio bound.

In the first crossing of each pair take a type
\((h,c)\) occurring at least \(L/H^2\) times among
its minimal varying pieces. Use the armed option at
one of them and use the shorter change option at the
others of this type. Thus each pair has an arm and
at least \(L/(2H^2)\) available increases of size \(h\).
Color the pair by \((h,c)\) and the position of this
arm base modulo \(h\) on the reference path. Take the
first and last pairs of a most frequent color and use
their arms to close the intervening segment. Its cycle
length \(T\) satisfies
\[
                    T\equiv 2c\pmod h,\qquad
                    T\ge pL/H^3 .
\]
Indeed at least \(p/H^3-2\ge p/(2H^3)\) complete
interior pairs of that color intervene for large \(R\).
Each contributes at least \(2L\). The endpoint arms
are disjoint off the apex and avoid the rest of this
path except at their bases.

Take a common \(\Lambda>1\) such that for all the finitely
many types and every sufficiently large \(T\) the interval
\([T/\Lambda,T]\) contains a dyadic congruent to \(2c\)
modulo \(h\), using the same periodicity as above. Choose
\(0<\epsilon<1/(4\Lambda)\). Among the \(t\ge p/(2H^3)\)
indicated interior pairs of the same color reserve the
\(\lfloor\epsilon t\rfloor\) cheapest by total reference
length. Their combined reference length is at most
\(\epsilon T\). Increasing lengths on these reserved
pairs gives a progression from \(T\) in steps of \(h\)
of width at least
\[
                        W=\epsilon pL/(8H^5),
\]
since each has at least \(L/(2H^2)\) changes. This uses
only the chosen arms at the two endpoint pairs.

For every other complete interior pair we may skip
both crossings, staying on the original strand. Take
only positive savings. Each saving is at most \(8RL+G\).
Group them by residue modulo \(h\), in batches of exactly
\(h\) within a residue, leaving fewer than \(h^2\)
unbatched. Each batch saves a multiple of \(h\), at most
\(H(8RL+G)\). Choose \(\delta\) sufficiently small and
\(K\) sufficiently large, depending only on \(H,\epsilon\),
so that
\[
 \begin{split}
 H(8/K+\delta)&<\epsilon/(8H^5),\\
 H^3\bigl(\delta+(16+8H^2+2H)/K\bigr)&<\epsilon .
 \end{split}
\]
Each batch saving is then at most \(W\), so taking
the batches successively fills the progression downwards
to the reference value minus their sum. This follows by
overlap of the two translates of the current progression.

The lower endpoint is at most
\[
            \epsilon T+G+(16+8H^2)RL+2H <2\epsilon T.
\]
Indeed count the reserved pairs separately, and all
traveled strands otherwise by \(G\). The two endpoint
pairs use at most \(16RL\) in bypasses. Omitted positive
savings leave at most \(8H^2RL\) more. At any pair with
nonpositive saving the reference costs at most the
strand route skipping both, so is already covered by
the strand budget. The two closing arms cost at most
\(2H\). Since \(T\) grows, the progression includes a
dyadic, proving the total strand length assertion.

## Summing the scales

At fixed \(L\) prune the retained tree further, keeping
only nodes of count at least \(L\). Its leaves have
disjoint sets of at least \(L\) original leaves each.
Thus there are at most \(m/L\) leaves and at most that
many branching nodes. Each bypass at this scale belongs
to a unary node of the pruned tree, since the originally
unique retained child has the full count of its parent
and the bypass count cannot exceed that count.

There are \(O(m/L)\) maximal unary chains of the pruned
tree. In each chain divide the indicated bypasses in
order into groups of \(4p\), leaving fewer than \(4p\)
ungrouped. The two-strand costs of all complete groups
at this scale sum to at most \(d\). Indeed each unary
node of the pruned tree corresponds to the interval of
the chosen terminal path in that node minus the interval
used inside its one surviving child. These edge differences
over distinct unary nodes are disjoint by nesting and
privacy of the child intervals. The groups use just the
differences in their separate ranges of unary nodes,
including intervening nodes. In particular a branch
removed in pruning may contribute to a strand but does
not itself bear any group at this scale.

Consequently the number of bypasses at this scale is
at most
\[
             4p\frac{d}{\delta pL}+O(pm/L)
                        \le C' Rm/L
\]
for a constant independent of \(R,L\). Choose a fixed
power \(L_0\ge 2H^2\). Summing over \(L=L_0,2L_0,\dots\)
gives \(N_{\ge L_0}\le 2C'Rm/L_0\). By (1),
\[
                R\le C(L_0)+2C_* C'R/L_0 .
\]
Take \(L_0>4C_*C'\). This rules out unbounded \(R\)
and proves the claim. Applying the density test to the
chosen routes themselves excludes unbounded pieces.

Thus the purported congruence modulo an integer greater
than two in [the large-piece setting](large_congruent.md)
is impossible, including equality of all changes. This
conclusion uses the local comparisons and bounded groups
there. It is not a restriction on arbitrary weighted
SPQR trees without the actual apex arms.
