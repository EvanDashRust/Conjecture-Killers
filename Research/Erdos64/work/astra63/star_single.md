# One single link is allowed in the claw argument

**Written extension, 2026-12-11.** Use vertex-disjoint claws in a
finite simple graph \(G\), as in [the exact star lifts](star_lifts.md).
Suppose a simple graph \(R'\) on some of the claws has the following
physical representation.

* A distinguished edge \(xy\) uses one link between its claws'
  leaves.
* Every other edge has at least two links between the corresponding
  leaf sets.
* Every vertex is cubic in \(R'\) except that \(x\) may have
  degree two.

Then \(G\) contains a dyadic simple cycle. In particular the link
condition can fall short of the all-doubled one at a prescribed
edge. We may ignore any extra physical link at \(xy\). There is no
minimality assumption. Work in the component of \(xy\).

Assume \(G\) has no dyadic cycle. In particular squares and octagons
are excluded, so the link matching and distinct leaf-pair arguments
in the preceding proof apply. Every nondistinguished edge has exactly
two links, since at least one of its ends has a second doubled edge.

## Interpolation with one fixed link

Consider a simple even cycle on \(n\) claws containing \(xy\). The
remaining edges form a path from \(x\) to \(y\), each with two link
choices. At an internal vertex, agreement requires one particular
choice on each incident path edge by the unique common leaf. At
either end, agreement requires one particular choice on the incident
path edge if the fixed link's leaf is available there. Otherwise
the end is permanently in disagreement.

Write \(m_0\) for the least possible number of disagreements. The
attainable values include every integer
\[
                      \max(2,m_0)\le m\le n-1 .
\]
Here is a direct verification. Call a path edge a conflict when both
ends have a preference and their preferences disagree. Write \(c\)
for their count. On each other edge use the preferred choice of
every end having a preference. This cannot increase disagreements,
so we can begin at \(m_0\) with these nonconflict choices. Changing
one conflict choice changes the number of disagreements by at most
one, since one end gains its preference and the other loses it.

First suppose an end is permanently in disagreement. Orient the
path from such an end. Set each conflict edge to favor its tail.
All counts from \(m_0\) through this new count have been attained.
Each vertex run obtained by cutting the conflict edges now starts
in disagreement, either for the endpoint reason or because a
conflict enters it. Switch off the preferred choices within each
run successively in the forward direction. Each step starts at a
disagreeing vertex and adds at most one new disagreement. All
vertices eventually disagree.

Now suppose both ends have preferences. For \(c=0\), using preferred
choices throughout gives zero disagreements. Turning off consecutive
runs of edges realizes every count from two through \(n\). For
\(c>0\), orient as before and set all conflicts to favor their
tails. This gives precisely \(c\) disagreements, with all counts
from \(m_0\) through \(c\) attained along the way. Write \(r\) for
the number of vertices of the first run. The other \(c\) runs
start in disagreement and can give all counts from \(c\) to \(n-r\).
The first run independently contributes zero or any integer from
two through \(r\). If \(n-r>c\), these translated intervals suffice.
If \(n-r=c\), all runs except possibly the first are singletons.
Reverse the orientation and restart from a minimizing assignment.
The new first run has size one, and the remaining runs give the
counts through \(n-1\). This proves the assertion.

With \(P(n)\) the greatest power of two at most \(3n\), we have
\[
                  2\le(P(n)-n)/2\le n-1.
\]
Indeed \(P(n)\ge n+4\) for even \(n\ge4\), and \(P(n)\ne3n\).
Disagreement counts correspond to actual simple cycle lengths
\(n+2m\) exactly as in the all-doubled case. Hence avoidance of
dyadics forces \(m_0>(P(n)-n)/2\). In particular an even cycle
that is straight except at at most one site is impossible here too.

## Starting at the distinguished link

Run the [odd-return construction](star_lifts.md#odd-returns-and-the-choice-of-a-new-link)
starting at \(x\) with the fixed link to \(y\). The two doubled
classes at \(y\) use distinct leaf pairs, so their union contains
every leaf. Choose a straight continuation at \(y\). Both special
vertices have now been visited. Every newly visited vertex has
three doubled classes, so all further straight continuations and
the choices of a shortcut-compatible departure are as before.
In particular the first exit \(v_1\) is neither \(x\) nor \(y\),
since a nonbacktracking first return has at least three edges.
Each detected return cycle is odd, by the preceding interpolation
if it uses \(xy\), or by the all-doubled argument otherwise.

At the final return to the older path, the same construction gives
\(k\ge1\) independent odd differences \(\delta_i>0\), with
all lengths
\[
          n=N-\sum_{i\in I}\delta_i,\qquad N\ge2k+\sum_i\delta_i,
\]
and a physical assignment on each such cycle with at most \(k+1\)
disagreements. The only fixed link was an original straight step,
never a recorded shortcut, so no choice of a link on a shortcut
is lost. Even if the first retained segment uses a portion of
the original path backwards, the physical links there can simply
be read in reverse.

For every even length \(n\) obtained, both interpolation arguments
give
\[
                       3n/2<P(n)\le n+2k .
\]
To check \(P(n)<2n\), only \(n=2k\) could cause difficulty since
all the lengths are at least \(2k\). At equality the first retained
segment has length one, every later completed segment has length
two, and the final closing segment has length one. The link \(xy\)
cannot be present. It could only occur within the first completed
segment of the original construction, and if that segment is
retained, its chosen portion ends at \(v_1\notin\{x,y\}\).
One edge ending there cannot be \(xy\). The closing segment and
later completed segments do not use this initial edge, since their
new vertices and their starting exits are different from \(x,y\).
Thus the all-doubled inequality \(P(n)<2n\) applies at equality
as well.

These are precisely the two bounds used in the
[all-scale arithmetic](star_lifts.md#why-some-choice-must-hit-a-dyadic).
They contradict the independent odd differences. This proves the
extension, without placing any extra edge in the physical lift.
