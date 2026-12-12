# Counting disjoint steps in an arbitrary critical chain

Work with the [smallest critical subgraph](smallest_critical.md)
in the disjoint-mark case. Use any maximal chain and the list
of steps in the [chain budget](core_budget.md). Call a step
a region if it is an end with more than two marks, an active
overlap, or a disjoint interval between successive pairs.
Only the last kind counts as a disjoint step here. The other
steps are rungs. Gaps carry private rails.

**Bound.** Each disjoint step is the first region from a
two-mark end. Thus there are at most **two** even among
arbitrarily many overlaps, at most one if either end has
more than two marks, and none if both do.

## Obtaining a positive estimate

The goal from an end is to obtain \(O\ge1\) after a step,
or \(I\ge1\) after a gap. This persists by the
[transport inequalities](core_budget.md#the-cost-of-one-step)
up to the input to each subsequent region, regardless of
intervening rungs, overlaps or disjoint steps.

An end with more than two marks achieves this at its first
region. At a two-mark end we can apply the local alternatives
[before the first region](critical_general.md#reaching-a-first-region).
That proof works here since nonbare private arms and moving
rails have positive surplus, and nonbare rungs have length at
least eleven. At an extreme rung the budget in \(Y\) permits
total cost two in place of zero. The opposite end costs at
least minus one, so a rung of length eleven is still impossible
there. The other uses of strictness in those alternatives are
positive lower bounds, independent of the final budget.

Consequently after the first region the estimate is
positive with just one possible exception. Indeed alternatives
1 and 2 yield positivity. Alternative 3 would require a
disjoint step (an active step gains three), with bare arms
and zero, one or two bare moves before it. Zero and two moves
give positivity by the [strict weighted end](weighted_strict.md)
and [two bare moves](two_bare_moves.md). These arguments use
only local degree and length comparisons and the two sibling
tests, still valid by comparison with the larger least narrow
graph. With one move the [triangle proof](unprotected_triangle.md)
forces the exceptional prefix if positivity fails. The data
at both exits \(x,w\) are then
\[
                       (f_i,F_i,U_i)=(3,5,7).
\]
In particular \(O=0\), so any nonbare movement in the next
gap gives \(I\ge1\). If both rails move by bare edges,
the two new clean maxima are at least eight by using the
old unrestricted paths and \(Z'\le8\), so \(I'\ge1\).

## The exceptional prefix

The physical edges used are the triangle \(s,u,b\), the
edge \(ua\), the cycle \(a,x,r,b,k,w,a\) and the chord
\(rk\). Paths between \(x,w\) on this side realize
**all** lengths two through seven. One list, in order, is
\[
             xaw,\ xrkw,\ xrbkw,\ xrbuaw,\
             xrbsuaw,\ xrkbsuaw .
\]
Thus a path on the opposite side between the pair sites
has length at least seven, by octagon exclusion. With
one forward bare move on one rail, the new pair has
exterior lengths three through eight and every connection
on the remaining side costs at least six.

With no move or just one bare move, a further unit rung
is therefore impossible. A longer rung would give
positivity as \(H_0\ge-2\) in either case. With one
bare move \(H_0\ge-1\) since the clean maxima are at
least six and seven, and \(Z'\le7\). Thus any next
disjoint step or active overlap yields positivity.
With no move an active overlap does too.

In fact a disjoint step immediately following the exception
with no intervening resources is impossible. Keep only
the two-edge path \(x,a,w\) on the exceptional side, with
\(a\) now a terminal, and keep the whole remaining side.
Each of \(x,w\) has two neighbors in the next interval
by the [chart lemma](chart_ports.md), and so has degree
at least three in the smaller subgraph. The other degrees
are sufficient, and connectivity follows since every
retained component reaches \(x\) or \(w\). Each path
from \(a\) to the opposite terminal can be lifted to a
path in \(Y\) longer by two, or separately by four,
using a clean approach of length three or five in place
of its first edge. Thus if \(D\) was the distance in
\(Y\), the new distance is at least \(D-2\) and the
new maximum at most \(2D+1-4\). This contradicts the
choice of \(Y\).

## Only terminal disjoint steps

Suppose a disjoint step has already passed at least one
region on each side. By the [two-sided proof](critical_interior.md)
one incoming \(I\) is at most zero. Thus this side uses
the exceptional prefix and then one bare move, as above.
It has \(H_0\ge-1\), and the input pair distance within
the interval is at least six.

Write \(A,G\) for the smaller proper minimum matching sum
and larger unrestricted maximum matching sum in the step.
Each of the two complementary chart traversals contains a
path between these inputs and at least one additional edge.
Therefore
\[
                   G\ge\max(14,3A),\qquad G-2A\ge5 .
\]
Use the [classification at a prescribed input](input_equality.md)
in reverse, prescribing the output minimizing the outgoing
clean maximum. Neither equality graph can occur since
each has only six vertices. Consequently the
[step estimate](core_budget.md#the-cost-of-one-step)
improves here to
\[
      \Phi'\ge H_0+3\ge2,\qquad
      \Psi'\ge H_0+G-2A\ge4,\qquad O'\ge2 .
\]
Joining at the output forces \(I\le0\) from the other
side. Thus it too has an exceptional prefix followed by
one bare move, and \(H_0\ge-1\). Use both incoming
clean maxima with a longest unrestricted matching in the
step. These are two physical terminal paths taken separately.
Their total exceeds twice the sum of the two incoming
short sums plus \(2A\) by at least
\[
                        -1-1+G-2A\ge3 .
\]
But the two short sums plus \(A\) total at least twice
the terminal distance by the short matching. This contradicts
criticality, which allows only two extra edges.

Thus each disjoint step is the first region seen from
at least one end. Such an end necessarily has two marks.
This proves the bounds. No count of active overlaps follows
from the assignment alone.
