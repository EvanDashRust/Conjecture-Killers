# Excluding a stationary system of lines at arbitrary degrees

Let the unimodular law be as in [positive metric speed](line_speed.md).
Thus the graph is infinite, locally finite, simple, one-ended,
2-connected, of minimum degree at least three, with no simple
cycles of length a power of two at least four. The lines are a
jointly unimodular family of disjoint oriented double rays.
Assume a jointly unimodular sequence of edge sets whose removal
gives finite components and whose expected incident counts at
the root tend to zero. The sets need not be nested.

**Theorem.** Almost surely there are no lines.

We use the [private switches and balanced subdivisions](../shore_push/PrivatePortsOnDiffuseLines.md)
from the bounded degree argument. There is no hypothesis on
the number of contacts of any pair of lines or their frequency.
We give a selection argument for switches avoiding other
retained lines and a metric bound on how many contacts can
occur in two long intervals. These replace the diffuse and
recurrent partner alternatives. All lengths count real edges
of simple paths and cycles.

## Positive density of disjoint changes

Suppose the line event has positive probability. We use
stationarity on the oriented line conditional on a line root,
by mass transport. A covariant property holding almost surely
at a typical line site holds at every line site simultaneously.
Indeed the set of exceptions would otherwise be visible by
sending mass to nearest exceptions. This applies also after
any of the independent decorations below. In particular for
each of a countable list of indicators, the frequencies in
both directions along each line exist and agree, by the ergodic
theorem. Existence of an occurrence anywhere on that line
implies positive frequency almost surely. Conditional on the
shift-invariant event of frequency zero the probability of
an occurrence at any fixed index vanishes.

We also use the following consequence of
[the speed theorem](line_speed.md#finite-multiplicity-is-impossible).
Any covariantly selected subfamily of the lines is empty or
infinite almost surely. Apply that theorem retaining just the
subfamily. It permits the full ambient graph and extra marks.

Some finite section of each line admits two replacements
differing in length by exactly two. They avoid the rest of
that line but may meet other lines. This follows directly
from [the stationary ingredients](line_speed.md#stationary-ingredients),
pairing two disjoint step-one sections if needed. Use the
union of the original section and the two options as support,
and the initial site in the line direction as anchor.

For some fixed bound \(M\) there is positive probability of
a root anchor with support of order at most \(M\).
Select one such switch per eligible anchor using iid labels.
Keep switches with strict priority minimum among all switches
with intersecting support. Each has finitely many competitors
by local finiteness and bounded support, so a positive
probability of selection. The supports are now globally
vertex-disjoint. For some fixed \(0<\alpha\le1\), with positive
probability there are lines having frequency at least
\(\alpha\) of selected anchors. Call these lines good.
By the subfamily observation there are then infinitely many.

## Two lines retaining switches

For a good line \(L\), call another line \(U\) heavy for it if
the upper frequency in the positive direction on \(L\) of
selected anchors whose support meets \(U\) is at least
\(\alpha/8\). Each \(L\) has at most \(8M/\alpha\) such partners
almost surely. To justify the bound despite the upper limits,
give all lines independent uniform colors in \([0,1]\).
For each dyadic interval of colors test whether a selected
support meets another line whose color is in that interval.
These frequencies exist almost surely in both directions
by the countable stationarity observation. In any dyadic
partition the sum of the frequencies is at most \(M\), by
the size bound at each anchor. Any finite list of different
partners eventually lies in distinct bins, and each bin's
frequency dominates the upper frequency of visits to that
partner. This proves the bound.

There must therefore be good lines \(L,U\) with neither heavy
for the other, by counting directed pairs in a sufficiently
large finite list. In the connected graph take a finite path
between them, with no other visits to either line, by trimming.
It can meet other lines. We show there is positive probability
of two retained lines joined by such a path avoiding all
other retained lines, with positive densities of switches
on both lines missing every other retained line.

Independently retain whole lines with probability
\(0<p<\alpha/(32M)\). Keep only switches on retained lines
that avoid the other retained lines. Given the previous
data, consider a pair and a path as just described.
The event that the two lines are retained and all other
lines touched by the path are discarded has positive
conditional probability. Under this condition the loss of
anchor frequency on each of the two lines has conditional
expectation at most
\[
                       \alpha/8+Mp .
\]
Indeed meetings with the other prescribed line cost at
most the first upper frequency. Each remaining support
tests at most \(M\) further lines, each retained with
probability at most \(p\). Take averages along the line
and use bounded convergence for the total loss. The
frequencies after retention exist almost surely on all
lines, hence also conditionally on almost every initial
realization and the indicated positive-probability color
event. All lines and finite paths in a realization form
countable sets. The pair and the path are used only to
lower bound existence probability, with no distinguished
choice in the law.

By Markov's inequality the probability that either loss is
at least \(\alpha/2\) is less than one. This proves the claim
with density at least \(\alpha/2\) on each of the two lines.

## Private connecting paths and regular endpoints

Call a path as in the claim a corridor. For some fixed
\(h\) there is positive probability of a corridor of length
at most \(h\) with both endpoint lines of retained switch
density at least \(\alpha/2\). Take all such corridors and
thin by independent priority minima on vertex intersection.
The competitors of each are finite, so a nonempty family
has positive probability. The corridors are vertex-disjoint
and their interiors miss the retained lines.

Independently flag these corridors with probability
\(0<q<\alpha/(32M)\). Keep the flagged corridors, and drop
every switch meeting any of them. With positive probability
some kept corridor has remaining switch density at least
\(\alpha/4\) on each endpoint line. Indeed, given the previous
data, require one such corridor to be flagged. It directly
removes at most \(h+1\) switches. Every other switch sees
at most \(M\) corridors. On each line the expected frequency
lost is thus at most \(Mq\), by bounded convergence as above,
so the claim follows by Markov's inequality. Discard
corridors failing this density test. Every remaining switch
avoids **all** remaining corridors, including their endpoints.

Replace each switch by its shorter option as baseline.
For accounting along a retained line, assign each original
edge in a switch section the shorter option length divided
by the number of edges in that section. Other edges have
weight one. These weights lie in \([1/M,M]\) so have a
two-sided average \(\lambda_L\) on every retained line \(L\).
Between corridor endpoints on a line the sum of the
weights is the actual baseline length, since no switch
section contains an endpoint. Put
\[
          a=\alpha/8,\qquad \delta=a/(M+h),\qquad
          \xi=\delta/100 .
\]

There are fixed \(v_0>0\) and \(R\) such that with positive
probability a corridor satisfies the following tests at
both endpoints. The speed \(v_L\) of its line is at least
\(v_0\). In either direction from the endpoint and for
every span \(x\ge R\),

* at least \(a x\) whole switch sections occur,
* the weight sum lies within relative error \(\xi\) of
  \(\lambda_L x\),
* the graph distance between the sites lies within relative
  error \(\xi\) of \(v_L x\).

These follow by the frequency and weight limits, the positive
speed theorem, and a countable exhaustion. For the first
test at most \(M\) anchors near the far end need be discounted.
Increase \(R\) to ensure \(2h\le \xi R\min(v_0,1/M)\).
Thin the passing corridors once more by independent priority
minima, declaring conflict at endpoint separation less than
\(R\) on a common line. Conflicts are finite and positive
probability of nonemptiness is preserved. By visibility
their endpoints have positive root probability \(\beta\).

Thus in any simple tour made of distinct such corridors
and mutually disjoint line segments joining their endpoints,
the baseline length \(B\) satisfies
\[
              B\le (M+h)T ,
\]
where \(T\) is the sum of the original line spans. There
are at least \(aT\) independent increments of two, and
hence if \(B\) is even every even integer from \(B\) through
\((1+\delta)B\) is available. All choices are simple. The
parts on the same line use disjoint sections, and all
switches miss the remainder of their own line, the other
retained lines, each other and the corridors.

## Polynomial savings on repeated contacts

Fix two retained lines \(L,U\). In any interval of \(K\)
sites of \(L\) the number of retained corridor endpoints
whose partner is on \(U\) is at most
\[
                       C K^{1-\epsilon}                       \tag{1}
\]
for fixed \(C,\epsilon>0\) independent of the lines and
interval. No control on the order of contacts on \(U\)
is needed.

Use a reference endpoint on each of the two lines and
record signed baseline coordinates by summing weights.
The coordinates at all corridor endpoints are integers.
Color a corridor between these lines by the parity of
the sum of both coordinates and its own length. For two
of the same color, the two line segments and two corridors
give an even baseline. Write \(x,y\) for the absolute spans
on \(L,U\) respectively. Both are at least \(R\).
The two ambient distances differ by at most \(2h\), so
\[
        (1-4\xi)v_L x \le v_U y \le (1+4\xi)v_L x .
\]
Indeed the upper ratio is at most \((1+2\xi)/(1-\xi)\),
the lower at least \((1-2\xi)/(1+\xi)\). With
\(w=\lambda_L+\lambda_U v_L/v_U\) the resulting baseline
therefore obeys
\[
                (1-8\xi)wx\le B\le (1+8\xi)wx,
\]
using the weight estimates and \(2h\le\xi x/M\).
Put \(u=1+8\xi\) and \(v=(1+\delta)(1-8\xi)>u\).
Consequently the distances \(x\) in this color class
avoid every interval
\[
                     [D/(vw),D/(uw)]
\]
for dyadics \(D\), by the available even lengths.

In any real interval of sufficiently large length \(s\)
meeting the color class, take one of its points. One
direction has room at least \(s/2\). Choose the largest
dyadic with \(D/(uw)\le s/2\), which exists uniformly
for large \(s\) since \(w\ge1/M\). Then \(D/(uw)>s/4\),
so there is an empty subinterval of length at least
\((1-u/v)s/4\). Take a fixed integer \(b>12/(1-u/v)\).
Among the \(b\) equal subdivisions at least one is
empty. Iteration to bounded length gives
\(O(K^{\log_b(b-1)})\) occupied integer sites per color.
This proves (1) after summing over the two colors.

## Passing to a finite graph

For each large integer \(K\) divide every retained line
into blocks of \(K\) consecutive sites, using independent
uniform phases. The set of first sites of blocks has
root probability at most \(1/K\) by mass transport within
the blocks. Use the assumed finite-component edge deletion
at sufficiently small expected incident count for this
fixed \(K\). Drop corridors that use a deleted edge or
have an endpoint block broken by deletion of an internal
line edge. Each deleted edge spoils at most one corridor
directly and at most \(K\) in a broken block. Indeed every
site is used as endpoint at most once. Sending one unit
from each lost endpoint to a responsible edge end bounds
the lost root probability by \(2(K+1)\) times the expected
incident count. Choose this small enough to retain at
least \(\beta/2\) endpoint probability.

Each surviving corridor and both its endpoint blocks are
in a common finite component. In some such component the
ratio of the number of surviving endpoints to the number
of whole unbroken blocks is at least \(\beta K/4\).
Otherwise send both endpoint counts and first-site counts
uniformly over the corresponding finite component, obtaining
a contradiction on taking expectations. Make a simple graph
on those blocks with one edge per joined block pair, retaining
one realizing corridor. By (1) its average degree is at least
\(\beta K^{\epsilon}/(4C)\).

A simple cycle of this graph traverses each visited block
once, making the turn on the line between its two sockets.
This gives precisely a tour of the type above with all
its choices. Some switches may leave the finite component,
which does not affect their privacy or the physical cycle
in the original graph. For every transition through one
block the baseline turn depends only on those two sockets,
and has cost at most \(MK\).

## Selecting the scale

Apply the balanced subdivision theorem of
[Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012)
as in [the line-block proof](../shore_push/PrivatePortsOnDiffuseLines.md).
A finite simple graph of average degree \(d\) sufficiently
large contains a subdivision of a clique of order
\(\Omega(\sqrt d)\) with a common number \(\ell\) of edges
on each subdivided clique edge. Thus our clique has order
\(\Omega(K^{\epsilon/2})\).

Group distinct branch vertices in pairs \(L_i,R_i\) called
stations. To visit station \(i\) use its fixed chain
\(L_i R_i\), then for a move to \(j\) use the chain
\(R_i L_j\). A directed tour of distinct stations gives
a simple cycle in the block graph. Assign to a directed
move \(i\to j\) the cost of the two indicated chains,
including all interior turns, plus the turns at \(R_i\)
and \(L_j\). The latter are determined by this move since
the other chain at each branch vertex is fixed. The costs
are additive on tours. Each directed cost is an integer
between \(2\ell\) and \(2\ell(h+MK)\).

Use [the balanced station calculation](../shore_push/BalancedStationCostAudit.md)
with zero endpoint loss. Explicitly, split the stations into
two equal classes, dropping at most one, and color every
cross pair by the geometric bins of ratio \(1+\eta\)
and the parities of both directed costs, with
\(0<\eta<\delta\). There are \(O((1+\log K)^2)\) colors.
For every fixed \(s\), if \(K\) is large the largest color
contains a complete bipartite graph with \(s\) vertices
on each side. Indeed for side size \(t\) and \(q'\) colors,
the sum over one side of the numbers of \(s\)-subsets of
neighbors in this color is at least
\(t\binom{\lfloor t/q'\rfloor}{s}\) by convexity. This
exceeds \(s\binom ts\) since \(t\) grows polynomially
and \(q'\) at most polylogarithmically in \(K\).

Let \(z\) be the sum of the two lower bin endpoints,
taking the bins from \(2\ell\). A tour alternating between
\(j\) distinct stations from each side has baseline in
\([jz,(1+\eta)jz]\), even for even \(j\). Take the largest
dyadic \(D\le(1+\eta)sz\). For sufficiently large fixed
\(s\) the interval
\[
             [D/((1+\delta)z), D/((1+\eta)z)]
\]
lies in \([2,s]\) and has length greater than two. Choose
an even \(j\) there. The tour can be adjusted to exactly
\(D\), a contradiction. This proves the theorem.

## Application to path limits

In [the path limit](path_mesh.md#path-order-and-the-limit)
the required edge deletions exist by the sequence form of
[fragmentation](hyperfinite.md) after enlarging the initial
deleted set and taking the degree-frequency subsequence there.
The local tests of the mesh allow all its bounded one-defect
comparisons. For budgets tending to zero take the corresponding
finite edge deletions in each approximant, passing to a
diagonal joint local limit with the path labels. The uniform
bound on the component order for each budget passes by
finite tests. The expected incident count is at most twice
the budget by truncation. Conditioning on a positive-probability
invariant event only multiplies this bound by a fixed factor.
All iid decorations used above can be made independently
after this joint limit.

Consequently the one-ended alternative carrying lines in
[the local interpolation reduction](local_reservoir.md#what-remains-for-interpolation)
is impossible. The argument only needs the one-ended graph
hypotheses of the speed theorem and the indicated finite
component approximations on that event.
