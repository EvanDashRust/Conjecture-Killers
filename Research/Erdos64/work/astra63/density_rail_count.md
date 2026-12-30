# A weighted terminal count with no bound on contact multiplicity

30 December 2026 UTC. Written result using
[the two-rail proof](power_rail_count.md),
[the full-component test](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component)
and the [contact normalization](contact_linear.md#2-a-bounded-divisor-on-one-component).
There is no degree hypothesis, no arity cap and no control on
the orders of the off-path components. The weight measures
**actual prices at a selected foot**, not a signed sumset size
at the component's two extreme feet.

## 1. Data and conclusion

Let G be simple, dyadic-free and of order at most the one-defect
minimum N. Take a longest path P between specified distinct sites,
of length m, with actual terminal savings K including zero and
\(k=|K|-1\). Use components W off P whose vertices are full in G,
meaning of degree at least three. A foot of W is a P site with
a neighbor in W. Every such W under consideration has at least
two feet by the one-defect test. Assign distinct P sites x to
incident components. A component can receive any number of
assignments, including all of its feet. Let e be the total
number of assignments.

For different feet x,y of W let \(R_W(x,y)\) be the lengths of
all proper passages, with open interior in W, and put
\[
   d_W(x,y)=\max_{1\le D\le m}
                \frac{|R_W(x,y)\cap[1,D]|}{D}.
\]
Use integer D. Call the pair complementary when two menu entries,
permitting equality, sum to a power of two of size at least four.
In particular a power price works. For \(\widehat d_W\) replace
\(d_W\) by one at complementary pairs.

For each x use the two extreme feet y of its W, omitting x itself
if it is one of them. Put
\[
  w(x)=\min_y d_W(x,y),\qquad \widehat w(x)=\min_y\widehat d_W(x,y).
\]
For each W select up to one of its assigned x as a special
representative. Use \(a(x)=\widehat w(x)\) there and \(a(x)=w(x)\)
everywhere else.

For every \(0<\tau\le1\) and \(0<\epsilon\le1\) there is an absolute
constant C such that
\[
    |\{x:a(x)\ge\tau\}|\le Ck/\tau,\qquad
    \sum_x a(x)^{1+\epsilon}\le C k/\epsilon .                  \tag{1}
\]
The same C works for arbitrary selections, allowing each component
its best one representative. No power projection pays a logarithm
for the number of different prices. In particular if e is a fixed
positive fraction of m and \(k=o(m)\), almost all assigned sites
have an extreme foot for which the price density tends to zero
**at every lower cutoff simultaneously**. If there are linearly
many special sites, the analogous statement includes absence of
any complementary pair at that selected extreme.

## 2. A two-rail variant with shared interiors

In the notation of the [two-rail estimate](power_rail_count.md),
allow any open-interior overlap **among rungs with the same Y end**.
All rungs are still actual simple paths, meeting the rails only at
their ends. Require disjoint open supports for different Y ends,
distinct X ends, and the actual numerical test
\[
             |p_i-p_j|\ne |x_i-x_j|+|y_i-y_j|                 \tag{2}
\]
for all distinct records, including equal-Y pairs. Then the
same ordinary count \(\rho n\) holds for n records.

Here are the precise modifications to that proof. The order choices,
the single-rung counts and the triple test on pivots are unchanged.
The pivots of different blocks have strictly separate Y ranges.
When the specified Y end is last, keep in each selected pivot
block the larger of the parts of T tying the pivot in Y or not
tying it. With no ties the old U,V choices for a moving record
use two disjoint rungs or just one. A given choice uses only one
moving record. On the ties use **straight X** in U and the
one-rung choices in V including the pivot. These V prices
are all distinct by (2). Thus in either case the local
\(|U-V|-1\) is at least \(|T|/4\), including a singleton T.
This changes the global \(|B-B|\) lower bound from
\(\eta n/32\) to \(\eta n/64\), still giving the stated
contradiction at \(\rho=10^{-14}\). No two tied paths are
used together. The skipped-block transitions have disjoint
Y ranges from the retained ones.

When the specified Y end is first, ties with the pivot are
discarded before any two-track use, and every two-rung exchange
has distinct Y ends. In each inductive call the new working
graph can keep just the selected paths, still with disjoint
open support from the other calls because their Y ranges are
disjoint. This proves the variant. In particular one need not
select a mutually consistent tree for proposed different
prices to the same Y site.

## 3. Choosing prices across one cut

Consider any subsystem containing whole assigned components,
with the menu of all its physical substitutions including zero
saving. Its excess cardinality is q. Fix a cut of P, with
left rail X and right rail Y. In this section Y denotes this
rail only. Count assigned x of weight at least \(\tau\) in
components straddling the cut by their **full** footprints.
For x on X use the rightmost foot y of its W. Thus all
assignments on X to one W use the same y, and records with
different y come from distinct components. Reflect for
assignments on the other side.

First take the special representatives with a complementary
price at the selected y. They come from distinct components,
so the original two-rail estimate applies. The larger price
in any putative equality (2) can be replaced by its complementary
one, forcing a genuine dyadic with the other path and the two
rail gaps. All these representatives together contribute
\(O(q+1)\) records.

Every other tested x has a cutoff \(D_x\) with at least
\(\tau D_x\) possible prices from 1 through \(D_x\). Retain
a largest residue class of the x coordinates modulo
\(s=\lceil8/\tau\rceil\). Process those records by
**nondecreasing** cutoff, with ties in any order. When
choosing a price at x, only previously processed sites
within distance \(D_x\) on X can enter (2), since both
prices are positive and at most \(D_x\). There are at most
\(2\lfloor D_x/s\rfloor\) such sites, and each forbids at
most two integer prices. They exclude at most
\(4D_x/s\le\tau D_x/2\) choices, so a permitted actual price
remains. Select a realizing path. The shared-interior
variant applies to all these selected paths, giving
\(O((q+1)/\tau)\) original assignments in this class of
the count, after restoring the s residues.

Consequently, whenever \(q\ge1\), at most \(C_0q/\tau\)
of the tested assignments straddle any cut. The thresholds,
the choice of direction, and the two-rail tests are all
local to this one count. In particular the reversed
assignment experiment is not required to use the earlier
paths through the same W at the same time.

## 4. From cuts to all assignments

Fix the threshold and use only components carrying at least
one assignment of weight at least \(\tau\). In a subsystem
of any of those components keep P, their interiors and all
incidences with P. If there are n qualifying assignments in
the system, then
\[
                  q\ge1,\qquad \frac{\max Q}{\gcd Q}\ge n/80
                  \quad(n>0),                                \tag{3}
\]
where Q denotes its full savings set and \(q=|Q|-1\).
For the numerator of the fraction take disjoint closed hulls
of the components greedily by decreasing span. Every dropped
one meeting a selected hull of span S fits in its threefold
enlargement. At most \(3S+1\le4S\) assignments have their
positions in this enlargement, since they are distinct.
The [fractional hull estimate](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component)
saves at least \(S/10\) in each selected hull and the choices
are physically independent.

For completeness, the divisor check from
[contact normalization](contact_linear.md#2-a-bounded-divisor-on-one-component)
needs full components only here. For exactly two feet the
whole side gives a unit step, by pruning terminal leaves
and using a nonbridge block with its two bivalent contacts,
as in [ordinary unit passages](unit_passage.md).
For more feet choose a nonextreme foot y and an inward
neighbor w. In W with the other feet appended as leaves,
if w can reach a left and a right foot by paths disjoint
except at w, then their lengths r,s give the three proper
prices \(r+1,s+1,r+s\). The extreme-pair saving minus the
other two is 2. Otherwise by the two-fan test, with left
contacts and right contacts separately merged for that
test, one W site other than w cuts it from all other feet.
Neither merged sink is a separator since each is reachable
without the other. The component at w behind that separator
has only the separator and y outside it. It is full inside
with a nonempty open part, so as in the two-foot case has
a unit change across those contacts. Append a fixed approach
from the separator to another original foot outside the
open part. This proves that the divisor divides two and
establishes (3).

Now apply [the median and residue argument](power_ear_count.md#the-two-halves),
counting qualifying assignments and removing entire components
at the cut. Explicitly choose \(F\ge\max(10^4,100C_0/\tau)\)
of order \(1/\tau\) and suppose \(n>Fq\) for a smallest
subsystem violating the bound. Cut between the two central
assignment ranks, rounding to within one. By §3 less than
\(n/100\) assignments are removed with their straddling
components. The two systems on the separate sides each retain
at least \(.48n\) assignments and are smaller. Their ordinary
savings sets A,B add physically using the cut edge, and their
individual counts have excess at least \(.48n/F\).

Order them by \(a=\max A\ge b=\max B>0\). If H stabilizes
the sum modulo a, with bars denoting projection, then
\(q\ge |B|-1+|\bar A+\bar B|\) by retaining the translates
of B by 0 and a inside each of its occupied residue classes
and at least one item in every further class. If
\(\bar B\subseteq H\), the integer \(a/|H|\) divides B,
so by (3) we have
\[
                q\ge |H|\ge b/(a/|H|)\ge .48n/80 .
\]
Otherwise Kneser's theorem gives
\[
                    q\ge (|A|-1)+\tfrac32(|B|-1)>n/F
\]
exactly as in the cited residue proof. Both cases contradict
the assumption. The full subsystem can only have fewer
savings than the entire original graph, proving the first
estimate of (1). Integrating that estimate against
\((1+\epsilon)\tau^\epsilon\,d\tau\) proves the second.

In particular if one marks only special representatives,
\(k=o(m)\) and their number is linear in m, then a linear
family of **distinct whole components** must each have a
proper menu to an extreme foot with no complementary pair
and vanishing maximum lower-cutoff density. The argument does
not furnish such density in the remaining case. It also does
not permit different actual Y sites from one W in the same
rail application.
