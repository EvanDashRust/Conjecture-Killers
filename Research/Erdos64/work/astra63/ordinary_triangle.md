# From a bare terminal triangle to the first interval

Use the hypotheses and ordinary lengths of the
[all-rung exclusion](ordinary_rungs.md). In particular
\(b=2d+2\) without any missing terminal length. Call an
active or disjoint step an interval. At a terminal with
a bare triangle we examine the steps up to the first
interval, which exists by that exclusion.

We use the ordinary [one-move](one_move_chart.md)
and [two-move](two_moves_ordinary.md) chart estimates.
After the triangle and one bare move on one rail or both
rails, a disjoint step gives \(O\ge3\) except in the
[exceptional hexagon](unprotected_triangle.md#the-equality-interval)
after one move, with \((f_i,F_i,U_i)=(3,5,7)\) at both
outputs.

**Claim.** At a bare terminal triangle the next listed step
is an interval. Its preceding gap consists of one or two
moving rails, with no further rung. If these rails have
total surplus at most one, this interval gives \(O\ge2\)
except for the hexagon or the seven-site active prefix
identified below. With larger surplus it also gives
\(O\ge2\). Each exception forces \(I\ge2\) before any
subsequent rung, and gives \(O\ge2\) after any subsequent
interval.

## Consequences of an extra rung

Use \(H_0,\Phi,\Psi,I,O\) from the [ordinary budget](core_budget.md).
All incoming estimates are at least minus one and outgoing
estimates are at most five. There is a nonempty gap after
the initial triangle by the
[degree argument](repeat_rung.md#a-bare-triangle-forces-one-bare-move).
Let \(\Sigma\) sum the surpluses of the moving rails on the
gap. Direct extension gives \(H_0=\Sigma-2\) at the next
listed step. Indeed with one rail of minimum \(m\) and
maximum \(B\), the data are
\[
              f=(1+m,1),\qquad F=(1+B,2).
\]
With both rails moving they are \(f_i=1+m_i,\ F_i=2+B_i\).

Suppose the next step is a rung. A long rung of length
at least fourteen would give \(O\ge H_0+14>5\).
Thus the rung is unit and the
[first-gap argument](ordinary_rungs.md#the-first-gap-after-a-bare-end)
forces two nonbare rails. At this pair before the rung
\(I_L\ge H_0+1\ge1\). Let \(I_R\) be the estimate arriving
from the opposite terminal, also omitting this rung.
Whenever \(I_R\ge1\), the
[common bound and Test 2](ordinary_rungs.md#a-common-bound-at-either-kind-of-end)
apply verbatim. They give
\[
 1\le I_R\le5-\Sigma-2(|m_1-m_2|-1)_+,\qquad
                 \Sigma=4,\qquad I_R=1 .                 \tag{1}
\]
These comparisons only use the two approach families
and the unit rung.

The opposite terminal cannot have two nonbare arms and
a rung, nor a triangle and a second rung before its first
interval. Each would give at least one arriving from the
right. The left estimate would likewise propagate to that
opposite pair, so the [same tests](ordinary_rungs.md#comparisons-with-two-nonbare-pieces)
force a surplus sum of at least three there. Together with
four from the left this exceeds the total available six
by the budget at the two terminal rungs. The sets of pieces
are disjoint since there is an interval between the two
tested rungs. An extreme mixed rung or long rung was
[already excluded](rung_two_gaps.md#long-rungs-and-mixed-arms)
without any deficit hypothesis.

Consequently it suffices to obtain \(I_R\ge2\) at the
tested unit rung from an end starting with an interval
or with a bare triangle and no further rung before its
first interval. Indeed this contradicts (1). All the
remaining arguments are local to such an approach.

## Ordinary positive estimates

An active step gains at least three over \(H_0\) by
[strict active transport](strict_active.md). With an
exterior two-edge path between the inputs, this gain
is at least seven by the
[ordinary active comparison](fork_active.md#charging-the-output).
In particular two bare raw arms or a triangle with one
bare move give \(O\ge5\) at a first active step.

For a disjoint interval use the smaller proper minimum
matching sum \(A\) and larger unrestricted maximum
matching sum \(G\). The [matching bound](small_matching.md)
and reversed [prescribed-input comparison](unprotected_plus_two.md)
give
\[
       Z'\le Z+A,\qquad
       \Psi'\ge H_0+G-2A\ge H_0+4,\qquad
       \Phi'\ge H_0+2 .
\]
The last inequality prescribes the exit minimizing \(F'\).
All two-contact and interval conditions are those of
the ordinary budget.

Thus either kind of step gives \(O'\ge2\) if \(H_0\ge0\).
At \(H_0=-1\) only a disjoint step with equality in the
prescribed-input bound needs attention. This means exactly
one nonbare terminal arm or moving rail of surplus one.
Its minimum is at least nine. In particular the long
input has \(f_i\ge9,\ F_i\ge2f_i-1\) and the other has
\(f_j\le2\). In the [two equality graphs](input_equality.md)
every proper minimum is at most three. Thus
\(Z'\le2f_j+6\) via \(j\), and both clean maxima are at
least \(F_i+1\ge2f_i\). This gives
\(\Phi'\ge4(f_i-f_j)-12>1\).

At \(H_0=-2\), a first disjoint interval without a
triangle gives \(O'\ge2\) by the
[ordinary bare chart](bare_ordinary_chart.md). The
disjoint intervals after a triangle and bare moves are
precisely the two chart cases specified at the start.
It remains to check the active step after two bare moves
and the persistence of the bounds.

## A weak active step after two bare moves

Write \(a,w\) for the inputs and \(z,w\) for the outputs,
with \(w\) stationary. The input has \(f_a=f_w=2\) and
\(F_a=F_w=3\). There are exterior \(a,w\) routes of lengths
three and four. Thus the active interval has no \(a,w\)
route of length four or five.

Use \(D,B,P,M,N\) local to the
[active comparison](fork_active.md#local-comparisons).
If the three ordinary inequalities
\[
 M+N\ge2D+8,\qquad N+B\ge2D+7,\qquad
             \max(M,N+P)\ge2D+7
\]
all hold, the output is at least \(H_0+7=5\).
If any fails, the proof there gives direct links and
\(N\le13\). Specifically these are the small-\(N\) cases
of the comparisons for the moving paths and the suffix
through the moving input. In the last comparison, all
approaches being nonedges would already give
\(M\ge2D+7\).

Apply the [one-spare theorem](spare.md) inside the
interval at \(z,w\), allowing \(a\) as spare, with the
same removal of \(w\) if it is a leaf. The order-seven
and order-eight rows give a forbidden \(a,w\) route
of length four or five, since before restoring a leaf
they contain lengths three and four between every pair
of bivalents. Thus only the triangle row is possible.
The moving block is a triangle \(a,z,v\) with \(vw\)
the only link, since a moving block has at least three
sites.

This seven-site prefix, including the two bare moves,
gives
\[
  f=(3,2),\qquad F=(5,5),\qquad U=(6,6),\qquad
                      H_0=0,\quad O=1
\]
in order \(z,w\). Indeed the moving triangle allows
one or two edges from \(a\) to \(z\), the route to
\(w\) avoiding \(z\) from \(a\) costs two, and unrestricted
crossings \(a,w\) and \(w,z\) have maximum three.
The prefix contains \(z,w\) routes of all lengths two
through six. Use \(z,v,w\), \(z,a,v,w\), and approach
\(a\) from \(z\) by one or two edges before taking the
exterior lengths three or four.

## Leaving either weak prefix

For the seven-site prefix a nonbare move already gives
\(I\ge2\) by [rail transport](paid_rails.md) from \(O=1\).
With no movement or just bare movements the new \(H_0\)
is at least zero. If one rail moves, the two clean maxima
are at least six and the short sum is at most six.
If both move the corresponding bounds are seven and seven.
A further interval therefore gives at least two. A unit
rung cannot be next, since the available inter-site lengths
two through six extend by the number of moves, zero, one
or two, and contain three or seven after this extension.
A longer rung gives at least fourteen over \(H_0\), impossible.

For the exceptional hexagon the prefix has
\(f_i=3,\ F_i=5,\ U_i=7\) and inter-site lengths two
through seven by the [explicit paths](critical_chain.md#the-exceptional-prefix).
One moving nonbare rail of minimum \(m\) and maximum \(B\)
gives
\[
   Z'\le6+m,\quad \min F'\ge7,\quad \max U'\ge7+B,
   \qquad \Phi'\ge 2+B-2m\ge2.
\]
If both rails move the new \(H_0\) is at least the sum
of their surpluses, since each unrestricted prefix can
extend cleanly from seven. Thus \(I'\ge2\) if either
is nonbare.

With no move or just bare moves a unit rung is again
excluded by the inter-site lengths. The clean sum is at
least minus two, ruling out a long rung. Two bare moves
give \(H_0\ge0\) and hence output at least two at any
interval. For one bare move we have \(H_0\ge-1\), since
the clean maxima are at least six and seven and the
short sum at most seven. An active step suffices.
For a disjoint step output below two would require
prescribed-input equality. Both equality graphs have a
path of length two or three between inputs \(c,d\),
impossible since the available exterior lengths now
include five and six.

Without movement, an active step has the exterior two-edge
path. For a disjoint step keep just that two-edge path
on the exceptional side and use its middle site as a
temporary terminal. The [ordinary bare chart](bare_ordinary_chart.md)
gives \(O\ge2\) for this comparison. Its hypotheses involve
only the interval, its two bare arms and the two-contact
bounds. Every such path into the interval can instead
start with a clean exceptional approach of length five
to the same input, gaining four in the long estimates.
In the short comparison use length three, adding at most
two to each minimum. Thus the original \(O\) is at least
the same.

In every case, once \(I\ge2\) or \(O\ge2\) has been
obtained, it propagates to the next tests. In particular
the opposite approach in (1) has \(I_R\ge2\), which is
the desired contradiction.

## Degree restriction on the seven-site prefix

In the seven-site case the moving exit \(z\) has exactly
one incidence in the suffix. Indeed suppose it has at least
two. Discard the prefix except for \(z,w\) and replace it
by a fresh triangle on \(s',u',w\) and the edge \(u'z\).
The only possible bivalents in the new connected graph
are \(s',t\), since the suffix has at least one incidence
at \(w\) by the original degree there. The graph is smaller.
It is dyadic-free since the new inter-exit routes of lengths
two and three both existed on the old side.

The replacement has short approaches \(2,1\) to \(z,w\),
clean maxima \(2,2\) and unrestricted maxima \(3,2\).
Cut any new terminal path where it switches to the suffix.
There is just one switch since the ends are on opposite
sides and there are only two exits. Replace the prefix
by a shortest old clean approach at the same exit, which
is only one longer than the corresponding new minimum.
Thus the new distance is at least \(d-1\). Separately
replace it by a longest old approach, using the clean
family if the suffix visits the other exit, unrestricted
otherwise. The old maximum in that family is at least
three greater than the new maximum. Consequently the new
maximum is at most \(2d-1\), contradicting the
[two-edge margin](detour_margin.md).
