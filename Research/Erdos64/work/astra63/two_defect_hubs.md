# A degree-free gap bound using the two-defect minimum

Write M for the least order of a finite nonempty simple dyadic-free
graph of minimum degree at least two with **at most two** bivalent
vertices, infinity if none exists. Here dyadic-free means no simple
cycle of length 4,8,16,... in edges. Thus M≤N for the
[one-defect minimum](terminal_comparison.md). Excluding finite M
would suffice for Erdős 64. Existence of a graph attaining M
by itself would not disprove Erdős 64.

Let G be finite simple dyadic-free of order **at most M**, with z
vertices of degree below three. Let P be a longest simple path
between its prescribed distinct ends s,t, m edges. Let g be the
largest integer in [0,m] such that no s–t path saves an amount in
[1,g] from m. Then, absolutely,

    g = O( z + sqrt(m+1) log(2m) ).                               (1)

There is **no additional bound on degrees or exterior order**. This applies to
a graph attaining M. It is about the unrestricted longest length
of this pair, with no parity prescription. The previous
[square-root theorem](square_root_gap.md) serves different
hypotheses. It works below N and keeps any prescribed parity but
charges maximum degree on the path.

## Two elementary tools

A connected piece with a nonempty full-degree interior W, with
at most two exterior contacts (actual vertices), is impossible
if its order is below M. Here full degree means degree ≥3 counting
the retained contact edges. Keep W and the contacts with just their
incidences to W. Prune any leaf contact. If two leaves share a
neighbor, that neighbor has another edge into W, so there is a
nonempty remaining side behind it with at most one contact. The
one-contact version already follows by pruning its leaf if needed.
Otherwise at most two sites end up bivalent, a contradiction.

Let R be a set of r sites on P. A family of passages between
distinct members of R, missing R internally, with disjoint
interiors, all of a single power-of-two length p≥2, has size at
most 2r when r<M. Parallel passages would make a simple 2p-cycle.
Any dyadic cycle in the resulting simple graph on R lifts to
a physical simple dyadic cycle by the private passages. The graph
is 2-degenerate by M, since even minimum degree three in any
subgraph would contradict M. Sum the degrees at deletion.
This is the [equal-price argument](geodesic_separator_alternative.md)
with the small-order comparison.

## When all but two feet are in a hub set

A component W of G−P will be called full if all its sites have
degree at least three in G. Fix a set R of h path vertices,
called hubs, h<M. Consider a family of full components whose feet
outside R form a nonempty set T of size at most two. Assume that
if there are two such feet, **every** passage between them through
W has the same length, their separation on P. This is automatic
when the separation is at most g. Call such a passage exact.
We assume m sufficiently large so pieces with W and a bounded
number of feet or a new apex below have order <M. In each case
only W plus at most four vertices are needed.

Apart from components covering in total O(h log²(2m)) distinct
nonhub sites, every component in this family is as follows:

    T consists of two sites three apart. W is a single edge.
    Each end has one distinct T neighbor and one neighbor in R.

The two R neighbors are allowed to agree. The conclusion is about
**covered sites**, even at arbitrary attachment multiplicities.

First a component has at least one hub contact by the two-contact
exclusion. Let q be the number of edges to hubs. When |T|=1
there have to be two distinct hubs. In particular q≥2. A common
W neighbor of two hubs gives a passage of price two. Otherwise
identify the hubs in the piece to a new vertex r. Keep just W,
all its contact edges and the resulting contacts. If |T|=1 and
q≥2, or |T|=2 and q≥3, this forces a dyadic. Indeed the new
vertex has degree q, and each nonhub foot either already has
degree at least two or can be pruned if a leaf, costing at most
one bivalent per foot. Two leaves with the same neighbor are
impossible because their exact passage would have length two,
giving a square with P. All other degrees are retained and there
are at most two bivalents.

The forced cycle uses the new vertex and must open between
**different** old hubs. We obtain a power passage missing the
hubs internally, but possibly using one or both nonhub feet as
internal sites. Its length is at most 3m by splitting at those
feet into at most three ears of P. Each ear costs at most its
span by ordinary longestness.

It remains to check the exception when |T|=2 and q≤2.
Use Y, the union of the exact passages between these two feet,
as in [exact passages](square_root_gap.md#exact-passages).
Their common length is at least three. Each internal bivalent
of Y requires its own exit to a hub, possibly via a component
off the chain of blocks. There are at most two such bivalents.
In a deepest parallel split the child paths all have equal length
at least two. Length two makes a square and length ≥3 would
give at least four internal bivalents. Thus Y is a path. It has
exactly two internal sites. Each needs an exit, and q=2, so
they use the two hub edges. Any indirect exit would be a nonempty
full interior with only the attachment and one hub as contacts.
Hence both are direct. No part off Y remains. This proves the
stated shape.

## Accounting for shared nonhub sites

For each component in the power-passage case select a passage as
above. Keep a maximal subfamily with pairwise disjoint T sets.
These passages have private interiors, even if a selected path
uses one of its own T sites internally. By the equal-price bound
over the possible powers, there are O(h log(2m)) selected
components. Their T sites form a set J of that same order.
If |R∪J|≥M the claimed covered-site bound is already true since
m+1≤M. Otherwise enlarge the hub set to R∪J. Every component
from the power-passage case has at most **one** remaining nonhub
site. For those with one, apply the one-site argument again in
the enlarged set. Take just one component per such remaining site.
Now the passages have private interiors, including at the remaining
sites, and miss the whole enlarged hub set internally. Counting
over the prices gives O((h+|J|)log(2m)) sites. This proves the
assertion. There is no bound on the number of passages through a
single nonhub host in the first step.

## A bin forced to use these components

If (1) failed along a sequence then g tends to infinity,
z=o(g) and m log²(2m)=o(g²). Set w=⌊g/32⌋, and partition P into
K=⌈(m+1)/w⌉ consecutive bins of at most w sites, only the last
possibly shorter. There are no within-bin chords, and each
component off P, even if not full, has at most two feet in each
bin by exactness and the three-leaf argument. A connection means
a component or a chord, the latter having price one.

Call a pair of bins large if we can choose 20 ears between them
with distinct feet on each side and in distinct connections.
The [four-ear proof](square_root_gap.md#reversals-and-four-ears)
applies. The only property needed there is that each tested
saving ≤g must be zero. Here it holds for either parity. Thus
large pairs cannot strictly interlace.

Choose a large pair at smallest index difference among differences
at least four, if there is one. Fix a full-sized bin X strictly
between them, or any full-sized bin X if no such pair exists.
No bin at index difference ≥4 from X makes a large pair with X.
Indeed reaching a bounding bin or staying between them reduces
the difference, and reaching outside strictly interlaces.

For each such distant bin take a maximal selection as in the
definition of large. Put its selected ends in that bin into R
and exclude from X **all** X feet of the selected connections.
This gives h=|R|≤19K and at most 38K excluded sites. For any
unexcluded x in X, in any connection touching x all feet outside
R must lie in the seven bins at index difference at most three
from X. Otherwise the corresponding selection could be enlarged
using the uncovered pair. These seven bins together have diameter
less than g. Hence every component touching an unexcluded x has
at most two nonhub feet, with all their passages exact. A chord
at x must run to R.

At most 3z+2 further sites can be ends, deficient, or touch
components with a deficiency. Thus all but

    O(z+1+K log²(2m)) = o(w)

sites of X have available either a chord to R or a price-two
arm to R using one end of a single-edge W as classified above.
Indeed h=O(K)=o(w)<M. Choose one such arm per served site.
The arms are internally disjoint and avoid P internally, also
when two sites use the same W, as they use different endpoints
of that edge.

## A placement contradiction

For an arm at position i of length p in {1,2}, mark both

    i+p,     i−p+8.

All positions are in an interval of size at most w+8. A collision
for two different sites gives a physical path of length four or
eight between their hubs, using the two arms and the intervening
part of X. Indeed a like-sign collision requires distance one
and unequal prices, and a mixed collision gives total price eight.
Equal hubs are impossible. Take a maximal collection of these
collisions with disjoint closed intervals in X. Their interiors
as paths between hubs are disjoint, so the equal-price estimate
bounds their number by 4h. Every other collision's interval has
length ≤8 and meets one selected interval, so deleting O(h)
sites removes all collisions. The two placements of an arm
are different. This gives 2(w−o(w))≤w+8, impossible.

This proves (1). The extra bivalent allowed at the minimum is
used in the hub identifications and in excluding genuine nonbare
two-contact pieces. The proof would not license those comparisons
throughout a one-defect minimum of potentially larger order.

The proof received a separate review of the two identification steps,
the pruning, the large-pair argument and the endpoint count.
It does not use a search or a Lean formalization.
