# Preserving parity at the longest length

Under the hypotheses of the
[unrestricted gap comparison](unrestricted_gap.md), fix either
parity. If a longest simple path of that parity between prescribed
ends has length \(m\) occupying a fixed positive fraction of the
order, there is a strictly shorter path **of the same parity**
between those ends of length at least \((1-\epsilon)m\), for
all sufficiently large \(m\). Here \(0<\epsilon<1\) is fixed.
The same extension applies to the local hypotheses in
[the bounded-degree version](bounded_degree_gap.md) and
[the two-bin argument](hub_gap.md) whenever the latter's
two-bin restriction is imposed after the refinement below.

In particular one can apply the unrestricted result to the
longest even cycle through a prescribed edge by deleting that
edge and taking odd paths between its ends. This gives a
relative gap estimate. It does not locate a dyadic length.

## Refining intervals

Here is the extra argument. Suppose \(P=v_0\ldots v_m\) has no
longer path of its parity between its ends, and no path of that
parity with positive saving at most \(\epsilon m\). Start with
\(K=\lceil4/\epsilon\rceil\) consecutive bins as equal in size
as possible, each of diameter at most \(\epsilon m/3\) for
sufficiently large \(m\). We will split them into a bounded
number of smaller bins. They need not all be of comparable size.
A passage joins distinct sites of \(P\) through one component off
\(P\), with all its internal vertices there. A chord is also
called a passage and is considered its own component.

**Initial multiplicity.** Each component touches at most four
sites of each initial bin. Indeed fix a tree inside it, spanning
the component, and for each foot in the bin add one incidence
to the tree as a leaf. Color each foot by its index plus its
tree depth modulo two. Between feet of the same color the tree
passage has the same parity as the distance on \(P\). Thus
these two distances agree, since a positive saving would be at
most the bin diameter and an increase contradicts maximality.
Three such feet are impossible since the middle leaf has
positive distance from the tree path between the outer leaves.
This proves the bound. The chord case is immediate.

**Within a bin.** Take all passages inside an initial bin whose
length differs from the span between the feet. Each difference
is odd. Treat positive and negative savings separately. Two such
passages from different components with disjoint closed spans
could both replace their spans. Their savings add, giving a
nonzero even saving, at most twice the bin diameter if positive.
Thus a family of pairwise disjoint spans for one sign uses a
single component and has size at most two by initial multiplicity.
At most two sites stab all spans of that sign, by the ordinary
interval greedy algorithm.

**Between two bins.** In two different initial bins in path
order let two passages from different components have endpoints
\((i,j),(i',j')\), with \(i<i'\) in the first bin and
\(j<j'\) in the other, and lengths \(p,p'\). The usual
reversal has saving
\[
                 (i'-i)+(j'-j)-p-p'.
\]
A nonzero saving must be odd. Color an individual passage by
\(i+j+p\) modulo two. Passages of equal color satisfy exact
equality whenever both coordinates increase and components
differ.

Represent each violation of equality by the union of the two
closed intervals \([i,i']\) and \([j,j']\). Group these unions
by the sign of the saving and the color of the first passage.
Within a group a pairwise disjoint family of unions has bounded
size. First greedily take unions with all supporting components
distinct. Each component occurs in at most four members of
the disjoint family, by its distinct sites in the first bin.
Each choice therefore eliminates at most eight members,
including itself.

For the chosen unions the two intervals cannot occur in
opposite orders on the two bins. Indeed write the four sites
on the first bin as \(a<b<c<d\) and on the second as
\(r_1<r_2<r_3<r_4\). In opposite order the four passages
join \(a,b,c,d\) to \(r_3,r_4,r_1,r_2\), respectively.
Traverse
\[
 a\to r_3\leadsto r_2\to d\leadsto r_1\to c
       \leadsto b\to r_4,
\]
where arrows use passages, wavy arrows use the indicated
segments of \(P\), and prefix and suffix are unchanged. These
segments are disjoint as are the four interiors. The saving
is the sum of the two original savings, since the omitted
segments have lengths \(b-a,d-c,r_2-r_1,r_4-r_3\).
It is nonzero and even, at most the sum of the two bin diameters
if positive. This is impossible.

There cannot be three chosen unions in the same order either.
Their first passages have the same color with both coordinates
strictly increasing. Writing \(s_i\) for the sum of the two
coordinates of passage \(i\), we would have
\(s_j-s_i=p_j+p_i\) for each \(i<j\). Addition and subtraction
give \(2p_2=0\), impossible. So the disjoint family has at
most sixteen members in total.

**Stabbing two intervals.** For completeness, in any finite
family of unions of two closed intervals on disjoint finite
axes with disjoint packing number \(N\), at most \(16N\) sites
meet every member. To prove this, put nonnegative weights on
members such that the total weight at each site is at most one.
Let \(S\) be their sum. The sum of products of weights over
ordered intersecting pairs, including self-pairs, is at most
\(8S\). Any intersecting pair has an endpoint of one in the
other and there are four endpoints per member, with two possible
orders. Thus some positive-weight member meets members of
total weight at most eight, provided \(S>0\). Remove it and
all members meeting it, and repeat. There are at most \(N\)
such steps, proving \(S\le8N\). Finite linear programming duality
gives nonnegative site weights of total at most \(8N\) covering
each member to weight at least one. Assign each member to one
of its constituent intervals carrying at least half a unit.
The assigned intervals have disjoint packing number at most
\(16N\), so the greedy interval algorithm on the two axes
gives the asserted set of sites.

## Applying the comparison

Split the initial bins at all the stabbing sites, leaving each
selected site in its own singleton bin. The number of bins is
bounded solely in terms of \(\epsilon\). A passage with both
feet in one new bin now has exactly the length of their span.
In particular no chord is internal, and each component has at
most two feet per new bin by the same tree argument without
colors. The equal length rule also applies to a pair of feet
in different new bins that were originally in the same bin
only if the corresponding equality is independently known.

For two new bins coming from **different** initial bins, all
increasing pairs of passages from distinct components satisfy
the crossing equality.

To cover **all** pairs do a second round of the two-bin
construction, using every pair of distinct first-round bins as
the two axes. Diameters have only decreased and the same
multiplicity bound suffices. Again make all chosen sites singleton
bins. Two final bins from distinct first-round bins inherit the
crossing equality, since a violating pair needs two distinct sites
in each final bin, while the union of the two closed intervals
would meet a selected site. Two final bins from the same
first-round bin have only passages equal to their spans between
them. All those passages therefore have the same color and exact
crossing equality is again required. The ordinary two-terminal
replacement inside any final bin is still exact.

## Checks in the downstream proof

Use the enlarged bin count throughout the subsequent estimates,
including in the allowance for boundary sites in a local comparison.
None of the arguments require a lower bound on bin sizes.

The reversal equality above involves distinct supporting
components. In the [four-foot edge case](bounded_degree_gap.md#components-with-four-feet)
the two passages of length two *in one component* have disjoint
interiors. If they occur in increasing order, the reversal saves
\(3+3-2-2=2\), directly impossible even at prescribed parity.
The lengthening by two interlaced equal replacements within
a final bin changes the length by twice the overlap, also even.
All further substitutions inside an equal-length passage preserve
its exact length, or use the established crossing equality.
Auxiliary constructions that give a dyadic cycle never require
a parity hypothesis on the path from which the bins were taken.
This proves the claim.

The [small geometric control](check_parity_bins.py) explains why
the second two-axis refinement is needed even inside an original
bin. Its forced tails do not satisfy the degree hypothesis.
