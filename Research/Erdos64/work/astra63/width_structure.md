# Edge deletions to bounded treewidth

## Two consequences of a finite ordinary calculation

Suppose that for some fixed treewidth \(p\ge2\) and fixed
cutoff \(B\) we have the following two facts.

1. Every nonempty graph of minimum degree at least three and
   treewidth at most \(p\) has a simple dyadic cycle of length
   at most \(B\).
2. Every graph of treewidth at most \(p\), with a designated
   bag in a width-\(p\) tree decomposition, all vertices outside
   the bag of degree at least three and no dyadic through \(B\),
   has bounded order, say at most \(M\).

An isolated vertex in the bag is allowed. No maximum degree
or triangle condition is imposed. The second fact concerns
arbitrary decomposition trees, including branches with more
than one leaf.

**Two-defect comparison.** The first fact alone implies the same
cutoff for minimum degree two with at most two bivalent vertices
\(x,y\), provided the graph with \(xy\) added still has treewidth
at most \(p\). With one bivalent vertex glue two copies at it,
joining bags containing it. With two take \(B+1\) copies arranged
cyclically, identifying \(y\) of each with \(x\) of the next.
Use a width-two decomposition of the cycle on the identified
vertices, attaching each copy's decomposition by a bag containing
both its terminals. Use only original edges of each copy. Every
vertex has degree at least three. A simple cycle using more than
one copy has to pass from one terminal to the other in all
copies, by the cyclic arrangement and simplicity. Its length is
at least \(B+1\). This proves the comparison.

**Packing theorem.** There are constants \(c>0,L,n_0\) depending
only on these hypotheses such that if \(G\) is simple and
3-connected of order \(n\ge n_0\), and deletion of at most
\(cn\) edges leaves treewidth at most \(p\), then \(G\)
has at least \(cn\) pairwise edge-disjoint simple dyadic cycles
of length at most \(L\). The treewidth of \(G\) itself is not
bounded in the hypotheses. In particular a dyadic-free graph
in this connectivity class must remain above width \(p\) after
any sublinear number of edge deletions.

The proof uses the written [active corridor argument](active_corridor.md)
and [bulk descent](pathwidth_hubs.md#returning-to-3-connectivity).
Here are the reductions, in particular why all comparisons can
be made at the original treewidth rather than the enlarged
pathwidth of the corridor.

## Locating the paths in a decomposition

If the packing claim fails take a sequence \(n\to\infty\)
with at most \(n/j^2\) edges to delete and a maximal packing
through length \(j\) of size less than \(n/j^2\), for \(j\to\infty\).
Also delete every edge of this packing. We get a spanning
graph \(H\) of treewidth at most \(p\), with no dyadic through
\(j\), differing from \(G\) in \(o(n)\) edges. Let \(D\) be
their endpoints. Only \(o(n)\) sites are in \(D\). All other
sites have unchanged degree and incidences.

Take a width-\(p\) decomposition tree of \(H\) and mark one bag
for each member of \(D\). Assume \(j\ge B\), so there is at
least one mark by the first fact. Let \(T\) be the minimal
subtree spanning the marks. It has \(o(n)\) marked, leaf and
branch nodes altogether. At a node \(t\) of \(T\), take its bag
and **all** the trees hanging there outside \(T\). Every vertex
of this part outside the bag occurs nowhere else in the
decomposition, hence is outside \(D\) and has all its original
neighbors in this part. By the second fact the entire part has
at most \(M\) vertices. This includes the combined size of
all hanging trees, irrespective of their number.

Enlarge the bag at \(t\) for the moment to contain this whole
part. The enlarged bags form a decomposition on \(T\) of
bounded width. Remove the enlarged bags at all marked, leaf
and branch nodes, putting their vertices into a set \(Z\)
of hubs. Add to \(Z\) all sufficiently high degree vertices
using the slowly growing threshold of
[the ordinary graph extraction](active_corridor.md#extracting-the-ordinary-graph).
This makes \(|Z|=o(n)\), leaves uniformly vanishing degree
tails outside \(Z\), and includes \(D\). Indeed \(H\) has at
most \(pn\) edges and only \(o(n)\) edges were deleted.

What remains of \(T\) is a disjoint union of paths. The number
of these paths is \(o(n)\) by the degree sum in \(T\), since
the sum of degrees of its branch vertices is at most three
times the number of leaves. Every ordinary vertex has its
enlarged-bag interval on exactly one path. All ordinary edges
are covered there. Concatenate the path decompositions of
\(F=H-Z\), with empty breaks. Its pathwidth is bounded by
\(M-1\).

## Realizing the comparisons at width \(p\)

Use the stationary ordinary bag process with actual spokes
from \(H\). The packing bound for links between hubs uses
treewidth at most \(p\) of \(H\) itself. Indeed the private
interiors contract to a simple minor on \(Z\), hence with at
most \(p|Z|\) edges. Tree decompositions restrict to subgraphs
and contracting an edge unites two meeting subtrees. The
degree bound on minors follows by taking a vertex exclusive
to a leaf bag after discarding redundant leaves. Thus the
[link and stationary arguments](pathwidth_hubs.md#keeping-the-actual-hub-ends)
apply. In particular the ordinary limit has no multiple spokes
and adjoining the single formal hub \(z\) at all marks creates
no dyadic. All finite ordinary incidences transfer to \(G\),
since no deleted edge has an ordinary endpoint.

Keep track also of boundaries between the paths and changes
of the hubs present in the enlarged bags. We may include the
hub introductions and forgettings as blank steps in the ordinary
word. There are only \(o(n)\) such steps. To see this, a hub
occupies a connected subtree of \(T\). If it appears on several
remaining paths, the appearances can be charged to the incidences
of those paths with removed nodes whose bags contain the hub.
Each removed node has at most \(M\) hubs and the total of their
tree degrees is \(o(n)\). Single-path appearances cost at most
\(|Z|\). Empty breaks and paths with no ordinary step need
only \(o(n)\) further flags. In any fixed window about a uniform
step the probability of encountering any of these events tends
to zero.

In particular any positive-probability finite ordinary window,
with arbitrarily fixed constant padding, can be realized within
one path with a constant set of active hubs. Use transitions
forgetting obsolete vertices before introducing new ones, without
inserting extra steps at unchanged bags. Pad by more than \(4M\)
on both sides. Then every participating hub occurs in the
**original** width-\(p\) bags of the path throughout the inner
window. Indeed being only in a hanging tree adds a vertex to
just one enlarged bag. Adjacent enlarged bags sharing a vertex
have it in both original bags by connectedness of its subtree.
A single enlarged bag and its two incident transitions account
for at most \(4M\) steps.

Consequently identifying all participating hubs to \(z\)
preserves treewidth at most \(p\) for the retained subgraph.
Their original subtrees have a common path bag, so their union
is connected and no bag size need increase. This suffices
for every comparison without a further identification. In
particular a finite ordinary component is impossible, by retaining
it with its spokes as in the active argument. A nonempty graph
of minimum degree at least two with at most one bivalent is
already excluded at this width by the first fact and gluing
at that vertex.

It remains to justify identifying one additional ordinary
site \(x\) with \(z\). The comparisons actually used have
an ordinary ray out of \(x\) avoiding all other retained
ordinary vertices.

* At a [finite branch](active_corridor.md#removing-finite-branches)
  its attachment has a double ray in the core disjoint from
  the branch interior. This also handles the operation adding
  an edge by merging before a deletion.
* For the [spare-arm comparison](armed_slots.md#boundary-degrees-and-spare-arms)
  the supplying link is unused by a witnessing double ray through
  the chosen pole, as verified in the
  [scope check](active_corridor.md#nonzero-changes-and-finite-losses).
  At most the opposite pole can lie on that ray besides the
  chosen pole. Take the tail avoiding it. Decorations are off
  the core.

Realize the first \(M+1\) edges of the tail together with all
retained vertices, their required incidences and entire ordinary
intervals in a finite padded window. This is legitimate for all
finite patterns occurring almost surely by countability of the
window types. Some vertex of the tail, allowing \(x\) itself,
must occur in an original path bag. Otherwise its connected
vertices are confined to a single hanging part, of order at
most \(M\). Contract up to the first such vertex after omitting
unwanted incidences. This does not identify any other retained
vertex. The contracted vertex and all the participating hubs
now occur in a common original bag. Identifying them preserves
width at most \(p\), as required. Only the retained edges are
needed, so no induced-subgraph assumption enters the argument.

## Completing the packing argument

Thus none of the local one-defect comparisons needed by the
active corridor proof can be dyadic-free. For its separation
tests a finite set of ordinary vertices has exactly its recorded
incidences in \(G\), including actual spoke ends before merging.
Trapping a nonempty finite ordinary set after deletion of at
most two sites contradicts 3-connectivity there. The resulting
[mark sparsity](active_corridor.md#consequence-and-scope)
gives only \(o(n)\) ordinary sites adjacent to hubs.
The number of components of \(F\) is \(o(n)\), by connectivity
of \(G\) since its ordinary incidences are unchanged. The
[bulk descent](pathwidth_hubs.md#returning-to-3-connectivity)
now starts at pathwidth \(M-1\). Its stationary layer step
transfers all incidences to \(G\) on mark-free windows, and
dyadic exclusion on ordinary vertices is in \(H\).
The contradiction proves the theorem.

## Instantiation and replay at treewidth four

Use the historical [ordinary treewidth checker](../../outputs/VerifyTreewidthFour.py)
from revision becce34. Run from this directory.

~~~sh
python3 ../../outputs/VerifyTreewidthFour.py 5 32 all --measure
~~~

The closure replay on December 12, 2026 gave

~~~text
6742 6742 2333 15726753 23206
CLOSURE COMPLETE 6742 2333 15726753
maximum real order by active-terminal count [(0, 0), (3, 18), (4, 34), (5, 35)]
~~~

The first line omits elapsed time. The two join counts are
attempted state/factor pairs and successful labelled joins,
respectively.

Here is why this finite calculation supplies **both** inputs.
For the second, root at the designated bag, deleting its
internal edges. This does not affect the required degrees
outside the bag or the order. Use five available positions,
padding unused ones by isolated placeholders. Defer an edge
to the first forget of either end, so all edges are recorded
exactly once. A child contribution is a join of factors,
a factor being the result of forgetting a vertex of degree
at least three after adding any chosen subset of its incident
bag edges. This covers an arbitrary decomposition by changing
one vertex at a time on each link, padding unused positions
and joining children at the same bag. Across a join, interiors
are disjoint and no edge is repeated. Associativity lets the
checker add one factor at a time. At the empty root of an
ordinary minimum-degree-three example every vertex can be
forgotten.

For each boundary matching and disjoint set of internal bag
positions the table contains the attained lengths up to 32
of systems of vertex-disjoint nonempty paths with these
distinct ends, measured by their **total** length. At most two
paths are possible. Cutting any such system by ownership of
edges gives systems of this kind on each side. The combine
test requires disjoint internal positions, with no internal
position an endpoint on the other side. Matching edges meeting
at a position concatenate there. A closed component is accepted
as a cycle test only if it is the entire nonempty union.
This gives exactly simple cycles that use both sides, including
a two-edge matching cycle representing two physical paths.
Simplicity of the physical graph rules out a physical double
edge. Already internal cycles have already been tested.
Forgetting disallows unmatched ends there and erases its internal
flag. These rules also handle the newly added star of incident
edges. Positive lengths make truncation safe, degrees cap at
three and canonical permutations relabel the entire table
and degrees together. The ordinary acceptance check excludes
nonempty states with all degrees zero or at least three.
The initial empty state itself cannot be reached by a nonempty
construction: its first occurrence would have zero boundary
degrees after a forget, with the preceding forgotten position
of degree at least three and the other positions empty.
That preceding nonempty state was already excluded.

For the order measurement, count forgotten vertices. Each
forget adds one, each join sums the two counts, and the
initial count is zero. The program registers the possible
predecessor states **also for previously reached states**.
Every nonempty state is tried with every factor, including factors
discovered after the state. The omitted joins with an empty state are
identities adding no forgotten vertices. The recursive maximum check would
report a pumpable state on a dependency cycle. The completed
acyclic calculation bounds the number of forgotten vertices
plus nonisolated bag positions as shown above. At active-terminal count \(i\),
at most \(5-i\) other bag vertices need be restored. Consequently the two
hypotheses hold for \(p=4,\ B=32,\ M=35\). This is a
computer-assisted input to the written packing argument.

## Finiteness with two defects

Another consequence is a terminating decision for treewidth
four and at most two bivalent vertices. In fact only finitely
many dyadic-free graphs of this width are 3-connected or
become 3-connected by adding one edge. Otherwise apply the
packing conclusion to their completions. Deleting that one
edge leaves the required treewidth, and at most one cycle of
an edge-disjoint packing can use it. The same argument rules
out such graphs of growing order avoiding all dyadics through
lengths tending to infinity.

To obtain the list effectively, use the finite word test of
[the width decision](width_decision.md#finite-decisions-and-termination)
on **trees** of width-four operations. Use five slots,
introductions, forgets and binary joins at agreeing bags.
Edges are added only at forget, with all vertices forgotten at
the root. Slots beyond the intersection of neighboring bags
are first cleared. At joins keep the same active vertices
on both sides, using otherwise disjoint interiors. These
instructions generate exactly graphs of the given width, by
the decomposition argument above without degree restrictions.
For a quantified set put a bit at each occupied position,
constant along persistence and agreeing at joins. This allows
exactly arbitrary vertex subsets. For an individual variable
require exactly one selected vertex by counting its selected
forgets up to two. Adjacency is seen at the forget recording
an edge. As for words, finite state products, projection and
complement via determinization implement the logical tests.
Emptiness follows by closing the finite set of possible subtree
states under all permitted operations.

Increase \(b\) until this test finds no such graph of order
above \(b\) avoiding dyadics through \(b\). Termination follows
from the packing argument. Enumerate the dyadic-free graphs of
order at most \(b\) in the indicated class. The
[three-connected extraction](width_decision.md#reduction-without-increasing-width)
takes an induced subgraph in this list from any dyadic-free
example of minimum degree at least two with at most two
bivalents and treewidth at most four. Conversely each member
of the list itself satisfies those degree conditions. Thus
emptiness of the list decides that assertion. The ring argument
additionally requires any listed graph to have two nonadjacent
defects, with the treewidth increasing to five on joining them.

## Computing packing constants

There is also an algorithm guaranteed to find valid absolute
packing constants. Consider any graph \(H\) of treewidth at
most four with a set \(D\) of at least four special vertices.
Require every component after deleting any set of at most two
vertices to meet \(D\). If \(H\) avoids dyadics through some
sufficiently large absolute \(L\), then
\[
                         |V(H)|\le C|D|
\]
for an absolute \(C\). Indeed add a wheel on \(D\), using
one of its vertices as center. At most \(2|D|\) edges are
added. The result is 3-connected, since after deleting up to
two sites the wheel remainder is connected and each component
of the remainder of \(H\) meets it. If the asserted ratio
were unbounded, use the packing theorem at its fixed cutoff
\(L\). All short dyadics would need newly added edges, impossible
for a linear edge-disjoint family.

Here is how to find \(L,C\) without computing constants from
stationary limits. Test successive integer \(L\) with the tree
automaton above for labelled \(H,D\) meeting these conditions
and excluding dyadics through \(L\). The condition on deletion
is expressed by forbidding a nonempty set disjoint from the
deleted sites and \(D\), with no edge to other surviving vertices.
Retain the special-vertex label in the input. Count vertices
and special vertices at their respective unique forgets. The
automaton has finitely many states, say \(s\), and transitions
of arity zero, one or two. Discard states that cannot occur in
an accepting derivation, by finite bottom-up reachability and
propagation down from accepting roots through feasible rules.

Construct a directed graph on these states. From a parent to
a distinguished child include an arc if the rule counts no
special vertex and the other child, if present, permits a
derivation counting no special vertices. Mark the arc positive
if a single derivation of this context counts both zero special
vertices and at least one vertex in total outside the distinguished
child. Track the two counts jointly. Both tests are finite closure calculations,
using zero or positive as the two possible counts for each
quantity. A directed cycle with a positive arc pumps an accepted
tree with fixed special count and unbounded total count. Use a
fixed accepting context and initial subtree at the repeated
state, inserting the cycle arbitrarily often. Thus eventually
some test has no such cycle.

When no such cycle exists, take a smallest derivation with given
accepted counts \(n,d\). On any descent a repeated state enclosing
a context of zero special count is impossible. Such a context
would either include a positive arc on a closed walk, or could be
removed without changing either count. Thus every subtree with
no special forget has at most \(2^s\) nodes. The minimal rooted
subtree spanning all special forgets has at most \(d\) marked
nodes and at most \(d-1\) branching nodes. Its remaining nodes
form at most \(2d+1\) unary chains, each of length at most \(s\).
This follows by contracting each chain, as all leaves are marked.
At each node there are at most two omitted subtrees. Consequently
\(C=5(s+1)2^{s+2}\) suffices for the displayed inequality.

Finally take \(c=1/(8C(1+L))\) and \(n_0=8C\). If at most \(cn\)
edges suffice to reach width four and a maximal packing of
dyadics through \(L\) has size below \(cn\), delete those
edges and all edges used by the packing. Mark all their endpoints
and pad to four marks if necessary. Every surviving component
after any two vertex deletions must meet the marks, since
otherwise it is still isolated in the original 3-connected graph,
and some marked vertex survives elsewhere. The displayed bound
would give \(n\le C(2cn(1+L)+4)<n\), impossible.

**Local expansion.** In any 3-connected graph \(G\) avoiding
dyadics through \(L\), let \(U\) be a proper nonempty vertex
set with \(G[U]\) of treewidth at most four. Write
\(\partial U=\{u\in U:N_G(u)\not\subseteq U\}\), the boundary
on the **inside**. Then
\[
                     |U|\le C\max(4,|\partial U|).
\]
For \(|U|\ge4\) mark this boundary, padding to four. A surviving
component missing the marks after at most two deletions would
be isolated also in the original graph, while a vertex outside
\(U\) survives. The displayed estimate follows from the labelled
bound. Smaller sets satisfy it directly.

For any hypothetical counterexample of minimum degree three,
take the induced graph \(J\) furnished by the three-connected
extraction above. If adding one edge is needed to obtain
3-connectivity, mark its endpoints in \(U\) in addition to
the internal boundary in \(J\). This gives the same estimate
with \(|\partial U|+2\) in place of \(|\partial U|\), also
for \(U=V(J)\) by padding to four marks. Indeed after at most
two deletions at least one mark survives, and any unmarked
component would remain separated after adding back the edge.
The bound refers to the extracted piece. No 3-connectivity of
an unrestricted least counterexample is assumed.

The constants are effective in the sense of a terminating
algorithm. The packing and list algorithms have not been run.
The argument leaves open a two-defect example of treewidth
four and the original question at unrestricted treewidth.
