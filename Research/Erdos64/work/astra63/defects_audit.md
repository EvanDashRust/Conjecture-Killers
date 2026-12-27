# Audit of the two-defect extension

**Verdict.** I find no gap in hexagon_defects.md, reviewed at SHA-256
6b0c781c6c58ee7025d90990e52390474c1ece4a3f3337013a87314a17a1df77.
The proof uses the preference-free ending. I also checked the revised version ending 45a52de92f26. The old fifth-seam or
suffix-rotation arguments would require new checks if reintroduced.

## Endpoint conditions

The paired slots at a plain H ignore internal R sites. A complete
H-to-H path has an even number of H sites, whether or not its seam
length is odd. The asserted larger extension adds two H sites. Every
query of a required seam in the R growth and the fresh-H test occurs
on a legal partial extension. The switches of arrival at a fresh R
change normal turns to normal turns. The change at the old terminal
from a phase-two departure to its opposite is another ordinary socket,
now of phase one. The alternate routes using nonnormal turns in a
price calculation need only the seams already known. In particular
the chorded-site comparison with a possible opposite seam is conditional
on that edge being present.

There is one useful distinction about S, the fixed initial sequence.
A missing required seam at a fresh site outside S is itself a valid
escape. A missing seam needed only to realize a specific return into
an old site can rule that configuration out without creating a new
case. The four-exit calculation gives a contradiction with zero
internal H turns before requesting a change at the preceding site.
This protects the possible one-seam initial pendant.

For the entering assertion, when X is the second H, the number of H
sites after it is even. If it is zero, we already have the zero-internal-H
contradiction. If positive, the preceding H lies beyond X. The
exceptional even digon can change an outgoing seam at X, but cannot
change an initial seam into X. When X is R neither of the two final
predecessors can be X after the classification. For an initial
singleton H the classification also keeps both predecessors outside it.

In the departing assertion the fixed data are **sites**, so an
already present parallel edge can replace an edge within the fixed
prefix. When \(w=X\), an alternative is \(2i-o\bmod6\) for incoming
and outgoing sockets i,o. It has the same parity as o. A replacement
through fresh R reaches another maximum if it gets to H, and preserves
that departure. In the exceptional digon, replacing the edge entering
w does not change o, and the new alternative still has its parity.
When \(X=x_2\), two H sites already follow X, so its own outgoing
socket is unrestricted. These checks suffice also when an altered
path makes the discarded former terminal available again. No old
hole becomes a required fresh departure.

## Reversal and fictitious sites

Growing a path with normal R interiors cannot create a return except
possibly to its predecessor, with only one such normal option. This
continues to hold when growing the second end, since any H already
reached is at the other endpoint. An R with three live sockets has
a live normal pair to different neighbors. Otherwise two normal pairs
with a common socket would have to use the unique opposite to one
socket in the same neighboring piece.

When a pendant H is used in the initial growth, the other defective
site has necessarily already been met. Orient from that side so every
dummy site and every hole lies on the fixed sequence. In the remaining
case the escape reaches the previously unvisited defective site Y.
A single new H suffices at phase zero. At phase p a second H allows
turn \(3-p\) at the first. The resulting complete path can be reversed
because whole H pairs reverse together and normal R turns are symmetric.
The reversed prefix through X includes all defects and all dummy sites.
The sole H after X is the original U. If X is plain H, the outgoing
socket opposite its single hole has the other parity, whose entire
class is live. If X is R, no parity condition is needed.

Every intersite edge added to an actual hole is a bridge, including
the link between two dummy H sites. A simple cycle cannot use it.
The only cycles confined to the dummy sites are six-cycles. The
argument therefore never transfers a fictitious edge into the old
graph. The auxiliary graph can have many holes, all within the fixed
initial sequence. No step applies a two-hole theorem recursively to it.

## Additional placement bounds

The companion normal_tracks.md proves two further claims. If there
are \(R_0\) chorded sites, \(B_R\) missing sockets on them and \(e\)
seams to plain sites, then with \(p=(B_R+e)/2\) one has
\(R_0\le p(p-1)\). Also one or two plain sites force at least six
missing sockets in total. Four missing sockets in a connected system
of more than two sites therefore require at least three plain sites.

A separate immediate corollary of the audited theorem is
\(B(S)+|\partial_Q S|\ge4\) for every nonempty set of sites S, where
\(B(S)\) counts original holes in S. Retain just those sites and their
internal seams. In particular if the total deficit is four, any proper
cut of size d has at least \(4-d\) original holes on each side.
A bridge is impossible, and a two-edge cut splits the holes two and
two. This needs no extra local classification.
