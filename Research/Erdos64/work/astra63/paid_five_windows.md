# A short two-edge leg with a genuine nonbare exit

30 December 2026 UTC. This uses the attached slot of the
[second inner-site test](first_bare_rung.md#6-removing-the-single-extra-unit-by-a-second-rank-test).
It resolves the four-residue obstruction in
[the short unit-tripod reduction](private_tripod_windows.md#6-remaining-arithmetic-at-a-two-edge-leg)
for this type of record. Neither an arbitrary two-edge
payment nor an abstract residue correction is assumed.

## 1. Results

Use the stopping path A of
[the narrow reduction](far_bare_returns.md#1-result-and-placement),
with its actual protected exterior. The parameter m is
the number of bare steps in the selected section. The
whole path A has \(O(m)\) sites, only \(O(m^{1-\xi})\)
of its steps are nonbare, and the terminal interval width
is at most \(m^{1-\xi}\), after decreasing \(\xi>0\)
if necessary. At level zero a new passage may omit the
protected slot f in a terminal **price test**, without
using any maximizing comparison on the new passage.

Take
\[
        D=2^{(\log_2 m)^a},\qquad
        F=2^{(\log_2 D)^{1/10^8}},\qquad 0<a<1
\]
with a fixed. Allow a set H of at most \(m/D^2\)
actual sites, possibly on A. The following two classes
each have fewer than \(m/F\) records eventually.

1. A bare tripod with all three feet on A, one leg
   \(x,u,v\) of length two to the center v. The other
   leg lengths are at most F. Two of the feet are
   within F logical steps on A and the third is
   separated from both by at least D steps. The
   two-step leg can be at **any** of the feet.
2. A bare two-step path \(x,u,y\) between feet on A
   at logical separation at least D.

In both classes u has a genuine **nonbare** incidence
slot to a specified site h of H. Its whole menu is
available. No other name can be used instead of h.
In the nonzero stopping domain h and that slot are
inside the domain. All the records miss H, excluding
the extra incidences themselves. The tripods or paths
are disjoint including tips, have open parts off A
and use no A edge. The extra slots have private
interiors and different logical edges; h can recur
arbitrarily. All support is in the permitted domain.
A repeated occurrence of the same H name is never
treated as two different vertices on one path.

In particular if the bound on the label count is
instead \(m/T^{\Omega(1)}\) at
\(T=2^{(\log m)^\gamma}\) with \(\gamma>0\),
one may take any sufficiently small fixed \(a<\gamma\),
using the corresponding thresholds in this statement.

## 2. Primary positions and dense bin pairs

Use the two-step leg's x as the first primary foot,
and choose a second foot y in the other cluster.
If x is isolated choose either of the close pair as y.
Thus the primary channel contains u one step past x,
has length p from x to y, and gives length \(p-1\)
from y to u. For a bare two-step path \(p=2\).
The third foot when present is the companion of
one of the primary feet. Its closed interval with
that foot is called the footprint, with a singleton
at the other primary site. The two-step case has
two singletons.

Take bins of \(B=\lfloor D/8\rfloor\) consecutive
sites, retaining only full bins of bare steps avoiding
H, marker ends, protected ends, and any prescribed
fixed-power-small deletion. Losing all bins touching
such sites costs \(O(B(m/D^2+m^{1-\xi}))\) sites,
adjusting \(\xi\) if needed. Drop records with a
footprint split by a bin boundary, at cost
\(O(mF/B)\), since each has a distinct primary site.
Thin to disjoint footprints including singletons by
greedy choice, costing a factor \(O(F)\). Thin to
one role assignment of the feet, one vector of leg
lengths and one order on the two tips of a nonsingleton
footprint. Also keep one residue modulo four of
each primary site in its own bin, measured from the
first end of the bin. All primary positions in a
fixed bin playing that role now agree modulo four.
These operations cost only a fixed power of F. There
remain at least \(m/F^{O(1)}\) records. The supports
of all the discarded records are simply ignored.

A label off A with at most \(10B\) records remaining
can be dropped with those records, costing at most
\(10B|H|\). Thus whenever a record uses such a
label we have another record using that same label
with x outside the two bins of the first record,
by distinctness of x. We use this second record only
for the two-edge link x,u followed by its nonbare
incidence, meaning the bare edge xu and the
whole incidence slot. Its other two feet are
not visited.


Put \(F_1=2^{(\log_2 D)^{1/10^5}}\) and
\(h_*=\lfloor B/F_1^{2000}\rfloor\). Retain a
constant fraction by coloring bins independently
to have fixed first and second roles. The pairs with
multiplicity at most \(h_*\) account for just
\(O(m/F_1^2)\) records. For tripods use
[the one-foot estimate](one_foot_signed.md#1-statement)
with the isolated foot and the two others in a single
passive bin. The power leg two supplies the signed
condition. The logarithm hypothesis holds since
\((F_1)^{.2}\gg\log m\). For the two-step channel
alone, every retained contact in a given bin has the
same parity. Keep every other site of that parity along
the bin in the sense of taking **all** sites of that
parity, adjoining consecutive such sites by a unit in
a new chart. Replace the two-step channels by units
there. Every chart circuit lifts at twice its length.
Thus [unit pair concentration](unit_pair_concentration.md)
applies directly, with B still an upper bound on the
number of sites and \(B/h_*\ge F_1^{2000}\).
The extra off-path slots are not used in either count.

A maximal matching of the remaining bin pairs now
gives \(\Omega(m/(BF_1))\) disjoint pairs, each of
multiplicity at least \(B/F_1^{2000}\), since each
selected pair accounts for at most \(2B\) contacts.
The next calculation concerns these disjoint pairs
of **entire** bins.

## 3. Piercing a five-rung pattern

Take one of the two forbidden patterns of
[five rungs](five_rung_windows.md#1-a-four-port-calculation).
Permute the names and orientations of its two
bins so the primary contacts occur in orders
12345 on the numbered rail and 13452 on the other.
If the pattern was 15234, exchanging the rails
gives this form. Take the primary channel for
every rung. Each full crossing has the same
price p.

Use the two pairing rows of that proof with
primary endpoints. Each supplies a nonconstant
menu of difference gcd dividing four. Indeed in
the tripod case use [the sliding footprint calculation](private_tripod_windows.md#2-the-local-changes)
on rung 4. The differences generate twice each leg,
in particular four. Both rows have difference gcd
dividing two if p is odd: they also generate \(2p\).
In the other case \(p=2\) and the original
five-rung identity directly gives four.
All diameters are \(O(B)\). The choice of either
row fixes all four outer contacts, regardless of
the inner landing changes.

For odd p these same rows and the exterior
reservation already give
\(O(w+B+1)\) disjoint patterns, by
[the three-term menu argument](private_tripod_windows.md#3-ordering-and-cutting).
For even p we give the missing actual variation.
At one chosen pattern attach an outward wire
at the u of rung 4 by its nonbare slot to h.
If h is on A that is the whole wire. Otherwise
continue from h along the other nonbare slot
of §2 backwards to its own u, then one step
to its x on A. Call the endpoint on A t.
This connection is simple with open support
off A, disjoint from the chosen pattern up to
the selected u. In the latter case omit the
other wire record's bin pair if it was taken
in the matching. The price of the wire has a
unit step from the first nonbare incidence.

Cut out the intervening gap to t at one outer
port of the chosen pattern. The **whole open gap**
must be disjoint from both of its bins. In
particular the chosen port faces t. Use the
new wire and the other three outer ports.
Write the ports in order as
\(0=X_l,1=X_r,2=Y_l,3=Y_r\) in the normalized
pattern orientation. The table lists two possible
new pairings for each omitted port. Giving r
means pair u with port r and the remaining two
ports together. The last two columns name full
crossings other than 4. Use rung 4 only partially
from u to the X or Y rail respectively.

| Omitted | r | X partial | Y partial |
| --- | --- | --- | --- |
| 0 | 1 | empty | 123 |
| 0 | 2 | 15 | 135 |
| 1 | 2 | 23 | 2 |
| 1 | 3 | 12 | 1 |
| 2 | 0 | 135 | 12 |
| 2 | 1 | 1 | 1235 |
| 3 | 0 | 5 | 23 |
| 3 | 1 | 1 | 12 |

On each rail put the active outer ports, full
crossing contacts and any partial contact in
linear order, joining consecutive entries in
pairs from the first. Tracing gives just the two
paths specified, with no extra circuit. Use ports
strictly beyond the five contacts if available,
otherwise a trivial connector at an extreme is
permitted. In each table row the full crossing
counts differ by an odd number. The rail-cost
difference is zero modulo four. Indeed all
inter-contact gaps on each rail are multiples
of four by preparation, and the flanks of every
used outer port are fixed across the two choices.
The partial prices are 1 and \(p-1\) in some
order. For even p the total price difference is
therefore \(p\pm(p-2)\equiv2\bmod4\).

The remaining exterior, with the artificial link
between A ends retained, induces a pairing on
the three ports and t, the latter continued along
the wire to u. At most one row for this omitted
port would disconnect the circuit. The other
row gives a true two-modulo-four change at
fixed pairing, independent of the unit in the
wire. These four possibilities cover every
residue modulo four within width \(O(B)\).
The location of the common cost can be large.
The outside f need not survive, since no
maximizing comparison is made here.


### Choosing a legal gap while keeping other patterns

Suppose k of the disjoint bin pairs have the pattern.
For large k choose a pair whose earlier bin is neither
in the first \(k/4\) nor the last \(k/8\) of the
earlier bins, and whose later bin is not in the
first \(k/8\) of the later bins. Such a pair exists
by counting. The endpoint t prescribed by its
record 4 lies outside both bins.

If t is on the left, join to the earlier bin by
omitting the gap from t to that bin. At least
\(k/8-O(1)\) pairs have their earlier bins still
later. If t is on the right do the reverse, retaining
the pairs with both bins earlier than the later bin.
If t is between the two bins, at least \(k/4-O(1)\)
pairs have their earlier bin before the chosen
earlier bin. For each of these, at most one of the
two gaps to t contains any part of its later bin,
apart from a possible pair containing t. Choose
the better gap. Thus in all cases, after omitting
the possible wire mate's pair, a fixed positive
fraction of the k complete bin pairs remain.

First assemble the chosen pierced pattern, fixing
the pairing but retaining the four price choices.
On every intact pattern successively choose one
of the two ordinary rows against its current
exterior, exactly as in the five-rung proof.
The four corrections are still available with
that same exterior wiring. Open at the artificial
link. Each use of the row bank consists of genuine
disjoint choices on a single terminal path.
Keep one common difference gcd \(g=1,2,4\) on
at least a third of the bank. Normalize its
menus by subtracting minima and dividing by g.
At \(k\gg B\) their total excess cardinality
dominates the largest diameter. By
[uneven interpolation](uneven_sumsets.md) we have a
progression of step g and width \(\Omega(k)\).
The translates by the four correction prices
of range \(O(B)\) fill a common consecutive
interval of width \(\Omega(k)-O(B)\).
Thus \(k=O(1+w+B)\). This also covers odd p
by the earlier case. The mechanism uses one
label insertion on one chosen pattern only.

## 4. An ordered bank at the original prices

Discard all bin pairs with the two patterns,
a negligible loss by §3. We return to the original
orientation, naming the rail of the paid x positions
X and the other Y. Apply the
[plateau selection](five_rung_windows.md#2-from-an-arbitrary-order-to-many-monotone-intervals)
with \(T=\lceil2^{(\log_2 D)^{1/1000}}\rceil\).
Take either a long running-maxima ladder on
each of a positive fraction of the bin pairs,
or disjoint plateau ladders each of at least
T rungs on that many pairs. Reorient Y inside
each ladder to increase with X. All retained
contacts and their closed footprints are in
the same order. At
\(V=\lfloor\sqrt D\rfloor\) or \(V=T\)
respectively the total number of retained
records is at least
\[
                     m/2^{(\log_2 V)^{1/40}}.                 \tag{2}
\]
Indeed the running-maxima count is at least
\(\Omega(m/(F_1^{2001}T))\), and the other count
is \(\Omega(m/F_1^{2001})\). The rails are pairwise
disjoint, and in the original graph they avoid H.
The only resources used below are already present
in those records and the bare rails. In particular
there is no need to exclude further incidences or
to separate neighboring supports by whole off-rail
components.

Set
\[
          R=\log_2 V,\qquad P=2^{R^{1/16}},\qquad
          N_0=\lfloor V^{1/4}\rfloor .
\]
Form blocks of \(N_0\) successive records, ignoring
incomplete groups at ladder ends. This leaves (2)
up to a fixed factor, since every ladder had at
least V records. All but \(O(m/P)\) records belong
to blocks of combined rail length \(\le N_0P\),
including full footprints. This follows by summing
the disjoint lengths, with the possible incomplete
groups already removed. We show that each such
full block gives a true power opening between H
sites, or a dyadic immediately. There will be
many more such blocks than \(|H|\log m\), since
\(N_0\le D^{1/4}\) and \(|H|\le m/D^2\).


## 5. An endpoint on the other rail changes the residue

Work inside one good block. The following construction
uses the [two outer turns](ordered_donor_turns.md#5-two-outer-turns-and-an-actual-correcting-middle)
with an additional choice of the rail at the right end.
Group consecutive records in triples. Discard triples
of combined footprint-to-footprint rail length
larger than \(P^2\). These number \(O(N_0/P)\).
By the [single moving path calculation](private_tripod_windows.md#2-the-local-changes),
on a surviving triple the passage advancing on Y
can vary via X with difference gcd dividing four,
or dividing two when p is odd. For two-step channels
use the three gains of detouring by two rungs:
the first and second adjacent gains minus the
outer gain give \(2p=4\). In either case the
straight option is present. The absolute price
diameter is \(O(P^2)\) since the fixed arm lengths
are \(O(F)=o(P)\).

Put \(g_*=4\) for even p and \(g_*=2\) for
odd p. Keep every \((\lceil P^4\rceil+1)\)-st
surviving triple as a candidate, using its first
primary contact on each rail for the candidate
coordinates \(X_i,Y_i\). These are the contacts
of the **same** record, giving the two possible
ways of leaving its paid u. Put \(Z_i=X_i+Y_i\)
in the increasing physical coordinates.
All candidate X coordinates agree modulo four
and likewise all Y coordinates. Each candidate
gap contains enough intervening good triples
to use \(O(P^2)\) of one common gcd dividing
\(g_*\), with the remaining material fixed straight.
The selected \(O(P^2)\) means a sufficiently large
absolute constant times \(P^2\). By uneven
interpolation in those independent menus, the
available Y prices in the gap contain two values
differing by \(g_*\), with the smaller value
congruent modulo \(g_*\) to the original
straight Y price. Indeed the straight option
fixes the residue at the common gcd, and the
normalized interval covers more than eight
consecutive integers. The detours are on X
strictly between the candidate contacts.

Let \(\tau_i\) be the cumulative excess over
the bare Y prices at these lower choices up
to candidate i. It is zero modulo \(g_*\).
For any \(i<j\),
\[
             |\tau_j-\tau_i|\le 4(Z_j-Z_i).
\]
Indeed the used rail spans are disjoint and
inside the indicated ranges. The total extra
rung cost per gap from the chosen triples is
\(O(P^2 F)=o(P^4)\), less than the rank
separation of the candidates. All these choices
will be used only within the horizontal middle,
so the complementary rail portions will be free.

Take indices \(l<i<k<j<r\) among the candidates.
The outer two designate turning rungs and i,j
give end arms. Let \(a_i,a_j\) be the actual
prices from the two u sites through their slots
to H, excluding any tripod edges. Start at
the first label and go to \(u_i\), use the one
edge to \(X_i\), go backwards to \(X_l\), cross
to \(Y_l\) and advance along Y, using the middle
changes only from i to k. There are two finishes.

* Stay on Y to \(Y_r\), cross to \(X_r\),
  return along X to \(X_j\), and use its one
  edge and the second slot.
* Cross to X at k, go to \(X_r\), cross to
  \(Y_r\), return along Y to \(Y_j\), then
  reach \(u_j\) at cost \(p-1\) and use the
  second slot.

All middle X intervals stay strictly between
\(X_i,X_k\), so these are actual simple paths
or cycles. The unused close tip of a traversed
tripod is never used internally by the crossing.
The intervening records have disjoint footprints.
The slots to H are used only at i,j and H
misses the entire rail system.

We have thus realized every price
\[
   a_i+a_j+ Z_r-Z_l + C_e + \tau_k-\tau_i+g_* t,
         \qquad 0\le t\le k-i ,                               \tag{3}
\]
where
\[
  C_0=2+2p+X_i-X_j,\qquad
  C_1=4p+X_i-Y_j+Y_k-X_k .
\]
The subscript e denotes the finish. In particular
\(C_1-C_0\equiv2p-2\bmod4\), equal to two
modulo four when p is even. If the slot prices
have one parity, the first finish is even, and
for even p **one** finish has baseline divisible
by four. No difference in an individual slot
had to hit any prescribed large price.


## 6. Angular choice

The candidates have density at least \(P^{-6}\)
in a containing half-open dyadic interval of
integer length at most \(4N_0P\). Use the
[discrepancy argument](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption)
on their distinct \(Z_i\) with this density bound.
For a sufficiently small fixed \(\theta>0\) this
gives a parent of dyadic length
\(V^{1/10}\le M\le V^{1/5}\) with at least
\(M/(4P^6)\) marks. Their relative distribution
over the \(2^{\lceil20\log_2 P\rceil}\) children
has total variation at most \(\theta^3\) from
uniform. Indeed the entropy cost is initially
at most \(6\log_2 P\), and there are
\(\Omega(\log V/\log P)\gg\log P\) available
successive levels.

Take all candidates within \(\theta^2M\)
of the parent center. On each nonbare slot to H
use [the individual donor comparison](folded_t3_count.md#2-a-finite-end-test)
with \(s=\lfloor M/(100(C+1))\rfloor\), where
C exceeds the fixed donor order plus two. It gives
actual slot prices
\[
                    a_i=Q_i-\sigma_i,\qquad
                    s/2\le\sigma_i\le Cs
\]
with \(Q_i\) dyadic. The terminal leaves of the
slot, if any, are pruned for the comparison
and their actual costs restored. A bounded
genuine slot could equivalently be treated
as a small price of the earlier proof.
The comparisons use only one such slot at a time.
Their individual orders are licensed by the
growing denial in the one-defect class.

Tag by \(Q_i\) and price parity. The number of
tags is \(O(\log m)\) by the path bound. Thus
two equal tags at i,j can be taken with
\(j-i\ge M/P^9\). Take k a middle candidate
between them and choose the finish of §5 with
the required residue. Then
\[
      W=\sigma_i+\sigma_j-C_e-\tau_k+\tau_i
\]
is divisible by \(g_*\), since all the
\(Z_i\) are congruent modulo four. Also
\(100\theta M\le W\le M/8\) for sufficiently
small \(\theta\). Indeed \(p\le2F\) and
the remaining correction terms have total
absolute value at most \(12\theta^2 M\).

Use a child centered to the left at distance
between \(10\theta M\) and \(20\theta M\)
from the parent center, and its translate
by \((\lfloor W/e'\rfloor-1)e'\), where
\(e'\le M/P^{20}\) is the child length.
Some such pair is occupied since the fraction
of empty children is at most \(\theta^3\).
Choose l,r there in that order. The second
child lies strictly beyond the central marks.
Thus \(0\le W-(Z_r-Z_l)\le3e'\). The difference
has the required divisibility, and \(3e'\)
is less than \(g_*(k-i)\). Equation (3)
therefore gives exactly \(2Q_i\).

Every good block yields a genuine dyadic or
an opening between **different** H sites.
The openings have disjoint supports off H.
[Fixed-power projection](direct_split.md#two-elementary-counts)
bounds their number by \(O(|H|\log m)\),
contrary to §4. This proves both statements
of §1. The proof does not assign the paid
slot to a height or price class without its
actual endpoint. A bare pair of price four,
without a short interior access and without
additional rung changes, is outside this test.


[Finite checks](check_paid_ports.py) and
[receipt](check_paid_ports.txt) verify the sixteen
choices in the pierced table and their two-modulo-four
changes, the sacrificial-pair geometry on all 10,395
ordered matchings of six pairs, and 8,000 two-sweep
routes with varied contact gaps. They are checks of
the indicated finite operations only.
