# Connected case for the fixed-edge theorem

Use the setup and the auxiliary path lemma of the
[general proof](general_steps.md). We assume there is no pair of
lengths differing by two. The even cycle \(C\) has length \(2h\),
the exterior \(Y=J-V(C)\) is connected, and \(L\) is its 2-connected
block through \(xy\), chosen with **maximum order**.

## Projections

Each link from \(C\) to the exterior projects to its endpoint if
in \(L\), otherwise to the unique attachment in \(L\) of the
component of \(Y-V(L)\) containing its endpoint. Two links
at adjacent sites in the index graph \(F\) must project to the
same vertex. In fact for distinct projections, subdivide \(xy\)
in \(L\) and take a two-fan from the new vertex to the projections.
Deleting that vertex gives disjoint paths from \(x,y\) in \(L-xy\),
allowing trivial paths. Extend separately through attached components
where needed and then via the links. These two tails and the two
arcs of \(C\) would give the required paths.

Thus all links at a nonisolated site have a single projection,
constant on each nontrivial component of \(F\). At least three
distinct projections occur, since every external neighbor of \(L\)
leads back to \(C\) without reentering \(L\) (otherwise there is a
cut vertex). Deleting at most two projections would separate \(C\)
from at least one remaining vertex of \(L\).

With no isolate this requires three index components. If there is
an isolate \(j\), at least two projections occur off \(j\), since
deleting \(j\) and the only such projection would again disconnect
\(J\). Thus in either case **three index components are necessary**.
Consequently \(h\) is odd, both ends of the chord are unavailable,
and \(h\ge5\), since a parity class of size three cannot split into
two nonempty classes on deleting two sites. Number the sites so
the ends are even. The intact class \(O\) of all odd sites has one
projection \(a\). Without an isolate the two even classes project
to two different vertices \(b,c\) distinct from \(a\). With an
isolate the nonsingleton even class projects to \(b\ne a\) and
\(j\) has a link projecting to \(c\notin\{a,b\}\). It may have
additional projections.

## Growing the exterior block

Take any component \(W\) of \(Y-V(L)\) attached at \(a\).
Its contact sites on \(C\) lie in \(O\), with the sole other
possibility \(j\) when present. At least two distinct contacts
are necessary, since otherwise removing \(a\) and at most one
site of \(C\) would disconnect \(J\).

Here is the test we use for a pair \(p,q\) of contacts. Suppose
one open arc of \(C\) between them contains two sites with
distinct projections reachable through links and tails outside
\(W\). Any \(p\)–\(q\) path internally in \(W\) with the same
parity as their separation would close via the **other** arc
to give an even cycle disjoint from \(L\). Its exterior contains
an ear between the two projections. Use the intervening part of
the omitted arc and the indicated links and tails. The tails off
\(L\) are disjoint because their projections differ. The ear
strictly enlarges the 2-connected subgraph through \(xy\), contrary
to maximality. For the same reason there is no even cycle supported
on \(W\cup\{p,q\}\) when this test applies.

**No isolate.** The two even classes interleave on the physical
cycle. Take one chord end to be zero, and on even sites \(i\)
use the residues \(-i\bmod h\). Adding \(h-1\) advances these
residues by one. Missing residues \(0,d\) leave classes
\(1,\ldots,d-1\) and \(d+1,\ldots,h-1\), each with at least two
members. The ordinary order of the even sites after zero gives
\[
       h-2,h-4,\ldots,1,\qquad h-1,h-3,\ldots,2 .
\]
Each list encounters both classes in the same order. Hence, between
any two odd sites, at least one open arc contains members of both
even classes. Otherwise the two classes could be separated into
two disjoint arcs, contrary to this alternation. This proves the
test for every pair of contacts of \(W\). There cannot be three,
by the tree parity argument applied in \(W\).

**An isolate \(j\).** Its two missing neighbors in \(F\) are the
chord ends \(j+h-1,j+h+1\), indices modulo \(2h\). In particular
\(j-2,j+2\) are both sites of projection \(b\). For two odd
contacts, the open arc containing \(j\) contains a \(b\)-site
unless the pair is exactly \(j-1,j+1\). Thus the test applies using
\(c,b\) except possibly at this one pair.

If \(W\) touches every odd site, span the links to those sites by
one tree in \(W\) with the sites added as leaves. Among \(h\ge5\)
odd leaves at least three have the same tree color. Two of these
form a pair other than the exceptional one and their tree path has
even length, a contradiction. So there is an odd site not touching
\(W\). Now even for the exceptional pair use the open arc missing
\(j\). It contains that other odd site and a \(b\)-site. A tail
from the odd site to \(a\) avoids \(W\), so this too passes the
test. By tree parity \(W\) meets at most two odd sites.

If \(j\) is a contact, take any odd contact \(p\). A longer
\(j\)–\(p\) arc, either in case of a tie, has length at least \(h\).
Its interior includes a site \(j\pm2\) of projection \(b\) and
at least two odd sites distinct from \(p\). At least one of those
odd sites does not touch \(W\). This passes the test using \(b,a\).
Every pair therefore passes, and three contacts of either parity
pattern are impossible.

## The odd class cannot alternate

In both cases, \(W\) has exactly two contacts \(p,q\). Take
\(T\) consisting of \(W\), those two sites, and just the edges
within \(W\) or from \(W\) to the sites. The test excludes any
even cycle in \(T\) and any \(p\)–\(q\) path agreeing in parity
with the arcs of \(C\). The auxiliary path lemma with external
vertex \(a\) shows that \(W\) has one or two vertices, each
adjacent to \(a\).

Thus at each odd site choose a route to \(a\) of length **one
or two**, direct or through its link endpoint. Two successive
odd sites in their cyclic order cannot have equal chosen lengths.
Take a site projecting to \(b\) or \(c\) outside the short closed
two-edge arc between them. Such a site exists as there are at least
two distinct even sites with those projections. Join it from both
odd sites by arcs in the same direction, one arc longer by the
two-edge segment between the odd sites. Use the chosen routes to
\(a\), a fixed route at the other projection, and a single two-fan
in \(L\) as above. Each resulting \(x\)–\(y\) path is simple and
their lengths differ by two. The two alternative routes to \(a\)
need never be used together.

This would require a cyclic alternation of two lengths on \(h\)
odd sites, with \(h\) odd. This contradiction completes the
connected case.
