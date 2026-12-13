# Perimeters with exterior stars

All graphs are simple and all paths and cycles are simple.
Take a path \(P\) of length \(m\to\infty\), together with
some chords and an independent set of exterior sites.
Each exterior site, called a center, has at least three
distinct neighbors on \(P\). Its neighbors are called
contacts. Suppose all but \(o(m)\) sites of \(P\) have
a chord or a center as neighbor, and the resulting graph
has no cycle of length a power of two at least four.
There is no degree upper bound or finite comparison.

**Span conclusion.** For any \(r_m\to\infty\) only
\(o(m)\) chords have span at least \(r_m\), and only
\(o(m)\) center incidences belong to centers whose first
and last contacts are at least \(r_m\) apart on \(P\).
We also have a linear number of disjoint bounded path
intervals admitting independent positive savings with
gcd one or two, as specified below.

For a perimeter cycle the same applies after opening at
any one edge. In fact one can work also with a disjoint
family of \(o(m)\) paths on \(m+o(m)\) sites, counting
edges between paths and centers contacting different paths
as having infinite span. In the cycle or single-path case
one may start with any ambient graph and retain as centers
all outside sites having at least three neighbors on the
perimeter, forgetting edges among them and other outside
sites.

## Passing to a limit

There are \(O(m)\) centers. Choose one pair of contacts
per center and put an edge between them on the perimeter
sites. No pair repeats, by exclusion of squares. Every
simple cycle in this graph lifts to one of twice its
length using distinct centers, so the hereditary linear
edge bound applies. The whole graph thus has order \(O(m)\)
and by the same bound has \(O(m)\) edges.

Take the [perimeter limit](even_perimeter.md#why-chords-cannot-escape)
off high sites, marking their neighbors and keeping the
path and center labels. All perimeter sites in the limit
lie on lines of path edges. Every site has degree at least
three counting a possible single mark. All centers have
at least two remaining line neighbors and no center
neighbors. Thus every component has a line. No finite
nonempty set has fewer than two exterior neighbors. If
it contains a line site, use the two tails, otherwise
use the two remaining neighbors of a center.

Consequently the [marked argument](one_hub.md#marked-components)
excludes marks, as only this first neighbor test is needed.
As in the perimeter proof the deleted sites have total
degree \(o(m)\), and the [splitting proof](integrable_ends.md)
gives at most two ends and the required invariant edge
deletions to finite components. The damage count works
as follows. In addition to the usual cut endpoints and
sites with degree below three, include all ends of
surviving path segments. A nonempty side off a block at
one cut vertex with no damage away from the cut vertex
must contain a linearly ordered path site. Indeed each
undamaged center has at least three distinct retained
path neighbors. Then the original finite path through
that site would have to leave the side in both directions
through the same cut vertex since no ends or cut endpoints
are present in the side. This is impossible.

By the [block argument](unique_block.md#proof) the component
is a double chain or 2-connected. The double chain has
just one line, and the one-ended 2-connected case is
impossible by [line exclusion](diffuse_unbounded.md).
We give the small modifications of the two-ended argument
needed here.

## Exactly one line in two ends

Use [the spanning-line argument](single_line.md).
Its proof that all lines are longitudinal applies to
any system of disjoint lines. The exclusion of three
tracks and the case without traps do not use spanning
either. Suppose two lines \(A,B\) and a finite component
after two deletions occur. This component must contain
a line site. Otherwise it consists of a single center
with at least three distinct neighbors, impossible.
As before exactly one line uses the component, passing
through both poles. All perimeter sites there are on
that passage. Every center inside it has all contacts
in that interval including the poles. Thus the switches
of size one or two from [the fixed-pair argument](single_line.md#three-tracks-and-the-case-without-finite-traps)
still work on disjoint line intervals. The actual
supports are disjoint as well, since any common center
would have all its contacts in both intervals.

The contacts between the two lines used for the record
argument can now be direct edges or paths of length two
through a center. There is at least one by connectivity.
Choose just one such path per center having neighbors on
both lines, by labels. Different contact paths then have
disjoint interiors. They miss all trap interiors. In
fact an interior site of a trap has no edges leaving the
trap and its poles, and a center inside has no neighbor
on the other line. A length-two contact from a trap
interior would have to use an interior center, as both
poles lie on the same line. It is therefore impossible.

Use exactly the [record selection](single_line.md#ordered-contacts),
with these paths in place of edges. A finite guard still
meets only finitely many of them. In the finite mean
gap proof let only line sites send mass. Their outflow
is at most one per site, sufficient for the bound.
For closure let \(c_i\in\{1,2\}\) count the edges of the
record path at \(i\). With the same baseline gap lengths
\(b_i\) and cumulative parity \(p_i\) as in that proof,
use records \(a,j\) at equal phase \(p_i+c_i\bmod 2\).
The baseline
\[
                       c_a+c_j+\sum_{i=a}^{j-1}b_i
\]
is even, grows linearly, and changes by \(o(j)\) between
successive choices since the added costs are bounded.
The two record paths are disjoint, including endpoints
by strict ordering, and avoid every switch interior.
Thus the same independent increments yield all large
even lengths, a contradiction.

## Returning to the finite paths

We have one line in each limit component. Consequently
both ends of every chord and all contacts of each center
are at finite path distance from each other. The fixed
bounds on these distances are local tests. As in
[the perimeter proof](even_perimeter.md#why-chords-cannot-escape)
uniform integrability gives the span assertion in edge
counts in the retained graphs. To restore the deleted
sites, in addition to their \(o(m)\) incident edges
discard all centers that have a deleted neighbor. There
are \(o(m)\) such centers, with \(o(m)\) further incidences
by uniform integrability. An actual path segment between
surviving contacts in the retained graph is a segment
of the original path with the very same length.

In every limit component the finite replacements of
line intervals give positive savings with gcd one or
two. If there are no centers, use the [chord argument](even_perimeter.md#bounded-adjustments-on-the-line).
Otherwise let three contacts of one center have indices
\(i<j<k\). A jump through the center between two contacts
of gap \(a\) saves \(a-2\). No gap equals two, by square
exclusion. If neither consecutive gap is one, the three
positive savings have gcd dividing two, by subtracting
their two shorter-gap values from the full-gap value.
If a consecutive gap is one, the other is at least three
and the two positive savings for that other gap and the
full gap differ by one.

By countability, some bounded line interval with such
a finite menu of positive savings occurs with positive
probability. This gives linearly many independent copies
in the finite graphs, permitting one listed saving per
copy or no change. For precision, at fixed radius bound
a ball of twice the witness radius by a sufficiently
large fixed order and greedily choose disjoint witnessing
balls. Each chosen ball excludes only boundedly many
other eligible centers of balls. All perimeter intervals
and any centers actually used are thus disjoint.

## Widely spaced contacts suffice

**Theorem.** There exist absolute constants \(H,c,n_0\)
with \(H\) a positive integer and \(c>0\) as follows. On
any simple even cycle with \(n\ge n_0\) vertices in a
dyadic-free graph, at least \(cn\) vertices satisfy **both**
conditions.

* They have no chord.
* They have no outside neighbor having at least three
  neighbors on the cycle which together cannot be covered
  by an arc of length less than \(H\).

Thus, for example, on a longest even dominating cycle in
a graph of minimum degree three, a linear number of sites
must be chordless with **every** outside neighbor attached
only within a short arc. Here dominating means that the
complement is independent. The result holds for an
arbitrary even cycle, regardless of the presence of other
outside components.

We prove a distance estimate first. Let a finite interval
of \(l\) edges on the path have internal chords and some
centers with all contacts there, the first and last
contacts of each center separated by at least \(H\).
Let \(u\) count interior sites with neither an internal
chord nor one of these centers. We claim that its endpoints
can be joined inside the interval and these centers by
a simple path of length
\[
                 d\le (1/2-\eta)l+C_1(u+1)                    \tag{1}
\]
for absolute \(\eta>0,C_1\), choosing an absolute \(H\).
This is a bound in the number of **perimeter edges**.

### A union of long jumps

Associate to each chord its span interval and the chord
itself as a jump of cost one. For each center take only
the interval from its first to its last contact, with
the two-edge jump through the center. Take a dyadic
threshold \(K\) between 16 and \(H\). On the real path
interval take the union of all closed jump intervals of
length at least \(K\).

Each connected component of this union has a passage of
length at most \((1/2-1/32)L\), where \(L\) is its
length. To prove this, take a minimal subcover of the
component by the indicated intervals. In increasing
left-end order they have strictly increasing right ends.
Each meets the next and is disjoint from every later
one beyond the next, since a middle interval covered by
its two neighbors would be redundant. Write \(s_i,c_i\)
for their lengths and jump costs. Let \(w\) be the sum
of the overlap lengths of consecutive intervals, so
\(L=\sum_i s_i-w\).

Use all jumps, going backwards along the perimeter
between them. This gives a simple path, since the
backward portions are disjoint in order and no two
jumps use the same center. A point intersection costs
zero. The saving over \(L\) is
\(\sum_i(s_i-c_i)-2w\). Alternatively use only the
odd-indexed or only the even-indexed jumps, moving
forward between them. The better saving is at least
\(\sum_i(s_i-c_i)/2\). The maximum saving is at least
one quarter of the first bound plus three quarters of
the second, namely
\[
                \frac L2+\frac18\sum_i(s_i-5c_i)
                 \ \ge\ \frac L2+\frac{3L}{64}.
\]
Here \(s_i\ge16,\ c_i\le2\). This proves the passage
bound.

### Choosing the threshold

Write \(q_K\) for the component count of the union
at threshold \(K\). Then
\[
                       \sum_K K q_K\le2l                       \tag{2}
\]
over any finite list of consecutive dyadic thresholds.
Indeed add the intervals in decreasing length order.
Whenever an interval meets none of those already present,
record its length. The recorded intervals are disjoint,
so their lengths sum to at most \(l\). Every component
at threshold \(K\) contains a recorded interval of length
at least \(K\). Each recorded length contributes to the
upper bound on the left by at most twice itself, by
geometric summation. This proves (2).

Use the [ordinary chord bound](even_perimeter.md#bulk-shortening)
in the gaps between components, including end gaps
when nonempty. In perimeter-edge units this bound is
\((1/2-\theta)L'+C_0(u'+1)\) for a gap of length \(L'\)
with \(u'\) exceptional interior sites, for absolute
\(\theta>0,C_0\). Each center interval is in the union
since \(K\le H\). Every interior gap site not originally
exceptional therefore has a chord. A chord it loses by
restricting to that gap has length less than \(K\) and
its gap endpoint is within \(K\) of a component boundary.
Consequently the sum of \(u'\) is at most \(u+2Kq_K\).
Joining all passages at their common endpoints is
simple and gives, for \(\theta_0=\min(\theta,1/32)\),
\[
        d\le (1/2-\theta_0)l+C_0(u+1+3Kq_K).
\]
Choose \(J>12C_0/\theta_0\) and \(H=16\cdot 2^{J-1}\)
with \(J\) an integer. By (2) some \(K\) among these
\(J\) thresholds has \(Kq_K\le 2l/J\).
This proves (1) with \(\eta=\theta_0/2\).

### Exact physical cycles

If the theorem fails for this \(H\), take a contrary
sequence with \(n\to\infty\) and only \(o(n)\) sites
satisfying both conditions. Open the cycle at any one
edge, leaving \(m=n-1\). Keep all chords and only
centers having at least three contacts with no covering
arc shorter than \(H\). Each therefore has span at
least \(H\) in the open path. Forget any other incident
edges of these centers. We have the initial hypotheses
of this note.

On a subsequence use the disjoint bounded adjustment
menus above. Reserve one contiguous segment of length at
most \(\eta m/10\) with at least \(\lambda m\) copies of
a fixed menu, \(\lambda>0\), by partition into a fixed
number of segments and discarding copies crossing their
boundaries. Keep those copies and partition the remaining
path edges into \(o(m)\) intervals of maximum length
\(o(m)\). For this bulk part retain only internal chords
and centers having **all** contacts within one interval.
The sum of exceptional counts \(u\) in (1) is \(o(m)\).
Indeed choose a span threshold tending to infinity so
slowly that its product with the number of cuts is
\(o(m)\). A lost incidence belongs either to the longer
spans in the span conclusion or to a site within the
threshold of a cut. A center used for an adjustment
has two contacts in the reserved segment and cannot
be used on any bulk interval.

Apply (1) separately on the bulk intervals. As in
[exact realization on a perimeter](even_perimeter.md#exact-realization),
this gives total savings at least \((1/2+\eta/2)m\)
for large \(m\). Pair the odd savings and discard at
most one, obtaining independent even savings each of
size \(o(m)\). Every even target saving between
\(\epsilon m\) and \((1/2+\eta/4)m\), for any fixed
sufficiently small \(\epsilon>0\), is attainable. Indeed
take a prefix of these savings just short of the target
minus \(\mu m\), with \(0<\mu<\min(\epsilon/2,\lambda/4)\).
The remaining even amount is \(\mu m+o(m)\). All large
even amounts are nonnegative sums of the positive
bounded menu savings by gcd one or two. This follows
by reducing modulo one generator, using nonnegative
representatives for the generated residues, then adding
copies of that generator. At most one copy of the menu
per unit of remaining saving suffices, within the
reserve. Disjointness ensures one simple path throughout.

Take \(D\) the largest power of two at most
\((1-\epsilon)n\) for \(0<\epsilon<\eta/8\). Then \(n-D\)
is even and falls in that range. The new path has
length \(D-1\), and restoring the omitted edge gives
the prohibited simple cycle. This proves the theorem.
