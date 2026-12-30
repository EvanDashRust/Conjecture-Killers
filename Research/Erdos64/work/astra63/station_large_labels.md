# Few actual labels for the large slots inside a congruent crossing

30 December 2026 UTC. This result addresses the large
odd moduli left by [the station test](station_reflections.md).
It localizes the cost to a **single actual label**,
using no proposed merge of different labels in an
eventual physical cycle.

## 1. Input and conclusion

Use the private whole records with actual H labels,
proper-passage bound \(F/2\), and successful folds of
[the fully restored rail case](folded_residues.md#2-consequence-on-a-rail).
Focus on those with through modulus \(g\to\infty\).
Use their logical version in a genuine rigid opening.
All through edges between the two rail tips are bare,
and every logical interior star is retained in the
record. In particular a bare bivalent's private
restoration to the folded apex with just one incidence
at that apex has no logical interior. A logical
interior would have at least two distinct original
H neighbors besides its base by 3-connectivity.
Here a whole slot is kept on each retained incidence.
Use the strict smaller-order comparisons, with no
raw interval assumption.

Save an exceptional set of \(O(|H|\log(2F))\)
records. Each other such record contains an exact
bare through piece of length \(t\ge g/2\) with a
through route P, having the following structure
for an absolute constant c.

* At at least ct different internal positions there
  are private approaches to actual H labels, ending
  in a **single nonbare slot** of true maximum
  \(p_i\ge ct\). The approach before that slot is
  bare, of length at most \(\epsilon p_i\) for one
  sufficiently small absolute \(\epsilon>0\).
  In fact these can be taken \(o(p_i)\) uniformly
  along a growing sequence. Each approach misses P
  after its start. Only H labels may repeat.
* In every dyadic class \(D\le p_i<2D\), the number
  of distinct labels of these approaches is bounded
  by an absolute constant. In particular one label at
  one scale receives \(\Omega(t/\log(2F))\) of them.
  When \(\operatorname{ord}_{\mathrm{odd}(g)}(2)>
  (\log_2 B)^{.1}\) at the station scales this is
  at least \(\Omega(g/(\log_2 B)^{.01})\).

The exact piece need not include either original
rail tip. Even if it is an unused parallel side,
its interior bivalents have their full original
restorations. No claim is made that all its sites
can be installed on the original maximizing rail
simultaneously with other crossings.


## 2. The exact piece and private short approaches

Take the whole through graph if exact, so its price is
\(g/2\). Otherwise take a deepest variable occurrence
in the reduced series, parallel and rigid decomposition.
It cannot be series. In parallel the longer of its
unequal exact children has length greater than g.
In a rigid node take the expansion on any internal
band edge. Such an edge exists and its length w has
\(g\mid2w\). Thus in either case one has the required
exact subpiece with \(t\ge g/2\), as in
[large moduli](gcd_decorations.md#1-long-discarded-alternatives).
The through graph does not include the folded apex.
At an internal bivalent of the subpiece the original
through incidences have all been retained. Supply one
original restoration at each such site.

We recall a useful stronger reading of the proof of
[long decorations in an exact piece](exact_decorations.md#3-large-spokes-and-their-actual-last-parts).
At all internal sites of a chosen through path P
there are power offers to the apex, from the site's
own restoration or from an unused parallel alternative
followed by one internal bivalent's restoration in
that alternative. The two-placement argument in
that proof gives a positive fraction with power
\(Q_i>t/100\), from which keep one per conflict pair.
For each retained i let \(D_i\) be the through length
of the unused alternative if used, zero otherwise.
Let \(p_i\) be the actual maximum of the **last
restoration alone**.

For every fixed C, no positive fraction of this
t-site list can satisfy
\[
                       p_i\le C D_i+o(t)
\]
uniformly, even after passing to a subsequence.
Indeed this is precisely formula (3) of the cited
proof. From that point its shortening calculation
depends only on this upper bound, the original
powers, and privacy. More explicitly
\(Q_i\le(2D_i+1)D_i+p_i\) forces \(D_i\gtrsim_C\sqrt t\)
there. Strict nesting and the dense chain selection
of §4 of that proof then give intervals of comparable
length D, in count w with \(w^2/D\to\infty\)
and total endpoint variation \(O(w)\).
The shortening at each fixed modulus H costs at
most \((2H+1+C)D+o(t)\) per endpoint. The paired
turns and bounded-step interpolation in its §§5–6
give a dyadic in the successful fold, since
\(wD=\Omega(t)\). None of these tests uses the
internal-cycle premise from the other version of
that result.

It follows first that \(p_i\ge ct\) for at least ct
sites, for an absolute \(c>0\), by the preceding
assertion at \(C=0\) and diagonal choice. Also
\(D_i=o(p_i)\) there after a negligible deletion,
by applying it at successive fixed positive C.
Take a through path of the unused alternative through
the same last bivalent and approach it directly,
at length at most \(D_i\). The approach does not
visit the other pole, and the unused alternatives
remain disjoint. This substitution no longer needs
to preserve the power \(Q_i\).

Since \(t\to\infty\), the [one-lead exclusion](exact_one_lead.md#1-statement)
applies inside this entire exact piece. Each last
restoration of growing maximum therefore has just
one final incidence at the apex. By the logical
hypothesis in §1 it is one whole slot ending at one
specific actual label. The maximum \(p_i\le F\)
by completing toward one original tip along a
through path containing the indicated bivalent.
The two approaches used in this bound and in the
preceding paragraph can be different.


## 3. Lifting a cycle on the actual labels

Fix one class \(D\le p_i<2D\). For every relevant
record partition P into consecutive cells of diameter
at most \(\epsilon D\), where \(\epsilon>0\) will
be fixed shortly. Since \(D\ge ct/2\), this needs
only a bounded number of cells.

Each slot has minimum \(d_i\), margin
\(p_i-2d_i\ge\gamma p_i\), a true unit change and
excess cardinality at least \(\beta p_i\), for
absolute positive \(\gamma,\beta\) by
[the slot estimates](rigid_width_exit.md#2-a-bounded-number-of-real-splits).
Take \(\epsilon<\gamma/20\). Choose a sufficiently
large absolute integer k. From each record with a
cell seeing at least k different H labels keep one
such cell and k of its different labels, forming a
hyperedge on H. Different labels of that edge can
be linked in the actual record by the two indicated
slots, the two short approaches and the intervening
P segment. The bare cost is at most \(5\epsilon D\).
The link misses H except at its two ends. Use only
**one** such pair in any record.

If there are more than \(k|H|\) hyperedges, repeatedly
delete vertices of degree at most k and all their
incident edges. A nonempty family remains, allowing
parallel hyperedges. Take a longest alternating path
of distinct vertices and distinct hyperedges, with
each edge containing the vertices on its two sides.
If all edges at the last vertex were used, the path
would have more than k edges. In that case an incident
edge other than the last \(k-1\) on the path closes
a cycle of at least k hyperedges: take that edge from
the final vertex to the vertex preceding that edge,
then the remainder of the old path. Otherwise choose
an unused edge at the final vertex. Its k vertices
are all on the old path by maximality, so going back
to the earliest and using the intervening path again
gives a cycle of at least k edges. This argument
requires only distinctness of used hyperedges and
of the listed vertices. Extra inclusions of a
previous vertex in an edge do not count as visits.

For a cycle of r hyperedges the actual linked paths
form one simple cycle with \(2r\) independent slot
menus. Its maximum minus twice its minimum is at
least \((2\gamma-5\epsilon)rD\). Each slot has
diameter at most \(2D\), difference gcd one and
excess cardinality at least \(\beta D\). Therefore
[uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test)
provides a consecutive interval with total endpoint
loss \(O_\beta(D)\), once k is large enough. Increasing
k if necessary, the interval's upper end exceeds
twice its lower end. All cycles physically lift,
so a forbidden power follows.

There are at most \(k|H|\) exceptional records per
class. The \(O(\log(2F))\) classes give the asserted
exception count. In every other record the bounded
cell count proves §1.
