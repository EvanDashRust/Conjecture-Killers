# Fixed residues near a long path

Fix positive integers \(q,t\) and \(0<\delta,\epsilon<1\).
Consider a [least one-defect obstruction](terminal_comparison.md#exact-reduction)
\(H\) to Erdős #64, and a subgraph \(G\) in which all but a
bounded number of vertices have degree at least three. For **any**
simple path \(P\) in \(G\) of length \(m\ge\delta |H|\), for
sufficiently large \(m\) there are \(t\) **distinct** lengths of
simple paths in \(G\) with the same ends, all congruent to \(m\)
modulo \(q\), either all in
\[
                  [m-\epsilon m,m)
       \qquad\text{or all in}\qquad
                  (m,m+\epsilon m].
\]
In particular at a longest path in any specified residue class
one gets the shorter alternative. Deleting a prescribed edge and
using paths between its ends gives the corresponding assertion for
cycles through that edge, with the shift of one in the residue.

This extends the [parity argument](parity_gap.md). It controls
isolated lengths in the middle of the spectrum. It does not exclude
a large gap between two clusters, guarantee a length near a
particular target, or ensure that a terminal path occupies a fixed
fraction of the order.

## Local statement

There are constants \(\eta>0,B,m_0\) depending only on the four
parameters, with the following alternative. Take any finite simple
dyadic-cycle-free \(G\) with \(|G|\le m/\delta\), at most
\(\eta m\) vertices of degree below three, and the indicated
path \(P\) of length \(m\ge m_0\). Either the path conclusion
holds or a **dyadic-free graph of minimum degree at least two
with at most one bivalent vertex** can be obtained by a bounded
comparison. The comparison starts with at most \(B\) vertices
of \(G\) and their edges. It uses the operations in the
[unrestricted comparison](unrestricted_gap.md#local-formulation),
namely omissions, identifications, adjoining one apex with
incident edges, and the cited incidence parity construction.
The resulting order is at most \(B+1\). This suffices for
the minimum application since \(m\to\infty\) forces \(|H|\to\infty\).
The low-degree allowance here counts vertices anywhere in \(G\).

Suppose the local statement fails. Work along a sequence with
\(m\to\infty\), allowed comparison size tending to infinity and
only \(o(m)\) low-degree vertices, with neither alternative.
All comparisons on boundedly many vertices are thus available
eventually. Write \(P=v_0\ldots v_m\), and call a decrease in
length a positive saving. Start with
\(K=\lceil4/\epsilon\rceil\) consecutive bins of nearly equal
sizes, each of diameter at most \(\epsilon m/3\) for large \(m\).
All subsequent refinements have boundedly many bins. No lower
bound on the size of a bin will be needed.

## A packing obstruction

We use three kinds of operations below. Each operation has a
support interval in each of at most three bins. It omits edges
inside those intervals and adds up to three passages whose
interiors are off \(P\). Its saving is the
total omitted length minus the total added length. For
operations supported in the same fixed bins, suppose that
the closed intervals on each bin are disjoint between operations,
and the added paths all have disjoint interiors. Suppose also
that **any even-sized subfamily** can be performed together,
giving one simple path with the original ends and with additive
savings. The number of such operations with nonzero saving is
bounded by an integer \(R\ge1\) depending only on the parameters.

Indeed in these applications the total added length is at most
\(m/\delta+3(m+1)\), since interiors are disjoint and each
operation uses at most three paths. Here we count only operations
with at least one interval in a common bin, so there are at most
\(m+1\) operations. Discard those with added length greater
than \(\epsilon m/(2qt)\), losing only boundedly many. From
sufficiently many remaining nonzero savings take \(2qt\) of one
sign and one residue modulo \(q\). Use successively the first
\(2q,4q,\ldots,2qt\). The resulting changes are divisible by
\(q\) and strictly monotone. A decrease is at most the sum of
three bin diameters, and an increase at most \(\epsilon m\) by
the cutoff. This contradicts failure of the length conclusion.

## Exposing boundedly many exterior vertices

A connected set off \(P\) touches a foot when it has a neighbor
there. Put \(k=R+1\) and \(d=3k\). For one initial bin there
cannot be \(k\) vertex-disjoint connected sets off \(P\) each
touching \(d\) distinct feet in this bin. To see this, select
the set with earliest third foot, keeping its first three feet,
and drop that set and the prefix of the bin through its third
foot. Each remaining set lost at most three distinct feet.
Continue to get \(k\) triples with disjoint closed spans. For
each triple, take a tree in its set and attach the three feet as
leaves. The three leaf distances cannot all equal the corresponding
path distances, since the middle leaf lies off the tree path
between the other two. Replace the interval between a disagreeing
pair by its tree passage. These replacements can be made in any
subfamily, contradicting the packing obstruction.

For each initial bin separately, add to \(G-P\) a formal leaf
for every incidence with a foot in the bin, labelled by that
foot. Take a forest, as a subgraph of this augmented graph,
maximizing the number of leaves subject to the following rules.

* Every tree has maximum degree at most \(d\) and at least
  \(d\) leaves, all formal leaves.
* The leaf labels are distinct within each tree.

The total number of leaves is bounded. Root each tree at
a nonleaf and count the original leaves as marks. Repeatedly
remove a deepest rooted subtree with at least \(d\) remaining
marks. Each removal takes at most \(d(d-1)\) marks by the
degree bound and the choice of depth. After stripping formal
leaves, these removed subtrees give disjoint connected sets
as in the preceding paragraph. Thus fewer than \(k\) removals
are possible in all, there are fewer than \(k\) trees, and
each tree has fewer than \(d\) leftover marks.

Delete the forest's branch vertices of degree at least three
from \(G-P\), and set aside its used labels in this bin. Both
sets are bounded by the leaf bound. Each remaining component
touches fewer than \(d\) distinct feet outside the set-aside
labels. Otherwise, if it misses the forest entirely, a minimal
tree spanning \(d\) new, differently labelled leaves in that
component could be added. Such a tree has maximum degree at
most its number of leaves. If the component meets the forest,
join an unused-label leaf to the first forest vertex encountered
on a path in this component. That vertex has forest degree two,
so this adds a leaf without violating the rules. Both cases
contradict maximality.

Let \(Z\) be the union of the bounded sets of branch vertices
over all initial bins. Use each vertex of \(Z\) as a separate
singleton bin and an additional hub. The new exterior components
are those of \(G-(V(P)\cup Z)\). Each has a bounded number of
distinct feet in each initial bin, even counting the set-aside
labels, since further deletions can only split components. A
passage runs between distinct feet with interior in one new
component. A chord or an edge between \(P\) and \(Z\) is
also a passage, regarded as its own connection. Edges within
\(Z\) are unnecessary.

## Refinement within one bin

In each initial path bin consider all closed intervals admitting
a nonzero-saving replacement by a simple path with the same
ends using the original interval and at most two passages,
each with both ends in this interval and no interior in \(Z\).
In any disjoint family,
a given supporting connection can occur only boundedly often,
by the foot bound just proved. Greedily thinning to disjoint
supports therefore retains at least a fixed positive fraction.
The replacements can then be made in any subfamily. The packing
obstruction bounds the disjoint family, so the interval greedy
algorithm gives boundedly many sites meeting every such interval.
Split at those sites, giving each its own singleton bin.

Within any resulting bin every passage equals its span, and
no two interlacing equal-length replacements with disjoint
interiors are possible. Indeed for \(a<b<c<d'\) the passages
\(a,c\) and \(b,d'\) together with the segment from \(c\)
back to \(b\) gain \(2(c-b)>0\). Thus no chord is internal
to a bin, and each component touches at most two feet per bin
by the tree argument. These conclusions persist on refinement.

## Refinement on two bins

On two distinct path bins from the preceding step, use the
orders inherited from \(P\). For two passages of lengths \(p,p'\)
between the bins with distinct feet on each side and disjoint
interiors, call the pair increasing or decreasing according to
the order of its ends. Either passage may belong to the same
component as the other. With coordinate gaps \(u,v>0\), call
the pair a violation if
\[
                             u+v-p-p'\ne0.
\]
Consider all unions of one closed interval per bin whose
rectangle contains both an increasing violation and a decreasing
violation. We show that the disjoint packing number of these
unions is bounded.

Otherwise, in an arbitrarily large disjoint family select two
witnessing pairs per rectangle. Thin greedily so that no two
rectangles use a common supporting connection. Each rectangle
uses at most four and each connection can occur only boundedly
often by its feet. By the monotone subsequence theorem we
can take arbitrarily many rectangles in either the same or
opposite orders on the two bins. Orient the second bin so
that the rectangles occur in the same order. In every rectangle
choose a violating pair **decreasing in these oriented orders**.
Omit the interval between its two feet on each rail and put
in the two passages. This connects each left endpoint to the
opposite right endpoint. Through the selected rectangles the
two strands swap at every chosen pair. An even number of pairs
restores the original pairing of rail ends, with two disjoint
strands and no detached cycle. Keeping all of \(P\) outside
the two rails therefore gives one simple path with exactly
the sum of the chosen savings, regardless of the orientation
of the second rail. This contradicts the packing obstruction.

By the [two-interval stabbing bound](parity_gap.md#refining-intervals)
a bounded number of sites suffice to meet all these unions.
Split all path bins simultaneously at the selected sites for
every pair, again isolating selected sites. On each pair of
final bins from different preceding bins at least one type
of violation is absent. Indeed both types in the same final
rectangle would have escaped all selected sites. A singleton
side admits neither type. For two final bins from the same
preceding bin, increasing violations are absent by the single-bin
replacement test, using the ordinary reversal on the interval
spanning the four ends.

Thus on each pair of bins we can orient the two rails so that
**all increasing pairs satisfy \(u+v=p+p'\)**. This includes
pairs with disjoint interiors in the same component. Orientations
here can depend on the pair of bins. In particular, on fixing
the orientation of a source bin, sufficiently spaced copies
of bounded-cost passages into one target bin have weakly
monotone target sites. The direction is fixed for the whole
source-target pair. Singleton bins in \(Z\) need no choice.

## Three moving groups

Independent orientations mean that an order argument alone
no longer excludes three strictly moving groups. Here is the
additional replacement needed for the
[extraction of ordered copies](unrestricted_gap.md#extracting-ordered-copies).

Suppose a linear family of distinct components of bounded cost
has groups in three path bins, with group intervals strictly
ordered and spaced by more than twice the cost bound on each
bin. Orient the three bins in common copy order. The general
extraction gives these orders by the preceding pairwise rule
once the ordinary groups are spaced. Of course the three
orientations may differ from the original path order.

Write \(A,B,C\) for the bins in order on \(P\), reversing the
whole copy order if necessary so that \(A\) points forward
on \(P\). A left or right end below refers to the common copy
order. Use the permutation \((U,V,W)=(A,B,C)\) if \(B,C\)
point the same way along \(P\), and \((B,A,C)\) otherwise.
For three successive copies \(x<y<z\) choose one passage
through each, respectively between
\[
                            UV,\qquad WU,\qquad VW.
\]
They exist by connectedness and have disjoint interiors.
Omit on each of the three bins the interval between its two
used sites. The saving is positive by spacing. The resulting
pairing joins \(U_L,V_L\), joins \(V_R,W_R\), and joins
\(W_L,U_R\). Concatenating two such triples gives exactly
the same pairing and no closed piece. In the middle, the
first triple's \(U_R\) continues via the second triple's
\(U_L,V_L\), the first triple's \(V_R,W_R\), and the second
triple's \(W_L\) to its \(U_R\). Induction treats any positive
number of disjoint successive triples.

Here are the complete traces after restoring the two original
connectors between bins. The signs specify the directions of
\(B,C\) relative to \(P\). Each trace starts at the entrance
to \(A\) and ends at the exit from \(C\).
\[
\begin{array}{c|l}
 ++ & A_L,B_L,A_R,C_L,B_R,C_R\\
 +- & A_L,B_L,A_R,C_R,B_R,C_L\\
 -+ & A_L,B_L,C_L,B_R,A_R,C_R\\
 -- & A_L,B_L,C_R,B_R,A_R,C_L
\end{array}
\]
Each uses every terminal exactly once, so with the prefix
and suffix it is a simple path. Disjoint triples of successive
copies now contradict the packing obstruction. In particular
three ordinary groups cannot occur linearly often.

## Applying the unrestricted comparison

For precision, the following checks give the transfer to the
[unrestricted proof](unrestricted_gap.md#concentrated-incidences).

* The count of bins, including \(Z\), is bounded solely in terms
  of the fixed parameters. Exterior components with order above
  the growing comparison allowance minus a fixed boundary
  allowance number \(o(m)\). Discard them and those containing
  a low-degree site. They touch only \(o(m)\) path sites. Every
  remaining component with a path foot has at least two distinct
  feet, counting \(Z\), and deletion of an interior vertex leaves
  every remaining piece attached to a foot. Otherwise a nonempty
  connected set of interior vertices has only one possible
  external neighbor. Restore that neighbor with its incident edges
  into the set, stripping it again if its degree is one. Every
  interior vertex originally had degree at least three, so this
  gives the excluded bounded comparison. The same apex and
  smaller-piece comparisons as in the unrestricted proof are
  available, counting the boundedly many additional boundary sites.
* Total cost is \(O(m)\). Between two path bins orienting as
  above gives weak reverse order for chords, since an increasing
  pair would have both gaps one and form a square. Direct edges
  into \(Z\) number at most \(|Z|(m+1)\). Exterior component
  costs are bounded in total by twice the graph order. Coverage
  fails at only \(o(m)\) path sites by the low-degree hypothesis
  and the discarded foot estimate.
* In the degree-tail partition put every site of \(Z\) among
  the hubs. Extract spaced copies on ordinary bins as in the
  unrestricted proof. Contacts on every other bin are weakly
  monotone in the first ordinary order, with their own choice
  of direction. The count of changes of a hub tuple and the
  repeated-tuple exclusion require only this monotonicity.
  The three-group exclusion above replaces the inference
  from mutually opposite orders. For two moving groups the
  [arm argument](moving_feet.md) already orients each rail
  separately. An additional singleton bin works as a closing
  rail of length zero.
* For separation of active and ordinary sites, comparisons
  into a common target bin use one and the same direction.
  For distinct targets the three-rail argument orients them
  independently. The active arm count and the fixed-site
  placement bound do not use the direction of a target bin.
  The exclusion of interlacing replacements needed in the
  last counting step follows from the single-bin test.
  Consequently the active part covers only \(o(m)\) sites.
* In the [ordinary two-bin proof](hub_gap.md) the same
  reasoning applies to the local agreement of labels.
  The four-foot edge case uses the increasing-pair equality
  also inside a single component for two disjoint passages,
  included above. Give each pair of bins its chosen orientations
  in that calculation. Interlacing is again excluded by the
  single-bin test. In the placement and final strip counts
  the lists are formed separately per pair. Reversing a bin
  for one list does not change its intervals of constant label,
  their spans or the number of runs. Thus the bound on the
  sum of spans and the final contradiction from
  [repeated halving](reversed_rungs.md#allowing-two-edge-rungs)
  are unchanged.

This proves the local statement and the claimed fixed-residue
consequence. Every replacement and every closing cycle uses
physical edges. The proof leaves the exact terminal target
\(D-2\) unresolved.

## A stronger alternative at the upper end of a gap

With the same parameters and hypotheses one can strengthen the
**longer** alternative as follows. There exist constants
\(c>0\) and \(D<\infty\) depending only on the fixed parameters.
If fewer than \(t\) distinct shorter lengths congruent to \(m\)
modulo \(q\) occur in \([m-\epsilon m,m)\), then for some
positive multiple \(s\le D\) of \(q\) **every** length
\[
                 m+js,\qquad 0\le j\le \lfloor cm\rfloor
\]
occurs between the same ends. We can arrange \(cD\le\epsilon\).
As before, in the local formulation the bounded comparison
remains an alternative.

Here are the changes for this assertion. Suppose it fails in
the local formulation. By diagonal selection take a sequence
with \(m\to\infty\), only \(o(m)\) low-degree vertices, comparison
allowance tending to infinity, fewer than \(t\) shorter lengths
as specified, and **no** progression starting at \(m\) of
bounded positive step divisible by \(q\) and of linear length,
even on a subsequence. For example require the failure of the
alternative for \(D=j q\), \(c=\epsilon/(j q)\) on instance
\(j\), with the low-degree allowance tending to zero. The same
packing argument now gives two different bounds.

1. Families of **positive** savings as in the packing obstruction
   still have bounded size \(R\), even without a bound on the
   added lengths. No increase needs to be controlled here.
2. For any fixed bound on absolute savings, families of
   **negative** savings with the same composability and
   disjointness have size \(o(m)\). Indeed a linear family
   contains linearly many with identical saving \(-h\). Taking
   multiples of \(2q\) of those gives a progression of step
   \(2qh\) and linear length.

We first recover control of large components, then refine the
bins. Components exposed in the new argument can have unboundedly
many feet, so the previous foot bound cannot be used at the start.

### Bounded-radius neighborhoods in the exterior

For each initial bin use the formal leaves and forests from
the earlier exposure argument, now with \(k=R+1,\ d=2k\).
Select **sequences** of such forests of bounded order, allowing
passage to a subsequence. Require that in each tree the
separations of all pairs of labels tend to infinity, uniformly
over its pairs. The leaves of one tree are still distinct in
label and the same degree bound \(d\) applies.

There is an absolute bound depending only on \(k\) for the
total leaf count of any such sequence, eventually. Indeed
the deepest-subtree pruning argument works with \(d=2k\).
If it gives \(k\) disjoint subtrees, each with at least \(d\)
original marks, take the earliest **second** foot successively
among the surviving subtrees and drop the prefix through it.
At most two feet per remaining subtree are lost at each step.
The selected pairs have disjoint intervals and their distances
tend to infinity. The tree passages are of uniformly bounded
length, so all the savings are positive, contradicting bound 1.
This bounds the number of pruned subtrees and hence the total
number of leaves as before.

On a subsequence maximize the constant total leaf count of
such a sequence, permitting further subsequences in the
maximization. The empty forest is allowed. Let \(M\) be a
common upper bound for these counts. Delete the branch
vertices as before. Put \(T=M+d\). For every fixed \(n\)
there is a finite \(a_n\) such that eventually every connected
set of at most \(n\) residual exterior vertices touches feet
in this bin coverable by at most \(T\) intervals of diameter
\(a_n\). Otherwise along a further subsequence we could choose
such sets each touching \(T+1\) sites whose pairwise separations
tend to infinity, by greedily taking leftmost uncovered sites.
Discard from the choice all sites within one third of that
minimum separation of any used forest label. This loses at
most \(M\) sites. If the connected set misses the forest, add
a tree using \(d\) of the remaining labels. If it meets the
forest, join one of their formal leaves to a degree-two forest
site at the first intersection. These extensions have bounded
order and preserve diverging separations within any tree.
Either extension contradicts the maximization.

Repeat for the finitely many initial bins, passing to further
subsequences, and form \(Z\) from all the exposed branch sites.
Further deletions preserve the conclusion for connected sets.
In \(G-(V(P)\cup Z)\) **every ball of any fixed radius \(r\)**
now touches at most \(T\) clusters of feet per initial bin,
each of bounded diameter \(b_r\) depending on \(r\) and the
sequence. Indeed, if \(T+1\) feet are separated by more
than \(a_{1+(T+1)r}\), join their exterior neighbors to the
center by paths of length at most \(r\). The connected union
contradicts the preceding conclusion, enlarging \(a_n\) to
a common bound over the initial bins if necessary. Greedy
leftmost selection gives the clusters. In particular every
fixed-radius ball touches only boundedly many actual feet
on \(P\), even at unbounded degree.

For fixed \(r\), call a path site bad if it is an end of
a passage through a residual component with both ends in
the same initial bin, length at most \(2r+2\), span at most
\(b_r\), and length different from span. Only \(o(m)\) sites
are bad. Otherwise choose one witness per bad site and thin
to a linear family with disjoint intervals and pairwise
disjoint interiors. For intervals this costs only a bounded
factor by the span bound. For a given interior vertex, all
witnesses using it start at feet touched by a ball of radius
\(2r+2\) about it in the residual exterior, so here too the
loss is bounded. Bounds 1 and 2 now give a contradiction.
Among good feet each cluster in a ball of radius \(r\)
therefore contains at most two sites. For three sites a
shortest-path tree to the center with the three feet appended
as leaves gives pair distances at most \(2r+2\). One pair
must disagree with its span.

Take \(r=L\) for a fixed positive integer \(L\). For every
good foot touching an exterior component of order at least
\(L\), choose one neighbor in such a component. The ball
of radius \(L\) around that neighbor contains at least \(L\)
vertices. Any exterior site belongs to at most \(2KT\) of
the chosen balls, by applying the good-foot bound at that
site. Counting gives the uniform tail estimate
\[
 \#\{\text{path sites touching components of order at least }L\}
                  \le \frac{2KTm}{\delta L}+o_L(m).
\]
Here \(o_L(m)/m\to0\) for each fixed \(L\). In particular
any bounded number of residual components together touch
\(o(m)\) path sites. For this last assertion apply the estimate
above \(L\) and the fixed-radius ball bound below \(L\), then
let \(L\) increase.

### Positive savings and bounded refinements

In a family of supports we may include, besides the one or
two path intervals, one singleton point for **each supporting
connection**, on an auxiliary axis indexing connections.
A bounded packing number for these augmented supports gives
a bounded transversal. Indeed for at most \(b\) intervals
per support the two-interval proof bounds the weighted sum
over ordered intersecting pairs by \(4b\) times the total
weight, using at most \(2b\) endpoints. Fractional duality
and assignment to an interval of weight at least \(1/b\)
then give at most \(4b^2\) times the packing number of
stabbing points. The bound is independent of the sizes
of the components indexed by singletons.

Apply this first to the single-bin replacement test, now
using only positive savings. Bound 1 controls packing of
augmented supports, since disjointness includes distinct
supporting connections. Split at the boundedly many selected
path sites and delete from consideration the boundedly
many connections selected on the auxiliary axis. They cover
only \(o(m)\) sites by the tail estimate or the two ends
of a chord. Henceforth no passage within one resulting bin
is shorter than its span.

Apply the same procedure on each pair of bins to rectangles
supporting **both signs of order** of a positive violation
\(u+v-p-p'>0\). Include singleton indices for all the
supporting connections in the two chosen violations.
Disjoint augmented supports again have bounded packing
number, by the monotone subsequence and two-strand argument
using bound 1. Split and discard as before. Within any
final pair of bins orient the rails so that for an increasing
pair with disjoint interiors
\[
                               u+v\le p+p'.
\]
For bins from a common preceding bin the ordinary reversal
and the single-bin test give this inequality. The total
number of bins stays bounded. Consequently chords have
weak reverse order in the chosen orientations by square
exclusion, and total cost of all retained connections is
\(O(m)\). Within each bin a component's feet span at most
its cost, since their passages are no shorter than their
spans. Thus even counting **all** distinct feet per
connection, the total incidence count is \(O(m)\).

### Negative savings at bounded cost

Fix a cost bound \(L\). We can mark \(o(m)\) path sites so
that all of the following hold among connections of cost
at most \(L\).

* Within one bin all passages between unmarked sites have
  length equal to their span.
* No two equal-length replacements with all feet unmarked
  interlace within one bin when their interiors are disjoint.
* Between two bins every increasing pair in the chosen
  orientations with all feet unmarked and interiors disjoint
  satisfies \(u+v=p+p'\).

For the first property, a strict inequality has bounded span,
and the bad-site proof above applies with span and length
bounds \(L\). For the second, interlacing gains twice the
overlap, and the four feet lie in an interval of diameter
at most \(2L\). The packing number of disjoint such intervals
is \(o(m)\). Otherwise, thin to disjoint supporting connections,
losing only a bounded factor since at cost \(L\) the number of
feet per connection is bounded. This contradicts bound 2.
Stab the intervals and mark the \(2L\)-neighborhoods of
the selected sites.

For the third, the remaining violations satisfy \(u+v<p+p'\)
so both gaps are bounded by \(2L\). A linear family with
pairwise disjoint unions of the two intervals could be thinned
at bounded loss to disjoint supporting connections and to
intervals spaced by more than \(2L\) on each axis. This uses
the bounded number of feet at fixed cost, and the fact that
disjoint integer intervals have only boundedly many neighbors
within fixed distance. Two members in the same order on the
two oriented bins would give a positive violation by taking
one passage from each. Thus the members are in opposite
orders. Reverse the second bin for the two-strand construction.
Any even subfamily is composable and all savings are negative
and bounded, contrary to bound 2. Therefore the two-interval
packing number is \(o(m)\). Stab and mark as before.

### Transfer with marked sites

Choose a cost cutoff tending to infinity sufficiently slowly
that the preceding marked set remains \(o(m)\) for all
retained costs. Discard higher costs. By the uniform tail
estimate the lost path coverage is \(o(m)\). Discard also
components containing low-degree sites. Their number is
\(o(m)\), and for each fixed cost bound the number of feet
per component is bounded. The same tail estimate therefore
gives \(o(m)\) lost sites here too. Take the cutoff below
the growing comparison allowance by a fixed boundary margin
or a fixed factor as needed. Indeed the number of boundary
vertices at cost \(L\) is at most a constant times \(L+1\).
All usual deletion and apex comparisons are available.

Add every marked site to the hubs in the degree-tail
partition. Among ordinary sites every group now has at most
two feet by the first marking property and the tree argument.
Mixed groups containing both ordinary feet and hubs can
still be discarded with \(o(m)\) lost path sites. At fixed
cost the ordinary feet in such a group are within bounded
distance of a hub, so the degree-tail argument applies.
At higher cost the count of connections is \(O(m/L)\),
and **ordinary** feet per connection are bounded uniformly,
even in a mixed group, by applying the tree argument just
to its ordinary feet. This also handles any other ordinary
groups of those connections.

In the ordered-copy extraction, spacing strictly greater
than twice the fixed cost bound requires just the positive
inequality. Consequently all but \(o(m)\) connections
meeting ordinary sites have at most two ordinary groups
by the three-moving-group argument, which used only positive
savings. Likewise all but \(o(m)\) have only one site per
hub group by the weak ordering of entire target groups
across spaced copies. In detail, any linear number of
exceptions would give a linear family of bounded cost,
spaced on a common ordinary bin, with two distinct hub
sites per copy in a common target bin. Weakly ordered
sets of two or more distinct sites then need linearly many
distinct hub sites, impossible. Thus rigid equalities
inside a group of several hubs are never needed.

The rest of the unrestricted transfer now applies. Every
doubled group used by the moving-feet proof is ordinary.
The separation and repeated-contact arguments use the
positive inequality at strict spacing. The active counting
argument uses interlacing exclusion only at ordinary sites.
After discarding the active part, the ordinary two-bin proof
has all three exact properties from the marking step.
This gives the same contradiction and proves the progression
alternative.

In particular, if there is a relative gap immediately below
a linear length in its residue class, a bounded-step progression
starts at that length and runs a linear distance **upwards**.
The size of that distance and the step are not prescribed,
so this alone does not put a dyadic cycle in the gap.

### Independent witnesses for the progression

In fact the progression can be witnessed by \(\lfloor cm\rfloor\)
independent changes, each increasing the length by \(s\).
A change uses one or two disjoint subintervals of \(P\) of
bounded total length. It reconnects the ends of each interval
to one another by simple paths, disjoint also from the unchanged
parts except at the joining ends. The new paths can use either
interval and boundedly many exterior vertices. Both the support
intervals and the used exterior vertices are disjoint across
changes. Consequently **every subset** can be used.

To verify this strengthening, impose failure of this witness
version in the diagonal argument, allowing both the step bound
and the support size bound to grow. Bound 1 is unchanged.
Bound 2 is only needed in three situations. For the single
passages at bad sites and the interlacing test, individual
operations already reconnect a single interval and have
bounded support. In the two-bin test, the selected negative
operations lie in opposite orders on the oriented rails, with
bounded support per operation. In each case fix a common
negative saving on a linear subfamily and group consecutive
members in blocks of \(2q\), using the order on the first
rail. The interval hulls of the blocks on each rail are
disjoint, so their total length is at most \(m\). Thus a
linear number of blocks have bounded total span by averaging.
For the two-bin test the even number of swaps in each block
restores the pairing of the two intervals' ends, exactly as
above. Each block in all three tests uses boundedly many
bounded-length passages. The blocks therefore supply the
excluded independent changes of one common bounded gain
divisible by \(q\). This proves the strengthening.
