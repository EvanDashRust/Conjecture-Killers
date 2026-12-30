# A powered pair crossing the cut with a third distinct foot

30 December 2026 UTC. This completes the remaining two-rail
orientation from [repeated power tripods](repeated_power_tripods.md).
We use its signed and three-rail results and the two-track
induction of [the grouped argument](grouped_tripods.md). No
requirement is placed on the price between the two feet on a
single rail. Even equality to that span is allowed.

## 1. Statement

Use disjoint finite paths X,Y and prescribe one end on each.
Take n tripods private outside their rail tips, with distinct
edges. In each use two different X sites \(a_i,b_i\) and a Y
site \(c_i\) as its leaves, with no further rail contact.
Only the \(a_i\) are required to be mutually distinct, and
an a site may equal another b site. Require each \(b_i,c_i\)
passage of price \(p_i\) to be a power and the union simple
and dyadic-free. Write M for the number of ordinary simple
path lengths in this system between the specified ends.

**Claim.** For an absolute \(\rho>0\) we have \(M\ge\rho n\).

In particular if the three tripod sites straddle a cut of a
path P, with one assigned site distinct across tripods and
the other two joined at a power, this result and
[the same-side theorem](repeated_power_tripods.md#5-two-rails-with-a-powered-pair-on-the-repeated-side)
give a linear bound. Separate the two possible physical sides
of the assigned site and the two possible placements of the
powered pair, and use the most numerous case. A power path
starting at the distinct site itself and crossing the cut
instead uses [the two-rail estimate](power_rail_count.md).
This conclusion needs the stated sites to **straddle** that
cut, not merely another site of a containing component.

In coordinates oriented from the prescribed ends, the one-rung
values
\[
                            b_i+c_i+p_i
\]
are distinct over any records with b and c weakly increasing
together. Equality for two records would make the absolute
difference of the prices equal the sum of the two rail gaps,
closing at twice the larger power. This includes zero gaps
and any two equal contact pairs, since each power is at least
two and the open arms are private. It follows that a tie on
either coordinate carries at most M records.

## 2. Choice of ranges

Induct on n as in the
[three-axis selection](repeated_power_tripods.md#2-tools).
Take \(\rho\) sufficiently small to include all bounded
initial sizes. If \(M<\rho n\), each site of X or Y has low
multiplicity, less than \(n/1000\) for large n, counting
both roles on X. Divide X into 1000 or fewer consecutive
bins by its \(2n\) incidences and Y similarly by n,
preserving ties. Close each bin when first reaching the
axis total over 1000. The size cap is \(3n/1000\) on
each axis. If half the records split their two X sites
between distinct bins, a fixed bin pair and a fixed role
order retain a positive absolute fraction. Use
[the three-rail case](repeated_power_tripods.md#3-three-rails-with-one-distinct-coordinate)
with both bins and Y, between the nearer X bin and the
specified Y end, with the preceding X portion fixed. This
works whichever of the two bins contains the distinct a.
The result contradicts the assumption for small enough
\(\rho\).

Otherwise retain the unsplit records. Discard bin pairs of
load below \(n/(4\cdot1000^2)\). At least \(n/4\) records
remain. Greedy selection gives ten or more disjoint bin
pairs, so four occur in monotone order and each has at
least \(\eta n\) records for fixed \(\eta>0\).
Orient X from its specified end and Y in the same group order.
Write \(F_1,F_2,F_3,F_4\) for those ordered groups.

If the prescribed Y end is last, use induction in the first
group from first X to last Y and the
[arbitrary-priced signed calculation](repeated_power_tripods.md#2-tools)
in the other three from first Y to last Y. Use just the
\(a_i,c_i\) paths for the latter, with distinct X contacts.
The path choices add up to translation. By Plünnecke–Ruzsa,
\(M^2\ge c_0\rho\eta^2 n^2\), a contradiction if \(\rho\)
is small.

Suppose henceforth the prescribed Y end is first, so both
coordinates are in the directions of §1. Let A be the
two-track totals across \(F_1\), from both first sites
to both last sites, in either pairing, and B the lengths
between the two first sites in the remaining three groups.
The two tracks are vertex-disjoint, allowing a trivial
track. A translate of \(A+B\) is physical by extending
both tracks to the ends of the B path. Use
\[
           M^2\ge |B|\,|A-A|,\qquad M^4\ge |A|^3\,|3B-B|       \tag{1}
\]
as in [the arithmetic of the earlier proof](repeated_power_tripods.md#2-tools).
Induction in the third group with fixed preceding flanks
gives \(|B|\ge\rho\eta n\).

## 3. Freeing many repeated Y sites inside the two tracks

We show
\[
                              |3B-B|\ge c_1 n                 \tag{2}
\]
for an absolute \(c_1>0\) independent of \(\rho\). Use the
third group. Thin by two to one order \(a_i<b_i\) or
\(a_i>b_i\), and use coordinates from the initial sites of
the last three groups. Order the retained list by increasing
a, and put \(Q=|3B-B|\). Close the two forward tracks
by a fixed crossing in \(F_4\). The
[exchange identity](repeated_power_tripods.md#the-signed-estimate-in-b)
puts \(2(x'+y)\) in \(3B-B\) for an inversion with ends
\((x,y),(x',y')\), \(x<x'\), \(y>y'\), in distinct records.
This holds for **either** X role in either record.

At any c strictly below the preceding c maximum, use that
maximizer and the present record, at their a feet. The
signatures strictly increase, so there are at most Q such
records. The remaining list has nondecreasing c, including
ties. Group it into classes of constant c.

**Cover by inversions, \(a_i<b_i\).** For each record f let
g be the last record of this remaining list with \(a_g<b_f\).
Whenever \(c_f<c_g\), use the closed interval of class
indices with ends at \(c_f,c_g\). Its *covered* classes
are those strictly between its ends. The exchange
\((b_f,c_f),(a_g,c_g)\) omits the open Y gap between the
two classes and the X gap between \(a_g,b_f\). All a
sites of intervening classes lie strictly before \(a_g\),
by the order of the list. They are still on the X track.
The omitted Y sites can now each be used once.

There are at most Q different covered classes over all
these intervals. Indeed for the first a of each such class,
the greatest b of strictly earlier classes exceeds that a.
Use the record giving this b and the current a in the
inversion formula. The b maxima never decrease and the
current Y coordinates strictly increase.

On the **uncovered** classes retain alternate classes in
their own order. The b sites of each precede all b sites
of the next retained class: a b from the earlier class
cannot exceed the first a in the next retained one,
since that would cover the skipped uncovered class.
All the b sites there strictly exceed their own a.
Within a class sort b increasingly with ties. Thus §1
bounds the number of these records by M, and trying both
parities gives at most \(2M\) records on uncovered classes.

**Reflected order, \(b_i<a_i\).** Now for f use the
first g with \(a_g>b_f\), making an interval when
\(c_g<c_f\). Its strict interior classes have their a
sites strictly after \(a_g\). The same exchange frees
their Y sites. The number of covered classes is at most
Q: at the first a of each one take the greatest c among
all records with b strictly below this a. That maximum
exceeds the present c by coverage and never decreases
as a increases. Thus the signatures using this a and the
maximizing c increase strictly. On alternate uncovered
classes the b ranges are ordered, since a later b cannot
be below the last a of the earlier retained class without
covering the skipped one. Again at most \(2M\) records
are in uncovered classes.

**Inside the freed gaps.** In either orientation, keep a
subcollection minimal for covering all covered classes by
strict interiors. The left ends increase strictly in their
order and so do the right ends, by minimality. At most
four closed intervals contain any one class. Indeed at
most two strict interiors can contain it, or the middle
one would be redundant, and at most one endpoint of
each kind can occur. Thus four colors suffice for disjoint
closed intervals within colors, by greedy ordering on
their first class.

Keep a color covering a largest total of records in the
covered classes, at least a fourth of the total. Its
exchanges use disjoint closed Y intervals. Their X gaps
are disjoint too, except possibly at a shared boundary
site. In detail, in the first orientation the gap starts
at \(a_g\) of the last class and ends at \(b_f\), no
later than the next a if one exists. In the reflected
orientation it ends at \(a_g\) of the first class and
starts at \(b_f\), no earlier than the preceding a if
one exists. To avoid even a common boundary, take the
heavier of the two alternating sublists. Now the selected
inversions occur in order in both rails, all tip sets
are disjoint, and they retain at least an eighth of the
covered mass. The X sites in any selected open class gap
that are used below avoid the other exchanges, by the
same next-a or preceding-a bounds.

Make all the selected exchanges in the two-track layout,
then close by \(F_4\). In an intervening class of r records
write \(u_1<\cdots<u_r\) for their a sites and \(p_j'\)
for the prices from those sites to the common Y site.
For any \(l<j\) the X track can replace its portion
\([u_l,u_j]\) by going via these two rungs at that common
site, saving
\[
                          D_{lj}=u_j-u_l-p_l'-p_j'.
\]
This uses only the freed Y site once and the two private
arms, with no visit to the other X feet of those tripods.
In particular for \(1<j<r\),
\[
                     D_{1j}-D_{jr}=2u_j-u_1-u_r-p_1'+p_r'.
\]
The local difference set has at least \(r-2\) elements.
The choices, including keeping X straight, are independent
across classes, with disjoint closed X ranges, disjoint
Y sites and different tripods. They thus give
\(|B-B|\ge 1+\sum (r-3)_+\) over the retained classes.
The cost of the first three records per class is at most
\(3Q\). Since \(|B-B|\le Q\), the original covered mass
was \(O(Q)\). Together with the discarded drops and the
uncovered classes this proves (2), using \(M<\rho n\)
for sufficiently small \(\rho\).

## 4. A split family for the A calculation

Consider a family of r records in which the two X feet
straddle one fixed cut of X. We need one of two outcomes:
some fixed positive fraction can be ordered nondecreasingly
in both b and c, or the difference set of the two-track
totals has at least \(c_2r\) elements, with an absolute
\(c_2>0\). A single tie of large multiplicity in b or c
gives the first outcome, also with both coordinates tied.
Otherwise thin to one orientation of the paired feet,
and make four disjoint ordered groups on all three rails
as in §2, decreasing the allowable tie fraction by two
before thinning.

Temporarily call the single rail R and the doubled rail S,
with feet \(u_i<v_i\) on S. Reflect both if needed so
the distinct a sites are the u sites. Order the groups
by R. If either S coordinate decreases over the groups,
the pivot plus three-rail linkage of
[the split argument](repeated_power_tripods.md#4-a-split-family-for-two-tracks)
works unchanged. Its three-rail assertion is available
for **any** two of the three designated rails even though
the distinct role is now on just one of the two S portions.

If both coordinates increase, take f,g,h in the first three
groups and a moving j from the fourth. Write r subscripts
for the R coordinates. Then
\[
                  r_f<r_g<r_h<r_j,\qquad
                         u_g<u_j<v_f<v_h .
\]
In the first layout take the R prefix to f, across to
\(v_f\) and the S suffix, and the S prefix to \(u_j\),
over j and the R suffix. In the second take

* R prefix to f, across to \(v_f\), backwards to \(u_j\),
  over j and the R suffix,
* S prefix to \(u_g\), across to \(r_g\), forward to \(r_h\),
  over h to \(v_h\) and the S suffix.

The two paths in each pair are disjoint by the indicated
orders. The moving terms are \(u_j-r_j+p'_j\) and
\(-u_j-r_j+p'_j\), with \(p'_j\) the same j crossing.
The differences therefore distinguish all j on the
distinct axis. For bounded r the difference set contains
at least zero and we can decrease \(c_2\). This proves
the split-family assertion.

## 5. Ordered blocks in A

Apply the displacement procedure within \(F_1\), with
the following modifications for ties on both rails.
Rank the \(2n'\) X incidences of any current family of
\(n'\) records, and rank the same incidences at their Y
sites. Break X ties by decreasing Y coordinate, Y ties
by decreasing X coordinate, and ties in both by opposite
orders in the two lists. Thus a tie of size r in either
list is reversed in the other. With d the largest absolute
rank displacement one has \(r\le d+1\). Indeed the two
extremes in a tie have total displacement at least \(2r-2\).
Each record has both Y incidences in one tie, so its two
X ranks differ by at most \(3d\).

For \(d\ge32\) reverse both lists if necessary for a pivot
incidence of X rank s and Y rank \(s+d\). There are at least
d later X ranks having lower Y ranks. Take d such incidences
and retain their entire tripods and that of the pivot in a
block. The selected incidences have X ranks at most \(s+2d\)
and Y ranks above \(s-d\), so both ranks of all the retained
tripods lie between \(s-6d\) and \(s+6d\). Recurse on
records with both X ranks below \(s-12d-4\), or both above
\(s+12d+4\). Only \(O(d)\) records are removed from these
calls, by the \(3d\) bound. The family's displacement and
tie bounds imply strict separation of both physical ranges
from the retained block. For smaller d take just one record,
clearing 500 X ranks either side of its first rank for
the next calls. Undo any reversals in ordering the blocks.
With charge d at large steps and one otherwise, the total
block charge is at least \(c_3 n\) for a fixed absolute
constant. Since the b,c pairs are ordered from block to
block, there are at most M blocks by §1.

At a large block there are at least \((d-1)/2\) other
records with a chosen incidence later in X rank and earlier
in Y rank. Account first for records with Y equal to the
pivot Y, or b equal to the pivot X. Each kind separately
accounts for at most M **over all blocks**, by ordering
the remaining coordinate within the tie, and using §1
in the original directions. At most one further record
per block has a equal to the pivot X. Thus these three
losses total at most \(3M\). The remaining incidences
are strict. Either both X feet are later than the pivot
or they straddle its X position.

In the straddling class apply §4. Its first outcome on
any blocks charges at most \(O(M)\) such records over
all those blocks, by assembling the selected ordered
subfamilies in the original directions. A reversal of
both coordinates leaves this orderability unchanged.
In the other outcome the local difference sets contribute
an absolute constant times their number of records,
less at most one per block when taking excess size.

In the other class use the pivot crossing with its X
prefix and Y suffix for one track. The companion track
can use the induction hypothesis on the remaining class,
from its first Y to last X, with fixed flanks to reach
the block ends. The working rail portions avoid the pivot
tips and the fixed track, even when another unused tip
of the pivot lies on them. Hence there are at least
\(\rho\) times the size of this class many two-track totals.

A singleton **total set** in the last class needs care
because its inductive coefficient need not cover subtraction
of one. In such a block the exchange against the pivot
using the powered incidence at b has zero change at
every record of that class. In local increasing coordinates
on both rails this forces
\[
             p_j=(b_j-x_f)+(y_f-c_j)-p_f',
\]
where \(x_f,y_f\) are the pivot incidence and \(p_f'\)
its actual crossing price. Two such records with b
nondecreasing and c nonincreasing would give price
difference equal to the sum of the two rail gaps,
impossible for the two powered passages. Thus the
records increase on both axes and their total number
over all singleton-total blocks is at most M. This
argument uses a possibly nonpowered crossing as pivot,
but only compares two powered passages with one another.

The small blocks and all the absolute losses cost
\(O(M)\) in charge, absorbed since \(M<\rho n\) with
\(\rho\) chosen small. So either the straddling
difference estimate or the remaining induction class
retains a fixed positive fraction of n. Two-track totals
add physically over the blocks, allowing either pairing.
In the induction class every retained block gives at
least two totals hence contributes at least half that
many in excess of one. In the difference estimate the
additional \(O(M)\) loss from summing excesses is harmless.
We conclude for fixed positive constants independent of
\(\rho\) that
\[
                      |A-A|\ge c_4 n
               \quad\hbox{or}\quad |A|\ge c_5\rho n .
\]
The former contradicts \(M<\rho n\) by (1) and
\(|B|\ge\rho\eta n\), and the latter by (1) and (2),
once \(\rho\) is sufficiently small. This completes
the induction.

## 6. Residual case

If a component has a selected power pair and an assigned
third foot **all on the same rail**, a fourth foot on
the other rail does not enter the preceding theorem.
Its additional branch may hit any leg of the tripod.
The crossing orientations proved here concern the three
specified sites only. In particular, it is not valid to
treat two routes from a common open component as independent
rungs merely because their endpoints differ.

The [local checks](check_mixed_power_tripods.py) and
[receipt](check_mixed_power_tripods.txt) verify the finite
layout and order bookkeeping, apart from the written proof.
No formal verification is asserted.
