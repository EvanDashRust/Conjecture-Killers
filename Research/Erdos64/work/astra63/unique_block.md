# Only one infinite block can remain

Consider a sequence of finite simple 2-connected graphs free
of dyadic cycles, of orders tending to infinity, with
\(o(n)\) bivalents. Assume that \(o(n)\) vertices meet
every [family 3 comparison](vertex_rank.md) up to an order
tending to infinity. For the positive-probability assertion
below, assume this also for family 2 in
[the scale theorem](edge_scales.md).

Start with *any* \(o(n)\) vertices and use the
[marked local limit](apex_limit.md#choosing-the-thresholds)
off the enlarged hub set \(Y_i\). This uses neither a
rank hypothesis nor a positive lower bound on hub degrees
to define the limit. A mark denotes an adjacency to a
deleted hub, and all marks can be attached to a common
apex without creating a dyadic cycle. All comparisons in
the [vertex theorem](vertex_rank.md#the-reduction-to-an-infinite-core)
hold almost surely by the family 3 test. The following
dichotomy is for the component of the uniform root.

* On the event of any mark anywhere in the component,
  there is exactly **one** infinite 2-connected block, and it is one-ended.
  At each of its vertices all other attached parts
  together are finite.
* On the event of no marks, the component has at most
  two ends. It either is an infinite 2-connected graph
  or consists of a double ray of finite blocks and
  bridges, with two contacts at each block and no
  consecutive bridges.

In total the probability of an infinite block is positive
under the additional family 2 assumption. The argument
does not say it is one. The marked component need not
have inherited physical minimum degree three before
reattaching the marks.

## Proof

The component cannot be finite by the local comparisons.
On the marked event the [finite-block result](vertex_rank.md#the-two-possible-kinds-of-turns)
rules out no infinite block. With two or more infinite
blocks, the [infinite transition kernel](infinite_recurrence.md)
and [infinite turn argument](infinite_turn.md) forbid
marks. In the unique-block case the nearest-block mass
transport of the kernel proof gives the assertion on
attached parts. The [two-ended exclusion](two_ended_marks.md)
and [many-ended exclusion](many_ends.md) then leave
only the one-ended case. Decorating the block by the
finite parts does not change the end count.

It remains to consider the event \(E\) of no marks,
if of positive probability. This is an invariant event.
Here one must justify a passage to finite hosts even if
the original degree sums at the hubs are linear. Take
in \(F_i=G_i-Y_i\) all vertices \(U_i\) at distance
greater than \(h_i\) from every mark, with \(h_i\to\infty\)
sufficiently slowly. Then
\[
   |U_i|/n_i\to\Pr(E),\qquad
   |N_{G_i}(V(G_i)\setminus U_i)\cap U_i|=o(n_i).
\]
Indeed for each fixed \(h\) the event of no marks in
the \(h\)-ball is local, and these events decrease
to \(E\). The inner boundary is contained in the sites
at distance exactly \(h_i+1\) from the marks, as no site
of \(U_i\) touches \(Y_i\). The probabilities of these
distance events tend to zero in the limit. Take a
diagonal sequence giving the convergence also jointly
with the countably many fixed finite rooted ball types.
The conditional uniform-root limit on \(U_i\) in \(F_i\)
is then precisely the law given \(E\). Passing to the
induced graph preserves that limit since any fixed radius
around the boundary has \(o(n_i)\) sites by uniform
integrability in \(F_i\).

Apply [the end theorem](integrable_ends.md) to \(U_i\)
inside \(G_i\). Its hypotheses hold by the boundary
estimate, the original defect count and uniform
integrability. Thus the component on \(E\) has at
most two ends almost surely.

With two distinct infinite blocks there would be
infinitely many live corners in each by the
[nearest-live argument](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction).
Deleting three distinct live corners of one infinite
block leaves an infinite side off the block at each,
since each corner has finite degree. These sides are
separate by the incidence tree, contradicting the
end bound. With just one infinite block, all attached
parts are finite, and no nonempty such part is
possible by [the finite-side comparison](apex_limit.md#finite-sides-and-the-number-of-ends)
without marks.

If all blocks are finite, prune private corners from
the incidence tree. No center has fewer than two
contacts by the same comparison. The remaining joints
have degree at least two by physical minimum degree
three and pruning. A vertex of degree at least three
would give three infinite directions, which in the
physical graph give at least three ends, by removing
that joint or the whole finite block at that center.
Thus the pruned tree is a double ray, and consecutive
ordinary edges are impossible by the degree condition.
Finally [the scale theorem](edge_scales.md#infinite-blocks-in-the-limit)
proves the positive-probability assertion.
