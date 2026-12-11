# Exact lengths from doubled links between disjoint claws

**Written result, 2026-12-11.** Let \(G\) be a finite simple graph
without a square or octagon. Choose any family of vertex-disjoint
copies of \(K_{1,3}\), each with a specified center and three leaves.
Additional edges in \(G\) are allowed. Form a simple graph \(R\) on
the claws by joining two when there are **at least two** links between
their respective leaves. A link is an actual edge of \(G\).

For every even cycle of length \(n\) in \(R\), **every even number
from \(2n\) to \(3n\) is a simple cycle length in \(G\)**. More
precise lengths follow below. Thus a graph avoiding all dyadic cycles
has no such \(n\) in any interval
\[
               2D/3\ \le n\le D,\qquad D=4,8,16,\ldots .
\]
Indeed the cycle of length \(2D\) would be present. The exclusion
concerns **even** \(n\). No minimum degree, completion hypothesis or
comparison to a smaller graph is used here.

**Consequence across all scales.** If \(R\) has any nonempty subgraph
of minimum degree at least two with at most one bivalent vertex,
then \(G\) contains a simple cycle of length a power of two at
least four. This includes the cubic case of the doubled-contact
graph. It gives a sufficient condition on an actual family of
claws and their links. There is no assertion that an arbitrary
graph of minimum degree three contains such a family.

## The available physical links

Links between the leaves of two distinct claws form a matching.
Two sharing an end give a square via the opposite center. Suppose
two different neighbors of a claw \(A\) in \(R\) both use the same
two leaves \(u,v\) there. Each of the two neighboring claws supplies
a length-four route from \(u\) to \(v\) through its own two leaves
and its center. Together these routes give a physical octagon. Thus
any two sets of contacted leaves at \(A\) intersect in at most one
site. Since both have size at least two out of three, they intersect
in exactly one. In particular a claw incident to a triple link has
no other neighbor in \(R\). The graph \(R\) is subcubic.

Fix a simple cycle \(A_1,\ldots,A_n\) in \(R\). Between every two
successive claws, including the closure, the link matching has size
exactly two. At each \(A_i\) the incoming and outgoing matchings
share exactly one leaf. Call it the preferred leaf for this turn.
Each incident cycle edge has exactly one physical choice preferred
by \(A_i\). Call a cycle edge a conflict if its two ends prefer
different physical choices.

## Exact interpolation

Independently choose one actual link on every cycle edge. In a
claw where the two chosen links meet, join them at that leaf. At
every other claw use two physical edges through its center between
the two distinct leaves. This is a simple cycle because the claws
are disjoint and each is used exactly once. Its length is
\[
                              n+2m,
\]
where \(m\) is the number of turns missing agreement. A turn agrees
exactly when both incident choices use its preferred leaf.

Let \(c\) count conflict edges and let \(\tau\) be the minimum
number of vertices covering them in the cyclic order.

* If \(c=0\), the attainable values of \(m\) by this construction
  are \(0\) and all integers from 2 through \(n\). Use all preferred
  links, or turn off a run of \(m-1\) consecutive preferred links.
  A single disagreement is impossible since changing any link
  affects both its ends.
* If \(c>0\), the attainable values are **all integers**
  \(\tau,\tau+1,\ldots,n\). Every conflict forces at least one
  end to miss agreement. Conversely take a minimum cover and use
  the preferred links on every nonconflict, then choose conflict
  links to satisfy their ends outside the cover, possible since
  no conflict has both ends outside. This attains \(\tau\).
  Orient the cycle and change the conflict choices one by one so
  each favors its tail. Each such change can gain agreement at
  one end and lose agreement at the other, so the total changes
  by at most one. The resulting disagreements are precisely the
  \(c\) heads of conflict edges. Thus all values through \(c\)
  have occurred. In each run of nonconflict edges following a
  conflict, turn off preferences successively in forward order.
  The first edge begins at a head already missing agreement, and
  each subsequent edge begins at the preceding new disagreement.
  Each change adds exactly one, ending at \(n\).

For even \(n\), \(\tau\le n/2\) by taking alternate vertices, and
\(n/2\ge2\). This proves the interval assertion. More generally,
if \(G\) is dyadic-free, put \(P\) equal to the greatest power of
two at most \(3n\). For even \(n\) we have \(P\ge n+4\) (check
\(n=4,6\) directly and use \(P>3n/2\) otherwise). Consequently
every such cycle must have a conflict, and
\[
                        \tau>(P-n)/2>n/4.
\]
The conflicts must include that many pairwise nonincident edges.
Indeed on a proper subset of a cycle they are disjoint path runs,
where alternating edges and alternating interior vertices give the
same matching and cover numbers, and the full even cycle has both
numbers \(n/2\).

## A restriction on straight paths

Call a path of \(R\) straight if one can choose its physical links
so that they meet at a common leaf at each internal claw. No
choice is imposed at its ends. Every path of length two is straight
by the unique intersection property. If a cycle is built by
concatenating \(b\) straight paths with disjoint interiors along its
cyclic order, at most the \(b\) joints need disagree. Thus in a
dyadic-free \(G\) every even cycle of \(R\) requires
\[
                              b>(P-n)/2 .
\]
In particular it cannot be made from three or fewer straight paths.
For even \(n\ge6\), \(P\ge n+6\) by the explicit check at
\(6,8,10\) and \(P>3n/2\) thereafter. At \(n=4\) use the interval
assertion.

For example an odd simple cycle that is straight except possibly
at one vertex has no simple straight ear between two distinct sites
of the cycle. Here an ear has interior disjoint from the cycle and
uses no edge of the cycle. One of the two arcs completes an even
cycle with the ear, and that arc splits into at most two straight
paths at the possible exception. Also if a straight path of length
\(L\) and an internally disjoint return of length \(r\) give an
even simple cycle, the return splits into \(\lceil r/2\rceil\)
straight pieces, so
\[
              (L+r)/4 < 1+\lceil r/2\rceil,\qquad L<r+6.
\]

## Odd returns and the choice of a new link

Suppose \(G\) is dyadic-free and fix a subgraph of \(R\) as in
the consequence. Work in a component of this subgraph. Every vertex
is cubic except possibly one of degree two. At a cubic vertex the
three classes of links use the three different two-element subsets
of its three leaves. Thus a specified incoming physical link has
an unambiguous straight continuation. Its leaf lies on exactly one
other class and determines a single link in it. In particular the
resulting walk does not immediately backtrack.

Start at the bivalent vertex if present, otherwise anywhere. Choose
one outgoing edge and one of its physical links. Continue straight
up to the first repeated vertex. Keep the simple segment through
the last new vertex \(v_1\), and record the next edge \(v_1a_1\)
as a possible shortcut, where \(a_1\) is the repeated vertex.
The segment from \(a_1\) to \(v_1\) and the recorded edge form
an odd cycle. Indeed this cycle has a physical link assignment
with at most one disagreement, at \(a_1\), so an even length
would contradict the straight path restriction. The cycle has
at least three edges.

At \(v_1\) leave by the third edge, distinct from the arrival
edge and the recorded edge. **Choose its physical link to meet
the recorded edge's class at their unique common leaf at \(v_1\).**
The physical link used on the shortcut in a later cycle can then
be chosen to agree with this departure. We do not have to keep
the original physical link that detected the odd cycle.

Continue straight with this initial choice until the next repeat.
If it is a vertex first visited on this new segment after \(v_1\),
record a new odd cycle with end \(v_2\) and shortcut \(v_2a_2\)
in the same way, then depart by its third edge with the same rule.
Continue until the first return to a vertex of the **older** simple
path, meaning one visited before the current departure. Such a
return must occur by finiteness. No unvisited vertex can be the
exceptional bivalent site since the walk started there if it exists.

For clarity, none of the exits \(v_i\) can itself be the target of
a return. At the time of departure its incoming neighbor and its
shortcut neighbor are already visited. Its third neighbor is used
immediately. Thus a first return from a new vertex cannot arrive
there except by immediate backtracking. Nor can an edge chosen
to start a later segment go straight to an older exit, since all
three neighbors of the older exit were visited by the first step
after it, before the later exit was reached.

Write \(S_1,\ldots,S_m\) for the completed straight segments,
ending at \(v_1,\ldots,v_m\) respectively. For \(i\ge2\),
\(S_i\) starts at \(v_{i-1}\), and its recorded \(a_i\) lies
strictly after \(v_{i-1}\). Denote the closing straight path from
\(v_m\) to the older vertex \(w\) by \(T\). Its interior is
disjoint from the earlier simple path. The site \(w\) belongs
to one of the completed segments, say \(S_j\), and is not an exit.

## Independent odd differences in one physical cycle family

There are \(k=m-j+1\ge1\) choices to make, one on each segment
from \(S_j\) through \(S_m\).

* For the part of \(S_j\) from \(w\) to \(v_j\), one option is
  the original subpath. The other goes along \(S_j\) from \(w\)
  to \(a_j\), in either direction as needed, then along the
  shortcut to \(v_j\). If \(w\) precedes \(a_j\), the common
  initial part is followed by the two alternatives around the
  recorded odd cycle. If \(w\) is on this cycle, the two options
  are its arcs from \(w\) to \(v_j\). In both cases the lengths
  differ by a positive odd integer.
* On each subsequent completed segment \(S_i\) keep the initial
  path from \(v_{i-1}\) to \(a_i\), which has length at least one.
  Use either the original remaining path or the shortcut to
  \(v_i\). Again the difference is positive and odd.

These choices and \(T\) give a simple cycle in the contact graph.
The segments were taken from a single simple path and only meet
their neighbors at their designated ends. The possible backwards
part from \(w\) to \(a_j\) lies on a portion of the first segment
used nowhere else. No shortcut repeats an edge of \(T\), by the
third-edge departure rule. Write \(\delta_1,\ldots,\delta_k\)
for the differences and \(N\) for the sum with all longer options,
including \(T\). Every length
\[
 n=N-\sum_{i\in I}\delta_i,\qquad I\subseteq\{1,\ldots,k\},
 \qquad N\ge 2k+\sum_i\delta_i
\]
is available. For the lower bound, the first shorter option has at
least one edge, every later shorter option at least two, and \(T\)
at least one.

**All these choices have an assignment with at most \(k+1\)
disagreements.** Keep the original physical links on any retained
straight parts, also if read in reverse. Each unchanged segment
can disagree at its exit \(v_i\). On using a shortcut, choose its
link to agree at \(v_i\) with the already prescribed departure.
This departure is always retained, since the next segment keeps
its nonempty initial part, or is \(T\). The only possible
disagreement paid for that segment is now at \(a_i\). The joint
at \(w\) can contribute one more. This counts disagreements on
each individual simple cycle without requiring different cycles to
use the same shortcut links.

## Why some choice must hit a dyadic

For any available even \(n\), let \(P(n)\) be the greatest power
of two at most \(3n\). The interpolation result and the assignment
above give
\[
       3n/2 < P(n) \le n+2k,\qquad P(n)<2n.
\]
Indeed avoidance requires \((P(n)-n)/2\) to be strictly smaller
than the minimum disagreement count, which is at most \(k+1\)
and at most \(n/2\). In particular every even \(n\) obtained
satisfies \(n<4k\).

Let \(L\) be the largest even length in the family. Such a length
exists since a single change flips parity, and \(L\ge4\) since
the cycles are simple. Hence \(k\ge2\). We claim that all integers
between the extreme lengths occur before restricting to even ones.

If \(N\) is even, \(L=N\le4k-2\) and
\(\sum\delta_i\le2k-2\). If \(N\) is odd,
\(L=N-\min\delta_i\le4k-2\), so the sum after omitting one
smallest difference is at most \(2k-2\). The smallest difference
must be one since \(3(k-1)>2k-2\). In either case
\(\sum\delta_i\le2k-1\). Let \(t\) count the ones. Each nonunit
difference is at most
\[
       2k-1-t-3(k-t-1)=2t-k+2\le t+1,
\]
where the last inequality uses \(t\le k-1\) if any nonunit
exists. Starting with all sums \(0,\ldots,t\), add the remaining
differences one at a time. Their translated intervals leave no
gap. This proves the claim.

The even lengths therefore fill a progression \(L-w,L-w+2,\ldots,L\)
of width \(w\ge\sum\delta_i-2\ge k-2\). The power \(P(n)\) is
constant along it. Otherwise at some successive \(n,n+2\) it
would at least double, implying \(P(n)<n+2\) from the strict
upper bound at \(n+2\). This contradicts \(P(n)>3n/2\) since
\(n\ge4\). At the small end, \(P/2<L-w\) and both sides are
even, as \(P\ge8\). At the large end \(P>3L/2\). Thus
\[
        3L/2 < P \le 2(L-w)-4,\qquad L>4w+8\ge4k,
\]
contrary to \(L<4k\). This proves the stated consequence.

## Relation to contractions in a least graph

In the [least one-defect graph](terminal_comparison.md#exact-reduction)
\(H\), choose any nonempty set of cubic centers at mutual distances
at least three, none lying on a triangle. Take their three full
neighbors as leaves, and contract the resulting disjoint claws,
retaining one edge for each adjacent pair of quotient vertices.
This is a valid smaller comparison under the following degree
check. A singleton cannot have two contacts to a claw by square
exclusion and hence keeps its degree. Each claw has at least six
outgoing edges in total, or at least five if a leaf is the defect.
At most three go to any one quotient neighbor by the matching
property. Two neighbors cannot account even for five, since a
triple and a double would use two common leaves, giving an octagon.
Thus each contracted vertex has degree at least three.

Some simple dyadic cycle is therefore forced in the quotient.
Its edges are genuine adjacencies, but their representatives need
not yet give a dyadic physical cycle. The interval theorem proves
that **every** such quotient cycle must use a singleton vertex or
a pair of claws with just one link between them. Otherwise its
quotient length \(D\) gives an actual cycle of length \(2D\).
For every choice of representatives the lift is simple and has
length \(D+2m\), where \(m\) counts the contracted claws crossed
between different leaves. Since \(H\) is dyadic-free one must have
\(m\ne0,D/2\). No claim is made that quotient cycles avoiding
the two listed difficulties always exist.
