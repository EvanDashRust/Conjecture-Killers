# No extreme rung in the single repeating block

Use the [single-block reduction](repeat_gap.md) of the
[repeating arm](one_defect_fork.md). Let the block have terminals
\(s,t\), minimum \(d=m-2\ge14\), maximum \(b_*=2d+4\), and
no terminal length with deficit \(1,2,3,5,6\) from \(b_*\).
Its order is at most \(N-8\), since it omits the interior
of the opposite arm of minimum \(m\ge16\). The two terminals
have degree two and all other vertices have degree at least
three. The pruned core is 2-connected, with two disjoint pairs
of marks and an interior separating pair.

**Conclusion.** Neither mark pair has a rung, subject in the
case of two nonbare arms to the following smaller-block result.

* There is no 2-connected dyadic-free graph of order at most
  \(N-8\) with two bivalent terminals, all other degrees at
  least three, maximum \(2D+2\) at terminal distance \(D\), and
  deficits \(1,2,3,5,6\) absent.

This is proved in the [first stage](fork_closure.md#first-exclude-an-independent-smaller-case)
by applying the phase test to a single block within this
order limit, then using the [serial analysis](fork_blocks.md)
with the [active interval bound](fork_active.md) and the
[disjoint](gap_disjoint.md) and [bare](fork_disjoint.md)
first-interval bounds. Only \(O>2\) with half charge is needed
at either end of that smaller block. In particular use the
unconditional \(O>2\) comparison for two nonbare arms there,
before obtaining any stronger arm surplus. The exclusions
of long rungs, mixed arms and a bare triangle below do not
use it.

## Conventions and initial bounds

Follow a maximal chain as in the [core budget](core_budget.md).
For clean minima \(f_i\), clean and unrestricted maxima \(F_i,U_i\)
and \(Z=f_1+f_2\), put
\[
 H_0=F_1+F_2-2Z,\qquad
 \Phi=\max U+\min F-2Z,\qquad \Psi=U_1+U_2-2Z,\qquad
 I=\max(\Phi,H_0+1),\qquad O=\min(\Phi,\Psi-1).
\]
Use either ordinary maxima or the full charge \(h\) of
[gap transport](gap_transport.md), as specified below. The
full charge of two consecutive lengths is the larger plus seven.
It is monotone under inclusion and commutes with translation.

Every ordinary approach from the opposite end has \(I\ge-1\)
just before a listed step. In fact even the two opposite arms
alone have \(H_0\ge-2\). Every step gives \(O'\ge I\) and
every intervening gap gives \(I'\ge O\). Thus with **full**
charge from \(s\), just after any listed step \(O\le9\) by the
join with the **ordinary** opposite \(I\), since \(2(b_*-2d)=8\).
Just before a step after the first, the full \(I\le9\) as well,
since one can take that step. When charging a varying prefix,
we extend by a fixed interval route. We never sum the two
increments of a prefix and its extension.

For every nonbare arm, moving rail, or two-contact branch with
all interior degrees retained and 2-connected completion, write
its minimum and maximum as \(a,B=2a-1+\sigma\). We have
\(\sigma\ge1\) by the [margin](detour_margin.md) on the block
chain, and \(B\ge14\) by the [ordinary bound](spare.md#replay-and-independent-checks).
For a bare edge \(a=B=1,\ \sigma=0\).

Suppose a rung of length \(l\) is available at the left mark
pair. Order the left arms by \(B_1\le B_2\) and put
\(\Sigma=\sigma_1+\sigma_2\). Use the ordinary approach from
\(t\), stopping before this rung. Its data satisfy
\[
 Z\ge 2d-a_1-a_2+(|a_1-a_2|-l)_+,\quad
 U_i\le b_*-B_i,\quad F_i\le b_*-\max(B_i,B_j+l)
 \quad (j\ne i).
\]
Indeed a clean path can close either directly or via the rung.
In particular
\[
 -1\le I\le10-\Sigma-l-2(|a_1-a_2|-l)_+ .
\]
A nonempty pair component gives \(l\ge14\), impossible.
Thus there is only the unit edge. Put
\(C=\Sigma+2(|a_1-a_2|-1)_+\). In the mixed case the nonbare
arm has minimum at least two since the terminal sends one edge
into each arm. Thus \(C=B_2-3\ge11\), giving \(I\le-2\).

## A bare triangle forces one bare move

Suppose the left arms are bare, with triangle \(s,u,b\).
An immediate disjoint or active interval is impossible.
In a disjoint interval the [two charts](chart_ports.md)
give degree at least two at each input within the interval.
In an [active overlap](overlap_run.md#geometry-of-an-overlap)
the departing input has two incidences in the moving block.
The stationary site has an internal link and a further
incidence into the remaining side after the overlap. Indeed
the open side toward the other terminal attaches to both
output sites by 2-connectivity in the ordering graph, and
the stationary site is not an opposite mark. Either interval
would therefore give both \(u,b\) degree at least four in the
block including their triangle. Deleting \(s\) would leave
only \(t\) bivalent, contrary to the definition of \(N\).

There must be another listed step by the interior pair.
Hence a nonempty [private gap](paid_rails.md) follows the
triangle. Use full charge from now through the bare case.
At each triangle site the unrestricted family is \(\{1,2\}\)
with charge nine. If both rails move, both unrestricted
prefixes extend cleanly by their respective longest rail
routes. Therefore
\[
 H'_0\ge18+B_1'+B_2'-2(2+a'_1+a'_2)\ge12
\]
using primes for the rails, contradicting \(I'\le9\).
If only one rail moves, with minimum \(D\) and nonbare
maximum \(B\), the clean maxima on the moving and stationary
sides are at least \(1+B,9\), the moving unrestricted maximum
is at least \(9+B\), and \(Z'\le2+D\). Thus
\(\Phi'\ge14+B-2D>9\).

Consequently only one rail moves, by a single edge \(ua\).
At \(a,b\) the data are
\[
       f=(2,1),\qquad F=(2,9),\qquad U=(10,9),\qquad H_0=5.
\]
A unit rung now gives a square through \(s,u\), and a longer
rung would give \(O'\ge H_0+14\). An active interval has the
exterior two-edge path \(a,u,b\). By the
[ordinary interval estimates](fork_active.md#local-comparisons)
there, \(M+N\ge2D+8,\ N+B\ge2D+7\) and
\(\max(M,N+P)\ge2D+7\), with letters local to that interval.
Indeed the predecessor cases in those estimates are excluded
by the exterior two-edge path. The
[output comparisons](fork_active.md#charging-the-output) therefore
give \(O'\ge H_0+7=12\) using the **ordinary** interval
lengths after the charged clean input families, in either
orientation. This leaves only a disjoint interval.

## A disjoint interval after the bare move

Write \(E\) for this interval from \(a,b\) to \(x,w\), omitting
both pairs' resources. Use \(f,F,U,Z\) for the **output**
data, still with full charge and ordinary clean minima. The
interval has the [usual properties](disjoint_core.md#the-intervals)
including complementary charts, degree at least two at the
four ports by those charts, and degree at least three elsewhere.
It is connected, since a chart connects all ports and its
completion is connected. Every component after one deletion
sees both surviving sides, by the
[separator test](critical_first_bias.md).

Put \(a_a=2,\ a_b=1\), the two short approaches. A proper
channel avoids all other ports internally. Every clean minimum
to \(j=x,w\) uses a proper channel. Indeed if a path after
entering the interval visits the other input, shorten it by
starting directly at that input with its short approach.
The interval has no \(ab\) edge, and the two short approaches
differ by just one. Each proper channel from \(i\) to \(j\)
of length \(q\) has two consecutive approaches of lengths
\(a_i,a_i+1\). At \(a\) the longer approach goes via \(b,u\),
which is allowed since the channel avoids \(b\). Hence
\[
                   F_j\ge a_i+q+8,\qquad F_j\ge f_j+8 .       \tag{1}
\]

Name exits so the chart orders are \(a,w,b,x\) and
\(b,x,a,w\). Reading the first after the clean input of
length two and the second after the clean family \(\{1,2\}\)
at \(b\) gives
\[
 U_x\ge f_x+2f_w-2,\qquad
 U_w\ge 2f_x+f_w+4,\qquad \Psi\ge Z+2 .                       \tag{2}
\]
Every channel to \(j\) from \(i\) costs at least \(f_j-a_i\).
In the first inequality the sum of the three excesses over
those floors can be added to the right hand side.

We claim \(\Psi>10\). Otherwise \(Z\le8\) and
\(U_x\le f_w+6\le12\) since \(f_x\ge2\).
The whole prefix, consisting of the triangle, \(ua\), and
\(E\), is 2-connected. After deleting an interval site
every component still meets a surviving input and reaches
the triangle. After deleting \(s\) or \(u\), the remaining
vertices reach the connected interval. Only \(s,x,w\)
can be bivalent. Apply the [one-spare theorem](spare.md)
with terminals \(s,x\). The ordinary unrestricted maximum
at \(x\) has its immediate predecessor, so the first bound
in (2), coming from an actual path, improves by seven.
Now \(\Psi\ge Z+9>10\), as claimed.

Thus \(O\le9\) implies \(\Phi\le9\). The minimum clean
charge cannot be at \(w\), since \(U_w+F_w\ge2Z+12\).
Using (1) and (2) with \(F_x\) gives
\[
 f_w\ge f_x+3,\qquad F_x\le f_x+11,\qquad
 U_x\le f_x+2f_w+1 .
\]
In particular each proper \(i,x\) route costs at most
\(f_x+3-a_i\). In the first chart the sum of the excesses
is at most three, including after any valid substitutions.

Keep the union \(H\) of the \(a,b\) paths of \(E-w\).
It contains \(x\) by the second chart, and \(E-w\) is
connected by the one-deletion condition. By the
[chain argument](unprotected_input.md#the-trimmed-chain)
each component outside \(H\) in \(E-w\) attaches at a single
site of \(H\), and sees \(w\). Its transit to \(w\) would
have spread at least nine by the
[ordinary spread bound](disjoint_core.md#a-strict-spread-threshold).
Both contacts with \(w\) in the first chart must therefore
be direct edges from \(H\). Indeed a leg using such a
component can vary its transit independently, since the only
accesses are its attachment and \(w\). The two contacts
are distinct and neither is \(x\). Neither is \(a,b\)
since \(f_w\ge5\).

Consider either contact site \(h\). If it is in the same
component of \(H-\{a,b\}\) as \(x\), it lies on a proper
route from some input \(i\) to \(x\). To see this, keep
that component and identify \(a,b\) to a single site,
discarding parallel copies of edges. This graph is
2-connected. Deleting the identified site leaves the
component, and after deleting an internal site every
survivor still reaches an input along some \(a,b\) path
of \(H\) containing the survivor. There are at least three
sites. Use a two-fan from \(h\) to \(x\) and the identified
site, then undo identification. The part from \(i\) to
\(h\) has length at least
\(f_w-a_i-1\ge f_x+2-a_i\), by appending \(hw\).
The proper-route upper bound leaves just one edge to \(x\).

Otherwise take an \(a,b\) path in \(H\) through \(h\).
It is internally disjoint from a proper \(a,x\) route.
Each part from an input \(i\) to \(h\) has length at least
\(f_w-a_i-1\), so the total is at least
\(2f_w-5\ge2f_x+1\ge5\). Follow this path from \(b\) to
\(a\) and then the proper route to \(x\), starting with
the clean family at \(b\). This gives
\(F_x\ge9+5+f_x-2>f_x+11\), impossible.

Both contact sites are therefore adjacent to \(x\), making
a square with \(x,w\). This excludes the bare rung.

## Two nonbare arms

The preceding arguments apply at either end. Thus every
ordinary approach from the opposite terminal arriving before
the putative rung now has \(I\ge0\). Indeed the first listed
step there is either a region giving \(O\ge\Sigma\), or
a rung with two nonbare arms giving \(O\ge\Sigma-1\), using
the opposite arm surplus sum. There is a distinct first
step there by the interior pair.

Let \(L=B_2-B_1\) and \(r_i=h(\mathcal L_i)-B_i\) for the
length set \(\mathcal L_i\) of arm \(i\).
Here we use the smaller-block result to infer
\[
                         \sigma_i=1\implies r_i\ge4 .       \tag{3}
\]
In fact if \(\sigma_i=1\), the arm has just one nonbridge
block between two compulsory leaf edges. With \(k\ge1\)
nonbridge blocks there are at most \(k+1\) bridges and
\(0=B_i-2a_i\ge2k-(k+1)\), forcing that form and equality
in the margin for the block. Both ports of the block are
bivalent, since otherwise the block alone would contradict
minimality of \(N\). Its lengths are the arm lengths minus
two. Thus \(r_i=0\) would violate precisely the stated
smaller-block result, proving (3).

Use **ordinary** data from the opposite end. Write
\[
 g(1)=g(2)=7,\quad g(3)=g(5)=g(6)=4,\quad
 g(k)=0\text{ otherwise},\qquad
 T=\max\{1+g(L+1),g(|L-1|)\}.
\]
The two possible closures of each clean path using longest
arms differ by \(L+1\) at mark one and \(|L-1|\) at mark
two. Hence \(\min F\le b_*-B_2-T\). Separately the direct
closure of an unrestricted path by all matching arm lengths
gives \(U_i\le b_*-B_i-r_i\). The closure of a clean
path by the rung and all lengths on the other arm yields
\(1+F_i\le b_*-B_j-r_j\) for \(j\ne i\). Thus
\[
 0\le I\le10-C-\min(r_1,L+r_2)-T .                        \tag{4}
\]
No two charges for a single closure were added.

If \(L=0,1\) then \(T=8\), and \(C\ge2\).
Equality \(C=2\) requires both surpluses one, so (3)
contradicts (4) even then. For \(L\ge2\),
\[
 C\ge L+2\sigma_1-2,\qquad C+\min(r_1,L+r_2)\ge L+2
\]
by (3). But \(L+T\ge9\), directly for \(2\le L\le7\)
and immediately above that range. This contradicts (4)
and completes the reduction.
