# Changing the shared vertex

Use the graph and maximal chain in the [separator budget](separator_budget.md).
Assume \(s,t\) bivalent, \(d\ge3\), \(H+st\) 3-connected and
\(H\) square- and octagon-free. Call a step an overlap if its
pairs share a site, and elementary if in addition its region
consists of only three sites.

**Theorem.** Suppose the overlaps, if any, form one consecutive
string, in any position including either or both ends. If none is
elementary, \(b>2d\). The shared vertex may change at every
step, and all degrees above the minimum are unrestricted.

The argument below also gives criteria for multiple strings and
for strings mixing elementary and larger regions. It does not
bound the number of such strings in a general graph.

## Three proper routes

In an overlap with pairs \(\{a,w\},\{z,w\}\) call \(a\)
the disappearing site and \(z\) the new one. Discard the two
pair edges. Let \(D\) denote the minimum length from \(a\)
to \(z\) avoiding \(w\). In a non-elementary overlap **each**
of the three pairs among these sites has a path of length at
least \(D+1\) avoiding the third.

For \(a,z\) this follows from the [punctured graph lemma](apex_width_one.md),
with at least \(D+2\) except for a triangle after deleting \(w\).
For \(a,w\) consider the 3-connected cap minus \(z\), which is
2-connected. Any interior neighbor \(v\) of \(z\) lies on a simple
\(a,w\) path there. Such a path avoids the added edge \(aw\),
since it passes through \(v\). There is at least one such neighbor
by the degree of \(z\) in the cap. The part from \(a\) through
\(v\) has length at least \(D-1\) by appending \(vz\). If the
whole path cannot exceed \(D\), then each such \(v\) sees \(w\).
There cannot be two by square exclusion. Thus \(az\) is an edge
by degree at \(z\), giving \(D=1\), impossible since the path
through \(v\) has length at least two. The remaining pair works
in reverse.

## Through a whole string

For \(m\ge1\) consecutive non-elementary overlaps start at the
first disappearing site \(i\) and end at the last new site \(j\).
Write \(T=\sum D\). There are two paths of length at least
\(T+m\), with different guarantees.

* One follows the **new** site at every step. It avoids the other
  initial site. A new site has never occurred earlier in the
  chain, so it can always be reached from the current site by
  one of the three proper paths.
* The other is constructed in reverse, again following the new
  site in that direction. It ends cleanly at \(j\), avoiding the
  other final site, and starts at \(i\) in forward order.

Only the current site and the fresh site occur among the three
ports of each step. By the interval property no previously used
site is encountered again. The two paths need not be disjoint.
In the notation of [individual charges](moving_charge.md), the
first path can extend the unrestricted prefix at \(i\). The
second can extend a clean prefix there to give a clean path at
\(j\). The unused initial site may persist in the final pair,
which is harmless precisely because the prefix in this second
comparison is clean. Consequently
\[
 U'_j\ge U_i+T+m,\quad F'_j\ge F_i+T+m,\quad
 Z'\le Z+T,\quad c'_j\ge c_i+2m.
\]
The short bound just follows the moving edge of the pair and
leaves the stationary site unchanged at each step, using shortest
proper routes.

If the string starts at \(N(s)\), then \(c_i=-2\) before it.
In the first region the triangle exception is impossible.
Indeed if deleting \(w\) leaves the triangle \(a,u,z\),
then \(uw\) is present and \(s,a,u,w\) form a square. Thus
the forward route gains an extra unit at its first step, giving
\(c'_j\ge 2m-1\). The same estimate holds from the opposite end.

## Closing

With at least one disjoint region on either side of the string,
start the individual estimate at the first such region at each
terminal. Both exits have charge at least one by
[the strict estimate](exit_charge.md). Both charges remain at
least one through consecutive disjoint steps, since available
pairs contain a perfect matching. Extend across the string and
join the two comparisons at \(j\) as in the [one-site proof](moving_charge.md).
If the string reaches a terminal pair on one side, use the
\(2m-1\) estimate from that end. If it runs from \(N(s)\) to
\(N(t)\), then \(m\ge2\) since the outer pairs are disjoint.
At \(N(t)\) we have \(U'_j,F'_j\le b-1\), \(Z'\ge2(d-1)\).
Thus \(2(b-2d)+2\ge c'_j\ge3\). With no overlaps the
[disjoint case](end_charge.md) applies.

This proof also handles multiple such strings provided that
between the last new site of one and the first disappearing site
of the next there is a sequence of available pairs. At a common
cut one can always join the left and right estimates whenever
the two charges at the same site have positive sum.

## Mixed strings

More generally take a string containing \(m\ge1\) non-elementary
overlaps and any number of elementary ones. In a forward path,
at every non-elementary step move to the new site. At an elementary
step follow the current rail, staying put if it is stationary and
otherwise using the actual edge. Use the same rule backwards for
a second path. The forward output site \(j\) is independent of
the input, because the last non-elementary step fixes the output
there. The reverse output \(i\) is likewise independent of its
input. Use \(i,j\) for the two ends of both paths. As before the
forward path avoids the unused starting site, and the reverse
one avoids the unused final site. A stay means continuing from
the same vertex without adding an edge or another visit.

Let \(r\) be the total count of stays in the two paths. Each
costs one against the short sum, since elementary \(D=1\).
Thus
\[
                   c'_j\ge c_i+2m-r.
\]
In particular a single mixed string between nonempty disjoint
chains suffices whenever \(r\le 2m+1\). This test counts stays
on the actual two trajectories. Replacing one of them by a
path that returns to an earlier stationary site would not give
the estimate.
