# Five rungs, arbitrary end orders and independent terminal changes

30 December 2026 UTC. This is an order reduction and a
localization for direct bare returns. The price identities
use arbitrary rail gaps. The only step required to be a unit
in the local five-rung test is one designated middle rung.

## 1. A four-port calculation

Take two disjoint rail intervals on one circuit. Within them
are five rungs, internally off the whole circuit and pairwise
disjoint including their ends. Number them in the order
\(1,2,3,4,5\) along the first rail X. Suppose their order
on the other rail Y, with the orientations chosen freely,
is **13452**. Use their actual fixed lengths \(p_i\).
Write the boundary sites as \(X_l,X_r,Y_l,Y_r\).

For the table below a string means use exactly those rungs.
On each of X,Y delete the open intervals and edges between
the first and second selected sites there, then the third
and fourth if present, in that rail's order. Retain the
ends, the rest of the two rails and the indicated rungs.
Let \(C(S)\) be the resulting total length. The following
rows each give two disjoint paths with no other components,
of the stated pairing, at every one of the four choices.

| Pairing | S | T | U | V |
| --- | --- | --- | --- | --- |
| \(X_lY_l,\ X_rY_r\) | 1234 | 12 | 1245 | 1235 |
| \(X_lY_r,\ X_rY_l\) | 24 | 23 | 2345 | 25 |

In each row
\[
                      C(S)-C(T)+C(U)-C(V)=2p_4.                \tag{1}
\]
Follow the two remaining strands to check the pairings.
The signed number of uses of each individual rail gap is
zero. The signed rung counts are zero except for two
copies of rung 4. The pattern **15234** is obtained from
13452 by exchanging the two rails and renumbering, and the
same rule holds with the middle of its increasing triple.
Either rail can of course be reversed.

Here is the simultaneous convention. Work on the stopping
path A of [the bare returns theorem](far_bare_returns.md#1-result-and-placement)
with one artificial link between its terminals. At level zero
retain its fixed real nonbare slot f, with its unit change.
At a nonzero stop keep the exterior unit available separately.
All changes to A at such a stop are within the stated
interior and avoid its third contact. Require the rail
intervals to avoid the protected steps and the rungs to
be internal to the permitted domain. In particular we
can require disjointness from the marker ends and from
the physical support of f except possibly a retained
boundary site. All fixed actual prices can be taken
at their true minima.

For disjoint such configurations, including disjointness of
**all** rail intervals, choose the row at each successively.
The current exterior induces a pairing of the four ports.
At most one row disconnects the circuit, since two different
pairings on four sites make one circuit together. The other
untouched rail intervals remain available. Once the rows are
fixed, every simultaneous choice in them gives a single
simple circuit containing the artificial link and the
protected f if present. The arbitrary end orders of different
configurations do not enter this conclusion. Open at the
artificial link. With all designated middle rungs direct,
[the two-role progression](module_progression.md#a-full-progression)
gives a step-two progression with a linear number of terms
on this actual terminal passage when the number k of
configurations exceeds \(C\log m\). Indeed every local
difference has polynomial magnitude since every physical
path in the body has length \(O(b^2)=m^{O(1)}\). The
reserved exterior unit interleaves the two parities.
Consequently
\[
                            k=O(w+\log m),                      \tag{2}
\]
where w is the terminal interval width. All pair tests
here use only one circuit at a time, regardless of the
signed notation in (1).

## 2. From an arbitrary order to many monotone intervals

Call a monotone ladder a matching between two disjoint
rail intervals in corresponding order after choosing their
orientations independently. Consider any two disjoint bins
of a rail with n direct rungs between them. Suppose neither
of the patterns of §1, with reversals allowed, occurs.
For \(T\ge2\), when \(n\gg T\), one of the following
holds with absolute constants:

* an increasing or decreasing ladder with \(\Omega(n/T)\)
  rungs,
* a family of ladders, each of at least T rungs, with
  \(\Omega(n)\) rungs altogether. Their rail intervals,
  including all skipped positions between extreme tips,
  are mutually disjoint.

Here is a direct proof. Order the records on the first
rail. On the other rail keep the larger side of the
first record's position, and reflect that rail if
necessary to put the retained records above this position.
Their Y values in X order avoid **2341** and **4123**:
prepending the old first record would give one of the
two forbidden patterns. Mark the running maxima of these
Y values and consider the intervening lists, each beginning
just after its maximum and ending before the next.
Within one list there is no increasing triple by 4123.
It partitions into two decreasing subsequences by the
length of a longest increasing subsequence ending at each
site. Moreover the closed Y hulls of the nonempty lists
have overlap at most two. Otherwise three preceding
maxima are strictly increasing and all exceed a common
point of those three hulls. At or below that point there
is a record in the last of the three lists. This gives
2341, impossible. Thus the hulls admit two disjointness
colors by the usual greedy interval coloring.

If there are at least \(n/(32T)\) running maxima, use
them. Otherwise lists of fewer than \(2T\) sites and
the maxima together cost less than \(n/8\). Take a
heavier color of the remaining lists and a longer
decreasing subsequence in each. This gives the second
conclusion.


## 3. A ratio-scale consequence

Suppose \(d=2^{(\log_2 m)^a}\), \(0<a<1\) fixed,
and there are at least
\[
             m/F,\qquad F=2^{(\log_2 d)^{1/10^6}}
\]
direct matching chords on A of logical span at least d.
They avoid protected endpoints and the preliminary
nonbare cut. We use only bare rail intervals. Any initial
fixed-power-small deletion costs negligibly many bins
and may be avoided as well. All ordinary rail lengths
outside the protected slots total \(O(m)\) in logical
steps: at level zero there are boundedly many pieces
after the breaks, each with no more bare steps than
X, and the remaining nonbare slots have sublinear
count. At a nonzero stop this follows directly.

There is a scale V, either
\[
            T=\left\lceil 2^{(\log_2 d)^{1/1000}}\right\rceil
                 \quad\text{or}\quad \lfloor\sqrt d\rfloor ,
\]
and a system of vertex-disjoint monotone ladders on A
as in §2, such that
\[
 \begin{split}
    &\text{each has at least V and at most d direct rungs},\\
    &\text{the total rung count is at least }
                      m/2^{(\log_2 V)^{1/100}},\\
    &\text{the number p of ladders is } O(m/V).
 \end{split}                                                    \tag{3}
\]
In particular \(\log\log m=o((\log V)^\epsilon)\)
for each fixed \(\epsilon>0\).

To prove this, divide A into consecutive disjoint
\(B=\lfloor d/4\rfloor\) site bins, ignoring those
meeting nonbare steps, protected endpoints or initial
deletions. At most \(m^{1-\xi+o(1)}\) sites are lost
for some fixed \(\xi>0\). All chords under consideration
join different bins. By
[unit-pair concentration](unit_pair_concentration.md)
the pairs with multiplicity at most
\(h=\lfloor B/F^{2000}\rfloor\) carry only
\(O(m/F^2)\) chords. Indeed \(z=B/h\ge F^{2000}\)
satisfies \(\log_2(2B)\le z^{1/10000}\) eventually.

Take a maximal matching on the remaining occupied pairs
of bins. At least \(\Omega(m/(BF))\) pairs are selected,
since each uses two bins meeting at most \(2B\) chords.
Discard those containing a forbidden pattern. By (2)
this costs at most \(O(w+\log m)\) pairs, negligible
as w is power-small and \(BF=m^{o(1)}\). Each remaining
pair contains more than h contacts. On at least half the
pairs the same alternative of §2 works at T. For the
first alternative take \(V=\lfloor\sqrt d\rfloor\):
each count is at least a constant times \(B/(T F^{2000})\),
more than V. The total is \(\Omega(m/(T F^{2001}))\).
For the second take \(V=T\), getting
\(\Omega(m/F^{2001})\) contacts. Both exceed the claimed
bound in (3) by the choices of powers. Trim each rail to
the two extreme contacts in its selected ladder.

## 4. Cutting the exterior of ordered ladders

Use ladders as in (3). All charged changes in this
section are price changes on the single terminal path
with the same protected exterior as in §1. Use the
common rank along each ladder, interpolated strictly
along each of its rails. Extra links are proper A
returns missing the rung edges. They may have arbitrary
lengths. They remain in the allowed terminal domain.

First consider any vertex-disjoint system of links
returning to their own ladder at rank separation at
least sixteen, with each designated source at least
eight ranks from either extreme. At most
\(O(w+\log m)\) ladders can occur in this system.
To check this count choose one such link per ladder.
Orient the ladder so the source comes first. Use the two
local choices of [the ordered-link proof](sharp_even_word.md#an-ordered-ladder-application),
the through pairing and the two caps. The spare rung
for the incoming cap is before the source. No final
margin beyond the later endpoint is needed, allowing
a trivial connector there. In each choice a single
path moves from one end of the link's intervening rank
interval to the other on the free rails. Keep at least
four intermediate direct rungs. Use one of them if a
switch of sides is needed. In the other three consecutive
reserved positions that moving path may stay on one rail
or detour by any two of the three rungs via the other
rail. Writing \(g_{ij}\) for the excess of the detour
over staying, we have
\[
                    g_{12}+g_{23}-g_{13}=2.
\]
The other routes of that layout miss the open switching
region. Thus one row can be chosen against the current
exterior, with (2) again applying. Consequently
any disjoint system of such same-ladder links has at
most \(O(d(w+\log m))\) members with sources at fixed
rank spacing. Indeed keep one per ladder in that system.
No entire ladder needs deletion for that version.


For a vertex-disjoint system of other links, one source
per at least 64 units of rank on each ladder and the same
end margin, activate ladders independently with probability
one half. Keep the links from active ladders to the passive
part, in number at least a quarter of the original by a
choice at least as good as expectation. In the intervening
passive stretches pair consecutive destinations. **Never**
pair across the artificial link or protected f, breaking
the lists at these two places if necessary. This costs at
most \(2p+2\) unpaired positions. Apply
[the sharp even selection](sharp_even_word.md) to those
pairs. There are at most p names, hence at most \(2p\)
additional pairs are lost. The retained word is connected
with even degrees. On each active ladder pair consecutive
source positions in rank order, using both rails. Each pair
is given a disjoint strip with an outer rung on each side
and at least four free rungs in the middle, by the spacing.

Use [the six-port table](six_ports.md#a-local-calculation)
and its connected reassembly. In each of the four table
rows just **one** path moves through the interval between
the two source positions, the other paths using exterior
portions or the links. Choose its sides by one middle
rung if needed. Three further middle rungs supply the
same independent two-role variation just proved. This
also works when the first row there would ordinarily use
two switches to ensure it uses a rung: in the present
test that path may go straight and its optional detours
provide the variations. Rung use need not be guaranteed
at every price.

For clarity, after pairing passive sites the chosen links
join active ladder ports. Putting table rows at those
ports and retaining the intervening active rail connectors
gives a disjoint circuit system. A strip involving more
than one circuit can merge all its incident circuits by
a row sharing no pair with the exterior matching.
A ladder with no used strip admits its straight pairing
or the two end caps. Minimizing the number of circuits
therefore puts both tracks of each active ladder on one
circuit and the connected word makes this a single
circuit. Both protected steps remain because no passive
pair straddled one, and no active rail contained one.
There is one independent two-role unit-middle variation
per used six-port strip. Opening at the artificial link
and applying (2) bounds their number by \(O(w+\log m)\).
Including all losses and the same-ladder case, any such
disjoint matching with rank-separated sources has size
\[
                         O(p+d(w+\log m))=O(m/V).              \tag{4}
\]

One may turn (4) into the following common label set.
There are \(O((m/V)\log m)\) damaged rank buckets and
a set Z of \(O((m/V)\log m)\) ordinary sites. Except
at the damaged buckets and within a constant margin of
the ends, every link with such a source and destination
outside its own ladder or of rank displacement at least
sixteen meets Z. Here one bucket represents the integer
part of rank on either rail of the same ladder.

Indeed take source buckets of one residue modulo 128.
Allow all the starts inside the chosen buckets. Sample
these buckets independently with probability one half
and permit as destinations the sites outside rank distance
sixteen from the sampled starts on their own ladders.
One can use a slightly smaller excluded radius of fifteen
to ensure that for a pair at distance exactly sixteen the
entire source bucket is eligible. In that convention use
the proof of (4) at threshold fifteen, which still leaves
more than four strict intermediate rungs. For each proposed
ordered source and destination the chance to test them
is at least one quarter, since at most one other sampled
bucket can interfere. Thus \(O(\log m)\) tests per residue
suffice by a union bound on actual rail site pairs.
Use vertex Menger with the internal A sites and A edges
forbidden, allowing only A sites which are sources or
destinations and using them only as endpoints. Attach
a common source node per bucket to impose capacity one.
The matching bound (4) applies. A cut at a common node
damages that bucket. All other cut sites are real and
go into Z. Take the union, also marking rail buckets
meeting Z. The same cut can include the preassigned
nonbare elimination set, the ends of protected steps,
and the possible boundary contacts of the local domain,
at negligible additional cost. This proves the assertion.

The conclusions concern direct matching rungs and their
surviving local systems. They do not identify arbitrary
long-rung prices with one, or provide an arbitrary
density theorem for terminal changes in an isolated
strip without the hypotheses used above.
