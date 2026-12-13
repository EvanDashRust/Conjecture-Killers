# Sublinear connecting forests after arbitrary small deletions

A dyadic is a power of two at least four. Graphs are simple
and undirected. Paths and cycles are simple, measured in
physical edges. We give a sequence theorem so that all
comparisons, including their uniformity, are explicit.

**Theorem.** Let \(G\) range over finite **2-connected**
dyadic-free graphs of orders \(n\to\infty\), with \(o(n)\)
bivalent vertices. Assume for each fixed \(B\), eventually,

* no nonempty dyadic-free graph of order at most \(B\),
  having minimum degree at least two with at most one
  bivalent, becomes a subgraph of \(G\) on deleting at most
  two vertices, and
* every 2-connected subgraph of order at most \(B\) with
  exactly two contacts and degrees at least three away
  from them passes the [path test](rank_packing.md) between
  the contacts. A contact has an incident edge outside
  the subgraph. Thus with extremes \(d,b\) of the path
  lengths we require \(b\ge 2d+2\) and gcd one of the
  differences.

For **any** \(o(n)\) deleted vertices \(D\), prescribe
any \(o(n)\) terminals in \(G-D\). In each component
containing terminals take a tree of minimum order
connecting its terminals. The total order of this
forest is \(o(n)\). In particular the sum of component
diameters after the deletion is \(o(n)\).

The statement permits unbounded degrees and arbitrarily
many separating pairs. In particular the diameter of a
sufficiently large graph attaining
[one-defect minimum order](terminal_comparison.md) is
less than any prescribed positive fraction of its order.
Here as always the threshold depends on the fraction.
The order formulation uses the computer-assisted
[comparison for the path test](two_link_sites.md#the-density-bound-on-each-cycle),
since a bounded failure yields a bounded one-defect graph.
The proof with explicit local tests does not require that
calculation.

## The only possible limit along a large forest

Suppose such a forest \(T\) has order at least \(\delta n\)
for fixed \(\delta>0\). The next argument also applies to
any second choice of the terminals and deletion set.
Use the [minimum forest argument](compact_spine.md#connecting-terminals-off-a-small-deletion)
on the physical graph \(G-D\). We recall the transfer
in this setting.

Orient the forest segments between all terminals and sites
of tree degree different from two. Their ends have total
tree degree \(o(n)\), since all leaves are terminals.
At a uniform forest site every fixed distance along the
segment to either end is eventually exceeded in probability.
Two sites at tree distance greater than \(4r\) from the
ends of their respective segments and at graph distance at
most \(2r\) must lie on the same segment within \(2r\)
steps. Otherwise join them by the shortcut, removing the
first \(2r+1\) edges toward the second on their tree path.
No branch or terminal is lost and the tree can be shortened.
Thus each radius-\(r\) ball has at most \(2r+1\) such deep
sites. Double counting gives tightness of the ball laws
at deep roots and avoidance in every fixed neighborhood of
any \(o(n)\) sites, including the bivalents.

Mark neighbors of \(D\). Use the [packing test](hub_progressions.md#marks-in-distance-layers)
for each fixed power including two. It applies since the
entire physical graph is dyadic-free. It costs \(o(n)\)
sites at each fixed power. The limit therefore has minimum
degree three counting the Boolean marks and is dyadic-free
even with all marks joined to one fresh vertex. Every fixed
finite comparison in the first hypothesis transfers from
the original graphs, as each finite pattern in the component
can be tested in a finite ball. In particular the tests with
one new or existing common vertex hold.

In a subsequential limit the forest is a single oriented
geodesic double ray in the component of the root, and the
law is stationary along it, by the deep-site bound and
negligible ends. The [allocation and level argument](compact_spine.md#connecting-terminals-off-a-small-deletion)
uses only these facts and the forest order bound. Namely
nearest-ray allocation has expected load at most \(1/\delta\)
by transfer with finite truncations. With ray sites \(p_j\)
use levels \(\min_j(j+d(v,p_j))\). The load transfers by
stationarity, giving finite expected level order, and the
levels on the ray are precisely its indices. Edges skip
no level. The [stationary strip argument](cycle_escapes.md#a-region-of-linear-diameter)
gives two ends by recurrence of bounded connected hulls
of the finite level sections. Bias by level order and
root uniformly there for a unimodular law. The expected
degree is finite by the hereditary linear edge bound on
three levels. These changes preserve almost sure
root-independent assertions.

The [marked exclusion](unique_block.md) gives no marks
since a marked component would be one-ended. It uses
only the unimodular law, finite expected degree, the
apex and the finite comparisons for this part.
In the unmarked case there is no finite nonempty side
behind a cut vertex, since that side and the vertex
would give a one-defect witness after pruning a possible
leaf. The two-end argument in the same reference gives
either a single infinite 2-connected block or a double
chain of finite blocks and bridges. Indeed the unmarked
host end-count argument there is unnecessary since we
already have two ends. The infinite block is impossible
by [the unbounded-cost strip theorem](spacing_mean.md).

Thus almost surely the limit is a **double chain of
finite blocks**. Each nonbridge block has precisely two
contacts and full degrees elsewhere. No two bridges are
consecutive. The distinguished double ray is longitudinal
by its levels, so it traverses every block of this chain.

## Extracting whole stretches of the chain

From any forest as above of linear order, after subselection
one can extract \(o(n)\) mutually vertex-disjoint subgraphs,
called stretches here. Each is a finite chain of nonbridge
blocks connected by single bridges or shared ports. Take
at least two nonbridge blocks per stretch. Its two end
ports are the only contacts in \(G\). Nonport sites in
each block have full degrees at least three and its two
ports are contacts in \(G\). Its intersection with the
forest is exactly one passage on an unbranched segment.
Except for \(o(n)\) edges, the whole forest is covered by
these passages. In addition, writing \(w(B)\) for the
total number of forest edges in selected nonbridge blocks
of order greater than \(B\),
\[
                     \lim_{B\to\infty}\limsup_n w(B)/n=0 .
                                                               \tag{1}
\]

Here are details ensuring simultaneous coverage. For a fixed
large \(t\) consider \(t\) consecutive sites of the oriented
limiting double ray. With probability tending to one as
\(t\to\infty\) this interval contains a passage as above
leaving at most \(2\lceil\sqrt t\rceil\) of its edges
uncovered. Indeed in the first and last \(\lceil\sqrt t\rceil\)
sites there are with high probability several complete blocks,
by stationarity and almost sure finiteness of blocks. Start
at the entrance to a complete nonbridge block in the first
part and finish at the exit of one in the last. For each
fixed \(t\), imposing a sufficiently large finite bound
\(H(t)\) on total stretch order costs at most \(1/t\)
additional probability. Take these bounds increasing.
Existence is a finite ball test including all required
incidences, forest intersections and absence of marks
on the stretch. Thus the certified contacts and full
degrees hold in the original \(G\).

Let \(t\) tend to infinity sufficiently slowly that the
fraction of forest sites failing this test as starting
sites is \(o(1)\), including sites with insufficient
remaining segment, and \(t\) times the number of segments
is \(o(n)\). Partition each segment interior into disjoint
groups of \(t\) sites, discarding partial groups at the ends.
Use a uniform offset modulo \(t\) so that the expected
number of failed full groups is \(o(n/t)\). Fix offsets
achieving this bound. Keeping one certified stretch per
successful group loses only \(o(n)\) forest edges, including
edges across groups and the discarded ends of passages.
The stretches cannot overlap off the forest. From any
shared site off it take a path in one stretch to its first
forest site. This path cannot leave the other stretch
until reaching a site of the forest, since its two ports
are forest sites. That first hit would be in both groups,
impossible.

To get (1) include in the diagonal choice the tests for
membership in a 2-connected subgraph of order between
\(B+1\) and \(H(t)\) for each integer \(B\le t\), with
error at most \(1/t\) in the corresponding probabilities.
Each such test is local at fixed parameters. In the
limiting chain the probability is at most that of
membership in some block of order above \(B\), tending
to zero by local finiteness and finite blocks. Count
each forest edge of a large selected block by its tail
on the oriented segment. Tails are distinct and pass
the test, proving (1).

## The second forest

Call a family of disjoint stretches **linear** here if
their chosen passages have linear total length. We show
that no linear family with \(o(n)\) members and (1) can
exist, even if the specified passages do not come from
a forest. In that formulation (1) counts the edges on
the passages. Thus the argument also applies to a
collection found by other means.

Choose one internal articulation separating the poles in
each stretch of such a first family. Delete just these
\(o(n)\) vertices and take a minimum connecting forest
as before on the set of all end ports. This second forest
misses every stretch except its end ports. Indeed any
remaining part accessible from outside a stretch has just
one attachment to the exterior, contains no interior
terminal and is useless in a minimum tree.

If the second forest is sublinear retain it as it stands.
Otherwise pass to a linear subsequence and extract stretches
in this forest by the same argument. The extracted passages
avoid all terminals, requiring this in the finite test since
they are absent in the forest limit. The new stretches also
miss the first ones off the forest. They avoid the deleted
articulations, and every route from the forest into a first
stretch must meet one of the end ports. The two families
together still satisfy (1).

Form a physical subgraph \(H\) consisting of the paths
specified by the first family and the entire second forest.
Thus the rank of \(H\), adding ranks over components, is
at most the number of first stretches, hence \(o(n)\).
Every edge of a first path lies on a cycle in \(H\). To see
this, in \(G\) there is a path between the end ports of
each first stretch outside its interior. Otherwise deletion
of its chosen articulation separates them. Such an exterior
path visits any other first stretch only by a complete
passage, since the interiors are private. Replace these
passages by the chosen paths and connect the remaining
port pairs in the second forest. This gives an exterior
walk in \(H\), hence an exterior simple path. Thus the
claim holds.

## Physical counting

The first family has at least \(\gamma n\) nonbridge
blocks of some fixed bounded order, for some \(\gamma>0\).
Indeed the bridges between blocks are fewer than the blocks
and each passage in a block has positive length. At least
half the first passage length is therefore spent in blocks.
Use (1) and then the fixed order bound.

Choose a uniform even edge set of \(H\) and decompose into
edge-disjoint simple cycles. There are at most \(o(n)\)
such cycles since they are independent in the cycle space.
All first paths are used with probability one half by
toggling a cycle through any edge of the path. In detail,
each individual path has this probability, since its
internal sites have degree two in \(H\). Thus there is
a choice using at least \(\gamma n/2\) of the indicated
blocks. Both first and second stretches are traversed
whole whenever used. No cycle can leave the passage of
a stretch at an internal site in \(H\).

Increase the fixed order bound to \(B\) so that the total
passage length in larger blocks from either family is less
than \(\gamma n/16\) for all sufficiently large indices.
In a selected cycle let \(j\) count traversed blocks of
order at most \(B\) and let \(z\) count all edges of the
cycle outside these blocks. All these \(j\) blocks pass
the path test. Their complete alternative passages can
be used independently without any other intersections,
by the full incidence and disjointness conditions.
Consequently by the
[physical interval count](rank_packing.md#branching-and-physical-parity)
\[
                            z\ge 2j-4B^3 .
\]
Indeed the maximum total minus twice the minimum is
at least \(2j-z\), and for \(j\ge2B^2\) the
[sumset lemma](menu_switches.md#an-interval-from-independently-varied-turns)
loses at most \(2B^3\) integers in total width from the
ends. A larger surplus would force a dyadic in the
retained interval. For smaller \(j\) the inequality
is automatic.

But \(J=\sum j\ge\gamma n/2\). Bridges inside all used
stretches number at most \(J+\gamma n/16\), since there
is at most one between successive blocks and every larger
block costs at least one passage edge. The outside edges
also include at most \(\gamma n/16\) edges in larger blocks
and \(o(n)\) other edges from the second forest. Hence
\[
          2J-o(n)\le\sum z\le J+\gamma n/8+o(n),
\]
a contradiction. This excludes such families and proves
the forest assertion.

For the diameter sum it suffices to take a diametral
pair in each nontrivial component. There are \(o(n)\)
components altogether. Otherwise linearly many have
bounded order, say at most \(s\). Choose one avoiding
all bivalents and the interiors of the maximal hub path
packings at powers through \(s+1\), including two. There
are at least two distinct deleted neighbors since \(G\)
is 2-connected and the component is bounded in a growing
graph. No site has two deleted neighbors by the packing
at two. Joining the affected sites to one new apex gives
minimum degree three except possibly a bivalent at the
apex. The packing test excludes every possible dyadic,
contrary to the first comparison. This completes the proof.
