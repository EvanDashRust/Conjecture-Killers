# Transport through all overlaps of a terminal core

Work in the [least narrow graph](core_detour.md), in the
2-connected case with disjoint marks. Let the physical maximum
and minimum terminal lengths be \(b,d\). Use one maximal
chain of separating pairs in the auxiliary graph obtained
from the core \(K\) by adding the source adjacent to \(L\)
and the sink adjacent to \(R\). Both connections are
**only for ordering**. This graph is 2-connected since
\(K\) is and both sides have at least two distinct marks.
All path lengths below use the original graph and its private
arms. Every pair in the chain is a pair of core sites.
For a two-mark end, the whole mark pair belongs to the
chain at its extreme since it is comparable with every pair.

**Theorem.** At any string of consecutive overlaps in this
chain, the outgoing \(I'\) dominates the incoming \(O\) of
[full transport](full_transport.md). This is independent of
the number of stationary-site changes or of the sizes of
pieces attached at a pair. The following end conclusions
hold whenever all the steps *between the two indicated
estimates* are overlaps.

* A side with at least three marks gives \(O\ge0\) at
  the nearest pair, strictly positive if it shares a mark
  with that pair.
* A two-mark side with a first overlap in which the
  stationary site has an internal contact gives
  \(O\ge\sum_i\sigma_i\) after that overlap. The same
  nonnegative bound without the surplus term holds if
  the first step goes to a disjoint pair.
* If these two end pieces do not use the same step, both
  estimates must be zero and \(b=2d\).

The local end bounds themselves do not need any hypothesis
on subsequent steps.

## Geometry of an overlap

Use the [open-side decomposition](pair_pockets.md#where-the-omitted-components-go).
In particular an interval between \(X=\{a,w\}\) and
\(Y=\{z,w\}\) has interior \(T_X\cap S_Y\). Omit the
edges and components assigned to the pairs themselves.
The interior has no marks, since any left mark outside
\(X\) is in \(S_X\) and similarly on the right. Every
interior site retains all its incidences, at least three.
Every such site can reach \(a\) avoiding \(w,z\), by
going towards the source in \(S_Y\) up to first contact
with \(X\), and likewise reaches \(z\) avoiding \(a,w\).
There is an \(a,z\) path avoiding \(w\), by following
a terminal path avoiding \(w\) between the two pairs.

After deleting \(w\), the ends \(a,z\) lie in a common
block, possibly a bridge. Otherwise an internal junction
\(v\) separates them. Then \(\{v,w\}\) is a separating
pair strictly between the given pairs, impossible. Indeed
a terminal path avoiding \(w\) must pass from \(a\) to
\(z\) in the interval. The new source component contains
\(S_X\) and \(a\), misses \(z,w\), and is contained
in \(S_Y\) with \(v\) missing. The block covers every
simple \(a,z\) path. An additional component off it attaches
in this deletion at a single site, necessarily internal by
the two reachability facts. It also sees \(w\) by
2-connectivity.

Consequently either the stationary site is isolated, or
the moving block is 2-connected and has a link to the
stationary site from an internal site. In the latter case
a component off all three ports touches all three. Indeed
the component of the moving block off its ends containing
the link site sees both ends by 2-connectivity. This
verifies all the hypotheses of the [active overlap
inequalities](active_overlap.md).

## Composition and ends

For each active overlap use \(O'\ge I\) from that proof.
Between active overlaps use the [private rail estimate](paid_rails.md)
\(I'\ge O\), allowing an empty string by \(I\ge O\).
These compose from left to right, beginning and ending with
possibly empty private strings. Pair resources at joins can
be ignored since adding them cannot decrease the estimates.
Use only resources on the indicated side of each join.

At an end with nearest pair disjoint from all marks on that
side, or at a two-mark end followed by a disjoint step, use
the [weighted end proof](weighted_first.md). At a shared
first pair \(\{a,w\}\) with at least three left marks, take
the components of \(K-\{a,w\}\) meeting \(L\), with their
incidences to the exits. They see both exits and the completion
by \(aw\) is 2-connected by the one-deletion test in \(K\).
The exterior edge at \(a\) exists since \(a\notin R\) and
the far component sees both exits. A single blocker other than
\(w\) between \(L-a\) and \(w\) avoiding \(a\) would,
with \(a\), give an earlier pair. Hence the [shared end
proof](weighted_shared_end.md) gives \(O\ge1\).

This last argument is for \(a\in L,\ w\notin L\).
If both exits are left marks, let \(m_a,m_w\) be
their arm minima and \(\sigma_a,\sigma_w\) their
surpluses. A component of \(K-\{a,w\}\) containing
a further left mark gives a path between the exits of
length \(h\ge2\). For \(i,j\) the two distinct exits
we have
\[
 f_i\le m_i,\quad F_i\ge2m_i-1+\sigma_i,\qquad
 U_i\ge2m_j-1+\sigma_j+h .
\]
Thus \(\Psi\ge2\), and \(\Phi\ge1\) if
\(h+\sigma_a+\sigma_w\ge3\), or either shortest
length improves on its arm minimum.

In the remaining case \(h=2\), both surpluses are zero
and the minima differ by the [sibling exclusion](core_detour.md#two-arms-on-the-same-side).
Say \(m_a<m_w\). Both marks have degree two in \(K\)
by edge and order minimality as in the shared-end proof.
Both have an exterior incidence and an edge to the common
middle site \(i\). After deletion of \(i\) no additional
site on this side could reach the exits, so by 2-connectivity
\(i\) itself is the further left mark. As \(f_w=m_w\)
its arm minimum is at least \(m_w-1\ge m_a\).
Hence \(F_a\ge2m_a\), \(F_w\ge2m_w-1\), and
\(U_a\ge2m_w+1\), giving strictness again.

At a two-mark end followed by an active overlap, use just
the two arms initially, so \(F_i=U_i=2f_i-1+\sigma_i\).
Writing \(\Sigma=\sum_i\sigma_i\), we get
\(\Phi=\Sigma-2\). By the [two-extra-edge estimate](active_overlap.md#consequence-for-transport)
we have \(\Phi'\ge\Sigma\). Also the unrestricted routes
of lengths \(M,N\ge D+2\) give
\(\Psi'\ge\Sigma-2+M+N-2D\ge\Sigma+2\).
Hence \(O'\ge\Sigma\).

Finally the [joining inequality](full_transport.md#two-estimates-at-the-same-cut)
gives \(0\ge2(b-2d)\ge O_L+O_R\) in the stated
configuration. This proves the assertions. None of them
assumes that a whole chain of pairs has only overlaps.
