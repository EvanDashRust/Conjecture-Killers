# First bivalents in an exact slot

Use the [armed slot](armed_slots.md) with every route of the
same length. Use the binary series-parallel description of
[exact parts](exact_line.md#parallel-parts-and-the-unused-branch).
At each internal bivalent assume only **one** private power arm
to the common apex of length at most \(L\). Fix one such arm
at each site. We require no bound on the other lengths in its
decoration or any arm in an unused alternative.

At the start of any parallel part there is a route encountering
an internal bivalent in fewer than \(P\) steps, for any fixed
power \(P>L\), \(P\ge2\). This remains true in reverse. Under
independent fair choices at the parallel parts the probability
of so encountering a bivalent is at least \(2^{-P}\).

Indeed follow a route in this part until its first bivalent.
At any current split each child starts with a single edge.
Its next endpoint is either a bivalent or the start of a
strictly nested parallel part. This follows by flattening
consecutive series and parallel operations. Each alternative
is a series starting and ending with an edge and has length
at least three. If the second link is an edge, the intervening
junction is bivalent. If it is parallel we are at the next
split. Thus the possible prefixes before the first bivalent
form a full binary tree of unit steps. Two prefixes choosing
different children agree only up to their splitting site and
are disjoint afterwards. Neither reaches the far pole of the
part where they split.

At each split, at most one child can give a first bivalent
whose distance from this split plus the cost of its fixed arm
equals \(P\). Otherwise the two prefixes from this site and
their private arms close a simple cycle of length \(2P\).
Choose a child avoiding all such first bivalents, irrespective
of which arm cost they use. The finite tree eventually ends
at a bivalent, say at depth \(t\) with cost \(c\). If
\(t+c\ge P\), the split at depth \(t+c-P\) already precluded
this leaf, since \(1\le c<P\). Hence \(t+c<P\). The probability
bound follows by following the selected prefix, and reversing
the roles of the poles proves the other direction.

Consequently, in every contiguous interval of \(P+1\) internal
positions of a random route, the probability of a bivalent
is at least \(2^{-P}\), provided the interval begins at a
split. Here the conditioning can include the entire route
prefix up to this split, since the choices within the new
parallel part are still fair and independent.

## Exact slots with a local bound on spare arms

**Theorem.** In the setting above assume also the following
local bound. For each \(K\) there is a finite \(C(K)\) such
that the two power arms supplied by **each** alternative of
each parallel part of length at most \(K\), one from each
pole avoiding the other, can be chosen of cost at most
\(C(K)\). Then the common route length is bounded in terms
of \(L\) and this function. In particular this holds if
the lengths of all paths to the apex **within** any one
private decoration are uniformly bounded. No such uniform
bound on the arms in the unused alternatives is required.

Indeed, for fixed length \(K\) there are only finitely many
possible undecorated exact parts. In a flattened parallel
part there are two alternatives, each a series starting and
ending with an edge, with nested parallel parts of length
strictly smaller. A series has at most \(K\) constituents.
Thus their orders are bounded in terms of \(K\). The
[unused-branch comparison](exact_line.md#parallel-parts-and-the-unused-branch)
gives the requisite arms using only decorations of interior
bivalents. Each arm stays within the finite part up to a
single final visit to a decoration. This proves the stated
sufficient condition. A bound on only one chosen power in
each private decoration suffices for the preceding first-
bivalent lemma. We do not infer the local bound \(C(K)\)
from that weaker condition here.

### Random routes and finite changes of route

Suppose lengths tend to infinity. Orient a route from the
first pole to the second and at each traversed parallel part
choose fairly between its alternatives, independently. The
length is deterministic. Index positions in traversal order
with zero at a uniform internal site independent of all the
choices. Along the route the traversed parallel parts give
intervals, disjoint except possibly at endpoints or strictly
nested. Distinct starts are distinct positions, as are
distinct ends. These properties follow since each alternative
starts and ends with an edge. An internal position which
is neither a start nor an end is a bivalent. We never
need arms at the two outer poles.

With each finite part record its ordered decomposition,
the selected private arm costs at bivalents, and one pair
of unused-branch power costs at each alternative satisfying
the local bound. Choose the costs in advance, independently
of the route. Increase \(C(K)\) to be nondecreasing and
at least \(\max(L,K)\). For every fixed \(K\) the records of parts
of length at most \(K\) have finitely many possibilities.
Record the part starting and the part ending at each
position, distinguishing absence from length exceeding \(K\),
and the private cost at a bivalent. Pass to a stationary
limit of these records, simultaneously for every fixed
window and cutoff \(K\), by diagonal extraction. The
vanishing fraction near either end makes this limit
stationary. The decreasing intersection of the events
of a start exceeding \(K\) will be called an infinite
start, and likewise for an infinite end. These are just
events on the limit of route records.

For use in this law and on the finite routes make the
following two assignments for each cutoff \(K\).

* In the **first** assignment, leave the route unchanged.
  Mark each internal site other than the starts and ends
  of parts longer than \(K\). At a bivalent take its own
  arm. Otherwise select one incident traversed parallel
  part by a fixed rule, preferring a start, and use its
  unused alternative to get a power arm at the site.
* For the **second** assignment reroute within every
  maximal traversed part of length at most \(K\) by
  deterministic choices throughout the part as described
  below. This leaves its length, the route outside and
  all longer intervals unchanged. Apply the same marking
  rule on this new route.

The second assignment, including the new roles of sites
inside changed parts, is readable from windows of bounded
size at fixed \(K\). The original start of the maximal
part is at distance at most \(K\) and its full record is
available. A site carrying an arm of length \(a\) projects
to its right and left images at \(i+a,i-a\).

Two assigned arms have disjoint interiors off the route
unless both choose the same unused alternative, so the
possible exceptions form a matching, exactly as for
[exact links](power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion).
At a parallel part of length \(d\), choose the traversed
alternative so the spare costs \(a,b\) at the earlier
and later poles satisfy \(a\ne d+b\). This is always
possible. A positive difference of two powers determines
them uniquely by its factor of two, and the alternatives
cannot offer the same power at the earlier pole. Two
such arms would meet only at that pole and at the apex,
closing a dyadic. Use this deterministic rule recursively
for the second assignment. Thus its **right images are
all distinct**, including within exceptional pairs.
Indeed a collision between other sites gives a simple
cycle of twice the larger cost. The left images need
not be distinct.

### The possible directions in the limit

The law with neither an infinite start nor an infinite
end has probability zero. Otherwise condition on this
invariant event and use the first assignment. For
any \(n\) consecutive positions the marked count \(p\)
satisfies
\[
                       2p-p/2\le n+4C(K).
\]
This is the [matched-pair count](power_extras.md#tail-recursion)
at a power strictly greater than \(C(K)\) but at most
\(2C(K)\). The inequality passes to each fixed finite
window, since it concerns just recorded costs and the
apex cycles in the approximants are forbidden. Take
expectations, let \(n\) tend to infinity and then
\(K\) tend to infinity. The conditional marked fraction
would tend to one, impossible.

There cannot be an infinite start strictly to the left
of an infinite end. Two such long intervals would have
to cross on sufficiently large finite windows. On any
invariant event of positive probability where starts
exist, they occur arbitrarily far in both directions
almost surely, since an extremal position would have
a translation-invariant probability distribution on
the integers. The same holds for ends. Thus the two
types do not coexist. Reversing the original orientation
if necessary, suppose the invariant event \(A\) of
having infinite starts has positive probability. Reversal
uses the same fair law, since the choices of alternatives
can be made independently in advance at all parts. In
this orientation use the second assignment.

Write \(Q_i\) for an infinite start and \(S_i\) for its
complement. On \(A\) the second assignments stabilize at
each fixed position as \(K\) tends to infinity. Indeed
any finite part avoiding a crossing with the infinite
starts has none strictly inside it. Nearby infinite
starts on either side thus bound all finite parts meeting
a fixed position. The maximal finite parts in this
range eventually use exactly the same deterministic
routes. A site of \(Q\) remains unmarked and every site
of \(S\) receives an arm. Write \(R_i,F_i\) for the
events that position \(i\) is a right image, respectively
a left image, in this stabilized assignment. All
statements about these events are under the law
conditioned on \(A\), denoted by \(\Pr_A\).

Right images remain distinct, since any finite collision
would stabilize. Thus
\[
              \Pr_A(R_0)=\Pr_A(S_0)=1-\Pr_A(Q_0).
                                                               \tag{1}
\]
For instance, sum over possible displacements of the
unique preimage and translate each term by stationarity.
The finite-cutoff events \(R_0^K,F_0^K\) converge to
\(R_0,F_0\) in conditional probability. The probability
of a different assigned cost or marking status at zero
tends to zero by stabilization. Each such changed
position affects at most two old and two new images,
so the image claim follows by the same translation
count, without a moment bound on costs.

### Charging just one direction

For the *unconditioned* law at fixed cutoff \(K\), take
any finite list of powers \(D>C(K)\). We claim
\[
                 \sum_D\Pr(R^K_0\cap Q_{-D})\le 1 .           \tag{2}
\]
To prove this in the finite model instead of \(Q_{-D}\)
use a traversed split at \(-D\) of span **greater than
\(D\)**. The qualification is determined before its
fair choice. Given the root index, the original network
and the choices up to this split, at most one of its
two directions can lead to \(R^K_0\). The base of the
contributing arm lies strictly between \(-D\) and zero,
inside the chosen alternative. The rerouting at cutoff
\(K\) preserves the split and its chosen alternative.
The route from the split to this arm followed by the
arm reaches the apex in exactly \(D\) steps. Two possible
directions would give a simple cycle of length \(2D\),
since both the routes and the finite spare alternatives
used inside the respective children are private.

For completeness, condition the finite sample on
\(R^K_0\) of probability \(p>0\). The relative entropy
in bits of this conditioned law is \(\log_2(1/p)\).
Expose the root index, then the original independent
choices in traversal order. At each position of the
list with the indicated split, the conditional choice
is forced, costing one bit against its fair law. The
other terms in the entropy chain rule are nonnegative.
Multiplying by \(p\) gives an upper bound
\(p\log_2(1/p)\le1\), also valid for \(p=0\).
This proof does not condition on having an infinite
start. Pass to the limit with the fixed finite list
and use \(Q_{-D}\) as a subevent, giving (2).

It follows by (2) and the convergence of \(R_0^K\) that
\[
              \Pr_A(R_0\cap Q_{-D})\longrightarrow0
                    \quad(D=2^j,\ j\to\infty).
\]
Here one first fixes \(K\), bounds the conditioned
intersections for \(R_0^K\) by the unconditional ones
divided by \(\Pr(A)\), then lets \(K\) increase. By
(1) the events \(R_0,S_{-D}\) differ in probability
tending to zero. Apply this also at \(2D\), compare
\(S_{-D}\) and \(S_{-2D}\), and translate by \(D\).
We obtain
\[
 \Pr_A(S_0\mathbin{\triangle}S_{-D})\to0,\qquad
                       R_i=S_i\quad\text{almost surely}.     \tag{3}
\]

For each fixed \(K\), \(F_0^K,R_{2D}^K\) are disjoint
for all sufficiently large powers \(D\). The corresponding
arms have bounded costs and their bases are separated
by more than \(K\), so even the matched-pair exception
is unavailable. They would close a cycle of length
\(2D\). Pass to the stabilized images by the same
approximation as above. Since (3) gives convergence of
\(R_{2D}\) to \(S_0\) in probability, we have
\[
                          F_i\subseteq Q_i
                           \quad\text{almost surely}.       \tag{4}
\]
No reversed entropy inequality has been used.

### Two continuations at an infinite start

The event \(Q_0\) has positive probability by stationarity
and \(\Pr(A)>0\). Make the following coupling at zero in
the original unconditioned finite samples. When zero is
a start, keep the prefix, flip its fair choice, and
resample all later choices fairly and independently.
When it is not a start leave the sample unchanged. Both
marginals are the same, and the status and span of the
start agree. Take a subsequential joint limit of records.
On \(Q_0\) both samples are in \(A\). All their \(S_i\)
for \(i\le0\) agree, since the traversed part starting
at each such position was already determined before
the split choice. Also all stabilized arms at positions
strictly before zero agree in cost and marking status.
In fact for any fixed cutoff no rerouted part can cross
the split once its span exceeds that cutoff.

By (3), for any fixed positive \(i\) each sample's
\(S_i\) agrees in probability with \(S_{i-D}\) as
\(D\) increases through powers. This remains true
conditional on \(Q_0\) by positive probability.
The past agrees in the coupling, so **all** \(S_i\)
agree almost surely. Hence the two right image sets
are identical by (3). Since their right images from
the past are identical and injective, and zero itself
is unmarked, their right image sets from *strictly
positive positions* also agree.

Such a future right image cannot be at any power
\(P\ge2\). Otherwise in each continuation some positive
site strictly before \(P\) has the corresponding arm.
For a large enough fixed cutoff the two witnesses occur
in both cutoff assignments with positive joint probability
on \(Q_0\), if the stabilized event had positive probability.
They transfer to the coupled finite samples with the split
at zero of span greater than both \(P\) and the cutoff.
The two directions are opposite, so the two paths from
the split to the apex, each of length \(P\), give a simple
dyadic cycle. This proves the assertion for every power.

Translate the resulting almost sure assertion to every
infinite start. If any stabilized mark at \(j\) has cost
\(c\), (4) makes \(j-c\) an infinite start. The mark
projects to the right at \(j+c\), exactly the forbidden
power distance \(2c\) ahead of that start. Hence under
\(A\) there are no stabilized marks. Every position must
be an infinite start.

Finally this is impossible by the first-bivalent lemma
on the **original fair routes**. In the finite samples
conditional on a start at zero of span exceeding any
fixed threshold, the probability of a bivalent within
the next \(P\) positions is at least \(2^{-P}\), with
\(P>L\) fixed. Pass to the limit first, then let the
threshold grow. On \(Q_0\) this still gives positive
probability of a bivalent, which cannot be an infinite
start. The contradiction proves the theorem.
