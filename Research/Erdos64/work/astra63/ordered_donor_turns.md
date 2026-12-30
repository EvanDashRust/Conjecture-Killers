# Closing the direct-rung alternative by two independently chosen turns

30 December 2026 UTC. This uses
[the five-rung reduction](five_rung_windows.md),
[the individual donor comparison](folded_t3_count.md#2-a-finite-end-test),
[linear loss at a three-neighbor boundary](embedded_loss.md)
and [an actual step of two](module_progression.md).
No raw interval or signed count inside a folded chamber
is assumed. The two outer turns allow arbitrary discounts
in a fixed multiplicative interval. The switches between
the two endpoint arms are used only to correct the final
rounding.

## 1. Result

Use the stopping path A, its linear order, the exterior
reservation and the common cut of
[far bare returns](far_bare_returns.md#1-result-and-placement).
All vertices, edges and contacts below refer to its logical
domain with the original incidences available at every
interior vertex. In a nonzero region put its exterior
contacts among the initial labels. The total A length
in logical steps is \(O(m)\), and the number of sites in
the entire body need not be bounded by a power of m.
Every physical path has polynomial length in m. All
prices used in cycles and projections are physical.
As in the other narrow arguments a growing denial
implies the one-defect order N is infinite, so the
fresh finite comparisons are licensed.

There cannot be a family as in (3) of
[five rungs §3](five_rung_windows.md#3-a-ratio-scale-consequence).
Consequently, at \(d=2^{(\log_2 m)^a}\) with any fixed
\(0<a<1\), a matching of direct bare returns of span
at least d has size less than
\[
                         m/2^{(\log_2 d)^{1/10^6}}.            \tag{1}
\]
This assertion concerns direct unit rungs only.

Suppose a family in (3) exists. Write
\[
 R=\log_2 V,\quad
 P=2^{R^{.05}},\quad B_0=2^{R^{.02}},\quad
 N_0=\lfloor V^{1/4}\rfloor .
\]
Use integer rounding where required. Thus \(P\) dominates
all fixed powers of \(B_0\), and \(B_0\) dominates
all fixed powers of \(\log m\). Also \(d=m^{o(1)}\).
Use the common cut of
[five rungs §4](five_rung_windows.md#4-cutting-the-exterior-of-ordered-ladders).
It gives \(O((m/V)\log m)\) labels H and as many
damaged rank buckets, including any meeting a label.
Include all the preliminary labels and protected sites.
Work off H for every linkage between surviving A sites.
All proper A returns there are bare by the initial cut.

Call a rank bucket **exposed** if a rail site there has
a nonrail incidence to H or to a component E off
\(V(A)\cup H\) which also sees H. At such a site
an incidence along a designated rung to a label is
allowed. We shall prove there are fewer than \(m/B_0\)
exposed buckets eventually, apart from the damaged
buckets and their fixed-size neighborhoods. This count
will leave long fully restored bare subgraphs.

## 2. Local supports

Drop buckets within 2000 ranks of the ends of any
ladder or of a damaged or label bucket, paying
\(O((m/V)\log m)\) buckets. Drop also buckets for which
the two rail neighborhoods within 1000 ranks have
combined length over P, paying \(O(m/P)\) buckets by
bounded overlap. A neighborhood uses the full portions
between the enclosing integer rungs, allowing rounding
out by one more rung on either side. If the asserted
exposure bound fails, select \(\Omega(m/B_0)\) exposed
starts at spacing at least 1000 ranks on each ladder,
counting both rails together. Take one witnessing incidence
per start.

For a component E used here let T be the set of its
actual surviving A contacts. All T lie on the same
ladder within sixteen ranks of the start. Indeed the
connection in E between two different contacts gives
a proper link avoiding H. The same rule holds for each
additional resource used at any site in the central
100 ranks of this neighborhood. A resource means a
component off \(V(A)\cup H\) with its A incidences or
one extra edge between A sites, including designated
rungs when testing the local cuts below. Distinct
selected neighborhoods therefore use private resources
off H, with disjoint surviving A contacts. The same-rail
proper passages through E have length at most P:
they are bare, and replacing this rail interval preserves
the terminal comparison including every protected step.
This uses the maximizing choice on **all** of A
in [the placement](far_bare_returns.md#1-result-and-placement),
not just a comparison in one of its sections.

Keep E with its entire slots to T and H, no other
edges at the contacts. Identify its H ends to a
single vertex z. At most \(O(|H|\log m)\) selected
neighborhoods give a duplicate or a dyadic in this
fold, since each gives a genuine power opening between
different H sites with private interior. We drop these.
Throughout we use the [fixed-power projection](direct_split.md#two-elementary-counts)
on the actual H sites. Every such path has at least
two steps and there are \(O(\log m)\) possible powers.

## 3. An individual end arm, allowing one extra bivalent

In each retained neighborhood the desired option starts
on a chosen local rail X. It goes to H and is disjoint
from the two rails except for this start. There will
be one specific possible extra opposite-rail visit,
which is handled in §4. For any sufficiently large
integer s, with \(s\gg P^{12}\) and \(s\le m\), one can
choose an actual price a of either form
\[
                   a\le P^{12},\qquad
       a=Q-\sigma,\quad s/2\le\sigma\le C s,                 \tag{2}
\]
where Q is a power of two and C is absolute for the
fixed comparison class. The two alternatives, the
power, and the actual final label can depend on s.

Here is the donor rule used in proving (2).
A connected physical graph has two specified terminal
sites, each of degree at least two, all other degrees
at least three except possibly one bivalent. It is
simple and dyadic-free. Join its two terminals by
s fixed donor copies in series with a unit edge
at each of the \(s+1\) joins. A donor is a single
fixed dyadic-free ordinary pole with bivalent ends,
which exists from the original denial. Every new
internal site is full, and at most the one previous
bivalent remains exceptional. A dyadic must traverse
all terms, giving a true passage of price \(Q-\sigma_0\)
in the original graph where
\[
                     2s\le\sigma_0\le (v+1)s
\]
for v the fixed donor order. The same applies after
restoring one or two pruned unit leads and a positive
or zero prefix of length at most \(P^{11}\), changing
only the discount bounds as in (2).


A direct incidence to H supplies (2) immediately:
use a bare step, or the physical slot, pruning terminal
leaves if needed. With just one surviving contact of E
use its whole restoration to z by the
[ordinary end test](folded_t3_count.md#2-a-finite-end-test).
If E has two or more contacts and its maximum proper
passage between different T sites is at most \(P^{10}\),
use [the two-prefix argument](narrow_return_cut.md#5-real-options-to-a-sparse-set-of-labels).
In detail the interior is connected after deleting T and z.
All neighbors of T there are on the return core on T.
Reach a z incidence on that core, or the joint of a
hanging side seeing z, from a T site. A bare prefix
of cost at most \(2P^{10}\) suffices by using a proper
passage through the indicated site and approaching
its open part at first hit if needed. A direct final
edge or a whole hanging side provides the end test.
The hanging side has full internal degrees, since
its only other contact is z. In each test the true
exit is determined by the last physical edge.

Suppose instead that some proper passage through E
exceeds \(P^{10}\). It joins the opposite rails.
Partition T into its two nonempty groups \(T_X,T_Y\).
For a nonsingleton \(T_X\) keep the return core on
\(T_X\), using only E, its X incidences and no z.
For a singleton take just its contact. Use the same
convention on Y.

We record the geometry also for more than two contacts.
In the nonsingleton case all neighbors of \(T_X\)
are in this core, and the core's part off \(T_X\)
is connected. Indeed join the interiors of any two
disjoint proper passages by a first connecting path
in the connected open part. That path is also in
a proper passage by taking the two tails to different
contacts. This works also when the two original paths
have the same two endpoint names. Every component off
the core attaches just once, by the
[return-core property](r2.md#the-return-core-and-a-separator-lemma).
The maximum on simple paths inside the core between
two X contacts is at most \(P\,|T_X|\le 2P^2\),
by splitting at all visits to X contacts. The core
completed by an extra vertex joined to every X
contact is 2-connected: after any deletion each
surviving old site reaches a surviving contact along
one direction of a defining passage. Its circumference
is at most \(4P^2+2\), using two disjoint approaches
to a cycle avoiding the extra vertex. Thus every path
in it has length \(O(P^4)\) by the
[vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits).

Fix a proper X,Y passage longer than \(P^{10}\).
It has just an initial segment in the first core
and a final segment in the second, with singleton
cases interpreted literally. The two cores cannot
meet. As in [the two-core argument](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test),
if they met, the component outside the first
containing the far-end neighbor would have its
unique joint in the second core as well, by
connectivity of its portion off the rail. This
would cover the long passage by two short segments.
The same conclusion is immediate if the far-end
neighbor is already in the first core. Write u,v
for the last first-core hit and first second-core
hit. The connected open middle between them is
in a component off both cores, with just these two
attachments apart from z. This component sees z.
Indeed it contains genuine logical vertices and
would otherwise be separated from the remaining
opening by u,v in the 3-connected completion.
Here the cores and the open middle of the chosen
proper passage use only bare edges, since all
proper returns avoiding H are bare. Slot remnants
incident to z stay attached to their logical
interior ends.

Use just this middle component, its two ends u,v,
and its z incidences, with the full indicated slots.
The middle is connected off these three sites and
all open interior degrees are full. The long u,v
path still exceeds \(P^9\) for large P. The ends
u and v can be reached from their respective rail
sites by the fixed prefix and reversed suffix just
described. Their interior sites are disjoint from
the middle and from each other. Either of these
prefixes has cost \(O(P^4)\).

Here is the one-extra-bivalent application. If u or v
reaches z in at most two steps in this middle graph,
use the corresponding short arm. Otherwise prescribe
u as the near end, allowing reflection. If v is a
leaf prune it, at cost at most one new bivalent.
If v already has degree at least two, keep it
as the possible extra bivalent. Use u,z as the
two donor terminals, pruning either terminal leaf
and taking its inward neighbor as terminal when
needed. The inward terminals remain distinct since
the u,z distance exceeds two. If v was pruned, its
neighbor cannot be one of the two new inward terminals.
Coincidence at z would give a v,z two-step arm,
and coincidence at u would force every u,v passage
to have length two. All the prunings are thus
compatible, with at most one extra bivalent.
The donor rule yields (2). The initial prefix uses
just one rail site and the folded last step gives
the actual label. The only possible extra rail visit
occurs at v when its group was a singleton and it
was not pruned.

If one side's v is off the rail, or a leaf, take
the opposite role as the start. Thus we have obtained
(2) with no extra rail visit except possibly under
**both** of the following conditions.

* Each rail has exactly one contact with E, now
  named x and y. Both contacts have at least two
  inward incidences in their respective slots.
* The central component has the prescribed very
  long opposite passage between those contacts.

In this exception (2) is available from **either**
chosen contact. Its only permitted extra rail visit
is the other contact, on the opposite rail.


## 4. When a donor may use the opposite contact

In the last exception consider the two coordinates of
x,y on their respective rails. A local crossing of
this pair of sites means a rung or a proper A link
avoiding H, with one tip strictly before the respective
site and the other strictly after the respective site,
inside the radius-100 neighborhood. A same-rail
crossing is allowed. Its open part is disjoint from
E by the latter's two-contact condition. All terms
“before” and “after” here are for the common rank
orientation.

If an opposite-rail crossing is available, use it
and the long x,y passage in E as two through strands,
exchanging the tracks. They have the opposite order
of tips on the two rails, so deleting the intervening
gap on each rail and inserting these two paths does
exactly this. The active neighborhoods have disjoint
supports. Make this substitution in an even number
of such neighborhoods on each ladder, missing at
most one per ladder. Both tracks still reach their
original separate far ends. Thus on a single true
terminal path the price from the long passages
alone exceeds \(P^{10}\) per retained neighborhood.
The entire terminal maximum is at most
\(O(m\log^{C_0}m)\) at level zero by the stopping
selection. In the nonzero case this comparison is
inside the selected region, on its same chosen
proper pair, whose maximum is asymptotic to m.
Hence the total count in this case is
\[
                   O(p+m\log^{C_0}m/P^{10})=o(m/B_0).
\]

If a same-rail crossing is available use the
**other rail** as the source of (2), bypassing the
possibly occupied contact of the crossing rail via
the actual crossing. This is a genuine return on
one unprotected interval and costs at most its
original span. It changes just that one local rail,
not the ambient route used for the previous test.
Its open support misses the chosen donor component.
After choosing a common source rail per ladder
by majority and calling it X, make all these
bypasses on Y. We keep only direct rungs untouched
by the bypasses. All contacts used in the following
tests, including at both ends of a bypass interval,
are disjoint from the retained arm interiors.
The assigned arm now avoids both working rails,
even when its witness needs the omitted contact.

It remains to bound the cases with no crossing.
These act as separators locally. Split the two-rail
lists at all damaged buckets and rail labels and
allow the earlier margins. Within each intact run
pair successive noncrossed exceptions, losing at
most one per run. For each such pair use the two
closed rail segments between the respective contact
sites, including all resources incident with their
strict interiors. Also include the two end components
E at the two pairs. All incidences toward H from
these retained interiors are kept. The strict
interior stars are full after this operation.
In fact an interior contact cannot have an off-H
resource also touching the strict exterior on
the other side of either boundary pair. The rank
bound confines the further contact to the same
ladder within sixteen ranks, so any crossing of
a boundary is in its radius-100 test. At each end
the two contact ranks differ by less than 32,
which leaves the claimed margin. A component
touching sites on opposite sides gives a proper
link through its open interior, whether or not it
also sees a boundary site. Every missing domain
incidence, including a marker incidence not used
in any physical test, has its inner exceptional
site among the labels. We use no edges between
labels.

Now put back the complete physical slots and fold
all H ends to a single fresh vertex. Each of the four
boundary sites has at least three retained incidences
from the inward rail step and the two or more contacts
with its own E. Each E sees H, so the merged site has
at least two incidences. This is a one-defect comparison
in the absence of a duplicate. Consequently each pair
gives a true power path between different H names,
including the two-edge case of a duplicate. The
strips are separated by the original guard spacing
and the cuts. Only H is shared. Thus the cost of
this last alternative and all lost end positions is
\(O((p+|H|)\log^{O(1)}m)=o(m/B_0)\).

We conclude that there would be \(\Omega(m/B_0)\)
surviving, separated sites on the X rails, each with
the price options (2) disjoint off H. Each arm misses
the working X,Y rails except at its own start. The
assigned start may have moved from the original
exposed site by at most sixteen longitudinal ranks.
Between successive surviving sites we have many
unused direct rungs, regardless of choices inside
the individual neighborhoods.


## 5. Two outer turns and an actual correcting middle

Cut the ladders at labels and damaged buckets as before.
Assign to each remaining site \(x_i\) an untouched direct
rung about 200 ranks **earlier**, calling this rung i
temporarily. In the original good neighborhoods there is
room to choose it, and both its tips are within distance
\(O(P)\) of the site in the respective local rails.
The assignment is in strict order. Moving the assignment
endpoint on the other rail across any bypass was avoided
by taking the earlier margin. Keep one common source rail
on each ladder and work with the bypasses on the other
rail from §4. Both working rails are genuine disjoint
paths, and all used rungs have length one.

Take consecutive disjoint blocks of \(N_0\) records,
ignoring incomplete groups at the cuts. Each block
uses both rails from its first assigned rung through
the later neighborhood of its last record. No support
or extra rung of a different block is required.
Their combined rail lengths sum to \(O(m)\), since
none of the bypasses increases length. Thus we have
\[
                     \Omega(m/(B_0 N_0))                      \tag{3}
\]
whole blocks with combined rail length at most
\(N_0 B_0^2\), losing \(O(m/B_0^2)\) sites on large
blocks and \(O((p+|H|)N_0\log^{O(1)}m)\) at cuts.
We find one real power opening or dyadic per block.

Use monotone physical coordinates on the two rails
X,Y, both increasing with rank. Keep every
\(k=\lceil C_1\log_2 m\rceil\)-th record as a candidate,
where \(C_1\) is a sufficiently large absolute constant
for the price bound. In every candidate gap the unused
records supply at least \(k-1\) disjoint direct-rung
triples strictly between the two assigned rungs and
strictly between the two starts in X order. For example
use three consecutive rungs about 200 ranks before
each unused site. No bypass through a retained arm
support intervenes. On Y a triple permits the straight
option or a detour via any two of its rungs with the
X interval in between. The latter X intervals are free
in the application. Their three gains satisfy
\[
                          g_{12}+g_{23}-g_{13}=2 .
\]
By [the progression lemma](module_progression.md)
within one gap we have a baseline and a price exactly
two higher. The variable part uses only that gap,
on both tracks. All changes have polynomially
bounded magnitude. Do this in each gap once.
Let \(\tau_i\) be the cumulative excess of the chosen
baselines over the respective Y portions up to
candidate i. In later choices use these baselines
**only between the two endpoint candidates**.
The \(\tau_i\) are integer bookkeeping and need not
be physical prices by themselves.

For candidate i write \(X_i,Y_i\) for the coordinates
of its assigned direct rung, \(Z_i=X_i+Y_i\), and
\(b_i\) for the X coordinate of the start itself.
Thin candidates by one common parity of \(Z_i\).
Reindex in increasing order. For \(i<j\) the true
limits are
\[
 \begin{split}
  &|\tau_j-\tau_i|\le Z_j-Z_i+O(P),\\
  &0<b_j-b_i\le Z_j-Z_i+O(P).
 \end{split}                                                    \tag{4}
\]
Indeed the detour intervals on each rail are disjoint
inside their respective assigned span. The additional
two units per used detour are absorbed within that
sum since each of its two rail spans is at least two
for a surviving direct triple used in the construction
(one can space the three rungs by two). The start
offsets on X are \(O(P)\). There are still at least
\(j-i\) independent changes between the retained
endpoints.

Here is the physical route, for **any** indices
\(p<i<j<q\) in this order. Start at the label of
the arm at i, reach \(x_i\), go backwards along X
to assigned rung p and cross. Follow Y forwards
to assigned rung q, cross and go backwards on X
to \(x_j\), then out along its arm. The X portion
strictly between \(x_i,x_j\) is unused except by
the chosen Y detours. The prescribed middle choices
stay strictly inside the Y sweep. Neither X flank
passes an endpoint needed by the other. In particular
the later assigned rung q comes after \(x_j\)
by spacing. Both arm supports are private. We obtain
every price
\[
   a_i+a_j+ Z_q-Z_p +2+b_i-b_j+
                         \tau_j-\tau_i +2l,\qquad 0\le l\le j-i .
                                                                  \tag{5}
\]
At identical labels these are actual simple cycles.
Otherwise the openings have no internal H contact.
This use of **two** free turning points does not
require that any donor hit a prescribed discount
with small additive error.


## 6. Choosing the turns without a price regularity assumption

Translate the distinct integer \(Z_i\) into one half-open
dyadic interval of length at most \(4N_0 B_0^2\). Their
density there is at least \(1/P\) eventually, since
\(kB_0^2=o(P)\). Choose a fixed \(\theta>0\)
smaller than \(1/(10^6(C+1))\), where C is from (2).
There is a dyadic subinterval of length D with
\[
                        V^{1/10}\le D\le V^{1/5}
\]
containing at least \(D/(4P)\) of these points, in which
their normalized distribution on the consecutive
\(2^{\lceil 20\log_2 P\rceil}\) equal child intervals
differs in total variation by at most \(\theta^3\)
from uniform. To see this take successive levels of
that subdivision inside the containing interval,
choosing all parent lengths in the specified range.
The potential
\[
               \sum_I (n_I/n)\log_2
                   \left(\frac{n_I D_{\rm top}}{n |I|}\right)
\]
uses the level cells I and the total n of marked points
in this block. Its total increase is at most \(\log_2 P\)
by the density. At each unsuccessful level at least
three quarters of the points are in cells of density
at least \(1/(4P)\) and hence of discrepancy above
\(\theta^3\). The increase on splitting is at least
a fixed positive constant by conditional relative entropy
and the binary discrepancy bound, as in
[Vivian 439 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma).
The number of levels is
\(\Omega(\log V/\log P)\gg\log P\). The contradiction
proves the assertion.

Let o be the center of the D interval and e its child
length. Thus \(e\le D/P^{20}\). At least
\(\theta^2 D/(5P)\) candidates lie within
\(\theta^2 D\) of o, by the discrepancy bound.
Choose (2) there at
\[
                        s=\left\lfloor D/(100(C+1))\right\rfloor .
\]
This satisfies \(s\gg P^{12}\).
Tag each candidate by its short type or the actual Q
in (2), and by the bit \(a_i+b_i-\tau_i\bmod 2\).
There are \(O(\log m)\) possible tags, since each
actual price is polynomial in m, and no consistency
of labels between tags or trials is required.
Take the outermost i,j in a largest class.
Their rank difference is at least \(D/P^3\)
eventually. The correction
\[
                          A=2+b_i-b_j+\tau_j-\tau_i
\]
has absolute value at most \(5\theta^2 D\) by (4).
For the short pair put
\(W=D/16-a_i-a_j-A\), and for the common-Q pair put
\(W=\sigma_i+\sigma_j-A\).
In either case W is an even integer in
\[
                              [100\theta D,D/8] .
\]
Here D is a large dyadic, and the parity follows
from the tag. The goal is to realize
\(Z_q-Z_p+2l=W\) in (5).

Take possible p cells wholly in
\([o-20\theta D,o-10\theta D]\). Translate each by
\((\lfloor W/e\rfloor-1)e\) to obtain the q cells.
They lie to the right of the central candidates and
strictly in the D parent, while the p cells lie to
the left. The translation is injective. At most
\(\theta^3\) of the parent's cells are empty,
so some such pair has both cells occupied.
For any two respective marks there,
\[
                        W-3e\le Z_q-Z_p\le W .
\]
The difference is even by the earlier thinning.
The available increments in (5) cover the residual,
since \(3e<2(j-i)\). We have obtained the actual
power \(D/16\) or \(2Q\).

The blocks in (3) use disjoint horizontal intervals and
disjoint resources, including their possibly modified
Y portions and the separate endpoint arms. Each by
itself tests the real power price, not the graph of
donors. Equal ends are already impossible, and (3)
exceeds \(O(|H|\log m)\). Thus fixed-power projection
contradicts the proposed number of exposed starts.

## 7. Finishing with bare interior stars

Take the **original** ladder rails. The total number
of positions in (3) of the
[five-rung reduction](five_rung_windows.md#3-a-ratio-scale-consequence)
is at least \(m/2^{R^{.01}}\). Discard all groups of
\(K=\lfloor B_0^{1/4}\rfloor\) consecutive rank buckets
meeting damaged or exposed locations, using a fixed
extra end margin of 2000, and incomplete groups.
The lost rung count is
\[
              O(K(m/B_0+(m/V)\log m))=o(m/2^{R^{.01}}).
\]
In the remaining groups take the two rail portions
between the first and last rung tips, together with
the retained rungs, internal chords, and each off-rail
component having all its contacts there. Every such
component has no H contact. Every internal vertex
of the graph has its full star except possibly rail
sites in the first and last twenty ranks. Indeed all
contacts are local by §2, and all missing outside
incidences were put into H. A component with only one
contact and no H contact is excluded by 3-connectivity.
Every edge in each remaining component with its rail
incidences lies on a proper A return. A part hanging
from the return core at one joint would have no other
exit, again impossible. Thus the entire retained graph
is bare by the preliminary cut.

Of the \(\Omega(m/(K 2^{R^{.01}}))\) groups, some
one has at most \(O(2^{R^{.01}})\) rail sites in
these forty end ranks. For precision one should
vary the grid origin: an individual rail site is in
an end strip with probability at most \(42/K\) for
a uniform offset in its ladder, and the previous
loss bound holds for **every** offset. Thus some
grid has \(O(m/K)\) such sites in total. The
[embedded loss theorem](embedded_loss.md#linear-order-from-a-vertex-boundary-of-three)
applies to this single actual bare subgraph with
those sites marked. Every unmarked site retains
its full completion star, and the order is strictly
below N. Its size is \(O(1+2^{R^{.01}})=o(K)\),
contradicting its two rail portions of at least
\(2K\) sites together.

This proves (1). The proof uses the protected unit in
the larger terminal path only for the independent
two-track reductions. The two-turn contradiction
itself is on a real path or cycle.


[Finite controls](check_five_rung_windows.py) and the
[receipt](check_five_rung_windows.txt) check the eight
ordered layouts on the five-rung pattern, the plateau
hulls in the two-pattern avoidance class through
length nine and two thousand physical sweep traces.
They do not check the underlying existence arguments
or constitute a formal proof.
