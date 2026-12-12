# Residues of repeated turns on the stationary core

Use the [decorated incidence tree and core](apex_limit.md).
In particular the physical graph and its augmentation joining
all marks to one common apex have no simple cycle of dyadic
length, meaning a power of two at least four. The core \(K\)
is a locally finite tree of minimum degree two. Each core
center represents a finite 2-connected block. A live corner
is one incident to the center in \(K\).

For each ordered pair of distinct live corners of a block,
a turn can use **any** simple physical path between the two
corners in that block. An ordinary bridge has its single
length one. Let \(g\) be the gcd of all differences of
lengths available on the same turn, over the entire core
in the given realization. Use \(g=0\) when all these
differences vanish.

**Claim.** Almost surely on \(g>0\), fix any oriented
turn and any path realizing it, with positions measured in
edges from its start. At positions \(x_i,x_j\), allow arms
of positive integer costs \(c_i,c_j\) to the apex. Each arm
is a simple path meeting the chosen path only at its base.
Use arms inside this block and its corners'
[finite groups](apex_limit.md#power-costs-at-the-actual-physical-joints)
before reaching the apex. For a bridge use its ends' groups.
These supports keep the arms private from the other turns
on the chosen double ray, apart from a possible shared endpoint at the base. The
positions may be endpoints, may coincide, and **the two arms
need not be disjoint from one another**. Then
\[
                       c_i+c_j+x_j-x_i                         \tag{1}
\]
is not congruent modulo \(g\) to arbitrarily large powers of
two. The order of the two positions is unrestricted. In
particular if \(q\) is the largest power of two dividing
\(g\), each arm whose cost \(c\) is a power of two satisfies
\[
                               c<q/2.                         \tag{2}
\]

The claim holds for every turn and choice described above
in almost every decorated environment. It needs the freedoms
of choosing nonshortest paths and of using the two arms on
**different occurrences** of the turn. It does not assume
that the law is ergodic or that a fixed orientation is seen
from every initial directed edge.

## A walk with finite mean physical duration

Use the unimodular tree law, degree notation \(d_K\),
normalization \(\lambda\) and stationary directed-edge
law of [the core construction](apex_limit.md#stationarity-on-the-core-with-all-attachments).
Keep the same directed-edge marginal. At a physical vertex
choose uniformly among neighbors other than the incoming
one. At a center with block order \(s\) and \(k\ge2\)
live corners, fix a spanning tree of the block and a cyclic
order of its live corners given by their first appearances
on a tour of this tree traversing each edge twice. These
choices can be made equivariantly using independent continuous
labels, retained with the environment. Adding such labels
preserves the mass transport identity by averaging over them.

On arriving from one live corner, with probability \(1/s\)
choose uniformly among the other live corners. Otherwise
choose its predecessor or successor in the cyclic order with
equal probability, also when they coincide. The transition
matrix on the live corners is symmetric with row and column
sums one. Thus the directed-edge law is stationary, with
reversible windows by the same argument as for the uniform
kernel. Every nonbacktracking transition has positive
probability. The walk \((V_t)_{t\in\mathbb Z}\) is a double
ray and never revisits a center.

Assign a duration \(a_t\) at time \(t\). At a center it is
the shortest physical length of the turn from \(V_{t-1}\)
to \(V_{t+1}\). At a physical vertex put \(a_t=1\) for an
outgoing bridge and \(a_t=0\) when entering a center. Thus
each bridge or center traversal has one time at which it
is recorded. The sum of durations from the time of one
recorded turn through the time just before another counts
the shortest physical distance **along these turns** between
their starts.

The mean duration is finite. Conditional on a rooted center
the incoming corner is uniform. The sum of the distances
between successive live corners in cyclic order is at most
\(2(s-1)\) by the tour. Thus the mean duration at that center
is at most \(1+2s/k\). The directed-edge root bias multiplies
this by \(k/\lambda\), and \(k+2s\le3\deg_T\) at centers
in the full incidence tree \(T\), of finite expected degree.
Physical vertices contribute at most one in the walk law.
At least one of every two successive durations is positive,
so by the pointwise ergodic theorem
\[
           S_n=\sum_{t=0}^{n-1}a_t,\qquad
           S_n/n\longrightarrow \mu\in[1/2,\infty)
                                                               \tag{3}
\]
almost surely. The limit can depend on the sampled walk.

## Seeing the gcd of the full environment

For each integer \(d\ge1\) let \(A_d\) be the event that
all turns on the two-sided walk have all their length
differences divisible by \(d\). This is invariant under time
shift and reversal. Up to null events it is determined by
either the future or the past separately. Indeed, by
recurrence in both directions, a violation at any time
would recur infinitely often in each direction, taking
the countable union over possible initial times.

Condition on the directed edge \((V_0,V_1)\) in the full
labelled environment. The two sides of the walk are
conditionally independent by its Markov construction.
Consequently the conditional probability \(h\) of \(A_d\)
equals its square, so is zero or one and agrees almost
surely with the event indicator. By stationarity and
invariance, \(h\) agrees at successive directed edges.
Full support gives agreement for **each** possible next
edge almost surely. Reversibility and reversal invariance
also give \(h(x,y)=h(y,x)\) almost surely.

These properties extend simultaneously throughout the
core. Indeed a null set for the stationary directed edge
is avoided almost surely after any finite sequence of
transitions and reversals, since each operation preserves
the directed-edge law. Each specified admissible sequence
of edges has positive conditional probability, and these
operations reach all directed edges of a connected tree.
Apply the same observation to the null event that \(h=1\)
at the incoming edge of a violating transition of positive
probability. Thus \(A_d\) holds exactly when **every**
core turn has all its differences divisible by \(d\).
Intersect over all \(d\). The gcd observed on the walk
is almost surely \(g\), including the case \(g=0\).

## Repetition and independently available increments

For each positive integer \(b\), record the event that
the turn now being traversed offers an increment \(b\)
above its shortest physical length. These increments have
the same gcd as all pairwise differences. Almost surely,
each increment observed anywhere has positive limiting
frequency in the future. In fact the ergodic theorem
applied to an event gives its conditional probability
given the invariant sigma field, and the event itself has
probability zero where this limit is zero. Use stationarity
and countably many events and initial times.

On \(g>0\) there are finitely many observed positive
increments \(b_1,\ldots,b_h\) with gcd \(g\), by stabilization
of positive integer gcds. For almost every walk there is
\(\delta>0\) such that for every large \(n\), the turns at
times \(1,\ldots,n-1\) can supply any sufficiently large
multiple of \(g\) at most \(\delta n\) as their total
increment. To see this, choose \(\delta\) so small that
each listed increment has at least \(2h\delta n\)
occurrences there. Greedily reserve disjoint pools of at
least \(\lfloor\delta n\rfloor\) for each increment.
All sufficiently large multiples of \(g\) are nonnegative
integer combinations of the listed increments. Indeed
after dividing by \(g\), their nonnegative combinations
cover every residue modulo \(b_1/g\), since in a finite
group they generate a subgroup and their gcd is one.
Fix one representative per residue and add copies of
\(b_1/g\). Before normalization, any representation of
a total at most \(\delta n\) uses at most
\(\lfloor\delta n\rfloor\) copies of any increment.
All choices concatenate independently since different
turns on the ray traverse different blocks, sharing at
most consecutive joints.

To repeat a chosen pattern **at the same cumulative
residue**, fix any positive integer \(d\) and augment
the stationary walk by an independent uniform initial
residue \(z\) modulo \(d\), updating it by addition of
\(a_t\) on each step. This extension is stationary because
translation preserves the uniform law, even conditionally
on the underlying walk. A pattern specifies a recorded
turn admitting a physical path of given length \(l\),
the two positions and specified arm costs, with the stated
privacy. These are countably many events, described by
finite witnesses in the decorated block and groups. Use
the same ergodic-theorem observation for each pattern
together with each initial residue. Since there are finitely
many residues, almost surely whenever that pattern occurs
at time zero the set of later times \(n\) with the same
pattern and \(S_n\equiv0\pmod d\) has positive limiting
density. Take the intersection over all \(d\), patterns
and initial times. In particular this holds for the
possibly random integer \(d=g>0\).

## Closing at a prescribed residue

On such a walk take the first chosen occurrence at time
zero and a matching later one at time \(n\), with
\(S_n\equiv0\pmod g\). Use the first arm at the former,
follow the selected path to its end, take the intervening
turns initially at their shortest lengths, then take the
second chosen path up to its second arm and return to
the apex. The length before varying the middle is
\[
      B_n=S_n+(l-a_0)+c_i+c_j+x_j-x_i .                     \tag{4}
\]
The excess \(l-a_0\) is a multiple of \(g\), even when
the first chosen path is not shortest. The two occurrences
are far apart for large \(n\). Their private arms have
disjoint interiors, and the resulting cycle is simple.
By (3), \(B_n/n\to\mu\).

Suppose there are arbitrarily large powers \(D\) congruent
to (1) modulo \(g\). For each sufficiently large such
\(D\), choose a matching recurrence time in
\[
      \frac{D}{\mu+2\delta/3}\ \le n\le      \frac{D}{\mu+\delta/3}.
\]
The interval has length proportional to \(D\), so positive
limiting density gives such a time by subtraction of the
two prefix counts. Then \(D-B_n\) is a positive multiple
of \(g\), tends to infinity, and is at most \(\delta n\).
Realize it on the intervening turns to obtain a forbidden
dyadic cycle. This proves (1) on the walk. Since every
oriented turn has positive transition probability at its
incoming directed edge, the same full-support and reversal
argument as above transfers the conclusion to all turns
of almost every environment.

The assertion also transfers from the directed-edge law
to the original tree law. A component event null under
the former has zero probability with the tree root in
the core, by the strictly positive degree bias there.
On that event send one unit from each vertex to its
nearest core vertex. The expected inflow at the tree
root is zero. Unimodularity makes the expected outflow
zero as well, proving the transfer.

Finally, taking the same power-cost arm twice gives
residue \(2c\). If \(2c\ge q\), then \(q\mid 2c\).
As \(g/q\) is odd, arbitrarily large powers of two are
congruent to \(2c\) modulo \(g\), by multiplying \(2c\)
by powers of two congruent to one modulo \(g/q\).
This contradicts (1), proving (2).
