# Two-ended blocks with unbounded finite pieces

**Theorem.** There is no unimodular random infinite locally
finite simple 2-connected two-ended graph of minimum degree
at least three, dyadic-free, for which every finite subgraph
passes the [two-site test](terminal_runs.md). A dyadic is a
power of two at least four. All cycles and paths are simple.

The [three-track argument](three_tracks_unit.md) excludes
three longitudinal tracks. We remove the bounded-piece
assumption from the exclusion in the
[two-track argument](two_tracks_unit.md).

## Spacing two forces diverging mean cost

Let \(c_1,\ldots,c_n\) be powers of two including possibly
one and two. Suppose \(2(j-i)+c_i+c_j\) is never a power
for \(i<j\). Then their mean tends to infinity as
\(n\to\infty\). Indeed with bounded mean take a subsequential
limit at a uniform index. Every fixed coordinate is tight,
and the ends disappear from fixed windows. The limiting
bi-infinite sequence is stationary, satisfies the same
exclusion and has finite mean by truncation.

Adjacent ones are forbidden. Thus the probability of a
one is at most half. At every even-cost site place the
integer \(c_i/2\), so for two such entries \(a,b\) at
\(i<j\) the quantity \(j-i+a+b\) is not a power. Retain
only entries less than a fixed power \(K\). In any interval
of \(t\) positions the [two-image bound](power_extras.md#tail-recursion)
gives at most \((t+2K)/2\) retained entries. Take expectations,
let \(t\) grow and then \(K\) grow. The probability of an
even cost is at most half.

Equality forces exactly one entry equal to one in every
neighboring pair almost surely. Condition on even cost at
the origin, restrict to even indices and halve the costs.
This gives another stationary law with the original exclusion,
since halving distances restores spacing two on the sublattice.
If the previous mean was \(M\), the new mean is \(M-1/2\).
Iteration is impossible.

There really are stationary examples of infinite mean.
Choose compatible uniform residues \(a\bmod 2^k\) for all
\(k\), by independent fair binary digits. Put
\(c_i=2^{\nu_2(i-a)}\), almost surely finite simultaneously.
Translations preserve this law. For different costs, the
valuation of \(j-i\) equals the smaller exponent, which
is then also the valuation of \(2(j-i)+c_i+c_j\). For equal
costs \(2^k\), the distance in indices is divisible by
\(2^{k+1}\), giving valuation \(k+1\) for the sum. In
either case the sum strictly exceeds the power of that
valuation. The probabilities of the costs \(2^k\) are
\(2^{-k-1}\).

## Finite bands with linear order

Consider a single finite band between two end-separating
pairs as in [the two-track proof](two_tracks_unit.md),
with the same convention on omitted components and virtual
edges. Let it have \(n\) vertices. We need no bound on
the orders of the finite two-pole expansions in its SPQR
path. Take reference through paths there and use the sum
of advances along them as a clock from zero to \(T\).
We claim that for any fixed \(A\), when \(T\) is sufficiently
large and \(n\le AT\), there is a small change or an armed
change as in [the node analysis](two_tracks_unit.md#options-at-the-nodes).

Suppose neither type occurs. All the node tests there
still apply, using power passages and arms of finite but
unrestricted lengths. The series (S) nodes advance by one
or two, the parallel (P) nodes are stationary, and the
rigid (R) nodes have incident marks and an exact slot of
length \(d\ge3\) opposite the shared site. In particular
\(T\) is independent of reference choices in this case.

Take a power rung at each P node. In each R take a power
rung at **every** interior position of its exact slot and
also the right endpoint if the next node is S. These
rungs can be chosen with private interiors except for a
matching of conflicts. Indeed use the
[matched-pair construction](power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion)
with the common stationary site as physical apex. Every
internal position either has its own decoration at a
bivalent or is a pole of a traversed parallel part.
At such a pole choose one parallel part there and use
the unused branch to the apex avoiding the other pole.
The outer right endpoint, when used, takes the outermost
unused branch. These arms exist by the
[unused-branch comparison](armed_slots.md#boundary-degrees-and-spare-arms)
with the [single-incidence clarification](nonbare_path.md#decorations-with-just-one-apex-incidence).
All unused branches chosen along the route have mutually
disjoint interiors, with disjoint decorations, except
when the two poles use the very same branch. The right
endpoint has no conflict since we omit the outer left
endpoint. At \(d=3\) the two interior positions have
their own decorations, since a smaller parallel part
would also need length at least three.

Let \(p\) count the rungs and \(r\) count the exceptional
pairs. The positions are distinct as in the two-track
count. Every two nonconflicting rungs give a simple cycle
of length their position difference plus their costs.
The sum of costs is at most \(2n+p\), by counting interior
vertices with multiplicity at most two and adding one
per rung.
Thus on a contrary sequence with \(T\to\infty\) and
\(n\le AT\), using \(p\le T+1\), the
[tail bound](power_extras.md#tail-recursion) with \(T+1\)
positions and minimum cost one gives
\[
                         2p-r-T=O(\sqrt T)
\]
as an upper bound. Each R contributes on its internal
positions alone at least
\[
        2(d-1)-\lfloor(d-1)/2\rfloor-d\ \ge\ d/8
\]
to this difference when \(d\ge4\), and at least one
for \(d=3\). Each S other than a possible first one
is paid for by a P or the right endpoint of an R
immediately preceding it, yielding one extra unit at
each S of advance one. No two S nodes are consecutive.
Thus the total R advance and the number of unit S
steps are \(O(\sqrt T)\).

The remaining S nodes have advance two and number
\(T/2-O(\sqrt T)\). They occur in alternating P and S
runs with \(O(\sqrt T)\) interruptions, since no two
P nodes are consecutive either. Consequently there are
linearly many P rungs in \(O(\sqrt T)\) lists of spacing
two. Within each list there are no conflicts. Lists
of length below \(T^{1/4}\) use only \(O(T^{3/4})\)
rungs. All longer lists have diverging mean cost by
the spacing result, contrary to the \(O(T)\) total.
This proves the claim.

## Applying the band bound

Take the [stationary choice of pairs](two_tracks_unit.md#stationary-choice-of-pairs)
with any fixed positive separation between their connected
hulls, conditioning on a positive-probability event of
bounded hull candidates and then rooting at a selected
anchor. The anchor intensity before the latter conditioning
is \(\rho>0\). Use every \(2k\)-th pair as a band endpoint.
There is an intervening connected guard as required for
the cap construction. The two end pairs are separated by
\(2k-1\) other disjoint pairs which every passage must
cross, so \(T\ge 2k\). The expected order of this longer
band is at most \((2k+1)/\rho\), by the same membership
transport from sites to anchors, including all intervening
sites. This estimate needs only local finiteness.

Choose \(A=4/\rho\), then \(k\) sufficiently large for
the finite band result. With positive probability \(n\le AT\)
by Markov's inequality. Thus with positive probability
a band has a small change or an armed change. Some fixed
finite type with such data has positive probability.
Under the \(2k\)-th successor shift, this type occurs
with positive asymptotic frequency on a positive-probability
event, and the sum of orders in the first \(j\) bands is
\(O(j)\) almost surely by integrability and stationarity.
Use arbitrary fixed baselines in all other bands. The
[closure through recurrent bands](two_tracks_unit.md#closing-through-recurrent-bands)
therefore applies as written. Only the fixed recurring
type needs a switch and bounded costs. It yields a simple
dyadic cycle, a contradiction.
