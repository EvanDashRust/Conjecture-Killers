# Two hubs with odd polygon blocks between arbitrary bounded end blocks

31 December 2026 UTC. This extends [the symmetric three-pole
reduction](two_hub_trees.md) by **not charging** a family of
internal cyclic blocks. The new ingredients are a bounded-access
lemma using only a single step of one or two at a terminal,
and a residue calculation for intervening polygons. No comparison
minimum is assumed.

## 1. Statement

Use \(H,x,y,F,B\) and the successful candidates counted by
\(s_K\) in [the tree theorem](two_hub_trees.md). In particular
\(F=H-\{x,y\}\) is connected but may have cut vertices. Ignore
end blocks of order at most B, allowing arbitrary internal
geometry in those blocks. Of the remaining nonbridge blocks
charge only those **other than odd cycles of length at most
31**. Let \(\rho\) be the sum of the cycle ranks of the charged
blocks. For effective finite K and C depending only on B,
\[
                         |F|\le C(1+\rho+s_K).                  \tag{1}
\]
The same conclusion holds if the charged blocks are paid by
their total number of distinct vertices. In particular with
bounded maximum degree after deleting the two hubs, the end
block cutoff B can be taken from §5 of the tree theorem.
Neither a degree bound nor a global order comparison enters
(1) itself.

Thus in a growing sequence under these hypotheses with
sublinear charged rank, there are linearly many open parts
of bounded order which give a genuine 3-connected dyadic-free
graph after making three copies on the same three poles. This
does not exclude those finite outcomes. In particular one
should not replace unsuccessful candidates by power arms
without checking the three-pole term.

## 2. A bounded downward access

Here and below enlarge B to at least 31. Consider the situation
in a pair of disjoint copies of a finite piece off the same two
actual hubs, with all incidences to those hubs recorded. In
the piece a mark means adjacency to either hub. As in the
tree proof, adjoining one common apex to the marks creates
no dyadic. Different true labels on any prohibited path give
a dyadic with the second copy. A single site cannot have both
labels since the two copies would give a square. In particular
two distinct marks do not share a neighbor.

We need the following downward access statement. Root a finite
branch made of bridges and odd cycles of bounded length,
assembled by their actual one-site joints as in a block tree.
At arbitrary sites also allow bounded terminal nonbridge
blocks meeting the rest only at that site. Every site except
possibly the root has at least three physical incidences
counting its possible mark. Each terminal block has at least
two marked interior sites. These assumptions apply below away
from all boundary sites of the piece. Then the root can reach
a label along this branch by a path of bounded cost depending
only on B. The claim is for a nonempty outward direction at
the root, and also holds if the root is directly marked.

### The discovery tree

If a site has a terminal block, stop there with an arm having
two prices \(p,p+w\) with \(1\le p\le B+1\), \(w=1\) or 2.
Indeed within the terminal block add the common apex to its
marked interior sites. The result is 2-connected by the two
contacts and all nonterminal degrees are at least three for
the prescribed joint and apex. Apply [the order-free local
variation proof](even_expander.md#2-local-variation-without-any-forbidden-cycles).
Each chosen path can use its own actual final label.

At any other site with an outgoing cycle of length \(2l+1\)
choose one such cycle. Offer two equiprobable continuations,
along the opposite arcs of length \(l\) to the two positions
at that distance from the current site. Continue only in
the descendants at the respective final sites. The two
initial arcs are disjoint after departure. Ignore side
directions at skipped sites. Either arc can later be replaced
by the other route to its own fixed end, adding one. This
replacement is not used at the very step where two paths
need to diverge. Record a flag at each departure of this
kind. If there are only outward bridges choose uniformly among
the available bridges, or among any two if more than two
are available. At a site with no outward direction, it must
have been reached via a cycle and be marked. Otherwise it
would have at most one internal incidence and its mark. Stop
with \(p=1,w=1\), where the extra unit uses the last cycle
change. It is available in all tests ending from more than B
steps above it.

This constructs a finite rooted tree in unit steps for the
baseline paths. Its extra vertices along a chosen arc have
just one child. Call a unary position exceptional if it is
one of the sites on a chosen cycle step after its departure,
including the arrival. Every other unary site, apart from
the root, is directly marked. Two such ordinary unary sites
at distance two are impossible. All exceptional unary sites
are within B steps after a branching site. In particular
every run of unary sites away from the root has at most
\(B+2\) sites. A branch of the discovery tree here means
an actual choice of at least two children.

### Probability of a long terminal route

Group trajectories by their depth \(n\) in the discovery tree
and their terminal data \(p,w\). Heights below are distances
up from the end, so successive decisions go from larger to
smaller heights. At any prefix a choice is forced if at most
one child can lead to a trajectory of the group. At a
branching position this costs a factor at most \(1/2\) of
surviving probability. This test applies also to any subgroup
specified below. Indeed two different children cannot both
reach an apex at the same fixed power cost from the point
of departure. Nor can they reach at two costs summing to a
dyadic. The two completed paths would be disjoint after
leaving and before reaching the apex. We only use changes
strictly below their first departing block. This observation
also applies to routes stopping at earlier direct marks
of the selected trajectories.

Put \(L=2(B+4)\). Test powers D in
\[
                100(L+B+2)\le D\le n/4 ,
                  \qquad i=D-p .
\]
There are \(J=\log_2 n-O_B(1)\) tests. A power is late when
at least L flags lie at heights below \(i-L-B-2\). These
form a suffix of the tests in increasing order. At a late
test, every branching site at heights \(i-L+1,\ldots,i\)
is forced. The baseline via the terminal at a height t in
this range needs \(i-t\) increments to give D. Use the
recorded cycle changes strictly below the first block.
If the terminal used the final-cycle convention, its price
one is the baseline, so that cycle may be among these
changes as well. There are at least two branching sites
in this window by the unary-run bound. A late window
therefore costs a factor at most \(1/4\).

For the other tests initially look at heights \(i-2\) through
\(i+1\). Ignore a test if the window contains an exceptional
unary site. Height \(i-1\) cannot be ordinary unary, since
the length from its mark to the terminal mark including
the two spokes would be D. At \(w=2\) every branch among
\(i,i-1,i-2\) is forced. For the two outside positions use
the same terminal price twice, and for the middle position
use one of each on the two hypothetical continuations to
give \(2D\). The outside two cannot both be ordinary unary
since their distance is two. This gives two forced branches.

At \(w=1\) branching positions at \(i,i-1\) are forced.
For an early window where \(i+1,i\) are **not both**
ordinary unary, the two steps at these heights together
cost a factor at most \(3/4\). If \(i+1\) is unary then
\(i\) must branch. If \(i+1\) branches, at most one
child can be ordinary unary among the successful continuations,
since two marked children would share a neighbor. Every
other successful child must branch and is forced. Thus
the two-step probability is at most
\((1+1/2)/2\), even if some child cannot succeed. With the
forced branch at \(i-1\) the factor is at most \(3/8\).

There remains the possibility of adjacent ordinary unary sites
in such a window. For \(w=1\) also classify by the **first**
nonignored early test \(D_0\) with this outcome, if any.
Write \(i_0=D_0-p\). Drop that test and the next one.
At each later early test \(D\ge4D_0\) also inspect the height
\(t=D+i_0-1\). If this is an exceptional unary site drop the
test. Otherwise it must branch, by the mark at height
\(i_0+1\) at distance \(D-2\). This branch is forced using
the mark at \(i_0\), which can be reached with its last
spoke in exactly D steps. Hence together with \(i-1\)
we again pay at least two forced choices.

For precision, partition the trajectories by the last early
test, the stated optional first adjacent outcome and which
early tests were dropped. There are \(O_B(1)\) drops. Except
at the last early test, every flag accounting for a dropped
unary site is below the flag threshold of the last early
test. Indeed the largest tested height for a previous test
at D is at most \(5D/4+1\) and such a flag lies at most B
higher, whereas the next power is \(2D\). There are fewer
than L flags below that threshold. Their affected windows
at different powers are disjoint even with these B-step
allowances. This bounds the number of groups for fixed n
by a polynomial in \(1+J\) of degree depending only on B.
Each local probability estimate is an upper bound on steps
still admitting any successful continuation, conditionally
on a prefix. Where the actual forced positions in a window
vary, choosing uniformly among successful children increases
each successful path weight by at least two for each forced
branch, proving the same window bound by summation. The
windows are disjoint along the traversal. Thus the probability
of reaching any terminal at depth n is at most
\[
                  O_B((1+\log n)^{O_B(1)} n^{-\log_2(8/3)}).
\]
The tail tends to zero since the exponent exceeds one.
Some terminal has bounded depth. This proves the downward
access claim. Alternatively a bound can be computed by
testing the finite rooted decision trees up to increasing
depth with the above restrictions and the explicit summable
estimate. The step-two case uses both terminal prices at
the middle position. One test per power by itself would
give an insufficient harmonic bound.

## 3. Charging intervening odd polygons

Take any path in the block tree of a connected tested piece,
from a physical site to a physical site. On each crossed
polygon of length \(k\) use the shorter arc between its
two path contacts, of length \(d\). The other option adds
\(h=k-2d\), a positive odd integer. Assume the piece has
at most two exceptional sites at which incidences can be
missing. Drop from the **list of tested polygons** the at
most two centers which are first hits of these sites on
the block-tree path. All crossed polygons are still used
in the actual route. On every remaining one every site
other than the path contacts admits a bounded-cost route
to a label, missing the polygon afterwards and contained
in its own side. Indeed it has its two cycle edges and at
least one further incidence, and the downward access
claim applies to any attached full direction. At a terminal
block encountered in such a direction, the two marked
interior sites are guaranteed by 3-connectivity and the
two-copy square test.

Here is the endpoint arithmetic at one tested polygon.
Use the long arc of length \(d+h\), numbering its interior
sites by \(t=1,\ldots,d+h-1\) from the entry. Write \(p_t\)
for the chosen bounded arm price. The possible accesses
from the entry and from the exit, using these sites and
either route around the cycle, supply residue sets \(A,C\)
modulo h containing respectively
\[
         p_t+d\pm(t-d),\qquad p_t+d\pm t .
\]
These formulas use \(k=2d+h\). For example the two distances
to the exit are \(d+h-t\) and \(d+t\). The index t covers
every residue modulo h. Both difference sets \(A-A,C-C\)
are therefore the whole group since h is odd. Both sets
also have two consecutive residues, by the two circular
arc lengths to an antipodal position on the long arc.

For every \(k\le31\), the set \(A+C-d\) contains a residue
of arbitrarily large powers of two modulo h. The independent
[residue check](two_hub_odd_residues.py) uses the following
short reduction. Most h have a power residue in any three
consecutive classes, which already proves it. Otherwise
translate A by \(-\lambda\) to contain zero and translate
C by \(\lambda-d\). If the new sumset avoided the power
residues, the second set could be enlarged to all classes
still avoiding those residues in combination with the first.
Enumerate the first set, requiring both sets to have full
differences. For the exceptional modulus 21 also enforce a
common value \(c=p_t+d-\lambda\) at each t so the two sets
contain \(c\pm(t-d)\) and \(c-u\pm t\) for a fixed shift
\(u=d-2\lambda\). Only \(d=0\bmod21\) remains, impossible
since \(k\le31\). See the [receipt](two_hub_odd_residues.txt).
This proof also allows any fixed larger finite list of odd
lengths satisfying the same residue test at every d.

The number of crossed polygons is \(o(m)\) uniformly on
long paths of physical length m. Otherwise, on a subsequence
one type \(k,d\), together with fixed bounded choices of
entry and exit arm prices having the required residue,
occurs a positive linear number of times. Thin by equal
entry coordinates modulo h on the shorter baseline, then
take alternate occurrences in order. For any two retained
occurrences use the exit arm in the first and the entry
arm in the second. The possible prices include
\[
                  F_j-F_i+c+h u,\qquad 0\le u\le j-i ,
\]
where \(F_i\) are the shorter baseline entry coordinates
and c is the sum of the two chosen prices minus d. The
skipped occurrences supply the increments. This is a real
path between two distinct marked sites with the spokes
included. The two endpoint arms are used at different
polygons, so there is no requirement that entry and exit
accesses in a single polygon be disjoint. All intermediate
turns use disjoint block interiors. [The integer selection
lemma](discrete_scales.md#integer-selection-lemma) forces a
dyadic among the positive-density eligible scales. This
contradicts the two-copy test. The comparison between the
long and short baselines loses at most a factor B, and all
bounds for a fixed positive fraction depend only on B and
that fraction.

## 4. Completing the three-pole reduction

As in the tree proof, remove the interiors of the small
end blocks, keeping them as decorations at their joints.
In each charged block keep a spanning tree and anchor both
ends of every omitted edge. This leaves a cactus of bridges
and odd polygons on the undecorated sites, with the original
small end blocks still available as attachments. The
omitted edges are all at anchors. If paying by distinct
vertices, anchor the entire charged vertex sets instead.
The number of initial anchors is at most \(2\rho+1\) in
the rank convention, including an arbitrary root.

Here are the minor changes to the bounded-piece count in
the tree proof. Orient the cactus away from the root.
For height counting only, give each outward polygon all
its nonparent corners as children of its parent corner,
of height one step further. Retain a bridge as one step.
At this point choose a large integer \(H_0\) as described
below. Write \(L(s)\) for the same bound on labeled types
as in the tree proof, and choose
\[
  M_0=1+2BL(B),\quad
  M_{j+1}=M_0+4B L(BM_j)M_j,\quad
  K=(H_0+2)(M_{H_0}+1).
\]
Anchor also the representatives of the open parts in a
maximum family counted by \(s_K\). With no anchors below,
an outward **group** is the union of a bridge child, or all
the child corners of one outward polygon, and their descendant
subtrees. It is connected and attaches only at the parent
corner. Thus three identical groups give the symmetric
three-pole success test. At height \(j+1\) a single group
costs at most \(BM_j\) and at most \(2L(BM_j)\) groups
occur when they avoid the selected open parts. The
recurrence covers them together with all the unselected
decorations. At an anchored root with only one group
the bound on its size still applies without requiring a
second exterior site.

Use the core of the height tree on ancestors of anchors
and sites of descendant height at least \(H_0\). A group
with some but not all children on the core costs at most
\(BM_{H_0-1}\) additional sites per corresponding core edge.
All groups wholly off the core have the bounded size and
count above. Nonanchor core leaves again give whole height
\(H_0\) pieces. Groups of \(H_0+1\) consecutive nonanchor
unary core sites give the other pieces. Include every full
polygon along this stretch and the off-core child subtrees
at its corners. At the last site omit the outgoing group
that continues on the core, so only that site and the first
site can have missing incidences. At the first site any
other contacts with an omitted incoming polygon are also
confined to that site. Each piece has order at most K, by
the recurrence including the one partially retained child
group per unary site. The count of decorations meeting the
selected open sets is unchanged. Each list has disjoint
pieces off the two hubs.

In either kind of piece take a **longest physical path**
in the retained cactus, ignoring the open decorations. Its
length \(m\ge H_0\) by the height count. Each block is
crossed at most once, since it is a block-tree passage.
Suppose there are two identical such pieces, recording
all actual hub incidences and the possible boundary sites.
By §3 at most \(m/1000\) polygons occur when \(H_0\) is
large enough in terms of B. Omit from service all positions
on those polygons, both path ends and at most two further
positions where a boundary projects onto the path. Thus
\(h\le 4+31m/1000\) positions are omitted. At the other
positions every unused direction is an entire candidate
or a direct mark. It is enough to select one. The length
of **every** pure arm at that position is bounded by
\(\min(i,m-i)+B+1\). Indeed it stays on simple cactus
paths until possibly entering one final decoration. Its
initial cactus portion could replace either side of the
longest path. Thus the same coordinate count (5) from the
tree theorem implies
\[
                  m\le16(4+31m/1000)+48(B+1)+64,
\]
impossible on enlarging \(H_0\). There are only finitely
many bounded piece types. Counting core leaves, branching
sites and unary runs now gives (1), exactly as in the tree
proof.

The threshold on \(H_0\) concerns just two-copy access and
the density of traversed polygons. It does not depend on K.
For a larger fixed list passing §3 choose the density cutoff
smaller than \(1/(32\max k)\) in the last count and increase
B accordingly.
