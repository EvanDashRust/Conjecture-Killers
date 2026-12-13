# Positive metric speed on every stationary line

Consider a unimodular law on infinite locally finite simple
2-connected **one-ended** graphs \(B\) of minimum degree at
least three, without simple cycles of length \(2^k,\ k\ge2\).
Retain a decoration by pairwise vertex-disjoint oriented
double rays called lines. They need not cover \(B\). We
require that the decorated law be unimodular.

**Theorem.** Almost surely, on **every** line
\(L=(x_i:i\in\mathbb Z)\) there is a \(v=v_L>0\) with
\[
     \max_{-r\le i,j\le r}
       \left|d_B(x_i,x_j)-v|i-j|\right|=o(r).
\]
Moreover the number of lines is either zero or infinite.
The estimate uses distance in the full graph, including
shortcuts through other lines. There is no finite comparison
test or degree bound in this theorem.

In the [missing-target reduction](local_reservoir.md)
it follows that every limit component carrying a line has
**infinitely many lines, all of positive metric speed**.
This is a restriction on obstructions to exact interpolation.
It does not give a uniform lower bound on the speeds.

## Stationary ingredients

If the root can lie on a line, condition on that event,
root its line at \(x_0\), and work with the stationary shift
along it, by mass transport. Any almost sure assertion at
a line root holds at every line site almost surely by mass
transport. The subadditive ergodic theorem applied to graph
distances gives
\(d_B(x_0,x_j)/j\to v\in[0,1]\) as \(j\to+\infty\), also
in mean. The speed is invariant under shifts. In fact the
uniform estimate of the theorem holds with this \(v\).
For each rational \(\epsilon>0\), call \(i\) good if all
distances from there to the right of span at least \(K\)
are within \(\epsilon\) times the span of the speed prediction.
For some finite \(K\) the good indices have positive limiting
frequency in both directions, by the ergodic theorem and
exhaustion, also in the nonergodic case. Thus every point
of \([-r,r]\) is within \(o(r)\) of a good start at or to
its left. This follows by applying the frequency limit on
a fixed mesh and then refining it. Moving the start back
this far costs at most \(o(r)\) in the estimate, plus
\(O(K)\) for small spans. Let \(\epsilon\) decrease to zero.

We will use the following choices on a typical line.
For \(a\le 0\le b,\ m=b-a\to\infty\), the first
\(\lfloor m/8\rfloor\) edges of the interval from \(a\)
to \(b\) contain at least \(\beta m\) disjoint sections
with two replacement paths differing by \(h\), where \(h=1\)
if \(B\) is nonbipartite, and \(h=2\) otherwise.
The paths miss the rest of this line but can use other
lines. The supports (sections and both choices) are
pairwise vertex-disjoint and bounded in order by a fixed
\(C\). The constants \(C\) and \(\beta>0\) may depend on
the realization.

Indeed the [small patch](universal_turns.md#a-small-step-despite-finite-traps)
provides two interchangeable passages differing by one
or two with disjoint escapes. In the nonbipartite case
also use any odd cycle with two disjoint escapes. The
[finite puncture and collar](local_reservoir.md#the-line-event-cannot-have-marks)
put each kind of change separately on \(L\), between
first and last visits, with other lines unrestricted.
Any such finite pattern recurring somewhere along this
line has positive frequency for some fixed support bound.
Here and below this use of stationarity follows by taking
countably many bounds. Conditional frequency zero gives
zero probability at any index on that invariant event.
If necessary take one odd difference \(2q+1\) and \(q\)
disjoint changes of size two farther along the line,
also avoiding that odd support. This is possible since
bounded supports at far indices escape any fixed finite
set by local finiteness. Taking the larger odd choice
against the larger even choices gives step one on a
single finite section spanning all of them.

Thus starts of \(h\)-changes of bounded support have
positive frequency. Bound also the order of the ball
of twice that bound at the start, retaining positive
frequency by exhaustion. As above, this gives linear
counts on every interval of fixed positive relative
size within \([-m,m]\). Greedy thinning now gives the
asserted disjoint supports.

## Two consequences of zero speed

Work on the event \(v=0\), assuming it has positive
probability. We first show that a typical origin lies
inside intervals \([a,b]\) of unbounded spans \(m=b-a\)
closed by **ears** \(Q\) of length \(o(m)\). Here an
ear runs from \(x_a\) to \(x_b\) missing the whole line
internally. Indeed a shortest route from \(x_0\) to
\(x_s\) has length \(o(s)\). Its successive visits to
the line give index intervals covering \([0,s]\).
For each fixed \(\epsilon\in(0,1)\), all intervals
whose route cost is at least \(\epsilon\) times the
span cover together only \(o(s)\) unit gaps. Thus the
stationary probability that the gap at zero belongs
to some cheaper interval is one, by averaging over
the \(s\) gaps. Take \(\epsilon\) down to zero. The
spans then diverge since each cost is positive.

Second, we can compress an arbitrary suffix of such an
interval, while avoiding the interior of \(Q\). Precisely,
for every \(\tau>0\), for all sufficiently large such
intervals and any \(c\in[a,b]\), there is a simple path
from \(x_c\) to \(x_b\) of length at most \(\tau m\)
meeting \(L\) only in \([c,b]\), and meeting \(Q\)
only at \(x_b\) when \(a<c\).

To prove this, fix rational \(0<\delta<\min(\tau/10,1/10)\).
For some fixed \(w\) the starts \(i\) with
\(d_B(x_i,x_{i+w})\le\delta w\) have frequency greater
than \(1-\delta\). Indeed at a typical site all large
\(w\) work, so this follows by exhaustion and stationarity.
Require also that the radius-\(2w\) ball about \(x_i\)
has order at most \(J\) and meets the line only at indices
within \(K\) of \(i\). Some fixed \(J,K\) suffice with
frequency greater than \(1-2\delta\), by local finiteness.
Use a shortest path at each good start, but disallow
any choice meeting the interior of \(Q\). This last
restriction makes only \(o(m)\) starts unusable. For
each site of \(Q\), if any such start lies within \(w\),
all of them within \(w\) of that site are in the chosen
start's \(2w\)-ball and hence number at most \(J\).

Partition the suffix into consecutive \(w\)-edge pieces,
allowing partial pieces at the ends. Choose the offset
modulo \(w\) minimizing the number of unusable full
pieces, including as unusable the starts within \(K+w\)
of either endpoint. There are at most \(4\delta m+o(m)\)
unusable starts in all, by the frequency estimate on
\([-m,m]\) and the new exclusions. Thus at most
\((4\delta m+o(m))/w\) unusable full pieces remain.
Follow the original line on these and the partial pieces,
and use the shortest routes on the rest. This costs at
most \(5\delta m+o(m)\) and stays off the line outside
the suffix. Erase loops to get the stated path. No
disjointness between the shortest routes was needed.

## Exact dyadic closure

In one of the intervals above take a dyadic \(D\)
in \([m/4,m/2]\). Fix a sufficiently small \(\lambda>0\)
with \(2\lambda<\beta\) and \((C+3)\lambda<1/16\).
Choose \(\lfloor\lambda m\rfloor\) of the disjoint
switches in the first eighth, discarding those hitting
\(Q\) first, which number only \(o(m)\). Write \(A\) for
the total signed change from using the shorter version
of each, so \(|A|\le C\lambda m\). Choose \(c\) by
\[
            c-a=D-A-\lfloor\lambda m/2\rfloor .
\]
This leaves the whole switch region in the prefix and
a nonempty suffix. Compress the suffix with
\(\tau<\lambda/(20(C+1))\). It hits at most \(\tau m+1\)
switches, which we discard, restoring their original
sections. The prefix, compressed suffix and \(Q\)
now form a simple cycle with all remaining choices
independent. Indeed the suffix misses the open prefix
on the line, and switches still in use avoid the suffix
and \(Q\).

The new minimum length differs from
\(D-\lfloor\lambda m/2\rfloor\) by at most
\((C+1)\tau m+o(m)\), including the restored costs,
the suffix and the ear. We still have at least
\((\lambda-\tau)m-O(1)\) independent increments of
\(h\). Thus \(D\) is in the resulting progression,
since for \(h=2\) every cycle is even. This is a
contradiction, proving strict positivity.

## Finite multiplicity is impossible

Suppose there are exactly \(k\) lines, \(0<k<\infty\),
on an event of positive probability. Condition on this
invariant event. Give the lines a uniform random ordering,
constant over the component, preserving unimodularity.
Use nearest-line-site cells with ties broken by iid
priorities as in [the mesh proof](path_mesh.md#two-ends).
The cells are finite and on each line their radii satisfy
\(r_i=o(|i|)\) in both directions. This uses the finite
mean of cell order conditional on a line root and
stationarity, and does not require independence.

Choose arbitrary index origins. For any other line \(L'\),
the minimum distance \(s\) to the first line \(L\) is
attained. The indices on \(L\) attaining this distance
have positive frequency in both directions by stationarity,
since the second line in this comparison is distinguished
invariantly by its number. Apply the argument at all fixed
possible values of \(s\). Thus every \(x_i\) on \(L\) is
within \(o(|i|)\) of some \(x'_{f(i)}\) on \(L'\), by
moving along \(L\) to such a contact. By the speed formula
at the two origins
\[
                 v'|f(i)|=v|i|+o(|i|).
\]
The sign of \(f(i)\) must be eventually constant on each
tail. Otherwise consecutive sites have approximating sites
of opposite signs with linear index separation, impossible
by the uniform estimate on \(L'\). The signs on opposite
tails must be different, by comparing the approximations
for \(i,-i\) and using both uniform estimates. Reverse
the numbering of \(L'\) if needed. It follows by taking
\(i\) nearest \(v'j/v\) that
\[
          d_B(x'_j,x_{\mathrm{round}(v'j/v)})=o(|j|).
\]

Align every line this way. Two cells with indices of
opposite signs and both large in absolute value cannot
be adjacent. Indeed their centers would be at distance
\(o(|i|+|j|)\), whereas their approximations on \(L\)
are at distance at least a positive constant times that
sum. There are only finitely many line pairs, so deleting
all cells with index in a sufficiently large finite
central range separates the two tails of \(L\). This
contradicts one-endedness and completes the proof.
