# Signed length counts with capped private restorations, including two leads

30 December 2026 UTC. This is a quantitative alternative to
charging **every** unsupported two-lead attachment. It uses a
single opposite traversal through a rung, in either orientation,
with its middle made variable. The change of rails between the
two endpoint arms makes the modulus of the gain sum compatible
with a dyadic. Large moduli use an adjustable saving from an
actual power spoke, so the loss is polynomial in the cap.
No raw interval or positive excess is assumed.
This is a written implication of the cited estimates.

## 1. Statement

Use a bare finite connected through graph F between two distinct
terminals. Let every vertex and edge of F be on a simple terminal
path. Let k count marked sites including both terminals. At each
unmarked bivalent use a prescribed physical private decoration,
either one edge to the outside or a connected nonempty interior
with all its incidences to the base and the outside. It meets F
only at that base. Use one or more incidences to the base, and
one or more to a set Y of h real outside vertices. All interior
vertices have degree at least three, counting those incidences.
The open interiors are disjoint, and contain no Y site. Different
decorations need not visit the same outside label. Use at most
one decoration per base. Require the whole physical graph simple,
dyadic-free, and of order at most the one-defect minimum N.
Work with either of the following two caps, uniformly at all the
prescribed decorations.

* Every path from the base to a label through just that decorating
  interior has length at most M. Use \(A=1+M\).
* The decorating interior has circumference below G, where
  \(G\ge4\). Use \(A=G\log(2G)\).

There is no bound on decorating orders. A label may have arbitrary
degree. Write \(m\) for the maximum length of a terminal path in
F, K for the savings including zero, and \(q=|3K-K|-1\). Let
\(L\ge1\) have \(2^L\ge16(2+\mu)\), with \(\mu\) bounding the
length of all simple paths in the graph after deletion of Y.

For one actual outside vertex, or one simple dyadic-free
simultaneous fold at a common vertex preserving the interior stars,
\[
                    m\le C (L+A)^{200}(q+k+1).                 \tag{1}
\]
For separate actual labels we have
\[
                    m\le C (L+A)^{250}(q+k+h+1).               \tag{2}
\]
In the folded case the first cap concerns all genuine approaches
to the final incidence, so still holds at the folded vertex.
Throughout C denotes an unevaluated absolute constant, enlarged
as needed. In particular a cap polynomial in L still gives a
polynomial in L.

The same conclusions allow original marked interiors to be
deleted and their joints charged once, or unselected decorations
to be omitted while marking the resulting unsupported bivalents.
Only the terminal core is used to calculate K. For example one
can start with an arbitrary connected bare subgraph, mark each
joint of a deleted hanging part with a marked site and choose a
full supported decoration at each other bivalent of the terminal
core if available. A hanging part without a label edge or mark is
impossible since retaining its joint and pruning a possible joint
leaf violates the smaller one-defect test, with the two roots
outside the open hanging part. This extension still requires
every chosen decoration to obey the stated cap.

## 2. A scale for exactness and the gcd

Take \(R=\max(2,\lceil C_0 A\rceil)\) for a sufficiently large
absolute constant. In a bare two-terminal piece with its internal
stars, complete original decorations at internal bivalents, and
one simple dyadic-free folded apex, use the
[exact result](exact_decorations.md) and the
[congruence result](gcd_decorations.md). The piece must be a
through network becoming 2-connected on adding the pole edge,
or a single edge. The comparison order with the chosen
decorations must be below N. We have the following consequences.

* An exact through length is at most R.
* If the through maximum exceeds R, the menu is nonconstant
  with difference gcd at most R.

Indeed, in the circumference version \(c r/\log(2r)<G\) gives
\(r=O(G\log(2G))\) for r the smaller of the modulus and
through maximum. No external bound on a power prefix is used for
these two consequences.

Enlarge the working logarithm to
\[
                   J=\max(L,J_0,R),
\]
where \(J_0\) is a sufficiently large absolute threshold. Thus
\(R\le J\). We prove the bounds with \(J^{200}\)
and \(J^{250}\) in place of the numerical factors.

## 3. Matching after removing old path labels

Argue by failure of the respective bound. The effective initial
label count is \(h_*=1\) in the one-vertex case, and h in the
separate-label case. If \(h_*=0\), use
[the ordinary signed theorem](linear_signed_count.md) directly.
Otherwise \(q+k+h_*+1\le 2m/J^{200}\).
Fix a longest terminal path P in F. Equivalently work off P
in the graph with the outside vertices deleted, including the
decorating interiors. The decorations do not affect any bare
terminal traversal. A bare component off P has at least two
different P contacts since F consists of terminal paths.
A component off P having just one P contact in total can only
be a decorating interior at that contact. Off-P components
needing a restoration at an interior bare bivalent keep the
whole prescribed decoration.

Use the [initial charges](positive_matching.md#two-elementary-charges)
and the [repaired small matching proof](label_edge_cut.md#3-the-small-matching-after-new-labels).
These take \(O(J(q+k+h_*+1))\) initial labels, including Y,
with the common vertex in place of Y when applicable. Keep at
most four fresh feet per residual component. Every residual
component has at least one initial-label incidence and no mark.
In all failure counts, at most \(2J\) times the number of labels
is paid on disjoint supports, by the actual power projection.
For each relevant test, omission of all but \(O(R)\) sites of P
leaves strict order slack even after making a new vertex, since
\(m\ge J^{200}\).

Suppose a maximal positive pair matching has fewer than \(m/J^4\)
records. Add all its components' feet to the initial labels,
giving size \(h_1=O(m/J^4+J(q+k+h_*+1))\). Every remaining
component has at most two fresh feet, and with two the proper
through price is exact. Select a maximal disjoint family of
two-fresh-foot pairs where the component fails its fold at
these labels or meets a path label in this set. The same
[tripod proof](label_edge_cut.md#3-the-small-matching-after-new-labels)
costs \(O(Jh_1+J^3q)\) records in all bisection depths. Add
their feet to get \(H_2\) of size
\(h_2=O(Jh_1+J^3q)=O(m/J^3)\). A surviving two-fresh-foot
component has no other P contact and passed its fold. Its bare
part with the two feet is a through network. Indeed every bare
site is on a terminal path in F, which must enter and leave this
part at the two distinct feet. The same holds for its bare edges.
The internal bivalents keep their prescribed decorations, so §2
gives exact span at most R. No two such spans strictly interlace,
since the exact passages would lengthen P by the reversal.

There is one additional deletion specific to the general caps.
Mark as unavailable each remaining site x with a component having
only x fresh but also meeting an old P label \(a\in H_2\).
Take one such component per site and fold at \(H_2\). Failures
cost \(O(J h_2)\). At a success the two ends x and the merged
vertex have one or two incidences each, since otherwise pruning a
possible other leaf gives a smaller one-defect graph. An arm to a
prescribed old P label a has price \(Q+e\) with Q a power,
including two, \(0\le e\le1\), by
[the edge test](label_edge_cut.md#pricing-a-prescribed-path-label-regardless-of-placement).
Indeed the entire chosen component here is the private side
at x. Also some price to a has a **positive saving**.
Except for the sole two-edge passage through the near leaf one
has a unit difference by the
[fixed exit argument](pendant_unit.md#a-unit-change-with-one-fixed-exit).
The two-edge passage cannot be exact since that would form a
square. The positive price need not equal \(Q+e\).

Assign these successes to the lowest bisection node containing
x and a. At each node, for the orientation with x on the left,
scan x in increasing order. Whenever a exceeds the previous
minimum u of the partners, the strict interlacing gives
\(2(u-x)\in2K_I-K_I\) as in the
[tripod scans](ancestral_signatures.md#two-scans). Otherwise
the partners are nonincreasing, so the genuine savings
\(a-x-Q-e\) are distinct within each of \(O(J)\) prices.
The local set \(K_I\) includes every actual single substitution
of its assigned components and zero. Since some substitution
saves positively in a nonempty node, \(|K_I|\le2q_I\) where
\(q_I=|3K_I-K_I|-1\). Reflect for the other orientation and
sum \(\sum q_I\le q\) at each depth. Thus only \(O(J^2q)\)
further sites are lost. These unavailable sites are merely
avoided, not added to \(H_2\).

Partition the P sites into consecutive disjoint groups of
\(8R+8\), ignoring a final remainder. Avoid groups touching
\(H_2\) or an unavailable site. Since the total sites to avoid
number \(O(m/J^2)\), there are still \(\Omega(m/R)\) groups.
Within each group choose a cutting site among its first \(R+1\)
and another among its last \(R+1\), neither strictly inside
any surviving exact span. The inclusion-maximal spans have
disjoint interiors and lengths at most R, so such cuts exist.
Any two-fresh-foot component touching the open interval of the
cuts has both feet in the closed interval. A component there
with a single fresh foot has no other P contact and thus is
an original decoration.

Keep the interval, all ordinary components touching its interior
and their required incidences, and the original decorations there.
There is no chord at an interior site since chord ends were
preliminary labels. All required interior stars are retained.
Every terminal traversal between the cuts has length exactly
the cut separation. The lower bound follows by the coordinate
triangle inequality using the exact spans, and a longer one would
lengthen P. In the bare part all edges are on through paths by
substitution of an exact passage in the interval. The whole
bare part is thus a valid through piece. The additional arms
are the original ones with their cap. A successful fold at the
initial labels contradicts §2, since the cut separation exceeds
R. Unsuccessful folds on these disjoint groups cost \(O(Jh_2)\)
in total, insufficient. This proves the matching lower bound.

## 4. Clean rungs and a proper middle

Return to the extraction at its original labels. Perform the
[remote-foot and ordering steps](positive_matching.md#remote-contacts-cost-only-a-signed-signature),
including the old-label deletion of
[the label-edge proof](label_edge_cut.md#4-finish-at-one-or-many-labels).
These steps require no bound on a through gcd. In detail, at the
common depth the components use disjoint fresh feet, so failures
of the individual folds cost \(O(J^2(q+k+h_*+1))\). The tripod
scans with the prescribed old-label edge test cost
\(O(J^2(q+k+h_*+1))\) as well. Thus we can require **no further
ordinary P contact** besides the two through four fresh feet at
each retained component. Use the
[proper price and binning estimates](positive_matching.md#proper-maximum-and-orientation)
with \(J\) in place of L. We have a common dyadic D, with
\[
                    D\ge m/(J^{10}(q+k+h_*+1))>J^{180}.
\]
The surviving lists in the original maximal \(D/128\)-edge bin
pairs have at least \(m/(100J^6)\) records altogether for large J.
After dropping lists with fewer than \(D/J^{12}\) records, the
remaining total is at least \(m/J^{15}\).

In one record call the open component E, its two clusters the
left and right, and its fresh feet T. On each side there are at
most two feet, of span at most \(J^{10}\), with all proper
same-side passages exact. Every proper passage costs at most
\(2D\), and some one between opposite feet costs at least D.
The bare interior, obtained by ignoring the attached decorations,
is connected. Every bare vertex and internal edge here belongs
to a proper T passage. Indeed a terminal passage in F using it
can be split at all visits to P, and the fresh feet are the only
P contacts. All decorating interiors with base inside E are
retained whole, since they meet F only at their bases. These
statements apply also in a separate-label test after an
individual successful fold. In particular, when those labels
are deleted the actual graph and all its ordinary connections
are unchanged.

For the single-apex proof choose one long proper crossing of
price at least D with feet \(x_i,y_i\) on the left and right
rails, in forward P order. Use the
[two compact end cores](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test)
on the **bare** part. This use of the end-core construction
stops before its congruence conclusion. For clarity, at a
double left foot the through paths between the two left feet
form a core, every transit costing at most \(J^{10}\). Its
internal bare sites form a connected set, containing all
neighbors of either foot in the component. The block-chain
and vine bound gives length at most \(4J^{20}\) for every simple
path in it. Use the same construction on the right, and a
singleton foot on a side with no companion. The original
crossing uses just its initial and final segments in those
cores and the cores are disjoint, by the single-joint attachment
argument in the cited proof. The intervening open component
has exactly two attachments, the last left-core site and the
first right-core site. Include them as poles. Every edge of
this middle network is on a pole traversal, by the preceding
proper T passage property. It is a through piece with all
original interior stars. There are no new off-core arms other
than the prescribed decorations. In particular (1) is being
proved with its original cap throughout.

Keep the two end segments of the original crossing fixed and
use all traversals of this middle. Write \(R_i\) for the
resulting set of prices. These are **proper** returns in E
between \(x_i,y_i\), missing every other foot, even in the
reverse orientation. They cost at most \(2D\), and have maximum
at least D. The middle itself has maximum at least
\(D-8J^{20}>R\). By §2 the difference gcd \(g_i\) of \(R_i\)
is positive and at most R. This choice of a subfamily avoids
any need to use a nonextreme foot in the interior of a layout.
It is not a bound on the gcd of a larger menu inferred in the
wrong direction.

## 5. Endpoint arms in the common-apex test

Work now in the single-apex case, with common vertex v. In
each retained list every E has a decorating connection to v.
At a specified fresh foot any prescribed base in E can be
reached by a path of at most \(4D\) in E, excluding its first
foot and meeting no other foot. Use a proper T passage through
the base. From the given foot join the interior of the passage
at first hit. The joining portion extends to a proper passage,
so costs at most \(2D\). The portion from that hit to the base
costs at most another \(2D\). If already at a pole of the
passage, use it directly.

For the cap on maxima every decoration has maximum below D.
For the other cap, at most one record per list can contain a
decorating maximum above \(C_1D\), with \(C_1\) an absolute
constant. Otherwise use
[terminal omission](terminal_omission.md) on the two chosen
decorations. Each has an interval of signed cost at most
\(C'G\log(2G)-c'p\) for its own maximum p. Choose \(C_1\)
so large that this is below \(-10D\), using \(D\gg R\).
With the approaches from the two left tips and their intervening
rail segment the two true intervals give a cycle interval with
upper end above twice its lower end. The arms are private and
the lower end at least three, a contradiction. Drop the one
possible record, retaining at least \(D/(2J^{12})\) per list.

At records of gcd one or two we only need an end arm of cost
\(O(D)\) from \(x_i\) to v, available by the preceding argument.

At any record with \(2<g_i\le1000\) we use the following
stronger endpoint choice. A nonconstant middle then has a nonbridge
block in its pole chain. Without an interior bivalent it would
give a difference of one or two by
[the fixed-pair step](fixed_two_spare_step.md), contrary to its
gcd. Thus the
[power-arm valuation](nonbare_path.md#what-a-varying-slot-must-offer)
applies to the middle. That input allows one-incidence
decorations and uses no size cap for the local conclusion.
There is an actual middle traversal with an off-passage power
arm Q to v from a site on it, possibly a pole, such that
\[
                         2^{\nu_2(g_i)}\mid 2Q .              \tag{3}
\]
For this use choose a difference of smallest two-valuation in
the menu. The conclusion holds since Q is a power at least
half the corresponding two-part, allowing one or two. The
proof either takes a bivalent's own arm or a spare arm in a
parallel alternative disjoint from a selected traversal except
at the starting pole. In the latter case the bare prefix lies
in the unused alternative and misses its far pole. The
comparisons are all strict by omission of the remaining P sites.
This is an application **inside the middle**, without requiring
an arm in a selected end segment.

In the spare case shorten the bare prefix modulo \(g_i\) by
[the residue-preserving prefix lemma](residue_prefix.md#a-through-network).
The maximum transit in that alternative is at most \(2D\)
since a full middle traversal can use it and all fixed exterior
prices are nonnegative. The arm's last decoration is unchanged.
This gives an actual arm of price \(a_i\equiv Q\bmod g_i\)
at most \(8g_iD+C_1D\), maintaining all avoidance because
the new prefix remains in the unused alternative and still
misses its far pole. In the direct case take the original
price. The full crossing on which this arm is based has some
price \(p_i=\alpha_i+\beta_i\in R_i\), with left and right
lengths \(\alpha_i,\beta_i\) up to the arm base. Either length
can be zero. We have two **separate** genuine end options to v
of costs \(\alpha_i+a_i,\beta_i+a_i\). An option may touch its
opposite foot if that is the arm base. It meets no other P
site and uses no other record. The opposite foot is outside
the used part of its rail in the layout below.

## 6. Choosing the two stations

Thin each original ladder to a largest common gcd g. If \(g>2\)
use the reference traversals from §5 up to modulus 1000 and
maximum traversals of the same menus \(R_i\) at larger moduli.
Write \(p_i\) for the prices of the respective reference
traversals. Thin further to common residues modulo g of
\[
                      x_i,\quad y_i,\quad p_i.
\]
For \(2<g\le1000\) also require common residues of \(\alpha_i,a_i\).
Use coordinates increasing along P on both sides, so that
\(x_i\) increases and \(y_i\) decreases along the list. The
loss is at most \(10^6R^4\) altogether. For \(g\le2\) the additional
thinning is unnecessary. In every case the remaining list has
at least \(D/J^{17}\) records for large J. Write N' for its size.
At \(2<g\le 1000\) take the first and last records as endpoints.

### Large modulus

Suppose \(g>1000\). Make a separate simple path by traversing
**all** N' reference rungs, switching direction at each one.
Link consecutive tips by the intervening B segment, then
the intervening A segment, and so on, always proceeding in
list order. The reference crossings have no other P contacts.
Distinct rungs have private open interiors, and the used
portions on each rail are mutually disjoint. The resulting
simple path has length T with
\[
                       N'D\le T\le 2N'D+D .
\]

In each middle network take
[power service on its maximizing passage](large_gcd_service.md).
The omitted end segments on a rung cost at most \(8J^{20}\)
steps. Thus for large J the supplied powers serve at least
\(.85T\) distinct interior positions of the path, since
the internal omissions on a middle of length l cost at most
\(100l/g\). The arms miss the path elsewhere, and they
are private off v apart from matching pairs within individual
rungs. This test uses the same common apex on all the rungs.

For spokes of price at most \(T/100\) the
[two-image placement](exact_decorations.md#3-large-spokes-and-their-actual-last-parts)
bounds their number by \(2(1.08T)/3\). Indeed take a power
\(4T/100<C'\le8T/100\) and write \(i+a,i-a+C'\) for a power a
served at position i. Any collision must be a matched pair,
and each pair can lose at most one image. Thus \(\Omega(T)\)
served positions have power above \(T/100\). Each rung has
at most \(2D+1\) positions. Choose one such position per rung
where possible, obtaining \(\Omega(N')\) stations.

Every chosen power Q is supplied by a spare arm in an unused
parallel alternative, since the last decoration alone costs
at most \(C_1D\). Let \(\alpha_i,\beta_i\) denote the distances
on the reference passage from the left and right tips to its
base, respectively. In this test they are measured on the
individual rung regardless of its orientation in the auxiliary
path. A spare arm avoids the whole passage except at its base
and has bare prefix in an unused alternative of maximum at most
\(2D\), missing the opposite pole. Its total price Q is bounded
by \(16D^2+C_1D\) by [the prefix bound](residue_prefix.md).
There are \(O(J)\) possible dyadic powers in this range. Pick
two chosen stations with the same **actual power Q** and the
same \(\alpha_i\bmod g\) as far apart in rank as possible within
a largest such class. They have at least \(c N'/J^2\) intervening
records, with an absolute \(c>0\). Use unshortened arm prices
\(a_i=a_j=Q\) initially. The auxiliary path has finished its
role. These two arms alone will be used in the final cycle.

## 7. Opposite end orientations and matching a dyadic residue

For \(g>2\) take the selected endpoints i and j, in that order.
Use the **left** end option at i and the **right** end option
at j. Starting on the left rail at \(x_i\), go to \(x_k\) where
k is the record immediately before j. Cross once along its chosen proper
passage of price \(p_k\), going from \(x_k\) to \(y_k\), then
backwards along P to \(y_j\). The end arms close this to a
simple cycle through v. The unused tips \(y_i>y_k\) and
\(x_j>x_k\) are safely outside the used rail segments, even
if an end arm uses its opposite tip as a base. All interior
detour pairs below lie strictly between i and k. In particular
their right-rail segments are strictly **before** \(y_k\) in
the reversed order along that rail, so they miss its final
used portion.

The baseline before the detours is
\[
   b=\alpha_i+a_i+x_k-x_i+p_k+y_k-y_j+\beta_j+a_j.
\]
With p and Q denoting the common endpoint residues of
\(p_i\) and \(a_i\),
\[
                 b\equiv 2p+2Q\pmod g.                         \tag{4}
\]
Here Q may be taken equal to a corresponding unshortened
power, by §5 or §6. For \(2<g\le1000\), \(b=O(RD)\).
For \(g>1000\) we have \(b=2Q+B_0\) with
\(0\le B_0\le 7D\), by the actual two selected arm prices
and the two rail lengths. The two different endpoint orientations
are essential for canceling the two unknown parts of the
reference passage.

Pair successive interior rungs as in the
[actual detour construction](batch_gains.md#2-a-ladder-in-either-longitudinal-direction).
A pair \(u<w\) offers zero or any of the gains
\[
           R_u+R_w+(y_u-y_w)-(x_w-x_u).
\]
They are genuine independent choices on P, since the crossings
are proper and the closed rail pieces of distinct pairs are
disjoint. Their union with zero, denoted \(S\), has gcd exactly
\[
                            d=\gcd(g,2p).
\]
Indeed the differences of each one-rung menu generate \(g\mathbb Z\),
and every nonzero-option gain is congruent to \(2p\bmod g\).
In particular \(b\equiv2Q\bmod d\). For \(g\le1000\) its
two-part is compatible with a large power by (3), and on its
odd part the residue of
\(2Q\) occurs among arbitrarily large powers. Their exponent
period is at most \(d\le R\), taking period one for odd part one.

For \(g\le2\), reserve the first, middle and last record and
use two of their left arms for which the sum of A coordinate
and selected arm price has the same parity. Pair intermediate
rungs in the longer available reserved gap, with both endpoints
on the left rail and no final crossing needed. The baseline is
even and \(O(D)\). A pair gain menu has gcd dividing g, hence
one or two, which may vary between pairs. Keep at least half of
the pairs of a single gcd d, retaining zero elsewhere. All
sufficiently large powers have the baseline residue modulo d.

In all cases we have \(n\ge D/J^{20}\) independent
pairs with a common d. In each pair designate the gain obtained
by using both maxima. Since a maximum in each \(R_i\) is at
least D and the whole left rail has length at most \(D/128\),
this gain is in \([D/2,13D]\). Every gain, including zero,
is in \([-D,13D]\).

## 8. Normalized integer calculation and the high multiplicities

Suppose no designated gain on the list occurs more than
\(D/J^{110}\) times. The
[integer lemma for batches](batch_gains.md#1-an-integer-lemma)
gives every **multiple of d** from some
\(u=O(D^2/J^{30})\) up to \(v\ge c nD\). We specify the
normalization since d need not be one or two. Use
\(r=4\lceil J^{30}/4\rceil\) and bins of width \(D/r\)
in the original gains. Extract disjoint batches of r different
values from the first half of the pairs, losing
\(O(r^2D/J^{110})=o(n)\) positions. Each batch supplies at least
\(r^2/4+1\) sums by taking \(r/2\) values, and these sums have
range at most \(D/2\). Attach to each batch one distinct spare
whole menu from the second half. All entries are multiples of d
and the difference gcd is exactly d since the extra menu
contains zero and has gcd d.

Translate each enlarged batch to minimum zero and divide by d.
The normalized diameter is at most \(15D\), the cardinality
is unchanged and the difference gcd is one. Use
\(\lceil4096D/r^2\rceil\) batches as in the cited proof.
This many are available since \(nr/D\to\infty\). With the
**original** scale \(16D\) as an upper bound on diameter,
[Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4)
gives an interval of length at least \(200D\) in this normalized
sum. Undoing the translations preserves residue zero after
multiplication by d. The initial cost is \(O(D^2/r)\), using
only \(O(D/r)=o(n)\) pairs. Add every other designated gain
independently as zero or its value, extending this progression
by its full size because each is at most \(13D\) and divisible
by d. No parity thinning is needed.

For \(g\le1000\) the cycles include every eligible price in
\([b+u,b+v]\) of the baseline residue modulo d. Since
\(D>J^{180}\) and \(n\ge D/J^{20}\), the ratio of endpoints
is at least \(c'J^{10}\) for large J. The lower endpoint
exceeds two and is well above the two-part threshold since
the baseline includes a nontrivial A segment of at least n
edges. The eligible powers discussed in §7 have ratios at
most \(2^{1000}\), an absolute constant. This forces a dyadic.

For \(g>1000\) we instead hit **exactly \(2Q\)**. Keep the
second endpoint power and shorten only the bare prefix in
the first power arm by the
[controlled saving lemma](residue_prefix.md#prescribing-the-saving-up-to-one-short-step)
at modulus g. Its original bare length is at least
\(Q-C_1D>T/100-C_1D\), and the unused alternative's
through maximum is at most \(2D\). We can reduce the price
in steps of size at most \(4gD\), each divisible by g, until
the remaining prefix costs at most \(8gD\). Take the first
total saving \(\delta\) meeting or exceeding \(u+B_0\).
This is possible since
\[
    u+B_0+4gD=o(nD),\qquad nD\le T,\qquad g\le J .
\]
Each new prefix stays in the unused alternative and still
misses its far pole. The same last decoration and the
original crossing up to the base of the arm can still be
used. We have
\[
                u\le\delta-B_0\le u+4gD\le v,\qquad
                              d\mid\delta-B_0 .
\]
Indeed \(d\mid g\) and (4) gives \(d\mid B_0\).
Selecting that multiple from the actual gain progression
closes a simple cycle of length \(b-\delta+\delta-B_0=2Q\),
impossible. No exponent period growing with g is needed.

Consequently on every original ladder there is a designated
gain of multiplicity above \(D/J^{110}\) on the selected
sublist. Use the
[high-multiplicity calculation](batch_gains.md#3-high-multiplicity-pays-directly)
unchanged on those actual proper choices. A fixed gain is
\(2(y_u-x_w)-s_u-s_w\), where each saving is in the original
node menu \(K_I\). Thus the sums of two savings are distinct,
by strict monotonicity of the positions. A particular value
can be charged by \(O(1)\) of the original bin pairs at I:
both coordinates are monotone over different ladders and
their magnitudes of change are individually bounded by
\(13D\) across charges of this same value. The bins have full
size \(D/128\) edges except for a possible final bin. Retain
only one sublist per original bin pair. Each original ladder
has at most D records. Summing by the disjoint nodes of the
chosen depth, the **original** record count is
\(O(J^{110}q)\), contrary to the lower bound \(m/J^{15}\).
This proves (1).

## 9. Transfer to separate real labels

For (2), retain the records of §4 with \(h_*=h\), each
successful in its own fold. For each use **all** its bare
sites and fresh feet T, all internal decorations and no
P incidences elsewhere. Take the outermost feet as roots.
In the bare graph trim to its through core for this particular
pair. Mark the retained feet and the attachment of every
omitted bare component. Each such component attaches at one
joint, and must contain a fresh foot. Otherwise it would
already be separated from the entire original bare F at this
one joint, impossible since every vertex of F is on a terminal
path and the two original terminals are on P. In particular
the number of marks is at most \(|T|\le4\), including the
chosen roots. No mark is required for a discarded decoration
private to an omitted base. Every remaining unmarked bare
bivalent keeps its **original** decoration inside the
successful fold and both versions of the cap are inherited.

The maximum between these roots lies in \([D/2,6D]\) by
the [proper and oriented estimates](positive_matching.md#proper-maximum-and-orientation).
The logarithm bound on ordinary paths is inherited from the
graph without Y. Thus the already proved (1), in its
\(J^{200}\) form, gives at least \(D/(2J^{200})-4\) signed
values on the full outermost-foot traversal menu. Here
\(D>J^{230}\) by failure of (2). Apply
[the spaced signed count](unmerged_t3_count.md#signed-count-including-the-first-record-in-every-node).
Indeed all visits to other fresh feet are inside the skipped
P span between the two chosen roots. Thus the signed sets
translated by twice the span and reflected are in
\(3K_I-K_I\). Their ranges are disjoint on taking the first
and every \(20D\)-th record within each node's full ordered
list. The count gives \(q\ge m/(60J^{215})\), contrary to
failure of (2). No simultaneous fold of distinct rung tests
or use of a deleted label as an ordinary vertex is needed.

The order reserve and the one-defect comparisons in this
proof were used on physical graphs. This result leaves
unbounded growth of the largest decoration as a separate
issue.

## Checks

The [direct finite controls](check_capped_decorations.py) with
[receipt](check_capped_decorations.txt) check prefixes in small
through graphs, including their residues, and explicit paths with
the two different end orientations. The latter include arm bases
at the opposite pole. They also check the gain gcd and target
residue through modulus 80, the normalized extra-menu batches and
the exact target equation with controlled prefix reductions.
The [earlier controls](check_exact_decorations.py) include long
nested prefixes. The checks are separate from the graph and
additive results used in the proof. No new formal verification
is asserted.
