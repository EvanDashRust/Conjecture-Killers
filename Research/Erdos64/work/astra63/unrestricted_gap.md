# Longest paths of linear size, without any degree bound

**Written theorem, 12 December 2026.** Fix \(0<\epsilon,\delta<1\).
In a [least one-defect counterexample](terminal_comparison.md)
\(H\), let \(G\) be \(H\) itself or the terminal graph after
deleting its bivalent vertex or a cubic vertex. One may also
delete any bounded number of edges. Let \(P\) be a longest
simple path **between its two prescribed ends** in \(G\), of
length \(m\ge\delta|H|\). For all sufficiently large \(m\)
there is a path with those same ends and length in
\[
                              [m-\epsilon m,m).
\]
There is no upper bound on degrees, no girth or triangle hypothesis
and no prescribed block decomposition. In particular taking out a
single edge first gives the same relative conclusion for longest
cycles through that edge, whenever their lengths are linear in
the order. All these statements concern edge counts of physical
simple paths or cycles.

The content is a uniform **local comparison**. Below is a formulation
that does not quantify over an asymptotic sequence of absolute
minima. The proof is qualitative and gives no practical numerical
threshold. It does not guarantee an exact saving to a specified
power, or that a longest path has linear size.

## Local formulation

Take finite simple dyadic-cycle-free graphs with a longest path
between its ends as above, and \(|G|\le m/\delta\).
Allow at most \(\eta m\) path sites of degree below three, and
at most \(\eta m\) exceptional components off the path. Every
other component \(W\) has at least two distinct feet (neighbors
on the path). All its sites have degree at least three and upon
deleting any site of \(W\) every remaining component of \(W\)
has an edge to the path. Keep these requirements even when feet
are endpoints of the path. They hold in the minimum application
by 2-connectivity, exempting components or sites affected by the
deletions and the possible defect.

For some \(\eta>0\), finite \(B\) and threshold \(m_0\) depending
only on \(\epsilon,\delta\), if \(m\ge m_0\), either the shorter
path exists, or one can obtain a **dyadic-free graph of minimum
degree at least two with at most one bivalent vertex** from one
nonexceptional component of order at most \(B\), by the following
local operations. Start from that component, its feet and their
incidences, omit edges or sites, make identifications or add one
apex with incident edges. We also allow the incidence parity
construction on any bipartite subgraph so obtained. It joins
two selected neighbors per used row on the opposite class,
with the possible removal of one leaf, as in the
[capacity proof](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees).
The resulting order is at most \(B+2K+1\), where
\(K=\lceil4/\epsilon\rceil\) is the bin count. Thus ordinary
one-defect minimality suffices in the application. An actual
counterexample to the original minimum-degree-three question
would follow from the second outcome by taking two copies and
identifying the bivalent vertices if needed.

If the formulation failed, take successive instances with
\(m\to\infty\), \(\eta\to0\), and the allowed size \(B\to\infty\),
without either outcome. Every comparison on components of any
**fixed** bounded size is then available eventually. In particular
we may discard components above the allowed size altogether.
Their number is \(o(m)\). Every discarded component has at most
two feet per bin by the
[geometric facts](longest_gap.md#geometry-and-the-supply-of-dyadic-lengths),
which use only the gap and longestness. We will contradict this
sequence. This also explains every use below of minimality in
the local version.

## Concentrated incidences

Use the same \(K\) path bins, and call each remaining component
or chord a connection, of cost its order plus one or one for a
chord. The total cost is \(O(m)\), by the order bound and weak
reversal of all chords between two bins. A component has a
power-length passage between feet in different bins, as in
[the apex argument](hub_gap.md#assumption-for-contradiction).
Count one as a power for chords. In each bin a connection
touches a group of one or two feet, separated by at most the
cost. All but \(o(m)\) path sites are covered.

Let \(d_i\) count connections touching site \(i\), once per
connection. Then \(\sum d_i=O(m)\). On a subsequence partition
the path sites into a set \(J\) of \(o(m)\) sites, called hubs,
and the remaining ordinary sites, so that **any** set of
\(o(m)\) ordinary sites meets only \(o(m)\) connections.
Indeed select a subsequence on which each fraction of sites of
fixed degree \(j\) has a limit \(f_j\). We have
\(\sum_j jf_j<\infty\) by the bound on partial sums. Choose an
integer threshold tending to infinity sufficiently slowly that
the normalized sum of degrees up to that threshold tends to
\(\sum_j jf_j\), by diagonal selection. Take \(J\) above the
threshold. Among ordinary sites the normalized tail above a fixed
\(t\) then tends to \(\sum_{j>t} jf_j\), proving the assertion
by first bounding the degrees by \(t\) and then letting it grow.

Ignore connections touching only hubs, as they cover no ordinary
sites. Discard those with both kinds of sites within one group.
At any fixed cost bound these touch an ordinary site within
bounded distance of a hub, so there are only \(o(m)\) by the
partition. Above cost \(L\) the count is \(O(m/L)\). This
fixed-cutoff argument will be used repeatedly: it suffices to
exclude a linear number of failures for each fixed cost bound.
Discarded connections meeting ordinary sites cost \(o(m)\)
**in count** and hence in covered sites, without any assertion
that their total cost is negligible.

In each remaining group all its sites are of the same kind.
Call a connection active if it has both ordinary groups and
hub groups. All other retained connections are ordinary.

## Extracting ordered copies

In any alleged linear family of bounded cost fix a pattern of
groups, bin names, offsets and component with its incidences by
thinning. Retain linearly many copies with their ordinary groups
separated by more than twice the cost bound in each common bin.
For example, first remove the copies touching ordinary sites of
degree above a sufficiently large fixed constant using the tail
estimate, then greedily thin. The degree bound on the retained
sites and the bounded spacing cost discard only a bounded number
of competitors per choice.

Every pair of ordinary bins in this pattern must have **opposite**
strict orders across copies. Otherwise the reversal formula would
require the sum of the two positive coordinate differences to equal
the total cost of the two passages, which is too small. Thus a
pattern with three ordinary groups cannot occur linearly often.
For a hub bin the contacts must be in weak reverse order relative
to the first ordinary bin. Each hub bin uses only \(o(m)\) actual
sites, so all but \(o(m)\) copies in this selection have only
one contact site per hub bin. Across the ordered copies the
combined tuple of hub sites changes only \(o(m)\) times by
monotonicity in each coordinate. In particular all but \(o(m)\)
copies have the same tuple as another selected copy. They
cannot contain any power-length path between distinct hubs
using the component and its incidences with ordinary feet allowed
internally but no other hub internally. Two such copies would give a simple dyadic cycle,
since their ordinary feet and interiors are disjoint. In all
these extractions the crossing formula needs only **one** path
in each of two different components at a time.

These conclusions prove that we may discard \(o(m)\) further
connections so that every ordinary connection has exactly two
groups, and each active connection has the following available
arms. For clarity, if linearly many connections lacked the
asserted property, make the preceding extraction from those
failures themselves.

* With one ordinary group, there is a power-length arm from
  one of its sites to a hub, by the apex passage and exclusion
  of a power between hubs. This includes a chord to a hub.
* With two ordinary groups, use the
  [two-moving-groups lemma](moving_feet.md). If both are single
  sites there is one power arm to a hub from each. For a double
  group there are two such arms with disjoint interiors, one
  from each of its sites. If the other group is a singleton
  we need not count any arm from that singleton.

The selected arms use interiors only in their own components.
In each **one** source bin they are pairwise internally disjoint,
since the double-group assertion holds simultaneously at its two
sites. No simultaneous choice between different source bins is
needed.

## Active and ordinary sites separate

Let \(S\) be the set of ordinary sites touched by an active
connection. For any fixed distance \(c\), only \(o(m)\) sites
in \(S\) have a site carrying an ordinary connection within
distance \(c\) in their own bin (including distance zero).

Indeed, otherwise choose linearly many witnesses of bounded cost.
Each connection has boundedly many feet, so this is possible
by the total cost estimate. Fix the central bin, one target hub
bin of the active connection, and the opposite bin of the ordinary
one. Thin the central intervals to large fixed separation as
above. Each active connection has a path from its central site
to the hub of bounded cost by connectivity, regardless of which
arms were selected for counting. Use this passage for closure.
For the ordinary connection take its power-length passage,
shifting the central socket a bounded distance if necessary.
Thin the opposite ordinary contacts to strict spacing using
the tail estimate again.

If the hub and opposite ordinary bin coincide, the two targets
per column are distinct. Their two-site sets are weakly ordered
between columns by separation, so each change between consecutive
hub sites is strict except possibly at isolated ties. More
explicitly a run of three columns with the same hub site would
force the middle ordinary target to be that hub as well. This
contradicts \(|J|=o(m)\) and monotonicity of the hub sites.
For different bins apply the
[three-rail argument with repeated closing sites](hub_gap.md#three-rails-when-the-closing-contacts-repeat).
The ordinary connections have exactly two bins, so the
[modulo-four alternatives](equal_ears.md) apply to them,
including the exceptional edge case. Closing passages can have
any common bounded length \(s\), fixed by thinning, since the
correction gcd in that argument divides two and hence \(2s\).
This proves the
separation. Consequently \(S\) consists of only \(o(m)\)
intervals in the bins: any boundary not at an uncovered or hub
site gives such a witness at distance one.

## Counting on the active part

Write \(M\) for the number of counted arms in all ordinary
groups, counting active connections only. Then
\[
                            2M\le |S|+o(m).
\]
To prove this, first restrict to cost at most a fixed \(L\).
Partition each bin into consecutive windows of fixed length
\(n\), with at most one shorter final window. In each window
the arms to any particular hub bin all go to a single hub site,
apart from \(o(m)\) exceptional windows. Otherwise select
linearly many sufficiently separated exceptional windows in a
common source bin with two distinct target sites in the same
hub bin. Across windows these sets are weakly ordered by the
crossing formula, since any two chosen arms in distinct windows
come from different connections once spacing exceeds the cost
bound. Two distinct sites per set require linearly many hub
sites, impossible. Windows meeting the boundary of \(S\) can
also be dropped. All dropped windows together touch \(o(m)\)
ordinary source sites at fixed \(n,L\), and hence account for
only \(o(m)\) arms by the degree tail assertion.

Within any remaining full window in \(S\) the arms have
disjoint interiors, avoid path sites internally and end at
at most \(K\) hub sites. Apply the
[fixed-site placement bound](hub_gap.md#a-capacity-bound-for-a-fixed-number-of-outside-sites)
to get twice the number of arms at most \(n+O_K(L^3)\).
This bound counts arms, including two from one component with
disjoint interiors, and permits repeated sources. In the
coincidence argument disjoint position intervals use different
arms and hence disjoint interiors. Summing, then sending \(n\)
to infinity for fixed \(L\) and finally \(L\) to infinity,
gives the estimate. Only \(O(m/L)\) arms were above the cutoff.

Every active connection offers at least half as many counted
arms as ordinary feet. The inequality is strict except for a
single ordinary group of two feet. Since all sites of \(S\)
are covered, it follows that only \(o(m)\) active connections
can be of any other kind. The total multiplicity in excess of
one at ordinary sites of \(S\) is also \(o(m)\).
If \(|S|\) were linear, after removing exceptional kinds and
repeated endpoints we would have linearly many disjoint pairs
of ordinary sites covering \(S\) up to \(o(m)\) omissions.

Their intervals are disjoint or nested, since interlacing
equal-length replacements would lengthen the path. Apart from
\(o(m)\) pairs their intervals are wholly in \(S\), by its
boundary count for any fixed cost bound followed by the total
cost estimate. Discard the others. Each minimal interval now
contains at least two unmatched sites of \(S\) since its length
is at least three. Thus there are only \(o(m)\) minimal
intervals. At fixed length bound there are only boundedly many
ancestors per minimal interval, and the total lengths are
\(O(m)\). As in the fixed-site proof this excludes linearly
many pairs. Therefore \(|S|=o(m)\).

## Conclusion

Discard the active part. The remaining ordinary connections
cover all but \(o(m)\) sites, and each meets exactly two bins.
Apply the [two-bin argument](hub_gap.md) starting with this
family. Its contradiction needs coverage up to \(o(m)\)
sites, the cost bound, the crossing formula and the local
comparisons for the retained components. None of the ignored
hub-only connections is needed. This proves the theorem.

There is no assumption that the longest terminal paths of a
least obstruction must have linear size. Even in that range
the result leaves the exact length \(D-2\) open.
