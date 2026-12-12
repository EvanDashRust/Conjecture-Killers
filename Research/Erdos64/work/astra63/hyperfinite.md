# Fragmentation with only one-defect comparisons

Graphs here are finite, simple and undirected. Cycles are
physical simple cycles. Use [family 3](vertex_rank.md).
On a connected subgraph \(S\), choose any subset of its
sites having neighbors outside \(S\), and add an edge
from each chosen site to a common vertex, new or already
in \(S\), keeping the result simple. We allow no change.
A successful comparison gives a dyadic-free graph with
minimum degree at least two and at most one bivalent,
hence would give a full counterexample to Erdős 64
by joining two copies at a sole bivalent if needed.

**Theorem.** Given \(\eta>0\), there are \(a>0\)
and \(b<\infty\) such that in every nonempty dyadic-free
graph on \(n\) vertices with at most \(an\) sites of
degree below three, at least one conclusion holds.

1. At most \(\eta n\) vertex deletions leave components
   of order at most \(b\).
2. At least \(an\) vertex-disjoint connected subgraphs
   of order at most \(b\) give successful comparisons.
   Disjointness is required only of the original subgraphs.

No degree bound or connectivity is assumed. The previous
[fragmentation argument](../shore_push/UnrestrictedSmallSeparators.md)
had an alternative allowing a donor with **two** bivalents,
which would not immediately refute Erdős 64. In particular
at the one-defect minimum \(N\), for \(N\) sufficiently large
in terms of \(\eta\), the first alternative holds. A tree
decomposition has bags of size at most \(\eta N+b\), by
using the deleted set together with each single remaining
component. This still allows unbounded width.

We prove a sequence form. Assume \(n\to\infty\), with
\(o(n)\) sites below degree three and sets of \(o(n)\)
sites meeting every successful comparison up to an order
tending to infinity. On any subsequence with convergent
degree frequencies one can start with **any** prescribed
\(o(n)\) vertices and enlarge them to a set \(Y\) still of
order \(o(n)\) by including all vertices above a slowly
growing degree threshold. After deleting \(Y\) the sequence
is edge-hyperfinite. For each \(\epsilon>0\) deleting
at most \(\epsilon n\) more edges suffices for a uniform
component order bound.

For the theorem, if false take \(b=i,\ a=i^{-3}\).
A maximal packing gives the required small hitting set
and \(n>i\). The sequence form with \(\epsilon<\eta/2\)
suffices, choosing one endpoint of each further deleted edge.

## Uniform rooting off the deleted vertices

Use [the marked limit construction](apex_limit.md#choosing-the-thresholds)
and [the comparison transfer](vertex_rank.md#the-reduction-to-an-infinite-core).
Take the threshold for the convergent degree frequencies.
It suffices that every subsequence has a further subsequence
with the asserted edge-hyperfiniteness. Otherwise at some
fixed edge budget one can pass to a subsequence on which
the minimum achievable largest component order diverges.
Pass further for local convergence after deleting the same
chosen sets.

The construction applies without any ambient connectivity.
The hereditary linear edge bound gives tight degrees.
For a chosen convergent degree distribution, the diagonal
threshold ensures uniform integrability off \(Y\). Mark
neighbors of the deleted set. At each fixed power \(d\ge2\)
a maximal packing of paths of length \(d\) between distinct
deleted sites with disjoint retained interiors covers
\(o(n)\) interior vertices by the same linear edge bound
on the link graph. Paths returning to the same deleted site
of dyadic length are already impossible. Thus in the local
limit the Boolean marks count all lost incidences, at most
one per site. Joining all marks to just one fresh apex
preserves dyadic exclusion. The marked limit has minimum
degree at least three counting marks. It is unimodular,
locally finite, with finite expected degree. All the local
comparisons hold since the fixed-radius neighborhoods of the
surviving hitting set have size \(o(n)\).

On the event that marks occur anywhere in the component
of the root, [the marked part of the block proof](unique_block.md)
applies. No 2-connectivity of the original graph was used
there, only the limit hypotheses just established.
Consequently there is exactly one infinite block, with
one end and only finite groups attached to its sites.
[The one-escape argument](one_end_marks.md#exhaustion-by-invariant-sets-with-finite-components)
therefore gives increasing invariant measurable subsets
of these components inducing only finite components and
exhausting them. This step includes the zero-change case.

## Transferring the marked exhaustion

In a locally converging sequence with uniformly integrable
degrees, suppose an invariant measurable subset of the
limiting vertices induces components of order at most
\(M\). It can be approximated arbitrarily well in rooted
probability by a fixed finite-ball test. Indeed the algebra
of such tests generates the measurable sets of rooted
marked graphs, and the approximable sets form a monotone
class. If the test disagrees at the root with probability
at most \(t\), the probability of any disagreement within
fixed distance \(M\) tends to zero with \(t\). To see
this, restrict the radius-\(2M\) ball at the root to
order at most \(K\). Send a unit from each such affected
root to one error within distance \(M\), splitting ties.
Each recipient receives at most \(K\), since all senders
are in the radius-\(2M\) ball of any one of them.
The omitted tail tends to zero as \(K\to\infty\).

Discard from the positive test set all sites of components
larger than \(M\) in its induced subgraph. This is another
finite-ball test, and in the limit disagreement is bounded
by the probability just estimated. It enforces the size
bound also in the finite graphs. Apply this to the marked
exhaustion, truncating the finite components in each stage
at a sufficiently large bound before approximation. We get
finite tests \(P_j\), each enforcing a fixed size bound,
converging in rooted probability to the event \(E\) of
marks somewhere in the component.

The root probability of a crossing edge at the root for
the cut defined by \(P_j\) tends to zero in the limit
as \(j\to\infty\). Indeed \(E\) is constant on components,
and the radius-one error bound applies. The expected number
of such edges at the root tends to zero by integrability.
For fixed \(j\) this expectation transfers to the finite
graphs by uniform integrability and truncation.

## The unmarked portion

In the remaining finite graphs \(F=G-Y\), take \(U\)
to consist of sites at distance greater than \(h\) from
the marks, with \(h\to\infty\) sufficiently slowly. As in
[the unmarked argument](unique_block.md#proof), the
fraction of sites tends to \(\Pr(E^c)\), and only
\(o(n)\) sites of \(U\) touch its exterior in \(G\).
For any fixed \(j\), the symmetric difference of \(U\)
and the complement of \(P_j\) in \(F\) has limiting
fraction \(\Pr(P_j\triangle E)\). Indeed the fixed-radius
no-mark events decrease to \(E^c\). A single diagonal
choice of \(h\) works for all the countably many tests.

If \(\Pr(E^c)>0\), the induced sequence on \(U\) is
edge-hyperfinite by the following modification of
[the splitting proof](integrable_ends.md#splitting-and-counting-contacts-in-blocks).
Degrees are uniformly integrable there and the
exceptional sites are negligible. The only use of
ambient 2-connectivity in that proof was to ensure
that a direction from a large block center through a
nonprivate corner contains a damaged site.

Add to the initial damage in \(U\) all sites of the
hitting set there. This costs \(o(n)\). Use the same
fixed \(M\) for large blocks as in that proof, so
eventually every comparison of order below \(M\)
meets the hitting set.

At any nonprivate corner \(v\) of a large block
in a final part suppose its direction in the incidence
tree contains no damage. Then all vertices beyond \(v\)
have their original degrees, at least three. Follow
the ordinary block-cut tree away from the block to a
leaf, counting bridges as blocks. The leaf cannot be
a bridge by the degrees. The leaf block has minimum
degree two and at most one bivalent, at the attachment.
If large, this contradicts the same physical expander
theorem used in the splitting proof, since its cut
profile is inherited and \(\epsilon_0 M\ge4\) for the
absolute bivalent tolerance \(\epsilon_0\) there.
If small, the entire leaf block, including its attachment
which could be \(v\), is a successful comparison using
no new edges, contrary to absence of damage.
Thus the required incidence count holds. The rest of
the splitting proof applies with the extra \(o(n)\)
damage. If \(\Pr(E^c)=0\), simply delete all edges in
\(U\) at negligible cost.

Finally choose \(j\) large. Cut the edges crossing
\(P_j\), all edges incident with sites outside both
\(U\) and \(P_j\), and the hyperfinite cuts inside
\(U\). The first two costs can be made smaller than
\(\epsilon n/3\) each for all sufficiently large
indices, by the probability estimates and uniform
integrability. Use the same budget in \(U\). Every
surviving component now has bounded order, inside
\(P_j\), inside \(U\), or isolated. This proves
the sequence form and the theorem.
