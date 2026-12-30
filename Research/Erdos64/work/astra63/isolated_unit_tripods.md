# A close pair opposite the unit foot

30 December 2026 UTC. Transfer of the
[direct five-rung reduction](five_rung_windows.md) and
[two-turn closure](ordered_donor_turns.md) to one class of
tripods on the same stopping path A. The modified A used
below need not be maximizing. Only certain local cost
comparisons need to be checked again.

Take \(d=2^{(\log_2 m)^a}\), fixed \(0<a<1\), and
\(F=2^{(\log_2 d)^{1/10^8}}\). Suppose there are at least
\(m/F\) vertex-disjoint bare tripods with open parts off
A in its permitted domain. Require them to avoid the
preliminary return cut and protected sites. Write the
three feet as x,y,z, with center u. Assume

* the x-arm is a single edge and x is at logical separation
  at least d on A from both y,z,
* the closed interval between y,z has at most F steps of A,
  and the other two arms each have length at most F.

Then this is impossible.

## 1. A genuine route with unit rungs

Orient y,z in A order. Remove tripods whose short closed
interval meets a protected step, the preliminary cut or
a nonbare step. This costs \(O(F)\) per exceptional site
by the distinct contacts, hence \(o(m/F)\) in all.
Greedily choose a subfamily for which these short intervals
are disjoint, and no x is in any selected interval. Each
choice excludes \(O(F)\) others, counting both conflicts
with the interval chosen and intervals containing the x
chosen. We keep \(\Omega(m/F^2)\) tripods.

Replace every selected interval by its y,u,z route. This
gives a single simple path \(A'\) retaining both protected
steps, with direct unit chords xu. Every replacement
costs at most its old bare interval by the actual
maximization on A. Conversely an individual replaced
portion lost at most F steps. Thus the distance from x
to u on \(A'\) is at least \((d-2F)/F\). Indeed the
two old tips y,z were both that far from x before
the local changes, and all other whole intervals retain
at least a \(1/F\) fraction of their own length. Hence
we may use span \(2^{(\log_2 m)^{a'}}\) at \(a'=a/2\)
and the looser rung density
of [five rungs §3](five_rung_windows.md#3-a-ratio-scale-consequence).
The stopping parameter m and upper bounds are retained
from the original A. There is no need to measure m by
the potentially smaller total length of \(A'\).

All returns off \(A'\) avoiding the common preliminary
cut are bare. To see this, take the original surviving
A vertices as the base set and their return core in the
domain minus the cut. Every new vertex of \(A'\) lies
in that core by its own y,z passage. All A steps
surviving the cut are bare and so are all proper
returns. Thus the entire return core has bare edges.
A path between distinct core sites stays in this core,
by [the return-core property](r2.md#the-return-core-and-a-separator-lemma).
This applies after the change to \(A'\).

The five-rung proof and its exterior matching tests use
only real independent terminals, the protected exterior
unit, the upper price bound, and the dense direct edges.
All apply verbatim to \(A'\). In particular this gives
the ordered disjoint intervals and their common sparse
cut on \(A'\).

## 2. The local comparison on the modified rail

A replaced interval has an old side on A and a new side
on \(A'\), each retaining its two endpoints. Enlarge
the label set used in
[two turns §1](ordered_donor_turns.md#1-result)
by the two entire sides of each such interval touched
on either side by a label. Mark every rank bucket
meeting these new labels. The increase is a factor
\(O(F)\), since the unions of the two sides of distinct
changes are disjoint. This does not affect the counts
there, since F is negligible compared with every
fixed positive power of \(B_0\) at both possible
values of V. One may always use the enlarged bound
\(O(F(m/V)\log m)\) in that proof. The distant-link
property is preserved by further deletion.

Consider a same-rail proper passage R in the local test
of §2 or §4 there, with the gap it replaces of length
at most P on \(A'\). Both its endpoints are local
contacts. We claim its length is \(O(PF)\). We prove
this allowing the interior of R to hit old omitted A
sites anywhere in the same resource. Any old omitted
interval whose open part is touched by the resource
has both endpoints among its surviving contacts,
because the entire old open side joins that component
off \(A'\) and no label touched either of its two
sides. Those contacts are confined by the local rank
condition to a region with \(O(P)\) rail sites, possibly
on both rails. Thus at most \(O(P)\) old omitted
intervals have this kind of interference.

Begin with the genuine path replacing the local gap in
\(A'\) by R. Restore all the other changes from \(A'\)
to A except those meeting the removed closed gap or
having old material hit by R. There are \(O(P)\) exceptions
of both kinds together. Every restoration is simple:
its new side in \(A'\) was retained whole, and the old
open side avoids the remaining path and R. The price
of the resulting competitor differs from the original
A by at least
\[
                         |R|-P-O(PF).
\]
All compared terms here are on bare portions, and no
protected step was lost. Thus the claim follows by
the maximizing property of A. This is also valid when
R is a single edge. If its interior is nonempty,
the whole resource has a local contact and is confined
as used above. The same calculation applies to the
local same-rail bypass chosen to avoid a second visit
in §4 of the two-turn proof.


For this version the local bound P on a same-rail
passage can therefore be replaced by \(P^2\) throughout
the small-core calculation, and the cutoff \(P^{10}\)
by \(P^{20}\). All fixed powers of P are still negligible
at the parent sizes in the two-turn selection.
The single-bypass prices on Y need no longer be
nonincreasing. Their **aggregate** length is
\(O(m\log^{O(1)}m)\), since the bypasses replacing their
disjoint gaps can be used together on one terminal route
from \(A'\), retaining the protected steps. This uses
the same top bound as the opposite-crossing charge.
For an interior stop the route is a proper passage in
the chosen region. Thus the expensive-block losses
\(O(m\log^{O(1)}m/B_0^2)\) are still \(o(m/B_0)\).
The bounded local distances to the assigned turns are
now \(O(P^2)\), which are negligible in the rounding
calculation. All other price and entropy comparisons in
the two-turn proof are unchanged. Its final embedded
loss is on the actual \(A'\) rails with their restored
interior stars, before making any optional bypass.
It gives the contradiction.

The use of a **one-step isolated arm** is essential
to this transfer. A unit leg belonging to the close
pair need not remain a direct rung after this change.
