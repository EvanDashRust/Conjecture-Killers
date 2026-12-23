# A density obstruction using cutvertices

Let N be the [one-defect minimum](terminal_comparison.md),
allowing infinity. Write z for the number
of sites of a finite simple dyadic-free graph X having degree
less than three, and c for its number of cutvertices.

**Written result.** For every \(\epsilon>0\) there is
\(C_\epsilon<\infty\) such that if \(|X|\le N\), then
every system of h vertex-disjoint simple paths, covering
m vertices, satisfies
\[
                m\le\epsilon |X|+C_\epsilon(h+z+c).             \tag{1}
\]
In particular the 2-connected case has \(c=0\).
There is no degree cap. The constant is not evaluated.
This argument does not exclude an individual graph of
minimum order N or give a sequence of different finite
global minima.

The 2-connected consequence already follows from [the earlier
packing bound](no_lines.md). Here is a different proof that
also gives the chain description under path-scale localization.
At positive density there is a [shorter exclusion of one end](line_chain_review.md#direct-exclusion-of-one-end-at-positive-density).
The [cycle-space step](chain_circulation.md) adapts the idea
in [short forests](short_forests.md) to exact price intervals
with an outside packing budget.

## A packing with no room outside it

Otherwise there is a sequence with \(n=|X|\to\infty\),
\(h+z+c=o(n)\), \(m\ge\epsilon n\). This implies
\(N=\infty\) for this contradiction. We use the one-defect
comparisons at all finite orders. For that sequence define
\[
   \rho=\lim_{r\downarrow0}\limsup_{n\to\infty}
     \frac{\max\{\text{sites covered by at most }rn
                          \text{ disjoint paths in } X\}}n .
\]
Here n indexes the orders along the sequence, possibly with
repetitions. By diagonal choice, pass to a subsequence with
a maximizing packing for some budget \(h=o(n)\), with
order \(m=(\rho+o(1))n\). In particular \(\rho\ge\epsilon\).
Write P for its sites and orient its paths arbitrarily.
On this subsequence
\[
                 f_X(j;P)=o(n)\quad\text{for every }j=o(n),    \tag{2}
\]
in the notation of [the finite cycle bound](chain_circulation.md).
Otherwise the union of the two packings beats the defining
limsup at all small fixed r. We do not keep the original
path budget in this last comparison.

## The limit must be a chain

The whole graph supplies localization (L) at every tolerance.
Use [local tightness](line_tight.md) and
[one-defect fragmentation](fragment_n.md), including all
low sites and all cutvertices of X in the removed set Y of
size \(o(m)\). Use a subsequential rooted limit of \(X-Y\)
at sites of \(P-Y\), with all path decorations. The limit
is locally finite with minimum degree three, dyadic-free,
unmarked, with at most two ends and no nonempty finite side
behind a single site. In particular every fixed ball at a
typical line site sees no incident edge to Y in the limit.
Line mass transport and the two levels of flags hold.
Any longer local substitution avoiding other path sites
contradicts optimality, by finite transfer. This is ordinary
longestness, without any parity condition.

Here are the necessary checks in removing the three-neighbor
condition of [the first-line result](line_first.md).

* If there are two ends and no cutvertex, apply
  [the two-ended line theorem](line_root_two_ends.md).
  Its finite two-site tests hold since \(N=\infty\). At
  least two lines are impossible. For a single line its
  conclusion contradicts local longestness.
* One end implies 2-connectivity, since a cutvertex would
  give a nonempty finite side. The [one-ended line theorem](line_root_one_end.md)
  gives a unique designated line of positive speed v, using
  the flags to cut into finite components. The [unmarked argument](line_unmarked.md)
  for sparse feet and [tripods](tripod_line_review.md)
  gives finite components off the line. In these steps an
  infinite block off the line has disjoint links to distinct
  line sites already by 2-connectivity. The speed bound
  using a 3-connected host in that argument can be omitted.
  Instead take finite components joining opposite tails
  with extreme feet separated by \(l\to\infty\), as in
  [line closure](line_closure.md#the-first-bound-on-speed).
  Their distinct foot count is \(o(l)\). Attach all the
  feet by their actual incidences, omitting line edges.
  These are the only possibly low sites. Paths between
  extreme feet have maximum at most l by substitution and
  minimum at least \(vl-o(l)\). Use [site deficit](site_deficit.md)
  to get \(v\le1/2\).
* The substitution intervals from [ambient tiles](ambient_tiles.md)
  need only 2-connectivity with the local finiteness changes
  in the unmarked proof. At \(v<1/2\) apply [foot phases](foot_phases.md)
  and [middle window](mixed_window.md). All weighted and
  site comparisons apply by \(N=\infty\). At \(v=1/2\)
  use [the half-speed result](half_slots.md) and
  [ordinary margin](ordinary_margin.md). A macroscopic
  private piece with both contacts of degree at least two
  is already a full pole. Otherwise remove at most one
  leaf edge at each end, preserving the comparison
  \(b=2d+o(d)\) and a growing distance. The full pole
  margin contradicts this.

Thus we have two ends and cutvertices. By the [ordered
cutvertex argument](marked_hier.md#two-ends-with-cutvertices)
they run in both directions, each gap a finite nonbridge block
or a single bridge. No additional branch is possible since
there is no finite side behind one site. Every double ray
must traverse this chain longitudinally, as confinement to
a tail in both directions would require repeating a
cutvertex. Thus there is one designated line, through all
the cutvertices. Every finite nonbridge block is a full pole
between consecutive cutvertices, and no two successive
bridges are possible. The line traverses each block at its
maximum price.

## Many private intervals in a window

In this limit consider the forward window of k line sites
from the root. The shift by one line site is stationary by
line mass transport. On a typical realization the frequency
of cutvertices starting a nonbridge block in the forward
direction is a positive number \(r\). Indeed the frequency
is its conditional probability on the invariant field.
Where the latter is zero, no such position occurs by
countably many shifts, impossible. For some finite K
depending on the realization, those starting nonbridge
blocks of maximum passage at most K still have positive
frequency. All assertions use a common almost sure set for
the countably many K.

Take the finite chain of complete blocks between the first
and last cutvertices in the window. Their positions omit
\(o(k)\) of its sites and the greatest line distance
between successive ones is \(o(k)\). This follows by
subtracting the prefix count limits at successive points
of a fixed mesh, then refining the mesh. Its number of
nonbridges is \(rk+o(k)\), and it has at most one more
bridge than nonbridges. Its maximum price B and minimum
price D thus satisfy
\[
                 B=k-o(k),\qquad B-2D\ge 2rk-o(k),
\]
since the individual maxima add, and each nonbridge
contributes at least three by [the additive estimate](full_third.md).

Let J be the largest individual block maximum, bridges
included. Then \(J=o(k)\). Reserve J nonbridges of maximum
at most K. Use two consecutive prices on each by [the unit
theorem](spare_unit.md). Starting at the other block minima
pass to their maxima one at a time. The jumps are at most J
and the reserves give J consecutive unit changes. Thus the
prices contain an integer interval \([a,b]\) with
\[
            a\ge4,\quad a\le D+o(k),\quad b\ge B-o(k),
            \qquad b-2a\ge 2rk-o(k).                          \tag{3}
\]
The losses are at most \(KJ+4\) per end. Only one chain
of physical blocks is used for (3). Each path is simple.

## Physical transfer and closing

Test a window for a finite chain as above with both terminals
on the window, all interior incidences present in the chain,
and no marked sites on its interior. Require an internal joint
of two consecutive blocks. Require that the designated sites
of the chain be exactly the corresponding consecutive line
segment, with its edges traversing the blocks in order. Test
that the chain has prices \([a,b]\) as above with
\(b-2a\ge0\), and that the open segment covers at least
\((1-\eta)k\) window sites. Call it strong if
\(b-2a\ge\gamma k\). This test does **not** require that
the joints really separate the entire graph. Only their
separation within the finite chain is tested.

Fix \(\gamma>0\) so small that \(\Pr(r>\gamma)>.99\).
By (3) for any fixed \(\eta>0\), as k grows the passing
probability tends to one and the lower limiting strong
probability is at least .99. At fixed k restrict to
chains of bounded order, with a sufficiently large bound
by exhaustion, so both estimates hold up to \(\eta\).
These are local events, since the whole chain is connected
to the window and we inspect all its interior stars. Select
a diagonal subsequence with \(\eta\to0,\ k\to\infty\),
such that
\(kh=o(m)\), all but \(o(m)\) sites of P start a passing
window and at least \(.95m\) start a strong one. This uses
local convergence at one fixed test at a time and includes
only windows surviving intact after deletion of Y. No
interior incidence to Y exists by the mark test, so the
claimed privacy is in X itself.

Partition each directed path into k-site windows at a
common offset modulo k, discarding the two incomplete ends.
Under a uniform offset each available start is used with
probability \(1/k\). Thus the expected fraction of sites
in failed windows or discarded ends is \(o(1)\), and the
expected fraction in strong windows is at least .95. Some
offset has \(o(1)\) in the first group and at least .8 in
the second, by Markov's inequality on the first group.
Use one witness per passing window, choosing a strong one
when possible.

These pieces are disjoint. Any common site is off P, since
their designated sites lie in disjoint windows. Within
the second piece a path from such a site to a designated
site would have to leave the first through a terminal of
the first, a P site forbidden in the second. Furthermore
each piece has an exterior path between its terminals.
Indeed its internal joint is outside Y and hence is
**not** a cutvertex of X. Take a path in X avoiding that
joint between the two terminals. Since the chain itself
splits there and has no other attachment, a simple such
path must be exterior.

The number q of pieces is at most \(m/k\), and the number
p of P sites outside their interiors is \(o(m)\). Their
total \(b_i-2a_i\) is at least \(.8\gamma m\). By
[the cycle-space inequality](chain_circulation.md) and
(2) it is \(o(m)\), a contradiction.

This proves (1) under the stated comparison. It does not
show that the necessary localization holds at a scale
\(m=o(n)\). The density assertion also does not by itself
show that a graph with boundedly many low sites has any
linear-size packing of long paths.
