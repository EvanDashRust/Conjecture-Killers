# A single block in the repeating arm

In the [equality fork](one_defect_fork.md#repeating-one-arm),
choose an arm lacking \(2m-1\), and remove both compulsory
end edges and their leaves. Suppose the remaining graph \(X\)
is one nonbridge block, with ports \(s,t\).

**Claim.** The dyadic minimum \(m\) of the original arm
is at least sixteen. Deleting both ports from \(X\) leaves
a connected graph. In the [pruned core](core_detour.md#core-and-arms)
there are two disjoint mark pairs. The core is 2-connected and
has a separator of order two between the pairs other than
the whole pairs. This is a necessary condition on this case.
The case with such a separator remains open here.

The proof uses a finite check with arbitrary degrees, described
first. All path lengths count edges, and all paths and cycles
are simple.

## Two possible additional bivalents

Suppose \(F\) is finite and simple, has no square or octagon,
and becomes 2-connected on adding the edge between its two
distinct terminals, which may already be adjacent. Both
terminals have degree at least two. Every other vertex has
degree at least three except for at most two more sites of
degree two. Write \(a,b\) for its shortest and longest
terminal lengths. The following two combinations are impossible.

1. \(b\le13\), with neither \(b-1\) nor \(b-2\) attained.
2. \(14\le b\le16,\ a\ge b-10\), with none of the deficits
   \(1,2,3,5,6\) from \(b\) attained.

Here and below a deficit is the maximum minus an attained
length. Use the [ordinary fourteen-edge lower bound](spare.md#replay-and-independent-checks)
for a nonempty interior with **no** exception and two contacts,
even when one or both contacts are leaves.

### Why the search can always extend

Take a counterexample of minimum order to the two combinations
together. Follow a subgraph starting with a longest terminal
path and also the terminal edge if present. The path has at
least two edges by 2-connectivity of the completion. At every
stage completion of this old graph by the terminal edge is
2-connected. A new ear has distinct old endpoints and new
interior sites. A tripod attaches a new center by three
internally disjoint positive paths to three distinct old
sites, and can be added as two ears.

A component outside the old graph has at least two old
contacts, since the completed target is 2-connected. Suppose
it has just two contacts \(u,v\). Take this component and its
incident edges up to those two contacts, omitting any direct
contact edge. The piece becomes 2-connected upon adding
\(uv\), since a component stranded by one deletion and missing
both surviving contacts would be stranded in the completed
target. There are disjoint paths in the old graph from the
two terminals to \(u,v\) in some order, allowing trivial paths.
Indeed use 2-connectivity of its completion. These links cannot
use the terminal edge, as both terminals are occupied.
Fix them, of total length \(e\). Every transit of the piece
extends to a terminal path by adding \(e\).

If there is no interior exception, the maximum transit \(h\)
is at least fourteen. This excludes row 1. In row 2,
\(14\le h+e\le b\le16\) implies \(h+e=b\) by the first two
missing deficits. The piece inherits all five missing
deficits and its distance is at least
\(a-e\ge h-10\). Remove any terminal leaves and move the
terminals to their neighbors. These steps only subtract
the same number from both extremes. The ends remain distinct
since the transit maximum was at least fourteen. Their
degrees are now at least two, and the completion is still
2-connected by the surviving-contact criterion. All interior
degrees are retained. The trimmed piece therefore violates
row 1 or row 2. It is strictly smaller, since the old graph
had at least three sites, of which only two contacts entered
the piece. This contradicts minimality.

Consequently every such component has an undesignated
exception. The search marks at most two old nonterminals
as needing only degree two. Maintain that all designations
are actual exceptions in the target. Every old vertex whose
degree is still below its requirement can be used for the
next step.

* If that vertex is an actual exception, designate it now.
  An old nonterminal already has degree at least two, since
  the partial completion is 2-connected. Thus a designated
  site is never deficient again. The two old terminals must
  reach degree two **without** counting a virtual edge.
* Otherwise use a missing edge. A chord is an ordinary
  extension. At a component with at least three contacts use
  a tripod including the chosen edge, by joining the three
  inside ends by a tree, adding the three contact edges and
  trimming. No designation need be made during such a step.
* At a two-contact component choose a path between the two
  contacts through one actual interior exception. It exists
  by a two-fan in the completion of the piece. Its first
  edge at the deficient site can differ from the initially
  chosen missing edge. The search tries every such ear
  length and every possible internal position for one new
  designation. If the component has **both** exceptions, the
  second can be designated once needed, even if already
  brought in on the same path. If they are in **different**
  components, the first designation leaves one available
  for the second component. At any later step a two-contact
  component entirely outside the then old graph still has an
  actual exception there by the same minimality argument.

Thus any true counterexample has a search branch until every
old site meets its required degree. Such a node aborts the
replay even if further edges of the target remain. Each
extension adds edges or makes a designation, so a branch
inside one finite target cannot continue indefinitely.

### Replay

Run from this directory with Python 3 and g++ supporting C++20.

~~~sh
bash repeat_gap_replay.sh > /tmp/repeat-gap.log
diff -u repeat_gap_replay.txt /tmp/repeat-gap.log
~~~

The [script](repeat_gap_replay.sh) takes the graph and ear
routines from [the earlier checker](short_independent.cpp)
at its recorded hash. In a temporary header it augments the
bounds on lengths of terminal paths using a proposed ear.
If a route has \(l\) edges outside the ear, each forbidden
deficit \(r\) prohibits the positive ear length \(b-r-l\).
The independent physical insertion check is adjusted to
reject the same deficits directly. Each new cycle or
terminal path using a tripod uses just one pair of feet
through the center. The [branching code](repeat_gap.cpp)
tries all three types of extension above. As in the
[one-spare replay](spare.md), an empty ordinary extension
list does not suppress the possible designations and ears.
An adjacent terminal edge is put in at the start. Adjacent
rows are unnecessary at \(b=2,3\) by the missing deficits,
at \(b=7\) by octagon exclusion and at \(b\ge14\) by the
distance bound. All length-bit indices are at most \(2b\).
Vertex-mask exhaustion throws an error.

The [counts](repeat_gap_replay.txt) are for full searches
without a cutoff and physical insertion cross-checks on
all queried pairs through \(b=10\). The optional argument
to the replay is the largest row receiving those additional
checks. Above fourteen the direct tests need space for up
to 54 existing sites plus fifteen inserted sites. The script
then uses GNU C++20 with 128-bit masks. Every row of the
ordinary search closes. The full direct check through
sixteen also matched the recorded counts on December 12.

## Applying the gap test

The single block has order below the one-defect minimum \(N\),
both terminal degrees exactly two and all interior degrees at
least three. By the fork result its distance is \(d=m-2\),
its maximum is \(B=2m\), and it lacks deficits \(1,2,3,5,6\).
Thus \(m=8\) would violate row 2. We have \(m\ge16\).

If deletion of the terminals disconnects the block, exactly
two components remain since both meet both bivalent terminals.
Take one component containing the interior of a shortest path.
In the other piece restored with the terminals, remove both
terminal leaves. Its new ends are at distance at least
\(m-4>m/2\) and the maximum is at most \(2m-2\). Identifying
these ends gives a smaller simple graph with all degrees at
least three. A forced dyadic uses the identification and
opens to length \(m\), the only eligible power. Restoring
the leaves gives length \(m+2\), which closes with the
shortest path in the first component to a forbidden cycle.
Thus deletion is connected.

Prune to the core \(K\). The two terminals give two marks
each by 2-connectivity and their degrees. Use \(a_i,\alpha_i\)
for the minimum and surplus of a left arm and
\(b_j,\beta_j\) for a right arm. A bare edge has zero surplus.
For a nonbare arm of minimum \(a\) and maximum
\(2a-1+\alpha\) we have \(\alpha\ge1\) and
\(a\ge10-\alpha\) by the [margin and spread](one_defect_fork.md).
These only need ordinary interior degrees and the two-contact
completion, with no assumption on compulsory edges.
For every crossing of length \(h\) put \(z_{ij}=d-a_i-b_j\).
Using minimum or maximum arms gives
\[
             z_{ij}\le h\le 2z_{ij}+6-\alpha_i-\beta_j .
\]
The slack on the right is an actual terminal path deficit.
Write \(\Sigma\) for the sum of the four arm surpluses.

## Common marks

With two common marks, sum the two crossed upper bounds,
using \(z_{ii}\le0\) at each common site. Every path
between the common marks has length at most
\((12-\Sigma)/2\le5\), since at each common site an
arm must be nonbare. The core has 2-connected completion
between those contacts by the one-deletion property.
Hence it is the single edge by the ordinary lower bound.
For any choice of left and right arms the core length
is now \(h=0\) or 1. At least one arm in the choice is
nonbare by distance. If the short route costs \(l\ge m-2\)
then its maximum-arm version has length
\[
        2l-2-h+\alpha_i+\beta_j\ge 2m-6 .
\]
Only \(2m,2m-4\) are possible. But the two crossed maxima
sum to two more than the two direct maxima, impossible
modulo four.

For a sole common mark let the sets be \(\{x,i\},\{x,j\}\).
Put \(\epsilon=-z_{xx}\ge0\) and
\[
 p=z_{ix},\quad q=z_{xj},\quad M=z_{ij}=p+q+\epsilon .
\]
Let \(P,Q\) be the longest \(x,i\) and \(x,j\) lengths in
the core. Both completions by their respective terminal edges
are 2-connected since after one deletion every component
contains a surviving mark of each side. Thus there are
\(x,i\) and \(x,j\) routes each through the third site.
In particular \(P,Q\ge1+M\). Their initial sections to
the third site have combined length at least \(M\) by the
walk via \(x\), and each final section costs at least \(M\).
Hence
\[
 3M\le P+Q\le2M+12-\Sigma-2\epsilon,\qquad
 M\le12-\Sigma-2\epsilon .
\]
If all arms are nonbare, \(\min(P,Q)\le12\).
If a left arm is bare, either \(a_x=1\), whence
\(p\le0\) and \(P\le6\), or \(a_i=1\) while
\(a_x\ge10-\alpha_x\). In the latter case
\(p+\epsilon\ge9-\alpha_x\), so
\(q\le3-\beta_x-\beta_j-2\epsilon\) and \(Q\le11\).
The right side is symmetric.

Neither \(i\) nor \(j\) can be a leaf, since deleting its
neighbor would strand it without the other side's mark.
If \(x\) is a leaf remove it and move the common site to
its neighbor. The neighbor is distinct from \(i,j\) since
deleting either of those leaves a connected graph. It retains
degree at least two, and the completions at the moved site
remain 2-connected. Apply [the one-spare theorem](spare.md)
to the shorter of the two maxima, subtracting one if a leaf
was removed. All three marked sites are bivalent in this
trimmed core. Every pair has a predecessor to its maximum,
which also holds upon restoring the leaf. No nontrivial
crossing can therefore attain \(B\) with its arms. The only
remaining possibility is the trivial crossing at \(x\),
so \(\alpha_x+\beta_x=6-2\epsilon\). Each nontrivial
maximum has deficit at least four. Consequently
\[
 P+Q\le2M+12-\Sigma-2\epsilon-8\le2M-2 ,
\]
contrary to \(P,Q\ge1+M\).

## Disjoint marks

Suppose the core has a cutvertex or has no separator of
order at most two between the mark sets other than the
two whole sides. Select complementary charts as in the
[weighted comparison](weighted_chart.md), with the extra
condition that completion of the core at each of the two
omitted turns gives a 2-connected graph.

For a 2-connected core this extra condition is automatic.
If there is a cutvertex, every component after deleting
one has both mark types, so there are two leaf blocks
each containing a left and a right mark off its junction.
All marks are thereby used, and the blocks form a chain.
The leaves are nonbridge blocks. Use the two nonlocal
turns as omissions. For either such omission use both
local turns and the other nonlocal turn. In each leaf take
a two-fan from the local endpoint of that other nonlocal
turn to the other local mark and the junction. Connect
the two junctions along the chain, possibly trivially.
This constructs the chart and proves the extra condition
by the block chain. The core has minimum degree two,
since deleting the neighbor of a leaf would strand it
without both mark types.

Write \(p\) for the sum of the two proper minima on omitted
turns and \(q\) for the sum on the other matching. Proper
paths avoid the other two marks. Put \(Z=z_1+z_2\) for the
two omitted turns, so \(Z\le\min(p,q)\) by additivity.
Let \(H_1,H_2\) be the unrestricted maxima in the core at
these omitted turns, and \(r_1,r_2\) their deficits in
the crossing upper bounds. The chart traversals give
\[
 p+2q\le H_1+H_2=2Z+C,\qquad
 C=12-\Sigma-r_1-r_2 .
\]
Thus \(\max(p,q)\le C\) and \(H_1+H_2\le3C\).
There cannot be a bare arm on each side, since then one
matching sum is at least \(d-2+1\ge13\). Hence \(\Sigma\ge2\).

If some \(r_i\ge7\), then \(C\le3\). The other deficit must
be zero, and the corresponding maximum is at most nine.
Otherwise both deficits are zero or four. For either of
these deficits the core path spectrum at the corresponding
turn lacks both immediate predecessors to its maximum,
since adding maximum arms would produce a forbidden
deficit one, two, five or six. This also holds for the
zero-deficit turn in the first case. There are at most
two extra bivalents in the core beyond the selected ends.
Row 1 therefore excludes the first case, and also the
second if either maximum is at most thirteen.

It remains that \(H_1,H_2\ge14\), requiring \(C=10\),
\(\Sigma=2\) and both deficits zero. There must be exactly
two nonbare arms of surplus one, both on the same side.
Thus \(H_i=2z_i+5\) for both turns, forcing
\(z_i\ge5\). Since \(Z\le10\), both \(z_i=5\),
both maxima are fifteen and both distances are at
least five. Each spectrum lacks all five deficits by
using maximum arms. This violates row 2, proving the claim.
