# Excluding unbounded binary hierarchies by exact cancellation

The theorem below is conditional on a factorization of the side turns.
It does not require bounded widths over all depths. All path lengths
are physical. Use the full poles and splits of [binary poles](binary_poles.md)
and the sequence hypotheses of [offsets](binary_offsets.md).
Each side is a singleton or 2-connected with three distinct contacts
including the terminal. The width of a **fixed node** stays bounded
along the original sequence. Depth-dependent bounds are allowed.
In particular \(N=\infty\) by the unbounded root distances.
Assign the two child indices 1,2 in any order.

## Data and extra hypotheses

Use the stabilized tree in the offset argument. Its two colors
refer to the prices \(P,2P\). At each node v use the two sets
\(R_v(p)\subset\mathbb Z\) of offsets r for which the price
\(p-r\) occurs. The menu of added lengths when moving to a child
i is \(A_i\), with minimum \(m_i\) and maximum \(b_i\). These labels
are local to each split. Let C be the menu of actual closure prices
for the two siblings. We use the following facts.

* \(R_v(p)=\bigcup_i (R_i(p)-A_i)\) and
  \((R_1(p)+R_2(p))\cap C=\varnothing\). In particular any
  length choices on a finite descent lift independently.
* At each node both colors have a finite offset. To see this,
  take the opposite comparisons of [the four tests](pole_phases.md#freeze-across-a-general-parallel-split)
  below that node. They force different powers with bounded
  adjustments. Lift one move back up. At a singleton split
  both colors occur at zero.
* Each nonsingleton split gives consecutive options on both
  moves. There are no three complete successive levels of
  singleton splits by [the elementary matching](binary_poles.md).
* A **gauge** is the set of prices of a fixed ordinary full
  pole translated by one, or the sum of finitely many such
  sets. The empty gauge is \(\{0\}\). At every node v and for
  every gauge G, some color has
  \[
                   R_v(p)\cap(1+G)\ne\varnothing.             \tag{T}
  \]
  Indeed join the large pole and the list of fixed poles in a
  cyclic string, using one edge at every seam. The graphs used
  are disjoint copies. Each fixed pole has distinct bivalent ends
  and is itself dyadic-free. A dyadic cycle is forced by N and
  has to use all the seams. In the empty case add a terminal
  edge, legal by the growing distance. For each fixed gauge
  only the two stated powers are in range. The test passes to
  the stabilized tree since the gauge is finite. There are only
  countably many gauges. We may further use an auxiliary gauge
  with minimum \(a+o(a)\) and maximum at most \(2a+o(a)\) as
  \(a\to\infty\). For any fixed tolerance choose one sufficiently
  late root pole with translated price ratio at most two plus
  this tolerance and take enough copies to round the required
  minimum upwards. A diagonal choice gives the stated form.

Write \(e_i=b_i-2m_i+2\). This is the sum of the two turn
excesses, with zero for a singleton side. It is nonnegative
by [the spare detour theorem](spare_detour.md).

**Theorem.** No such tree exists under these extra assumptions.

1. On every descending path of n steps starting at the root,
   \(\sum e_i\le 2n+K\) for a fixed K.
2. When both moves have bounded e the entire split has
   bounded width, uniformly in the nodes.
3. For each move there is a gauge \(G_i\) and an integer \(c_i\)
   such that
   \[
             c_i+G_i\subseteq A_i,\qquad |c_i|\le K'(1+e_1+e_2)
                                                                  \tag{F}
   \]
   with \(K'\) fixed. No bound on the maximum of \(G_i\) is
   imposed.

For the first hypothesis, suppose for instance that all fixed
nodes have a common lower bound on \(b-\lambda d\) with
\(\lambda\to2\) along the original sequence and the root
value is bounded above. At each move
\[
 b_{\rm parent}-\lambda d_{\rm parent}
 \ge b_{\rm child}-\lambda d_{\rm child}
          +b_i-\lambda m_i .
\]
Sum along any fixed path and use bounded widths on that path
before passing to the limit.

### Slightly more general data

The proof works unchanged for numerical data with the same
bounds and (T) if closure cost and one offset of each color
are bounded by a function of split width, and
\[
                    R_v(p)\supseteq R_i(p)-A_i
\]
holds for each child. We only use this inclusion, and the
two-child exclusion at C. The closure menu C must be nonempty and finite, and the
auxiliary gauges of asymptotic price ratio at most two in
the proof of (T) must be available. The menus \(A_i\) must be finite
nonempty sets of positive integers. It suffices that every
full three levels contain at least one **move** offering
consecutive prices. These variants are used for attachments
at a shared vertex and for the bounded blocks on either
side of a growing block.

## A stationary tree

Select a fair random child repeatedly, starting at the root.
Take the descendant tree at a uniform time \(0,\ldots,n-1\)
and pass to a weak limit as \(n\to\infty\). This is a law on
labeled rooted binary trees. At the new root the average of
the two e-values has expectation at most \(2+K/n\). At a
fixed descendant h levels away the bound for the expected average
along a further random descent is
\((2(n+h)+K)/n\), and thus the expectation at any prescribed
word of length h is bounded by \(2^h\) times this. Hence by
hypothesis 2 the widths at each fixed position are tight.
All finite menus are then tight, since the closure price
is at most twice the width by the contact estimate in the
four tests. For (F) keep only the integer c and the gauge's
**set of prices**, also tight by containment. A set in its
discrete range retains the property of being a gauge. The
R sets have compact binary coordinates on the integers.
These observations give the limit by diagonal compactness
and tightness on countably many positions.

The law is stationary when moving to a fair child, by
telescoping the averages. The mean of the e-value of the
chosen move is at most two by truncation. All facts above
about finite menus, lifting, exclusions and (T) survive at
every node. In particular the existence of an offset of each
color survives because its absolute value can be bounded by
a function of the local width via the four tests. All uses of
infinitely many finite tests here are countable intersections.
We no longer require a uniform K for paths from a random root.

Use the stationary process obtained by following further
independent fair child choices. Use the pointwise ergodic theorem
with conditional means on the invariant sigma field. It is
enough equivalently to work on almost every ergodic component
of this process. No assertion that a prescribed ray has the
typical limiting frequencies is needed. The indicator of
a chosen move offering consecutive prices has positive limiting frequency almost
surely. Indeed from any node such a move occurs within
three choices with conditional probability at least \(1/8\).
In successive disjoint windows of three use the bounded
martingale difference strong law. Thus the frequency is at
least \(1/24\). Some bounded menu with consecutive prices on the chosen
moves has positive frequency, by countable additivity of the
conditional distribution.

## The exact intervals on a typical ray

Use a typical ray and consider its first n moves. At cutoff H
keep the full menus \(A_i\) on moves of maximum at most H.
For all other moves use (F). Write \(G(n)\) for the sum of
the latter gauges. Let \(l_n,u_n\) be the sums of the
minima and maxima of the kept moves, respectively, adding
\(\sum c_i\) from the other moves to **both**.

For fixed sufficiently large H and all large n the descent
costs include the full sumset
\[
                    G(n)+[l_n+k,u_n-k]_{\mathbb Z},           \tag{1}
\]
where k is a constant depending on H. Indeed reserve H copies
of a kept menu with two consecutive entries, and on those
copies use the two entries to make an interval of length H.
On the other kept moves change one minimum to its maximum at
a time. Gaps in the resulting list are at most H. The reserved
interval fills them, losing at most \(H^2\) at each end.
The gauge choices are independent of all these changes.

Let \(l(H),u(H)\) be the limits of \(l_n/n,u_n/n\), existing
by integrability of \(1+e_1+e_2\) at the current node.
Indeed the fair move has mean half the sum of these two errors. Let M be the conditional
mean minimum on a move, possibly infinite. The relation
\(b_i=2m_i-2+e_i\) and the bound on \(c_i\) give
\[
 \begin{array}{ll}
 M<\infty: & l(H)\to M,\quad u(H)\to \mathbb E[b_i\mid\mathcal I]>M,\\
 M=\infty: & l(H)\to\infty,\quad u(H)/l(H)\to2 .
 \end{array}
\]
Here \(\mathcal I\) denotes the invariant field. In the finite
case the strict gap uses positive frequency of consecutive options.

### Finite conditional mean is impossible

Use all actual menus, with no gauges. The sums of minima and
maxima divided by n converge to two different finite numbers
\(m<b\), \(m\ge1\), by the ergodic theorem, using truncation
on invariant subsets of bounded conditional mean. Also the
largest individual maximum is \(o(n)\), by tail summation
on each such subset. Thus the interval argument works losing
\(o(n)\) at either end by reserving \(o(n)\) copies of a
fixed menu of positive frequency, enough to cover the
largest jump. Each color has a bounded offset at the node
after n moves for a set of n of positive asymptotic density,
with some fixed bound along this ray. This follows by applying
the ergodic theorem to the increasing tests for both colors
with offsets in \([-j,j]\). A set of positive **limiting**
density has consecutive terms of ratio tending to one.
Lifting those offsets by the intervals now gives both colors
at every sufficiently negative integer at the initial node.

This contradicts (2) of [the offset argument](binary_offsets.md)
whenever the initial node is a child, as its sibling has
arbitrarily large positive offsets by (T). Under the stationary
law any almost sure property at a child holds almost surely at
the root and conversely. More explicitly the property of
having both negative tails has probability zero at either
child, hence probability zero at the root. So the finite-mean
case has probability zero.

### Infinite conditional mean forces overlapping intervals

Fix H along the ray sufficiently large that \(l(H)>0\)
and \(1.99<u(H)/l(H)<2.01\), retaining a consecutive menu
of positive frequency. All subsequent choices are on
this one ray. For an arbitrarily large real t choose
\(n=\lfloor t/l(H)\rfloor\). Formula (1) and (T) with
gauge \(G(n)\) give, at the initial node, **one color**
covering all offsets
\[
                 -[1.05t,1.95t]_{\mathbb Z}.                 \tag{2}
\]
Indeed (T) supplies a terminal path of price \(p-1-g\) at
the far node for some \(g\in G(n)\). Lift it with exactly
that g in (1), independently with every integer in the
interval. Since \(l_n/t\to1,\ u_n/t>1.98\) eventually,
the displayed coverage follows.

We also claim that for **every** large t one color has some
positive offset in
\[
                        [1.2t,1.8t].                          \tag{3}
\]
Now take \(n=\lfloor 3t/l(H)\rfloor\), and in (T) use
\(G(n)+J\) where J is a further gauge with minimum at
least \(3.7t\) and maximum at most \(7.5t\), available as
noted above. Lifting cancels the \(G(n)\) term exactly.
For some \(j\in J\) the offsets at one color therefore
contain the integer interval
\[
                    [1+j-5.9t,\ 1+j-3.1t]_{\mathbb Z}.
\]
The left end is at most \(1+1.6t\). The right end is at
least \(1+0.6t\). If the right end is less than \(1.3t\),
the interval contains every fixed integer for all sufficiently
large t in this case. This is impossible at a node with a
sibling, since each color has a finite offset there and
there is a fixed closure cost. Thus (3) follows. To use this
fact under the stationary law, take the initial node to be
a child, and use stationarity as above. Equivalently, at
each child there is a fixed integer forbidden in each color,
and this last property has full probability at the root too.

## Color propagation gives the contradiction

With probability one, (2) and (3) hold at every node,
with thresholds allowed to depend on the node. These are
measurable assertions, for instance by testing integer t
only, which suffices here. This follows by stationarity,
conditioning on the tree to obtain a typical ray, and a
countable intersection at all descendant positions.

At a child u, the color covering (2) for **integer** t
must be unique and the same for all sufficiently large t.
Indeed its sibling offers (3) at that t, say at r of color p.
For any fixed closure cost c, \(r-c\) is in the indicated
positive intervals of (2) both for t and for \(t+1\).
Thus neither covering can be of color p. There are only two
colors. In particular u has a whole negative tail in a fixed
color, and the positive offsets in that color are bounded
above at its sibling by physical closure. Also no interval
as in (2) with the other color can occur there at u at
arbitrarily large t.

If a color p has offsets bounded above at v, it also has
offsets bounded above at **each** child by lifting through
one fixed cost. Therefore the property of having at least
one color bounded above holds at every child by the preceding
paragraph and at the root by stationarity. Exactly one color
is bounded above by (T), and this color persists to all
descendants. Call it p. The color of the negative tail at
every child is then p, since the other color is unbounded
above at the sibling.

Now work along a typical ray with the initial node itself
having the eventual uniqueness and covering conclusion,
again by stationarity. There are infinitely many n at which
the offset set of color p at the node after n steps is
bounded above by the **same finite integer** M. This follows
from stationarity by recurrence for the countable family of
events, one for each possible p and M bounding it at the
initial node. The gauge inclusion (1) is still available.

Choose one fixed auxiliary gauge with minimum greater than
M. At each of these n apply (T) with \(G(n)\) plus this
auxiliary gauge. It can give only the other color since all
gauge prices are nonnegative. On lifting, the extra cost is
bounded independently of n. The very argument for (2), with
\(t\) the nearest integer to \(n l(H)\), now gives the
whole interval (2) in the other color for arbitrarily large
integer t. This is the contradiction.

No invocation of (T) depends on simultaneous disjoint
witnesses at different scales. For a fixed stabilized tree
and a fixed finite descent all gauges used in one test are
finite fixed graphs. Only the actual integer prices are
canceled. The forbidden sum (2) of the offset argument uses
a single pair of physical sibling paths. The stationary
argument replaces any requirement of uniform bounds across
depths, provided that the three extra hypotheses hold.
