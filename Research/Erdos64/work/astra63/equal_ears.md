# Equal-length ears at two groups of feet

Let \(W\) be a nonempty finite connected graph, with edges out
to two disjoint nonempty sets \(A,B\) of feet, each of size at
most two. Use only the edges of \(W\) and its edges to the feet.
All feet occur. Every vertex in \(W\) has degree at least three
counting these edges. Assume square exclusion and that every
component of \(W-z\) for \(z\in W\) has a link to a foot.
A passage between two distinct feet uses only interior vertices
of \(W\) between them and at least one such vertex.

Suppose within each group of two feet all passages have the same
length, at least three. Then for **each** \(a\in A,b\in B\)
there are two passage lengths **incongruent modulo four**, with one
possible exception to this rule. The exception has two feet on
both sides, with \(W\) a single edge. Each end of that edge is
adjacent to one foot from each side, using every foot once.
No upper degree or global minimality hypothesis is needed.

## Proof by induction on the interior order

For two feet total, completing by the edge between them gives
a 2-connected graph, directly by the condition on deletion and
connectedness of \(W\). Apply the
[arbitrary-terminal theorem](general_steps.md#arbitrary-terminal-degrees).

Fix a pair \(a,b\) with constant passage length modulo four. By swapping
groups assume \(A=\{a,a'\}\). Take a passage
\[
        Q=(z_0=a,z_1,\ldots,z_k,z_{k+1}=a'),\qquad k\ge2 .
\]
There is no chord on it by equal length. Each component \(U\)
of \(W-V(Q)\) sees an internal site of \(Q\) by connectedness
of \(W\). It has at most two contacts on \(Q\), including the
ends. Indeed every passage via \(U\) between two such contacts
has to equal the length of the replaced segment. For three
contacts, a tree with these as leaves through \(U\) cannot have
their three distances on a line. Any two contacts have separation
at least three, since separation one cannot be matched and
separation two makes a square.

Use as new groups the contacts of \(U\) on \(Q\) and its
neighbors in \(B\). Deletion inside \(U\) still leaves every
component with a link to one of these boundary sites. This follows
from the original deletion condition since they include all
ways out. Likewise \(U\) cannot have just one boundary site,
since that site would be internal on \(Q\) and its deletion
would strand \(U\). If there are no contacts in \(B\), there
are exactly two contacts on \(Q\). This is impossible by the
two-foot case. The equal-length assumptions apply to both new
groups by replacement on \(Q\) and by inheritance for \(B\).

Suppose \(U\) reaches \(b\). Every passage inside this smaller
configuration from an internal contact \(z_i\) to \(b\) has
constant length modulo four by prefixing \(Q[a,z_i]\). Induction forces
the exceptional edge configuration. In particular \(U\) sees
both \(b,b'\) of \(B\), all \(b,b'\)-passages must have
length three, and its two contacts on \(Q\) have separation
three. Choose a site \(z_j\) strictly between them. This internal
site has a third edge, leading directly to \(B\) or through a
different component with an exit to \(B\). Thus from one of
\(b,b'\) go to \(z_j\) by that route, follow \(Q\) to
\(z_i\), and reach the other foot through \(U\). This is a
passage of length at least \(1+1+2=4\), impossible.

Hence \(b\) is joined only directly to internal sites of \(Q\).
There is at least one such neighbor \(z_i\). All their indices
are congruent modulo four, using the prefixes from \(a\).
Some internal site has no edge to \(b\) since \(k\ge2\).
It needs a third edge, so there must be another foot \(b'\).
If a remaining component \(U\) exists, its only contact in
\(B\) is \(b'\). Choose an internal contact \(z_j\) on \(Q\),
possibly \(z_i\) itself. Prefixing by \(b,z_i\) and the segment
to \(z_j\) shows that all \(z_j,b'\) passages via \(U\) have
the same length. Induction rules this out since one group is a
singleton.

Thus every internal site not seeing \(b\) sees \(b'\) directly.
No site sees both, since that would give a two-edge passage
within \(B\). Two successive neighbors of \(b\) on this list
would be at least four apart and force three consecutive
neighbors of \(b'\) between, giving a square. Hence \(z_i\)
is the unique internal neighbor of \(b\). All indices \(j\ne i\) among
the internal sites have the same \(|i-j|\) by the lengths
between \(b,b'\). At least one is adjacent to \(i\), so there
can be only one, since two would give a square through \(b'\).
This leaves exactly the stated edge configuration, completing
the induction.
