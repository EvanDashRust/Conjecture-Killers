# Private arms in congruence-rigid networks

A **slot** here is a finite simple two-terminal network \(W\) with
distinct poles \(s,t\), a single edge or 2-connected upon adding \(st\).
A route means a simple terminal path. The following comparison
hypotheses model a finite part of a two-ended graph with one
external vertex \(z\). No graph is assumed to be cubic.

At each internal bivalent site put a private decoration to \(z\).
It is either an edge to \(z\), or a connected piece attached just
at that site and \(z\), supplying at least one incidence at the
site and at least two at \(z\). Every other vertex of the decoration
has degree at least three. Use disjoint interiors outside the slot
and allow only the common \(z\). In the latter case require a
power-length arm to \(z\) within the decoration. Powers on arms
include one and two. Every other internal site has degree at least
three already, and any extra decorations there can be ignored.

Assume the resulting graph is simple and dyadic-cycle-free. In
particular no two private arms close a dyadic cycle via a segment
of a route. Assume the small comparisons below cannot yield a
dyadic-free graph of minimum degree at least two with at most one
bivalent vertex. It suffices for the order including all decorations
to be **less than** that of a least such graph. An actual small
comparison of this kind would itself give a full counterexample by
[gluing](terminal_comparison.md#exact-reduction).

**Slot theorem.** Let \(L\ge4\) be a power of two and put \(g=4L\).
Suppose the route lengths agree modulo \(g\). Assume each power
arm used below (including spare arms) can be taken of length at most \(L\). A sufficient
condition is that **every** power-length path to \(z\) in the
decorated graph has length at most \(L\). Then

1. every route has the same actual length \(l<g^2/2\),
2. the reduced SPQR tree rooted at the terminal edge has no rigid node,
3. some route has \(m\) distinct internal sites with private
   power-length arms to \(z\) missing the route elsewhere and
   mutually disjoint except at \(z\), with \(2m-l\ge1\) when
   \(l\ge3\). At \(l=2\) this excess is zero.

The exact-equality hypothesis alone also implies items 2 and 3
without any prescribed bound on arm lengths. Take \(L\) larger
than the entire decorated graph in the theorem.

## Two placement bounds

Use [the endpoint injection](../shore_push/DyadicArmPacking.md).
With private arms of lengths \(r_i\le L\) at distinct integer
positions on a path of length \(l\), the values
\(i+r_i\) and \(i-r_i+4L\) are all distinct. A same-side collision
gives a path distance equal to the positive difference of two
powers, closing a cycle of twice the larger one. A cross collision
gives a cycle of length \(4L\). Thus even counting both endpoints
we have \(2m\le l+4L-1\), and counting only internal sites
\[
                         2m-l\le 4L-3.
\]
On a cycle of length \(b\ge4L\), reduce both placements modulo \(b\).
Same-side collisions give the same short arc, and a cross collision
uses the directed arc of length \(4L-r_i-r_j\) strictly between zero
and \(b\). Consequently \(2m\le b\). Moreover
\[
                   b\equiv2\pmod4\quad\Longrightarrow\quad 2m<b .
\]
Indeed equality fills every residue. Each pair of placements has
the same parity, whereas the number of residues of each parity
would be odd.

For any subnetwork we record an excess \(2m-l\) for a route with
its chosen arms internal. Excesses add along concatenation if we
do not mark common poles. An additional arm at an internal junction
adds two. Throughout, choices in different links have disjoint
interiors, including decorations. Whenever a pole is used as an
extra mark, the arm is supplied by a link omitted from the route.

## Boundary degrees and spare arms

Open the reduced SPQR tree at its parent edges as in the
[strand proof](clean_strands.md). Congruence passes to all
subnetworks by substitution. Include in each subnetwork all
decorations at its internal bivalents, none at its poles.

Every subnetwork other than a simple path has **at least three**
internal bivalents. Otherwise take a deepest nonseries node.
Its links are paths of length at most three, since they use
at most two internal bivalents altogether. Parallel alternatives
have to be equally long, impossible by simplicity, square exclusion
and the bivalent count. A rigid node would have a link internal
to a band, with length divisible by \(g/2\) by the
[interior-weight lemma](interior_weights.md) and the band reduction.
This too is impossible.

Hence for any nonpath subnetwork the degree of \(z\) in the
decorated subnetwork is at least three. **Each pole has degree
at most two.** Otherwise only the opposite pole could be deficient.
If it is a leaf remove it, leaving at most one bivalent. This is
a forbidden small comparison. In particular a parallel node has
exactly two alternatives, each having degree one at **both** poles.

In any nonbare link with poles \(x,y\) and degree one at \(y\),
there is a power arm from \(x\) to \(z\) avoiding \(y\).
Indeed if the incidence count at \(z\) is at most one, the link
must be the two-edge path with a direct spoke in the middle,
giving the assertion. Otherwise identify \(x,z\). A common
neighbor immediately supplies length two since \(y\) has no
spoke. Without a common neighbor the merger is simple with
degree at least three. Remove \(y\), leaving at most one
bivalent vertex. A dyadic cycle from this comparison must open
at the merger to the claimed arm, as all other cycles were already
present. We use this lemma in an **unused** parallel alternative.
Only one end of that alternative supplies an arm at a time.

## Induction through series and parallel nodes

Inductively all routes in a node have the same exact length.
Record excess \(-1\) for a bare edge and zero for a two-edge
path with its one armed bivalent site. For lengths at least three
we prove excess at least one, hence at least two for even length.
We exclude rigid nodes below.

In a parallel node choose the inductive routes in the two children.
If their lengths sum to at least \(g\), their physical cycle has
nonpositive excess. Since the lengths agree modulo \(g\), both
being at least three is impossible. With one length two, the other
would be long and give positive excess as well. With one length one,
the sum is two modulo four, and excess at least zero contradicts
the **strict** cycle bound. Thus the sum is less than \(g\).
The lengths agree exactly, and must be at least three by simplicity
and square exclusion. Either route works. The unused alternative
supplies a private arm at either chosen pole if this node occurs
inside a series composition.

A series node with no parallel children is a path, every internal
site armed. Otherwise let there be \(k\ge1\) parallel children
and \(a\) bare edges. Each junction between consecutive bare
edges is bivalent and armed. If \(a>0\), direct each parallel
child toward one fixed bare edge in the list. Their indicated
endpoints are all distinct internal junctions. Use an arm there
from the unused alternative in each child. The excess is at least
\[
                  k-a+2k+2\max(0,a-k-1)\ \ge\ 2k-1 .
\]
If \(a=0\), then \(k\ge2\) and the child excesses alone suffice.
In either case the route length is less than \(2g^2\). Indeed
the path bound gives \(2m-l\le g-3\), so \(k\le g-3\), and
\(a\le g\) by the displayed inequality when \(a>k+1\).
Each parallel child has length below \(g/2\), so
\(l\le(g-3)g/2+g<g^2/2\). When \(l\ge g\) the excess is
at least three. Indeed \(k\ge2\) suffices by the same count,
and \(k=1\) would need more than \(g/2\) bare links.
A literal path
has \(l-2\le g-3\) by the same path bound.

## No rigid node

In the first band choose two distinct neighbors of the first
terminal (besides the local root edge) and join them inside the
connected band. Together with their two terminal links this is
a real cycle upon expanding the chosen routes. There is no
contracted terminal on it. Each internal link has length a
positive multiple of \(g/2\), thus contributes excess at least
two. If there are at least two internal links, the length
exceeds \(g\) and the excess is positive, impossible.

For a single internal link let its length be \(w\), with entry
lengths \(a,b\). The two prefixes, direct or through the other
neighbor, can have a common continuation. In the 3-connected
skeleton delete the first terminal and the other neighbor and
route to the last terminal. This gives \(a\equiv b+w\bmod g\).
If \(w=g/2\), at least one entry has length greater than
\(g/2\), so the cycle exceeds \(g\) and has positive excess.
If \(w\ge g\) the same contradiction holds unless both entries
are bare. Then \(g\mid w\), the cycle has length two modulo
four and its excess is at least zero, again impossible.
This completes the proof.

## What it leaves

In a long path with many complete networks the arms above have
a genuine common end only after the link-packing reduction, as in
[the pathwidth argument](pathwidth_hubs.md). The theorem does not
supply this hypothesis for arbitrary graphs. In particular its
comparison assumption must be justified anew if the network is
not small compared with the globally chosen minimum. The theorem
also does not cover losses of internal incidences at a boundary.
