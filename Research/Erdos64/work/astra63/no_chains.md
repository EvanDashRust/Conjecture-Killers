# No double chains in the uniform limit

Use the hypotheses of [sublinear connecting forests](short_forests.md).
In particular the ambient graph \(G\) is finite, simple and
2-connected of order \(n\to\infty\), is free of dyadic cycles,
has \(o(n)\) bivalents and passes the two local tests there.
Write \(F=G-D\) for **any** deletion of \(o(n)\) vertices.
No uniform integrability of degrees is needed in the first
argument. All distances below are intrinsic in components
of \(F\), unless indicated otherwise.

**Theorem.** In any locally finite subsequential limit at
a uniform vertex of \(F\), almost surely
\[
                 \lim_{r\to\infty}\frac{|B(x,r)|}{r}=\infty
\]
at every site \(x\) of the root component. In particular
the component cannot be a double chain of finite blocks and
bridges. In the [marked limit](unique_block.md), with the
additional high-degree deletion there, this leaves only
a unique infinite 2-connected block with one end and finite
groups. On the unmarked event the component is this block
itself. The last conclusions use also the
[two-ended exclusion](spacing_mean.md).

The result concerns a uniform root in the **whole residual
graph**. No path, forest or other structure of linear order
need have been specified.

## Packing balls of different radii

The forest theorem implies the following packing bound.
Take vertex-disjoint balls \(B(x_i,r_i)\) with positive
integer radii, each containing a vertex at distance exactly
\(r_i\) from its center. If there are \(o(n)\) balls then
\[
                             \sum_i r_i=o(n).                 \tag{1}
\]
Indeed take all the centers and one such vertex per ball
as terminals, using at most twice as many terminals as
balls. Each tree connecting the terminals in its component
must use at least \(r_i+1\) sites of the ball, by following
the path from its center until first reaching distance
\(r_i\). Apply the theorem and sum over the balls.

Fix a positive constant \(C\). For any integers \(k_n\to\infty\),
only \(o(n)\) vertices \(x\) can admit **any** radius
\(r\ge k_n\) with
\[
     |B(x,2r)|\le Cr,\qquad
     \text{some vertex at distance }r\text{ from }x.          \tag{2}
\]
Choose one such radius per candidate, greedily keeping
disjoint balls of radius \(r\) in nonincreasing order of
radius. The number kept is \(o(n)\) by their minimum
order. Every rejected center lies within twice the radius
of the ball that excluded it, so the selected balls account
for at most \(C\sum_i r_i\) centers by (2). Use (1).

The limiting component is infinite since the
[component count](short_forests.md#physical-counting)
in \(F\) is \(o(n)\). If with positive probability the root
admits arbitrarily large radii as in (2), for each fixed
\(k\) we can impose a finite upper bound on the tested radii
while keeping a common positive lower bound on this
probability. Transfer these finite ball tests and let
\(k\) grow sufficiently slowly. This contradicts the
finite assertion just proved. Taking all positive integers
\(C\) and passing from even radii to arbitrary radii by
rounding proves the volume assertion at the root. It passes
to all sites in its component by the triangle inequality.

## Why this excludes a double chain

Condition on that invariant event if it has positive
probability, and orient its two ends by a uniform coin.
This preserves unimodularity. Count bridges as blocks.
Each block has a left and a right port, the contacts to
the preceding and following blocks respectively. Every
port is the left port of exactly one block. Assign to
each port the vertices of that block except its right
port. These cells partition the component, and an edge
can change the port index by at most one.

The root has positive probability to be a port, and
conditional on this its cell order has finite mean, by
sending one unit from each vertex to its assigned port.
The port-rooted law is stationary for the successor
on ports by the same mass transport identity. Thus
by the ergodic theorem the total order of cells at
indices from \(-r\) through \(r\) about the root is
\(O(r)\) almost surely, with the constant allowed to be
random. This bounds the ball of radius \(r\), a contradiction.
The argument includes chains with unbounded block orders.

## Direct extraction of long stretches

Here is also a direct version using the full physical
contacts. It gives the linear family needed for the
[stretch argument](short_forests.md#extracting-whole-stretches-of-the-chain)
without first producing an ambient linear forest.
Work with the marked limit, retaining flags for neighbors
in \(D\). Suppose there is positive probability of an
unmarked double chain as in [the dichotomy](unique_block.md).
There are infinitely many nonbridge blocks in both directions,
since consecutive bridges are impossible.

Give sites two independent iid continuous priorities.
In each nonbridge block choose one **internal** vertex by
least first priority. One exists because the two ports
are distinct and the block has at least three sites.
These representatives are distinct. Let \(p>0\) be the
probability that the root is such a representative on
the indicated event. Positivity follows from visibility
by mass transport, since there is a representative in
each such component. Equivalently send a unit from every
site of such a component to a nearest representative,
splitting ties.

For fixed \(t\ge1\), select a representative if its second
priority is least among its own and those of the next
\(2t+1\) nonbridge blocks **in each direction**. Conditional
on the graph and first priorities these keys are iid.
The probability of a selected root is \(p/(4t+3)\).
Keep the stretch of \(2t+1\) consecutive nonbridge blocks
centered there, with their intervening bridges and shared
ports. The selected stretches are vertex-disjoint, since
at least one whole nonbridge block intervenes. Only their
two end ports can have exterior incidences. Choose as
passage a shortest route within the stretch between
the end ports. Its length is at least \(2t+1\).

We give details of finite transfer since true block
membership in the infinite graph need not be locally
recognizable. For each fixed \(t\) restrict the selected
roots further to stretches of order at most \(H\), also
requiring the ball of radius \(2H\) about their representative
to have order at most \(J\). Choose finite \(H\) and then
\(J\) retaining probability at least \(p/(2(4t+3))\),
by local finiteness. The record at a site is empty unless
it is such a retained root. Otherwise record the stretch,
including its end ports and block chain, within its
\(H\)-ball. This is a measurable finite-valued record,
using the order of the first priorities in that ball
to index the at most \(J\) vertices.

Approximate the record by a common fixed-radius rule at
each site with root error at most \(\epsilon\). Indeed
finite balls with their marks and priority orders generate
the needed events, so the finitely many record classes
can be approximated in probability by those tests.
Check every proposed nonempty record locally, rejecting
invalid records. Require the center in its stated central
block, the two order bounds, the stated chain and its
ports, absence of flags on the stretch, and all incidences
of its vertices except at the two end ports to lie in
the stretch. Check the full degree conditions of the
chain as in the extraction theorem. These tests keep all
correct nonempty records. They ensure that the two
end ports are the only possible contacts even in the
original \(G\).

Finally reject both records in every intersecting pair
of proposed stretches. This too is local, since their
centers must be within distance \(2H\). A correct nonempty
record lost in this step meets an erroneous nonempty
one, since the actual retained stretches are disjoint.
Its probability is at most \(J\epsilon\) by mass transport,
sending from every erroneous nonempty proposal to all
sites of its \(2H\)-ball. Thus with
\((J+1)\epsilon<p/(4(4t+3))\) the final local rule
selects a root with probability at least \(p/(4(4t+3))\).

Apply the rule in the finite graphs. Local convergence
holds with the two iid priority orders, by conditioning
on the finite unlabelled ball. Thus for every fixed \(t\)
and all sufficiently large indices there is a labeling
with at least \(p|F|/(8(4t+3))\) disjoint stretches,
where \(|F|\) counts vertices. Let \(t\to\infty\) slowly.
There are now \(o(n)\) stretches by disjointness, with
total passage length \(\Omega(n)\).

Prescribe the midpoint of each shortest passage, rounding
to either central vertex, and its two end ports as terminals.
A path from the midpoint reaching either port must use at
least \(t\) edges inside the stretch before its first exit,
since both subpaths of a shortest passage are shortest
there. Hence any connecting forest has linear total order,
contrary to [sublinear connecting forests](short_forests.md).
This proves the direct exclusion as well.
