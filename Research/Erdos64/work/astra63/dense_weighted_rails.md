# Linear two-rail counts weighted by dense menus

30 December 2026 UTC. This version of
[the one-cut theorem](power_rail_count.md) needs no power
selection or pairwise avoidance. Instead the price menus
are dense on their own scales and the different starts
have disjoint **coordinate intervals** on the first
rail paying their weights. It applies to a replacement
rail even when it is not a longest path.

## 1. Data

Take disjoint oriented unit paths X,Y. Record i has
coordinates \(x_i,y_i\) and a positive integer weight
\(w_i\). The \(x_i\) are distinct and the \(y_i\)
can repeat. Each record offers an integer menu \(R_i\)
of prices of paths with just these contacts on the rails.
The open supports are private outside X and Y. Write
\(p_i=\max R_i\). Fix a constant \(0<c\le1\) and assume
\[
     |R_i|\ge2,\qquad |R_i|\ge c p_i,\qquad p_i\ge c w_i .
\]
Require real intervals in X coordinates containing \(x_i\)
of length at least \(c w_i\) with disjoint interiors.
They are only for counting. They may extend beyond the
ends of the working rail segments in every restriction.
Write \(W=\sum w_i\).

Then the number M of ordinary path lengths between any
prescribed end of X and any prescribed end of Y satisfies
\[
                             M\ge\rho W                        \tag{1}
\]
for some \(\rho>0\) depending only on c. No graph-order
comparison or upper price bound is required.

**Interval count.** Suppose that in the order by x
some centers \(z_i\) are increasing with all differences
at least the corresponding x differences. If a set of
integers contains \(\Omega_c(p_i)\) values within \(C p_i\)
of \(z_i\) for each i (a common translation allowed), its
size is \(\Omega_{c,C}(\sum w_i)\). Indeed select disjoint
closed windows \([z_i-Cp_i,z_i+Cp_i]\) greedily by
decreasing \(p_i\). A selected window accounts for records
of no greater maximum within \(2C p_i\) in x coordinates.
Restrict their counting intervals to length \(cw_j\)
about or incident to their marked sites. They fit in a
range of length at most \((4C+2)p_i\), proving the bound.
Reversing all centers changes nothing. We use only bounded
absolute C below.

## 2. Weighted inversion blocks

For two tracks from first to last on both rails, with
either pairing, let A count their actual total prices.
An inversion is strict at both ends, so exchanging the
two continuations is possible. In the next selection,
fixed independent path menus in distinct ordered blocks
add by concatenation. Where consecutive blocks touch in
Y we may use alternate positive-Y-span blocks instead.

We use the following consequence of (1) on **smaller**
families. One can delete records of total weight
\(O((|A|-1)/\rho)\) to leave a list in nondecreasing Y
order. In invoking this consequence in an induction proof
of (1), use it only in a proper subfamily. If the two
tracks are subintervals in a larger system, its price
count minus one may replace \(|A|-1\) whenever all such
track choices can be extended jointly with fixed portions.

Keep aside records in no inversion. None can invert a
record retained later. For the rest, replace each record
by \(w_i\) consecutive copies in its X ranking, and use
Y ranking breaking ties by increasing X rank, including
the copies. Let d be the maximum absolute rank displacement.
Every weight in the current calculation is at most d.
Indeed the copies of i occupy a consecutive block in both
orders, with the same internal order. If its first rank
moves from a to a larger rank, the first a positions in
the new list are outside this block, but only \(a-1\)
positions originally preceded it (ranks start at one).
One of them therefore came from rank at least \(a+w_i\).
This gives \(d\ge w_i\). For a move to a smaller rank
reverse both orders. If the block has not moved but has
an inversion, a partner has passed the whole block,
again giving the bound.

After reversing both lists if necessary take an incidence
at X rank a whose Y rank is \(a+d\). There are d later
X ranks of earlier Y rank. Every represented record is a
strict inversion partner of the pivot, by the stable tie
rule. Keep the entire pivot and all these partners as
a block, of partner weight at least d. Before adjoining
the rest of their copies the selected positions are
within \(2d\) of a on both axes. Recurse on records wholly
below \(a-6d-4\) and wholly above \(a+6d+4\) on the X axis.
The two recursive calls are in order and separated from
the retained block on both rankings. At most \(O(d)\)
weight is lost to that step, since all records there have
weight at most d. One may set aside noninverting records
at each call. Returning to the original directions gives
ordered blocks, with disjoint X ranges, and Y ranges of
positive length in order, allowing equality only at
shared boundary sites.

The pivot with its X prefix and Y suffix is one track.
The other uses (1) on the partners from first Y to last X
with fixed flanks, hence has at least \(\rho d\) prices.
There are at least two totals since already one inversion
with one menu varied gives two. Therefore the local excess
cardinality is at least \(\rho d/2\). Sum over alternating
blocks separately. This proves the deletion estimate,
including small blocks.

## 3. Signed variation across ordered groups

Take three separated consecutive groups on both rails.
For B use paths between a specified initial and a specified
final rail, keeping the first and last groups as guards.
If the middle group has weight m, then
\[
                         |B-B|\ge c_0 m                        \tag{2}
\]
with \(c_0>0\) depending only on c.

Use the rank procedure of §2 in the middle group but now
break all Y ties by **decreasing** X rank. Do not set any
record aside. A tie of r copies has its first and last
ranks reversed in X, so \(r\le d+1\). In particular the
weights are at most \(d+1\). When \(d\ge1\), the same
selection of the pivot and d ranks and enlargement to
whole records works, now allowing records tied with it
in Y and even its own copies. Clear \(10d+10\) X ranks
to each side before recurring. The displacement and tie
bounds give strict separation on the two actual rails.
If \(d=0\) all rows are singletons in strict increasing
order and constitute separate blocks. Total retained
weight is at least a fixed fraction of m, since the
weight of each large block is at least d.

Retain alternate blocks with greater weight, allowing
a skipped pivot between successive ones. In one retained
block orient both ranges so the pivot f is first in X
and last in Y. Write r and q for the range lengths and
take coordinates from their beginnings. Take local
families U,V as in
[the signed detour test](repeated_power_tripods.md#2-tools).
Use straight X in U and the pivot menu in V. This gives
excess cardinality at least a constant times the pivot
weight. For every other record e at coordinates i,j use
in U the first crossing f followed by e back to X, and
in V the crossing e from X to Y. Choose a fixed price
\(p_f\) at f. Then \(U-V\) contains
\[
                           p_f+r-2i+(R_e-R_e).
\]
This is true also if \(j=q\), when the first path visits
the common Y tip only once. The interval count at centers
\(-2i\) pays the other record weights. The use of a signed
set means that the two e prices need not occur together.
Thus \(|U-V|-1\) pays the whole block up to a factor,
since it is at least one.

Read the local paths backwards after any reversal. In
each family separately the entrance and exit sides are
fixed. Join the chosen paths in order using skipped pivots
and the outer guards to change sides as needed. This gives
two translates of the independent sums inside B. Their
difference proves (2).

## 4. The ordinary induction

Orient X from its prescribed end. Suppose \(M<\rho W\)
in a first violation by number of records. Choose \(\rho\)
small depending on c. At a single tied Y site one-rung
prices in the union, with the original flanks, translate
the \(R_i\) there by \(x_i\) and a constant. The interval
count therefore implies that no one Y site, or X record,
has weight above \(W/1000\). As in
[the four groups](power_rail_count.md#2-set-up), this
gives four groups of weight at least \(\eta W\) in the
same order after possible Y reversal. For example close
bins greedily when first reaching weight \(W/100\);
no bin has weight above \(.011W\). The at most \(100^2\)
bin pairs of weight below \(W/40000\) together cost at
most one quarter. Greedy selection of the remaining ones
gives at least ten pairwise separated bin pairs, enough
for a monotone subsequence of four. Use the notation
\(F_1,\ldots,F_4\) in their X order.

If the specified Y end is last, use A for prices from first
X to last Y in \(F_1\), and B for the continuation from
first Y to last Y in the other three groups. By induction
and (2), \(|A|\ge\rho\eta W,\ |B-B|\ge c_0\eta W\).
As a translate of \(A+B\) is physical, Ruzsa's inequality
gives \(M^2\ge |A||B-B|\), a contradiction.

If the specified Y end is first, take A for the two-track
totals in \(F_1\) and B for paths between the two first
sites in the other three groups. The two tracks close by
the B path and the fixed intervening portions, serving
either pairing. In \(F_1\) the nondecreasing list after
§2 has weight \(O_c(M)\) by the interval count on
\(x_i+y_i+R_i\). Thus the deleted weight is at least
\(\eta W/2\), forcing \(|A|\ge c_1\rho W\).

In the third group scan x in increasing order. Again the
weak successive maxima of y have weight \(O_c(M)\) by
the interval count. At every strict drop take the inversion
against a maximizing preceding y, and use the fixed closer
from the fourth group in
[the two-track cancellation](repeated_power_tripods.md#the-signed-estimate-in-b).
Allow the price of the moving record i to vary independently
in the two tests. We obtain in \(3B-B\) the sets
\[
                            2(x_i+y_{\max})+(R_i-R_i).
\]
The centers are separated by at least the x differences
since the running maximum never decreases. The interval
count now gives \(|3B-B|\ge c_2 W\).
Finally \(M^4\ge |A|^3|3B-B|\) by the same
[Plünnecke–Ruzsa bound](https://arxiv.org/pdf/1101.3507#page=2).
This is impossible for sufficiently small \(\rho\).
All the constants \(c_i\) can be fixed before choosing
\(\rho\). A single record already gives
\(|R_i|\ge c^2 w_i\), providing the start of the induction.

## 5. Application to ears on an arbitrary path

Let the records instead meet a single path at two distinct
tips, with the counted \(x_i\) one designated tip as before.
Keep the price and disjoint-support hypotheses. In addition
assume that every menu has a unit difference. Then the
number of lengths between the two prescribed ends, minus
one, is at least \(c_3 W\). There is no assumption that the
path maximizes its length.

Indeed every cut has crossing weight bounded by a constant
times the total length count by (1), applied separately for
the two possible sides of the designated tip. These
statements hold for every subsystem of whole records.
The savings set in a nonempty subsystem has difference gcd
one, using the unit step of one menu. Its diameter is at
least a constant times the sum of the weights. To verify
this, put \(D_i=\max(p_i,l_i)\) with \(l_i\) the span on
the path. Either \(l_i>2p_i\) or the diameter of \(R_i\)
is at least \(cp_i/2\). Thus some passage changes the
price by at least \(cD_i/8\) in absolute value. Take
disjoint closed spans greedily by decreasing D. A selected
span accounts for records whose coordinate intervals,
trimmed to lengths \(cw_j\), lie entirely within distance
\(3D_i\) of \(x_i\). These weights total \(O_c(D_i)\).
The selected positive changes can be used together and
so can the negative changes separately, giving the
required diameter bound.

Use the [median-residue induction](power_ear_count.md#the-two-halves)
at a weighted median, after translating the price sets to
minimum zero. A first violation of \(W\le C(M-1)\) for a
large constant C cannot have a single weight above \(W/100\),
since that record alone gives excess at least \(c^2w_i/2\).
Thus there is a cut keeping at least \(.49W\) on each side
before removal of the crossing records. Their total weight
is at most \(W/100\) by (1) and choice of C. The rest of
the cited proof uses only the two diameters, the gcd and
the physical addition of the two residual systems.
This proves the assertion.
