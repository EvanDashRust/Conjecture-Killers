# A fixed pair with two extra bivalents

**Theorem.** Let \(X\) be finite, simple, 2-connected
and square-free. Prescribe two distinct vertices \(s,t\).
If at most two vertices outside \(s,t\) have degree two,
there are simple \(s,t\) paths whose lengths differ
by one or two.

Neither an order restriction nor octagon exclusion is used.
The square hypothesis is necessary in this generality,
as shown by antipodal roots in a square. With three extra
bivalents, adjacent roots of a pentagon give just the
lengths one and four, so the bound on bivalents is sharp. This proof
strengthens [the gcd conclusion](site_deficit.md#a-fixed-pair-and-two-internal-bivalents)
using [peripheral cycles](movable_step.md), without a
choice of either terminal.

## Reduction to a peripheral cycle

Suppose otherwise, minimizing order. As in
[the fixed-pair reduction](site_deficit.md#a-fixed-pair-and-two-internal-bivalents),
suppress just the nonterminal bivalents, recording strand
lengths. There are no loops by 2-connectivity. Parallel
strands could only have lengths one and two by square
exclusion. In this case a simple \(s,t\) path through the
shorter edge exists by 2-connectivity. It cannot visit
the bivalent on the other strand as well. Substituting
the longer strand gives the conclusion.

Thus the suppressed graph is simple, is 2-connected
by projecting paths after a deletion, and has nonroot
degrees at least three. Add the root edge if absent,
treating it as virtual. While a pair separates the
graph, keep a component of its deletion missing the two
roots, with its edges to the separating pair, now made
the new roots with a virtual edge. Such a component
exists since surviving old roots are together. This
preserves 2-connectivity by the one-deletion test,
and preserves all nonroot degrees.
Two disjoint links from the old roots to the new ones
exist by 2-connectivity, allowing trivial links. They miss
the new interior since they end at first contact with the
new roots. They cannot use the old virtual edge, since both
old roots are occupied. Thus every path between the new
roots avoiding the new virtual edge extends with the same
additive cost to one between the previous roots.

The resulting simple 3-connected graph \(R\) has a
virtual edge \(ab\). Indeed at least one nonroot remains
at each stage, forcing order at least four. All edges but
\(ab\) are physical strands with pairwise disjoint interiors
and a total of at most two subdivision sites, the original
nonterminal bivalents. All lengths on expanded simple
\(a,b\) paths avoiding \(ab\) differ by neither one
nor two. Every physical cycle avoiding \(ab\) is
square-free.

Call a cycle of \(R\) peripheral if induced with
nonempty connected complement. We use
[the cycle decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided)
also in the following slight generality. A cycle avoiding a
nonempty connected set \(S\) of sites is a symmetric
difference of peripheral cycles avoiding \(S\).
Indeed use precisely that induction, with \(B\) the
component of the complement containing all of \(S\).
A chord split leaves \(B\) intact. Every splitting path
used off the cycle is in another component, so misses all
of \(S\). Thus the same progress in \(|B|\), or in
the length for a chord split, proves the statement.
We will use \(S=\{a\},\{b\},\{a,b\}\), the last
being connected by the virtual edge.

## The two missing positions

For a peripheral cycle \(C\) avoiding \(b\), let \(n\)
be its physical length and set
\[
 h=\begin{cases}
 (n-1)/2 & n\text{ odd},\\
 n/2-1 & n\text{ even}.
 \end{cases}
\]
Positions on the expanded cycle are original if they
represent sites of \(R\), and missing otherwise.
Two positions at separation \(h\) give arcs differing
by one or two.

If \(a\) lies on \(C\), **both** positions at
separation \(h\) from \(a\) must be missing. Otherwise
a private approach from \(b\) to the other original
position is possible. That position has an edge off
the cycle by minimum degree and inducedness, and the
complement is connected. The approach avoids \(ab\)
and expands to a physical path reaching the cycle only
at its target. Appending the two arcs contradicts failure.
Likewise for cycles through \(b\) avoiding \(a\).
Both types of cycles exist, by decomposing a cycle
through \(a\) in \(R-b\), and conversely.

In particular both missing sites really occur and there
are just two possibilities.

* For odd \(n\) the two positions are consecutive and
  belong to a single edge \(f\) of length three.
* For even \(n\) they are at cyclic distance two.
  They belong to two edges \(f,g\) of length two with
  a common endpoint.

The same long edges occur on **every** peripheral
cycle containing just one root. These edges cannot
touch either root. Indeed \(n\ge5\) in the odd case
since the cycle has at least three original positions.
In the even case \(n\ge6\). In either case \(h\ge2\),
and we can use a cycle through each root separately.

## A cycle missing both roots

We claim that a peripheral cycle \(C\) avoiding both
roots cannot have exactly one missing position, or two
consecutive missing positions. Use \(n,h\) as before.
On the original positions form the graph joining two
at cyclic separation \(h\).

No two different sites of the same component of this
graph admit vertex-disjoint approaches from \(a,b\)
in either order with interiors off \(C\).
Indeed if two such approaches exist, keep their exterior
parts and the edge \(ab\) in a spanning tree of the
connected complement. These parts with \(ab\) form
a tree, allowing a trivial exterior part. Give each
original site an edge to the complement, using the
specified approaches at the selected pair. Color the
site according to which of the two trees after removing
\(ab\) contains its chosen neighbor. Adjacent positions
of different colors would give two disjoint approaches
using this tree, whose expansions work with the two arcs
of \(C\) to give the forbidden difference. Hence
colors are constant on each component, contrary to the
specified approaches.

For each component of positions there is therefore a
single blocker separating that component's sites from
the two roots by the exterior. More precisely work in
the complement with the sites of this component added
using only edges to the complement. By Menger a set
of at most one site meets all paths to \(\{a,b\}\),
including possible endpoint deletions. Two disjoint paths
would work as the prohibited approaches, by taking their
last contacts with the cycle. They could not use \(ab\)
because their root endpoints are distinct.

Before the missing positions are deleted the position
graph has \(\gcd(n,h)\) components, either one or two.
With one missing position there are still at most two.
The same holds with two consecutive missing positions,
since if there are two initial components they are the
parity classes. Thus after either deletion the number is
at most two.

Delete the at most two blockers from \(R\). Some cycle
site survives. If any root survived, connectivity after the
deletion would give a path to that root whose part after
last contact with the cycle contradicts the blocker at
that contact. Thus there are precisely two components,
say \(A,B\), and their respective blockers are \(a,b\).

Write \(E=R-V(C)\). Every exterior neighbor of an
\(A\)-site is either \(a\) or in a component of
\(E-a\) missing \(b\), since otherwise it reaches \(b\)
while avoiding its blocker. Denote the union of \(a\)
and all such components by \(E_a\). Define \(E_b\)
symmetrically for \(B\). These sets are disjoint.
Indeed from any site of \(E_a\) there is a path to
\(a\) avoiding \(b\), impossible in \(E_b\).
Every simple approach from \(a\) hitting the cycle for
the first time while avoiding \(b\) ends in \(A\)
and stays in \(E_a\) before that hit. It cannot end
in \(B\) by the blocker at \(b\). Its portion after
leaving \(a\), if nonempty before the hit, lies in
the component of \(E-a\) containing its final exterior
site.

Choose an endpoint \(x\) of the long edge corresponding
to a missing position on \(C\), interchanging roots so
\(x\in B\). An exterior edge at \(x\) leads into
\(E_b\), giving an approach from \(b\) to \(x\)
in \(E_b\) before arrival. In the 2-connected graph
\(R-b\), take a two-fan from \(a\) to \(C\),
stopping at first hits. Both hits lie in \(A\) and
the fan before the hits lies in \(E_a\).
Join those two hits on \(C-x\), giving a cycle through
\(a\) disjoint from the connected set of vertices of
the \(b,x\) approach. Apply the decomposition avoiding
that set. Some peripheral cycle through \(a\) avoids
both \(b,x\), impossible since it must include the
long edge incident with \(x\). This proves the claim.

## Eliminating both long-edge patterns

If there are two long edges \(f,g\), every peripheral
cycle avoiding \(b\) uses both or neither. This holds
for cycles containing \(a\) by the two missing positions,
and for cycles missing both roots since a single long
edge would contribute exactly one missing position.
By decomposition the same holds for every cycle in
\(R-b\). Let \(z\) be the common endpoint of \(f,g\).
Any neighbor of \(z\) other than their two other ends
and \(b\) gives a cycle in \(R-b\) using \(f\)
but not \(g\), since \(R-\{b,z\}\) is connected.
Thus the only possible further neighbor is \(b\).
By reflection the only possibility is \(a\), contrary
to degree at least three.

If there is a single long edge \(f\), no peripheral
cycle missing both roots uses it, since it would give
two consecutive missing positions. By the decomposition
avoiding \(\{a,b\}\), no cycle of \(R-\{a,b\}\)
uses it. Thus \(f\) is a bridge there.

Each of the two components after deleting this bridge
has contacts to both roots, since otherwise removing
one root and the opposite endpoint of the bridge would
disconnect \(R\). Take one such component with both
roots and their incidences into the component. All
its edges are unit strands and all nonroot degrees
are at least three except possibly the endpoint of
\(f\) which retains degree at least two.
Every block lies on the chain between the roots, since
otherwise a component hanging off it would be separated
in \(R\) by deleting its attachment and the opposite
endpoint of \(f\). A nonbridge block on that chain
would be a smaller instance with at most one bivalent
off its chain ends. Its two differing paths would extend
using fixed paths in the other blocks. Hence the chain
is a path with the sole internal vertex at the endpoint
of \(f\). Applying this to both sides gives a physical
square. This proves the theorem.

In particular in the [connected site](site_deficit.md)
with \(k\le2\), either the terminal route has just one
edge or a nonbridge block supplies a difference of one or
two using a fixed extension through the rest. This last
implication needs the site hypothesis for the bound on the
number of extra bivalents left in an individual block.
