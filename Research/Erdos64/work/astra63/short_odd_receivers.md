# Small odd through prices with a short power at one end

30 December 2026 UTC. This gives a short-rung exclusion
for an arbitrary fixed odd price, including three. The
end price can be at a repeated occupied receiver.
No unit or change in the through menu is needed.
The proof uses [a repeated-contact projection](occupied_power_bins.md),
[the long-parent construction](SignedTripodSaving.md),
[one spare on one turn](occupied_light_clusters.md#4-correcting-on-just-one-parent)
and [the negative progression](negative_turn_bank.md).
We use no graph-order comparison on a contracted
three-subdivision.

## 1. Form of the exclusion

Use the stopping path A in the narrow setting of
[far prefixes](far_prefixes.md), with parameter m.
It is enough that \(O(m)\) sites are on the rail
apart from \(O(m^{1-\xi})\) exceptional sites
or steps, \(\xi>0\) fixed. We work on the bare
pieces between those exceptions, allowing any
number of breaks of that order. Set
\[
 B=\lfloor 2^{(\log_2 m)^a}\rfloor,\quad
 F=2^{(\log_2 B)^{1/10}},\quad
 0<a<1/2,\quad
 (\log B)^2=o(\log U),\quad U=m^{o(1)} .
\]
Let H be at most \(m/U\) actual sites, on or
off A. Take a disjoint bank of actual proper
returns between tips x,y off H, of span at
least U on A, with simple through price p
at most F. For each record require also a path
of price c a power, at most F, from x to a
specified actual label h in H. It can visit y
as an extra internal site but otherwise misses A.
It meets H only at h. Different records have
disjoint supports including all tips, except for
shared final labels. A record's two choices can
overlap arbitrarily. The through returns avoid H.

Write \(p=2^\nu u\) with u odd. Require
\[
                  2^{\nu+1}\mid c,\qquad
        \operatorname{ord}_{u}(2)\le\sqrt{\log_2 B},           \tag{1}
\]
with order one at \(u=1\). Then the number of
records is less than \(m/F\) eventually.
In particular a price-three channel qualifies
with **any** specified power at least two through this ceiling.
The price-three statement also works when the
short arm has an even price c **not** divisible by three
and the same tips have two short choices differing
by one or two under the indicated privacy.
These auxiliary prices must be at most F as well.

Suppose otherwise. Keep a common p,c, at cost
a fixed power of F. Use bins with at most B
sites, discarding any meeting H or an exceptional
site, any interrupted by an exceptional step,
and incomplete ends. This costs \(o(m/F^b)\)
positions for any fixed b. Each retained link
joins different bins. By coloring bins take
a fixed fraction with all x in I bins, all y
in J bins. We have \(m/B^{o(1)}\) records and
\(O(m/B)\) bins. We use no requirement on
actual lengths after an artificial clearance
of any receiving site.

## 2. A reservoir at one end of every long parent

Put \(z=B^{10^{-9}}\) and \(h_*=B/z\).
We first bound the population on pairs of
multiplicity at most \(h_*\) by
\(O(m z^{-.001})\). Use only this subbank
throughout §§2–3. At one representative per
occupied pair (I bin, actual h), the
[occupied-contact projection §1](occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts)
gives at most \(O(mB^{-10^{-8}}\log m)\)
pairs by using H as singleton passive bins.
The optional visit to y is private and is
outside the I bins and H. In the price-three
variant with no power use instead
[the repeated passive change estimate](occupied_light_clusters.md#2-preparation-and-a-capped-incidence-bound)
at B, since \(\log(2m)=B^{o(1)}\). This
leaves the same displayed bound valid. No
order condition between x and a passive
contact is used. Discard any I bin with
more than \(B z^{-1}\) such labels. This costs
\(O(m B^{-10^{-8}}z\log m)=o(m z^{-.001})\)
records by the number of distinct x sites.

At each I bin group the remaining contacts
consecutively into chunks of
\(R=\lfloor Bz^{-.01}\rfloor\), allowing a
shorter last part. Color J bins independently
red or blue at probability one half. We
require at least \(R/4\) blue partners in
each whole chunk. Indeed the random blue
count has variance \(O(Rh_*)\), since each
J bin contributes at most \(h_*\) places.
The failure probability is \(O(z^{-.99})\).
There are \(O(z^{.01})\) chunks per bin.
Discard I bins with any failure. The expected
loss is \(O(m z^{-.98})\); hence we can
retain at least half the prior records less
this error in the red graph, by expectation.
If the proposed bound on the subbank fails
with sufficiently large constant, its red
records exceed \(tB z^{-.001}\), with t the
total bin count. Use only red J bins in the
parent and chain construction.

Each reserved chunk at a retained I bin
has at least \(\Omega(z^{.99})\) blue records
of **one** actual receiver h. These are
unused by every red record and private off h.
For any \(2\le W\le W_0=\lceil z^{.014}\rceil\)
two such blue contacts agree in coordinate
modulo W. We can replace their whole intervening
linear turn by their two c choices meeting
at h. The increment has magnitude \(O(B)\)
and residue \(2c\bmod W\). The path is
simple even with the y visits, since all such
sites are different and in blue bins.


## 3. One final insertion repairs the common odd factor

Run [the parent construction and variable progression](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts)
with multiplicity \(h_*\), weighting each red
record by \(1/h_*\). We spell out all changes
relevant to the arithmetic and to reserve access.
There is no need to bound the order of a
subsystem first, since
\(\log(2m)\le z^{.0001}\) eventually. Use
the original bin count t in place of that
subsystem's order. The same deletion and
expansion argument has diameter \(O(\log^3(2m))\)
in the step of closing the initial paths.
This is \(o(z^{.004})\).

Make the initial parent cycles using long turns in
the internal I bins of the initial paths, taking
the record count for further use on these bins
only. The paths alternate the two colors, so
this has only a constant loss. Each such turn
encloses at least \(h_* z^{.999}/100\) **red**
contacts, and therefore contains a full original
chunk strictly inside it. This is enough even
if no blue record itself is used in constructing
a parent. Each parent has several different
such I turns. The usual parameters are
\[
      D_0=\lfloor Bz^{.002}\rfloor,\quad
      U_0=\lceil Bz^{.005}\rceil,\quad
      K=\lceil z^{.120}\rceil .
\]
Each active parent has length in \([D_0,U_0]\).
For the peeling tests use each I turn itself
as one sector, with its real coordinates.
Each sector now has at most B sites, and there
are at most \(O(t)\) sectors counting also
passive paths. The partner cap at a label
pair is \(2\lceil z^{.004}\rceil h_*\).
The quoted threshold, sampling, and end-list
bounds of §§2–3 therefore hold with their
original slack, including \(W_0\), irrespective
of the fixed red price p.

We have a chain of K active labels alternating
with passive labels, with a real progression
of step W produced by at most \(z^{.100}\)
internal active turns. Among the later active
turns set aside one additional turn fixed to
its **long** arc. Since the two tips of the
long arc are in one I sector, this arc uses a
whole other long I turn and its reserved chunk.
Proceed with the usual grouped flips on other
unused internal active turns. End lists are
in the sampled passive bins as in the cited
proof. An extension by two fresh links in
the current coordinate and price classes
adds \(2p\bmod W\), all new turns having
zero residue. Let \(W=2^\lambda w\), w odd.
We may choose fewer than w such extensions
to put the initial residue r of the chain
in the class
\[
                    \gcd(r,w)\mid p .                        \tag{2}
\]
Indeed the attainable residues modulo w are
one class modulo \(g=\gcd(p,w)\). Choose one
whose gcd with w is the gcd of the initial
residue with g. At each odd prime power
in w where the exponent of g is smaller,
avoid the next power of that prime when
the residue is zero modulo the part of g.
This is possible independently by the
Chinese remainder theorem. Additions cost
\(O(W_0)\) positions, as before.

There is a useful wider common price interval
in this application. A chain's progression,
before the optional blue insertion, starts
below \(K D_0 z^{-.001}\) and ends above
\(3KD_0/4\). Indeed the early process turns
and the one reserved long arc cost at most
\((z^{.100}+1)U_0=o(KD_0 z^{-.001})\).
All short turns are now of length at most B
rather than merely \(D_0/128\), and all
links cost at most B. Their total
\(O(KB)=o(KD_0 z^{-.001})\) fits this lower
bound too. At least \(K-o(K)\) of the
grouped turns have a long option at least
\(D_0-B\) in the all-long choice.

Use the same disjoint interior selection,
sampling and
[simple end graph](SignedTripodSaving.md#5-extracting-a-simple-end-graph)
as there. In particular retaining one W and
residue r and matching coordinate residues
on the sampled paths gives
\(\Omega(tz^{-.184})\) edges on
\(O(tz^{-.25})\) vertices. The reserved
long arc costs one active position already
paid in each chain. The proof needs no
distinctness of the **blue** receiver names
in this count. Use the last W of \(2W\)
consecutive even end-cycle lengths
\(k_1,\ldots,k_W\) guaranteed in that proof,
with \(k_W<2k_1\).

On an actual k-cycle among these, use one
reserved long arc and one of its whole
chunks. Insert the blue correction of §2
there, **once on the entire cycle**.
All old choices in the progression are
independent of it. Turns at sampled ends
have length at most B and residue zero.
Thus for each such k the actual simple cycles
include every integer congruent to
\(rk+2c\bmod W\) in
\[
                [\,2 k_W K D_0 z^{-.001},\
                                     k_1 K D_0/2\,].          \tag{3}
\]
All error charges \(O(kB+B)\) from the final
turns and the one insertion fit by
\(B/D_0=O(z^{-.002})\). The label h on
the inserted turn lies outside all the bins.
The arc replacement omits only a linear
subinterval of a bin turn. The optional blue
tips in other bins and the record interiors
have not been visited elsewhere. In particular
no overlapping artificial copy of h has been
used.

The ratio of the endpoints in (3) exceeds
\(z^{.001}/8\). Pick a dyadic Q in it with
\(Q\equiv 2c\bmod \gcd(r,w)\), possible by
(1),(2) and the logarithm of this ratio.
In the special price-three case with
\(3\nmid c\) the required exponent occurs
at least once every two exponents. To fix
the two-part, one can if necessary use the
following class choice at the outset of the
construction.


After the fewer than w extensions imposing
(2), allow either no further pair or **w**
further pairs. This preserves the odd residue.
The two options differ by \(2pw\), of
valuation \(\nu+1\). We can therefore arrange
\(\gcd(r,2^\lambda)\mid 2^{\nu+1}\) whenever
\(\lambda>\nu+1\); the smaller cases already
satisfy this divisibility. The extra \(O(W_0)\)
extensions are included before the common
residue thinning. Since Q exceeds W and
\(2^{\nu+1}\mid c\), we have
\[
                       \gcd(2r,W)\mid Q-2c .
\]
Some one of the W consecutive even k values
therefore satisfies \(rk\equiv Q-2c\bmod W\).
Use that simple cycle in (3). This is the
contradiction proving the light-pair bound.

## 4. Heavy pairs and short pieces

There remain \(m/B^{o(1)}\) records on
multiplicity greater than \(h_*\). Take a
maximal disjoint matching of those bin pairs,
of size at least \(m/B^2\) for large m.
On each match order by the X contacts of
the chosen power arm, and call that bin
active for the rest of the proof. The other
bin is passive. Thin within the match to
a single coordinate residue on either bin
modulo \(16p\), losing at most \((16p)^2\).
In particular at least five records remain.
Select three in monotone order on those
two rails after allowing a reversal of the
passive order. Drop all other records of
the pair.

On the active bin retain one marked position
of the selected triple, with its c access.
In **other** selected triples there is a
single-track menu. Keep straight or cross
to the passive rail and back at any two of
the three rungs. Relative to the straight
rail these changes are multiples of \(2p\).
Their signed combination for the adjacent
pairs minus the extreme pair is \(2p\).
The menu thus has difference gcd exactly
\(2p\), diameter \(O(B)\) and a nonzero
choice in one sign. Select a common sign
over at least half the matches, and one
coordinate residue of the active markers
modulo \(2p\) on their original rail pieces.
This leaves at least \(m/B^3\) marks.

Take pieces of \(\lfloor\sqrt U\rfloor\) sites
and use the disjoint coloring rule of
[the negative progression §2](negative_turn_bank.md#2-signed-changes-on-one-selected-side-and-on-both).
No passive bin of a contact can be on
that same piece by the initial separation
at least U. We may keep only marks in
red pieces whose matched passive bins are
in blue. The power paths from the endpoints
use no other rail site except possibly their
own y on the blue bin of their own record.
This is why there is no interference with
the intervening detours **even when a power
required its opposite contact**. Each match
uses entirely different bins from the others.
All pieces have the genuine bare metric in
use, are free of H, and have disjoint active
and passive footprints against other tests.


There are at least
\(\Omega(m/(\sqrt U B^3))\)
pieces of marker count \(\Omega(\sqrt U/B^3)\).
In one such piece take the coordinate span
from the first to last mark and apply
[the signed progression construction](negative_turn_bank.md#3-a-progression-starting-near-the-straight-path),
with normalization \(2p\) in place of four.
More precisely orient the sign of change as
\(\epsilon\in\{-1,1\}\) so each intermediate
triple offers a strictly positive value after
orienting and dividing by \(2p\).
For any two marks with rank gap k at least
\(10^8 B^2\), their intervening portion and
the two c paths give every length
\[
          \Delta X + 2c + \epsilon\,2p j,
                   \qquad 2\cdot10^6 B^2\le j\le k/4 ,
                   \qquad j\in\mathbb Z .                     \tag{4}
\]
Indeed \(10^5B\) intermediate menus normalized
to have difference gcd one and diameter at
most \(10B\) give a seed interval of length
greater than \(100B\) in absolute range
\(10^6 B^2\) by uneven interpolation. Add
the remaining positive choices one at a
time, each at most \(10B\). The seed translates
overlap. This is a simultaneous construction
on the red rail portion with one visit at most
to any of the passive bins.

We check the angular count when the odd order
in (1) is not bounded. Use eligible dyadics R
congruent to \(2c\) modulo \(2p\), in
\([U^{1/10},U^{1/5}]\). They occur every
\(\operatorname{ord}_u(2)\le\sqrt{\log_2 B}\)
exponents for large m since the two-part
divides \(2c\), or every two exponents for
the additional price-three case. Take a list
of such exponents at gaps between
\(15\log_2 B\) and \(20\log_2 B\).
There are
\(\Omega(\log U/\log B)\gg\log B\)
entries. At each listed scale use aligned
parents of length \(2R\) split into
\(2^{\lceil 10\log_2 B\rceil}\) children.
The corresponding refinement bands are
disjoint. The discrepancy proof of
[the negative angular choice](negative_turn_bank.md#4-the-power-choice)
therefore gives a regular parent at a listed
scale with \(\Omega(R/B^3)\) marks and
relative total variation at most \(1/1024\)
on the children. The entropy budget is
\(O(\log B)\) by the piece count.

For child length e, translate a child in the
first quarter by \(R-\epsilon\,2e\).
Some pair is occupied, and two corresponding
marks have rank difference
\(k\gtrsim R/B^3\). Their coordinate gap is
within e of the stated translation. Thus
\(\epsilon(R-2c-\Delta X)\) is between
\(e/2\) and \(4e\), since e dominates F.
It is divisible by \(2p\), and
\(2\cdot10^6 B^2\le e/(4p)\)
while \(4e/(2p)<k/4\). Equation (4) realizes
R exactly. These openings are private off H
across red pieces, so
\(O(|H|\log m)\) are possible by fixed-power
projection, fewer than the number of pieces.
This proves the theorem.
