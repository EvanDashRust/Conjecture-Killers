# Transport through arbitrary private rail pieces

Use a separator chain in the [projected core](core_detour.md)
and the notation \(F,U,f,Z,I,O\) of
[full transport](full_transport.md). As there, omit pair edges
and components hanging just at a pair from the intervals.
All comparisons concern physical paths.

Consider a consecutive run of overlaps in which each interval
consists of a transit from the departing port to the arriving
one and the isolated stationary port, after the pair resources
are removed. Allow arbitrary internal structure in this
transit. A run of unit edges is one instance.

**Theorem.** The outgoing \(I'\) is at least the incoming
\(O\) for such a run. The length or number of the transits
does not enter the bound. It applies to runs between disjoint
steps and to prefixes already carrying the incoming bound.

## The rails

The moving port's successor inherits its rail name. The two
rails are disjoint because a freshly appearing site has
never occurred before, by the interval property. Break the
run at **every internal pair** having a physical pair edge or
a component attached just there. Each such pair admits a
rung, a simple physical path across it, using only resources
of that pair. Assign it to the break and use it once. As
in [the chain decomposition](pair_pockets.md#where-the-omitted-components-go),
vertices introduced and then dropped strictly within one
remaining run have all their incidences within the run.
Here one uses the auxiliary graph with terminals adjacent to
the mark sets for the ordering. Such internal vertices are
not marks, as a mark would be accessible from its terminal
on the other side of an intervening pair.

Take one resulting piece. Either rail that moves at all is
a connected physical graph between its initial and final
sites. All other sites on it have degree at least three
within it. Completion by its end edge is 2-connected if
there are interior sites. Indeed an interior part stranded
away from the surviving ends after one deletion would also
be stranded in the 2-connected core. By the same argument
as for [terminal arms](core_detour.md#core-and-arms), the
minimum \(D\) and maximum \(B\) on this rail satisfy
\[
                      B=2D-1+\sigma,\qquad \sigma\ge0 .
\]
This uses minimality in the narrow class after removing
leaf ends, and holds also for a single edge. It is the
**whole rail between breaks** to which this test applies.

## A piece with one moving rail

Write \(a,w\) for the input sites and \(z,w\) for the
outputs. We have
\[
 Z'\le Z+D,\quad F'_z\ge F_a+B,\quad U'_z\ge U_a+B,
                    \quad F'_w\ge U_w .
\]
The last inequality uses freshness of \(z\). We claim
\(I'\ge O+\sigma\).

If \(U_w=\max U\), use
\[
 I'+2Z'\ge1+F'_z+F'_w\ge 1+B+F_a+U_w.
\]
Otherwise the maximum unrestricted prefix at \(a\) can
extend directly, giving
\[
 I'+2Z'\ge U_a+B+\min(F_a+B,U_w).
\]
For the \(U_w\) term use \(O+2Z\le U_a+U_w-1\).
For the \(F_a+B\) term use \(O+2Z\le U_a+F_a\)
and \(2B-2D\ge\sigma\). This proves the claim.

## A piece with both rails moving

Now the two final sites are both fresh. Each unrestricted
prefix can be independently extended cleanly along its own
rail by its maximum. Therefore
\[
 I'+2Z'\ge1+\sum_i F'_i
    \ge1+U_1+U_2+\sum_i(2D_i-1+\sigma_i).
\]
Using \(Z'\le Z+\sum_iD_i\) and the same \(U_1+U_2-1\)
bound gives \(I'\ge O+\sum_i\sigma_i\).

## Rungs and composition

At a break, adding the rung makes the new unrestricted
maximum at either site at least the opposite clean maximum
plus one. The clean lengths do not change, since using this
rung would visit both boundary sites. Thus \(\max U\ge
1+\max F\) and \(\min U\ge1+\min F\) after the addition.
It follows that the new \(O\) dominates the previous \(I\).
This composes the estimates and proves the theorem, with
the sum of the rail surpluses as additional gain.

The argument does not cover a moving piece where the
stationary site has its own incidence inside that piece.
Ignoring that incidence can leave a third deficient site
on a rail, so the displayed lower bound for \(B\) would
need a new proof there.
