# Exact powers using the shortest length of a prescribed parity

Let G be a connected dyadic-free subgraph of a finite simple
3-connected H. For distinct s,t and either **attainable** parity
let m be the **least** length of a simple s–t path in that parity.
Let b be the greatest simple s–t length **without a parity restriction**.
Let z be the number of sites of G missing any H incidence.

**Theorem.** Fix Δ,C≥1 and δ>0. Assume

    maximum degree in G ≤ Δ,     b≤Cm,     z≤C m^(1−δ),

and the [hereditary site estimate](site_deficit.md) in every
connected subgraph omitting at least one G site, for all terminal
pairs. This is licensed at order at most N with computer-assisted
dependencies. Then for constants K and γ>0 depending only on
Δ,C,δ and all sufficiently large m, G has all s–t lengths
of the selected parity in

    [m+K, (2+γ)m].                                          (1)

In particular choose the **even** parity if attainable. Then
G has a simple s–t path of length D−2 for a dyadic D, regardless
of the parity or magnitude of the ordinary distance. More generally
any positive r=o(m) with r+m even gives a D−r path. A physical
return of length r internally outside G closes a dyadic. The
hypotheses include neither a bound on the total order relative
to m nor any assumption on how the exterior attaches.

## Two oriented rails

Take a shortest path P of the chosen parity. Use the
[common-cut lemma](shortest_parity_cut.md) to delete a middle
site q, leaving disjoint paths A,B directed inward from s,t.
Charge the lost incidences, adding O_Δ(1) marks. Drop a singleton
rail and charge its neighbors too, leaving that stretch of P
fixed for the final assembly. Keep the components carrying the
remaining rails. A single path is shortest with the other deleted.
In the two-rail case the sum of the lengths of any two disjoint
through paths, in **either matching** of the outer ends to the
inner ends, is at most b. They join by the original edges through
q into one simple s–t path. This is an ordinary upper bound,
not an application of parity minimality to the new length.

A section has one or two nontrivial rail intervals and a subgraph
meeting the original P precisely there, containing both intervals
when there are two. Its price l is the ordinary maximum passage
length for a single interval, or the greatest total of two
vertex-disjoint passages from the two left ends to the two right
ends in either matching. Disconnected sections carrying the two
intervals separately are allowed. Every component kept meets
the rails. The size a is the **sum of the interval lengths**.
Thus l≥a. Count all retained sites losing H incidences as marks.

## Splitting one section

Take k>32 fixed, and set r=max(3,⌈l^(4/5)⌉). Split the section
by the [synchronized cuts](shortest_parity_cut.md#synchronized-cuts)
at k−1 equally spaced values of the total coordinate. In the
one-interval case use ordinary cuts. These give at most k groups
of total length at most a/k **each**, at loss O(kr), including
the cuts and any discarded singleton intervals. Use all cross
ears of length <r in the parent for the running maximum.
These really are ears off the original P, and every interval
is geodesic in the parent with the other interval removed.
The change of origins of the coordinates does not affect the
original order or the inversion inequalities.

We now realize the groups in disjoint subgraphs. If the parent
has fewer than three rail sites drop it. Otherwise first do
the [one cleaning](paired_rails.md) on its original rails.
Every nonempty set off the rails behind at most two neighbors
contains a mark, by 3-connectivity of H. For each pair of
intervals in **different** groups apply the two-rail bound.
For intervals from the same rail the gap is at least r. For
intervals from opposite rails the cuts guarantee that no
pair of their tips admits a cross ear of price <r, even in
the parent before cleaning. A separator of size

    O_Δ((1+l/r)^4) = O_Δ(l^(4/5))

therefore suffices for each pair, using deletable tips and
working off the rails except at those tips.

Delete the union of these separators and the omitted rail
sites, restoring separator sites in retained intervals with
just their own interval edges. A path between different groups
would contain an ear between such groups, by taking successive
visits to retained intervals. A restored site cannot provide
an end of such an ear. The separators forbid the remaining
possibility. Retain just components meeting the intervals and
combine those of the same group as **one** child, even if
disconnected. If the parent had u marks, the total child mark
count is at most

    2u + O_(k,Δ)(l^(4/5)).                                 (2)

Only the initial cleaning doubles u. Losses at all other cuts
are charged at bounded degree to the discarded or restored sites.

All child choices work simultaneously. Indeed read the groups
in their common order, carrying the two incoming strands along
the untouched rails to the next group. A group with two
intervals permits the matching supplied by its two disjoint
paths. A group with one changes only the corresponding strand.
The partial paths from the two starts are at every stage
disjoint with one free end per rail. A permutation changes
only which start reaches which free end. Thus there is no
detached circuit, and the two paths leave at distinct ends.
This proves

    sum of child prices ≤ parent price.

It also proves physical compatibility recursively at all depths,
using a dropped interval unchanged. No assumptions on the
parities of intermediate substitutions are needed.

## A bounded partition

With p=k^J≤m, exactly the [geometric summation](geodesic_partition.md#quantitative-loss)
from (2) gives at depth J

    a_i≤m/p,     Σ l_i≤b,      number of groups ≤ p,
    m−Σ a_i + Σ z_i ≤ O_(k,Δ)(b^(4/5)p^(1/5)) + O_Δ(2^J(z+1)).

Use k with log_k 2<min(δ,1). Fix a large L. Choose J maximal
with M=m/p≥L, so L≤M<kL. The last bound is then

    O_(k,Δ,C)(m L^(−1/5)) + o(m).

Drop groups with a_i<M/2 and then those with l_i>W. This loses
at most O(m L^(−1/5))+o(m)+kLCm/W in total length, by the
bound on pM−Σa_i and the price sum. Later the integer W can be taken as
large as needed after L. Do one further cleaning in each surviving
section, at most doubling the total marks. The retained graphs
now have bounded **order**. Indeed every retained off-rail
site had a three-fan in that section before cleaning. Two arms
end on the same interval, hence give a return through the site
which can be installed while keeping the other interval, if any,
fixed. Its length is at most W. With the degree bound and
at most kL+2 interval sites this bounds the order uniformly,
even if the path certifying a distance was lost during cleaning.

## A bounded connected piece almost never has both rails

Root uniformly on the original P. We prove that for fixed R
the probability of seeing a site of each of A and B in the
radius-R ball tends to zero. Pass to a putative contrary local
limit including the bounded sections and all their mark and
edge flags for a sequence of losses tending to zero, first
increasing L, then W accordingly. At any fixed loss η we can
have at most ηm original path sites uncovered and at most ηm
marked sites total in the sections. They are disjoint. Section
membership, marked vertices and the retained edges permit
recognition of each connected piece by a bounded exploration.

The law is stationary along either line at a root of that color,
with mass transport between all line sites by finite double
counting and extension. Every visible vertex has degree at
least three. There are no dyadic cycles or finite nonempty sets
behind at most two neighbors, by the usual marked-site and
3-connectivity argument. The rail colors mark oriented double
rays since there were boundedly many ends. There is at most
one line of each color in the root component. For every fixed
radius, the chance that the ball about the root fails to stay
within its bounded section, using only retained edges there,
is O_(Δ,R)(η). A first lost edge requires a section mark near
the root. In that section all sites of one color belong to a
single interval of bounded length. Thus two different lines
of that color cannot both be seen at fixed radius, letting
η go to zero.

There are at most two ends, by the
[separating-ball count](tight_exteriors.md#ends-and-lines).
Here are details with the present flags. If more ends occur,
for some fixed radius a ball centered at a line site separates
three infinite components with positive rooted probability.
By independent priorities choose centers of this kind with
disjoint balls, requiring that their balls and first neighbors
lie in a single retained connected piece with the ball stars
unchanged. The probability of selection stays bounded below
for small η by the degree bound. Within one finite retained
piece each such ball sees three different branches reaching
marked sites. Indeed follow each infinite side until leaving
the finite piece. Contract the disjoint connected balls and
take a spanning tree pruned to the marks. Each chosen ball
has degree at least three, because even in the full graph
the three sides were different after removal of that ball.
There are at most as many chosen balls as marks. Redistribute
both counts equally on the line sites of their piece. The
expected mark count so normalized is at most η by finite
counting and transfer of bounded tests. The center count has
expectation its root probability by line-site transport.
This is impossible for small η.

On the invariant event that both colors occur there are thus
two distinguishable lines. A cut vertex could separate only
infinite sides, hence only in the two-ended case. Both lines
would then be longitudinal by [the guard ordering argument](line_root_two_ends.md#what-is-integrable)
and would both have to pass through the cut. Thus the graph
is 2-connected. With one end apply the
[two distinguished lines proof](line_root_one_end.md#if-two-lines-can-be-distinguished).
With two ends use the
[guard and cell argument with no finite two-pole regions](geodesic_isolation.md#applying-the-line-results-with-these-hypotheses).
The two lines give integrable through pairs, and no additional
comparison is needed since no finite piece is behind two sites.
Both cases yield a dyadic, a contradiction. This proves the
assertion about radius R.

In particular for **any fixed** L,W in our construction, the
connected pieces still containing both rails after the final
cleaning have o(m) rail sites in total. Otherwise both colors
would be visible at a fixed radius by the order bound. Drop
those pieces, splitting the surviving disconnected sections
into individual one-interval sections. Their terminal choices
are independent on the original rails. Their price and mark
sums did not increase. This step is where it matters that
cleaning controlled actual order, not just a count of passages.

## Closing the length calculation

Discard individual intervals of length less than L^(1/2) at
cost ≤2p L^(1/2). Drop any remaining section with more than
its length to the power 9/10 in marks. This costs at most

    (kL)^(1/10) (O(m L^(−1/5)) + o(m)).

Each remaining interval of length d_i is a geodesic in its
own connected section. Indeed the opposite rail is absent
and all other P sites are absent. Apply the
[strict margin](geodesic_margin.md) with exponent 1/10,
mark coefficient one and the original degree bound. It gives
a common γ₀>0 for which the terminal maximum is at least
(2+γ₀)d_i once L is large enough. The local comparison
hypothesis is inherited. Choose L large enough that also
the relative length losses are small compared with γ₀,
then W large enough, then m large. The retained lengths
sum to enough that

    Σ(maximum−d_i) ≥ (1+γ₀/2)m.

The terminal maxima are bounded by W. In each section
d_i>5z_i+1, so the
[unit middle arm menus](geodesic_integers.md#a-local-test-with-no-length-cutoff)
are available. Apply the [paired two-edge changes](superlinear_grid.md#pairs-giving-a-two-edge-change)
with this fixed W. The loss to the exact step-two reserve and
parity correction is O_W(1), at both ends of the range.
Use P unchanged elsewhere, including q. This proves (1).

The constants are ineffective. Neither a large shortest
representative nor the ordinary upper bound is supplied by
the existence of a long path of the chosen parity alone.

## Only bounded local tests are needed for (1)

For fixed Δ,C,δ the interval conclusion itself holds under
weaker assumptions. There is an ineffective fixed B for which
it suffices to exclude dyadic cycles of length at most B in G
and require the site bound only on connected subgraphs of
order at most B. The size of the resulting terminal lengths
can of course exceed B.

To see this, choose the strict margin constants at exponent
1/10 first. Fix k,L,W for the preceding proof. Each retained
connected piece after cleaning has order at most

    V = (kL+2) · (1 + Δ + Δ² + ... + Δ^W).

If bounded tests did not suffice, take failures with tests
through orders and lengths tending to infinity and m tending
to infinity, keeping the same K and γ obtained by the bounded
menu calculation. Every limit used to exclude two lines still
has no dyadic by finite transfer. The strict margin theorem
is used only **in the individual finite pieces** of order ≤V.
Eventually these satisfy its original dyadic and site hypotheses
outright. All other arguments are unchanged. Thus (1) cannot
fail along this sequence. This does not by itself bound the
order to which one must check the unrestricted problem.
