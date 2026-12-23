# A long proper exit with arbitrary endpoint weights

Use physical simple paths. Write N for the [one-defect minimum](terminal_comparison.md)
(infinity allowed). This is a written argument using the
computer-assisted physical estimates in [site deficit](site_deficit.md).
The weighted graph in the proof is allowed to have dyadic cycles
through **one specified vertex**. No simple cycle in a quotient
is treated as a cycle in the original graph.

## One artificial terminal

Let F be finite, simple and connected, with distinct vertices s,t.
Assume F−t is dyadic-free and \(|F|<N\). Put z equal to the number
of sites off s,t of degree below three. Let \(\nu\) be the maximum
number of dyadic cycles in F disjoint outside t. On each edge e at t
put an arbitrary nonnegative integer \(\lambda_e\). With e(P) the
last edge of a simple s,t path, put
\[
 d=\min_P (|P|+\lambda_{e(P)}),\qquad
 b=\max_P (|P|+2\lambda_{e(P)}).
\]
Here and below bars on a path denote **edges**. Then
\[
             b\ \ge\ 2d-8-6z-12\log_2(1+z+\nu).              \tag{1}
\]
It suffices more generally that the smaller physical estimates hold on
the parts of F−t below and that every one-defect comparison of order
at most \(|F|\) embedding after one deletion into F−t is excluded.
Every subproblem has the same property.

## The composition estimate

We give the transfer in some detail to specify what is needed from
the earlier arguments. Suppose J is a nonbridge block with ends a,t,
with the edge \(at\) absent and J−{a,t} connected. Here a is the local start.
All other notation for d,b is local to J. There is no restriction
on squares through t.

Do [arm pruning](core_detour.md#core-and-arms) from a,t. This part
uses just 2-connectivity and the connected deletion hypothesis.
Each core port has a private arm to its terminal, with separate
arms if both types occur. A terminal path uses one arm of each
type and a core path. All other arms can be left unused. Distinct
arms at t are disjoint outside t, including their distinct core
ends. Write \(a_i,b_j\) for arm minima from a,t respectively,
using the first weight rule on the t side. Write arm maxima as
\(2a_i-1+\sigma_i,2b_j-1+\tau_j\), using the second rule on the
t side. Set \(c_j=\max(0,-\tau_j)\), \(C_t=\max_{j\ne k}(c_j+c_k)\).
Both port sets have at least two sites. Let \(z_0\) count sites
deficient off a,t and outside all t-arm **interiors**. Then
\[
                   2(b-2d)\ \ge\ -4-6z_0-C_t .               \tag{2}
\]

The interior transport is exactly the unweighted one. Here are its
inputs and the check that the cost \(C_t\) only applies once.

* Any private two-contact piece off t with i interior losses has
  maximum at least twice minimum minus \(1+6i\). It lies in
  the physical graph J−t. Its blocks form an end-to-end chain,
  by 2-connectivity of J. On a nonbridge block with j interior
  bivalents use \(B\ge2m+1-6j\) by the
  [multi-loss proof](two_spare_detour.md#debiting-the-spares),
  including its zero- and one-loss inputs. Consecutive bridges
  require distinct additional interior losses. With i=0 a
  nonempty interior gives surplus at least two by the same proof.
  The three-contact sum bound has debit at most 6i as in that
  proof. The a-arms have these ordinary bounds.
* For any i,j core path of length h, writing \(q=d-a_i-b_j\),
  \[
       q\le h\le 2q+(b-2d)+2-\sigma_i-\tau_j.
  \]
  The two comparisons need not use the same transit. If (2)
  fails, adding this upper bound at two distinct ports of
  each type gives a total **strictly below** twice the sum
  of the corresponding q's. The a-arms have disjoint interiors.
  Thus the [common-port and chart argument](marked_detour.md#common-ports-charts-and-geometry)
  applies. Two common ports violate the bound in the opposite
  orientations. For one common port use it once on each side
  and two further ports in the leaf interior. A cutvertex or
  absence of an interior pair gives the two chart traversals
  with distinct ports on each side and total at least twice
  the smaller proper matching sum. These contradictions leave
  a 2-connected core with disjoint port sets and an interior pair.
* Order the separating pairs and use the prefix data \(I,O,\Phi,\Psi\)
  of [marked detour](marked_detour.md#proof-dependencies-and-notation).
  For a prefix starting at t use the first weights for clean minima,
  the second weights for both maxima. The internal gap and
  listed-step estimates of [local transport](marked_transport_review.md)
  use only addition of ordinary interior path lengths to those
  data. They apply with 6 per loss in disjoint open interiors.
  In the prescribed-input estimate at zero debit, the review
  uses absence of proper two-contact interiors without losses.
  Here use [unprotected input](unprotected_input.md) itself
  instead. A nonbare contact permits strict variation. At
  equality both contacts on the tight traversal are therefore
  edges, giving the same square as detailed in the separate review.
  All square exclusions in this calculation concern the
  physical core, which omits t.
* The first-step outgoing bound is \(O\ge-2-C\), with C the
  open and arm-interior debit at the ordinary end, and the
  open debit **plus** \(C_t\) at the weighted end. Indeed
  in [the first-step proof](marked_detour.md#first-steps)
  the two raw arms are distinct in the two-port case. With
  both exits ports use their two arms. With one exit a port
  the sum uses that arm and a distinct leaf arm, and the
  additional contact is physical. With neither exit a port
  the charts and the two opposite orders each use a sum of
  two distinct arm surpluses, bounded below by \(-C_t\).
  This holds anew for every port pair in the proof of
  \(\Phi\), which is a contradiction from a single asserted
  failure. No sum over different choices is taken. All
  comparisons use integer lengths and the displayed arm
  minima and maxima only.
* [Join](marked_detour.md#joining) at the last step with its
  reflected output. Each concatenation picks exactly one
  t-arm so its corresponding weight has already been counted.
  This proves (2). A port persisting through several cuts
  incurs no repeated debit.

The earlier calculations for interior transport do not require a
minimum counterexample in the weighted class or the removal of a
redundant terminal arm.

## Logarithmic cost of recursion

We prove (1) by induction on the order of F. Set \(m=1+z+\nu\).
For \(m=1\), F is dyadic-free and all sites off s,t are full.
Then t has degree at most two. Otherwise retain the graph, removing
s if it is a leaf. Its neighbor was full and at most one bivalent
remains, contradicting the one-defect comparison. Fix the last
edge of any s,t path, with other end p. In F−t keep the component
containing s and p. At p=s the direct path gives \(b\ge2d-1\).
Otherwise use the [site comparison](site_deficit.md) there for s,p.
Its k is at most four, counting at most two terminal deficits and
at most two sites losing t. Thus the maximum loses at most five
against twice distance. Appending the edge loses one more and its
weight cancels. This proves (1) in the base case.

Take \(m\ge2\). In the chain of blocks from s to t trim everything
off the chain. Every newly deficient internal chain site can be
charged to an omitted deficient vertex. Otherwise a component
attached there, with the attachment retained and then deleted if a
leaf, gives a physical graph with at most one bivalent. Components
hanging at s or t require no charge. No path changes, and \(\nu\)
cannot increase. Keep m from the original F in all estimates.

Let J be the last block and a its entrance. The prefix s to a
has maximum at least twice minimum minus \(1+6z_p\), where
\(z_p\) counts internal prefix losses after trimming. For a nonempty
prefix this follows by the same physical chain bound as in (2).
It holds also with a=s. Write \(z_J\) for losses in J off a,t,
so \(z_p+z_J\le z\). The two portions concatenate independently.
An edge \(at\) gives \(b_J\ge2d_J-1\) with weights, including the case
of a bridge. Otherwise J is nonbridge.

If J−{a,t} is disconnected, take the sides consisting of one
component each with a,t and its incidences. Every side contains
an a,t path and every edge of a side lies on such a path, since
each lies on an a,t path in J which can visit only one component.
If any side is 2-connected use just that side in (2). Its deletion
of the ends is connected, and passing from a side back to J only
increases the maximum and decreases the minimum. If no side is
2-connected, each is a chain of at least two blocks, so **no**
cycle of a side through t visits a. This handles the possible
shared vertex a in the packing count. The \(\nu_i\)'s of these
sides sum to at most \(\nu\), and \(\sum z_i=z_J\). For one side
\(m_i\le (m+1)/2\le3m/4\). Use induction just on this side,
retaining the prefix separately. The saving \(12\log_2(4/3)>1\)
pays even the possible one-unit prefix loss. This proves (1)
in that case.

We now have J or a 2-connected side on which (2) applies. Each
whole t-arm is a smaller graph with its own start at its core port.
For the maximizing pair j,k in \(C_t\), apply induction to the
arms separately. Their deficiencies count only interiors, all
incidences there being retained. Thus
\[
 c_i\le 7+6z_i+12\log_2 m_i,\qquad
 z_j+z_k+z_0\le z_J,\qquad m_j+m_k\le m+1 .
\]
Here the packing inequality uses disjointness outside t. The
geometric mean is at most \(3m/4\). From (2) and the prefix,
\[
 b-2d\ \ge\ -1-6z_p-2-3z_0-7-3(z_j+z_k)
                       -12\log_2(3m/4).
\]
This gives (1) since \(12\log_2(4/3)>2\). The induction never
needs a bound for the number of sites behind an arm.

## Reading the conclusion without weights

For each edge e at t that can occur last, let \(d_e,B_e\)
be the ordinary minimum and maximum among paths ending with e.
Discarding no edges, assign \(\lambda_e=D-d_e\) with D the
largest such \(d_e\), and any weight to an unused edge.
Then (1) gives at least one e with
\[
             B_e\ge 2d_e-8-6z-12\log_2(1+z+\nu).             \tag{3}
\]
Conversely (3) implies (1) for every weighting, since the
minimum d is at most \(d_e+\lambda_e\). This conclusion uses
a common final edge for the two bounds.

## Physical exits, with reuse of destinations

Let W be a finite connected physical graph with root s and edges
to a nonempty set Y of exterior sites. Keep W and all these
incidences and assume this simple graph is dyadic-free. Suppose
\(|W|+1<N\), and let z count sites of W other than s of degree
below three including their exterior edges. A proper passage between
two distinct labels in Y stays in W internally. Suppose every such
passage has at most L edges, with \(L\ge2\). A proper exit begins
at s and first hits Y on its last edge. For at least one **specific
final incidence**, the minimum and maximum of proper exits using
that incidence satisfy
\[
       B_e\ge 2d_e-O\big(1+z+|Y|+\log_2\log_2(2L)\big).       \tag{4}
\]
All constants are absolute. If no site of W sees two members of Y,
one can replace \(|Y|\) in the loss by \(\log_2(1+|Y|)\).

Choose one actual exterior edge at every site of W having any.
Replace the exterior ends of these edges by t and apply (3).
A simple path ending at t uses exactly the chosen incidence as
its final edge and lifts back to a proper exit, preserving both
extrema for that edge. For the new low sites, at each site
with at least two exterior neighbors use two of them for a
two-edge passage. These passages have disjoint interiors.
In any family of such disjoint passages on Y of one fixed
power price \(D\ge2\), with distinct ends in each passage,
the graph of pairs is simple because two parallel paths would
give a cycle of length \(2D\). Any dyadic cycle in that graph
would lift, through pairwise disjoint interiors, to a physical
dyadic. The [hereditary linear edge bound](https://arxiv.org/abs/2010.15802)
therefore gives \(O(|Y|)\) passages at each price. Thus the new
z in (3) is at most the original \(z+O(|Y|)\). Every cycle counted
by \(\nu\) opens to a passage between **different** actual labels,
since otherwise it was a physical dyadic. The same count at all
the at most \(\log_2 L\) prices gives \(\nu=O(|Y|\log(2L))\).
Substitution in (3) proves (4).

In particular, with \(z+|Y|=o(L)\) as L tends to infinity,
for any 1-Lipschitz physical coordinate f there is an exit to
some \(x\in Y\) with price at least \(2|f(s)-f(x)|-o(L)\).
This works for each specified connected tail of the
[mesh calculation](exterior_mesh.md) by taking its entrance
as the root, keeping that tail's component and adjoining just
the labels it sees. No bound on the degrees at the labels is
needed. Crucially, the label of this exit is **not prescribed**.
Two different tails could choose the same label, in which case
joining them does not give a proper passage between distinct
labels. The mesh calculation cannot use (4) as its full tail
hypothesis without a further argument.

The [separate composition review](weighted_exit_review.md)
checks (2) conditional on the indicated arm costs. The induction,
physical interpretation and estimates above are separate written
deductions. None are formalized.
