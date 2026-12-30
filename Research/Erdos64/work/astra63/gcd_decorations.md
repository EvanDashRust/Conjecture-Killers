# Large congruence moduli force linearly many long decorations

30 December 2026 UTC. Written extension of
[the exact passage test](exact_decorations.md) using the
[selected variable tree](large_gcd_service.md#the-selected-tree).
This argument concerns actual decorations at bivalents. No mark
on an alternative is counted at both its ends.

## Claim

Use the same hypotheses as in the exact passage test except that
the terminal lengths need only agree modulo an integer \(g\ge1\).
They have maximum t. In particular **both ordinary leads** on
every private decoration are allowed. Put \(r=\min(g,t)\).

For sufficiently large r there are at least \(ct\) original
decorations each containing a cycle of length
\[
                              \ge c r/\log(2r)
\]
avoiding both terminals, where \(c>0\) is absolute. Thus all the
cycles are off the bare piece, miss the common apex and are mutually
vertex-disjoint. Independently, at least \(ct\) original decorations
have actual terminal maximum at least \(cr\). The two counts need
not pick the same occurrences.

The exact case is already proved, so assume that the terminal
lengths vary. Then \(t\ge g+1\), hence \(r=g\).

## 1. Long discarded alternatives

Take a maximizing passage P. Use the same reduced decomposition and
the terms *variable* and *exact* as in
[power service](large_gcd_service.md). Congruence is inherited by
all subpieces, since any passage through one can be extended through
its parents. A selected passage in any traversed subpiece maximizes
its length. The sum of numbers of traversed skeleton links over
the rigid nodes is at most \(41t/g\), by
[the link count](large_gcd_service.md#how-many-links-can-one-rigid-passage-use).
We will keep both endpoints of each of these links as possible cuts.
In particular at most \(82t/g\) positions are needed for this.

Every parallel occurrence has just two alternatives and one incidence
per pole in each alternative, by the same pole test. Fix
\(\epsilon=1/1000\). At a traversed **variable** parallel occurrence
call it large on the unused side if the maximum of that alternative
is at least \(\epsilon g\).

Inside each such unused alternative there is an **exact** subpiece
of length at least \(\epsilon g\). Use the whole alternative if
exact. Otherwise descend to any deepest variable occurrence inside
it. This is not a series node because its children all have constant
passage length. In parallel, its longest child has length at least
g since two lengths differ by a nonzero multiple of g. In a rigid
occurrence take a link internal to a band. Such a link exists, and
its weight w satisfies \(g\mid 2w\) by
[the band identity](two_differences.md). Its child is exact of
length at least \(g/2\).

If there are at least \(t/g\) such traversed parallel occurrences,
use the exact passage result in these exact subpieces. All their
interiors are disjoint, since further selected decisions are in
the traversed alternative and not the unused one. An interior
bivalent there is an original bivalent and keeps its decoration.
Use only interior decorations. The exact result therefore gives
both claims after reducing c, by summing the lengths, and the
price and cycle thresholds follow by monotonicity.

## 2. Clusters of the other parallel poles

We may now cut P at all poles of parallel occurrences large on the
unused side at a cost below \(2t/g\) positions. Consider every
remaining traversed variable parallel occurrence. Its interval on
P has length
\[
                   l=kg+b,\qquad k\ge1,\quad 0<b<\epsilon g ,
\]
since the unused maximum b is strictly below \(\epsilon g\) and
congruent to the selected length, which is at least g. These
intervals are laminar in edges.

For each k take the inclusion-maximal intervals for this k. The
family over all k contains at most \(4t/g\) intervals. In fact
a leaf of this inclusion forest pays at least g edges. A node
having just one child pays at least \((1-\epsilon)g\) extra
edges, since the child's k is strictly smaller. All the paid edge
sets are disjoint. There are at most as many branching nodes as
leaves. This proves the bound without summing one cost per k.

Each original interval is contained in a representative interval
of its own k with length differing by less than \(\epsilon g\).
Its ends are within \(\epsilon g\) of the corresponding ends.
Group these left ends at each representative and likewise the
right ends. Each group covers an interval of length at most
\(\epsilon g\) on P. Cut at the first and last **actual** end in
each group, and ignore the edges of P strictly between these cut
positions, meaning all the edges of that subpath. The number of
such positions is at most \(16t/g\), and the total ignored length,
even with multiplicity, is at most \(8\epsilon t\). Singletons
cost a cut but no omitted length. Keep also the cuts from §1 and
both terminal ends of P.

## 3. Whole exact passages on the retained runs

Every interval between successive cuts not ignored is a series
of full exact subpieces with their original interior stars. To
see this in detail, descend through all traversed variable nodes,
stopping at the first exact children, including individual edges.
These exact occurrences partition P in edges, since the children
traversed in a series or rigid node partition its passage, and
at a parallel node its one traversed child gives the passage.
Keep their **full** expansions even when P traverses just one
of their own internal choices. Each cut just used is a boundary
between such occurrences or an endpoint of P, since a variable
node cannot descend from an exact occurrence. Thus no exact
piece has been cut in its interior.

Consecutive exact occurrences on a retained run are joined at
the actual shared site. Nonconsecutive ones have no common
site because their interiors are private and P is simple.
At an internal joint of the run no unretained incidence can
come from a traversed variable series node, which omits no
child. Any incidence in an unused child of a traversed variable
node would meet P at a variable parallel pole or a variable rigid
skeleton site. Each such site is a cut or is strictly inside an
ignored interval. Consequently every bivalent internal to the
series, whether in a child or at a joint, is an original bivalent
with its original decoration. The series is a valid through piece
upon adding its pole edge, or a single edge. Its common length is
the length of the retained run.

There are at most \(102t/g\) runs, allowing endpoints, and they
cover at least \((1-8\epsilon)t\) edges. Discard the runs with
fewer than \(g/1000\) edges. More than half of t remains in runs
of lengths at least \(g/1000\). Apply the exact passage result
separately. Their interiors and all decorations counted there
are disjoint off the apex, proving both claims.

The argument is a finite implication with unevaluated constants.
For instance an upper bound B on every actual decorative maximum
now gives \(r=O(1+B)\). This does not force \(g\le2\), nor
exclude a bank of unrestricted two-lead decorations.
