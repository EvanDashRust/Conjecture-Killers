# Independent review of the chorded quota and the two exterior leads

31 December 2026 UTC. Written review of the four 00:36 UTC drafts,
with a separate computer-assisted check of the exit statement. No
formal verification. I found no gap affecting the stated absolute
quota. I would spell out the following details when using it.

## Stationarity and the split graph

* In §§3–4 of `absolute_chord_quota.md`, every finite nonbridge
  block has two different unmarked bivalents **of that block**.
  Each needs an exterior incidence. This excludes a finite side off
  a single joint, even a side consisting of just bridges, since the
  latter would have a leaf. Consequently the live sides and core
  used in the two recurrence papers need no order comparison here.
  On the event of a live block, every nontrivial innermost group
  reduces to its base. A live corner has at least one other core
  connection and every incident bridge has infinite sides. The
  singleton infinite-block case is separate and does not enter this
  use of recurrence.
* For a **unique** infinite block the appropriate transport is
  slightly different from intrinsic nearest-live transport. Send
  from each exterior vertex to its unique attachment on that block.
  An infinite side would give infinite inflow at a single corner,
  while the outflow is at most one. This is the separate argument
  in the cited infinite recurrence paper and makes precise the
  shorthand about the same transport in §4.
* In the residue argument the two marked occurrences are widely
  separated along an incidence double ray. A physical route within a
  block can pass through other live corners. The incidence tree
  precludes any such corner also occurring on a nonconsecutive turn,
  since that would give a second connection between the two block
  centers. Different turns meeting at a corner on the double ray can
  only be consecutive, and they use that corner as their joining
  endpoint. Thus the two unit marks give a simple apex closure. The
  infinite-block transition law must average the matching choices
  **before** sampling transitions. That is what the cited proof
  does. A single fixed matching would generally lose full support.
  Its first-moment estimate concerns the intrinsic shortest duration
  of the selected turn. No moment estimate on the longer alternatives
  is needed for the finite-increment pools.
* In §4, when passing to a smallest separated side, use a **single**
  boundary edge regardless of whether the boundary vertices were
  adjacent. Paths using its interior substitute into an \(a,p\) path
  constructed by a two-fan from a vertex on that side. When the
  augmentation itself is 3-connected, its artificial vertex \(p\)
  may have infinite degree. Every cycle through \(a\) avoiding \(p\)
  has only finitely many incident edges in the suppressed block.
  All off-cycle components missed by the \(p\)-component contain
  no live corner, so each is finite by nearest-live transport.
  Their union is finite by the finite incidence count. This makes
  minimization of the complement in the peripheral argument valid.
  No formal edge survives on that cycle. Two successive nonunits
  violate the common-neighbor restriction on the original marks.
* In §5 the partner test is on the forest induced by high vertices
  **of F**, which is the right forest for a tree or a single infinite
  block. The stationary law biases by degree in that forest, vanishing
  off it. In conditioning the prefix test, fix the initial vertex,
  incoming edge and full environment before exploring the possible
  continuations. A prefix allowing two different next edges to a
  successful target forces that actual target to have a partner at
  that scale. Its unique bivalent neighbor in F has just one remaining
  edge. Thus at most one such scale is possible per successful
  trajectory. The expectation bound \(2\) follows by summing the
  probability under successive uniform feasible choices, including
  the case that some starting data admit no success. The reversal step
  controls the **sum** of the two-sided partner probabilities by
  shifting each term separately to times \(0,2h_j\) on the same
  stationary law. The shifted events are disjoint. No independence
  between scales is asserted.
* The bounded-degree deletion in §6 starts after the apex marks
  have disappeared at the root almost surely. Uniform integrability
  removes the degree tail at arbitrarily small incidence cost, and at
  any fixed subsequent girth threshold the short-cycle sites cost
  \(o(n)\). In the cited deletion proof take the first dyadic scale
  at least \(2^{48}\) and large enough for the stated convergent
  tail. This uses none of the earlier high-label comparisons in
  that paper.
* For §7 the radius needed for the **probability** of qualifying
  seeds can grow with the chosen constant \(L\). All short cycles
  through the proposed seed sites and all local incidence equivalences
  there are decided inside radius \(B+L+2\). In contrast, the
  neighborhood depth in turning that probability into a disjoint
  family is at most \(2B\), independent of \(L\). This distinction
  justifies fixing the disjoint density before the final girth cutoff.
* In §8 terminal omissions must be counted at copies, before
  identifying any physical coincidences. A selected seed occupying
  a physical vertex uses only one copy of it. A different copy there
  cannot be contracted inside a second seed by physical disjointness.
  If contraction leaves just one terminal which is a seed, then every
  chosen exterior role is either free or in another split component,
  so omitting the tree in this component loses none of those roles.
  For a putative short quotient circuit, a positive-length internal
  seed turn forces its two seams to have the seed copies at its ends
  because the physical cycle is short. A zero-length turn forces the
  two seams to have the same copy as each other, even if it differs
  from that of the seed. This suffices for a closed trail after
  contracting the selected seed lifts, with each retained seam label
  occurring exactly once. A loop or digon gives a real physical cycle
  by simplicity and the separation of retained seams from seed edges.

## Priority, bounded degree and the exit statement

In `priority_quotient.md` §§2–4, both forward trees used for a possible
small nonsampled component omit the start itself. Their randomness
is disjoint. A candidate met on a truncated degree-two chain costs
at most one sampling trial before the next branching site. Retained
edges have strictly increasing colors in their sent directions, so a
strict minimum forces the actual pair. In the balanced subdivision
the endpoint trees \(x,y\) use their **fixed** physical tree routes
for parity. All other branch turns are independent of which pair of
paths is selected. After each large jump the local minimum count
applies afresh, with the two endpoint trees charged at most \(2T\)
positions. A single intermediate circuit at the crossing suffices.
The balanced-clique input has the stated square-root dependence on
average degree in [Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012).
The absolute density bound for dyadic-free graphs is supplied by
[Liu and Montgomery](https://arxiv.org/abs/2010.15802).

For the explicit bounded-degree alternative the corner tree paths
are again reference choices for parity. If an active turn must be
restored to its reference, it consumes just that visit. Distinct
passive windows on the same polygon have disjoint vertices. In
§6 read the statement that girth at least \(G_0\) is impossible
with the additional premise **no simple quotient cycle has a
dyadic lift**. The literal girth assertion without that premise
would fail for high-girth cubic quotients decorated by triangle
cells at all vertices. Such quotients of arbitrary girth are easy
to construct. Properly edge-color a finite ball of the trivalent
tree with three colors, and let each color swap endpoints of its
edges and fix the remaining vertices. A nonempty reduced word in
the three involutions of length at most the ball radius moves the
center, so the cubic Cayley graph of the generated finite group
has larger girth. The argument gives the promised alternative
of §1, and the host in each quota application is dyadic-free. The
subcubic search in `bounded_chord_quota.md` uses the entire
unmarked reverse trees only up to depth \(r\). Any repeated
unmarked vertex there making a cycle would give an unmarked cycle
of length at most \(2r+1<L\). This is enough for that argument.

The bounded proof can also use the same starting lemma as the
absolute proof. In the subcubic case take \(d\le n/1000\), as the
final choice of \(\tau\) already guarantees. Remove a maximal
packing of cycles of length at most \(g=2^{48}\), of total order
\(s\). Each packed site has at most one neighbor in the remainder.
If \(s<n/22\), then the remainder has girth above \(g\) and total
deficit at most \(3d+s<0.054(n-s)\). The bounded-degree conclusion
of `explicit_girth.md` gives a contradiction, independently of any
minimum order. Thus the same \(\lambda_0=1/(22g)\) works and the
initial bare quotient quota can be avoided.

A useful precision in `chorded_exits.md` §4 is that switching to a
different pair of ports may also change the exterior neighbors.
For simultaneous use of the alternate choice in the subcubic
case, choose the alternate leads before disjoint thinning, or take
the stated separation at radius at least two in the remaining
graph. The statement on one circuit already requires private
modules and fixed exterior material.

The threshold for the reserve in that section can be reduced to
\(m\ge 10B+4\) without changing the endpoint errors. Choose one
four-difference identity per module as there and set aside at most
one module for parity. Whenever more than \(3(2B+1)\) modules
remain, some chosen identity consists entirely of differences that
each occur in at least four distinct remaining modules. Indeed each
rare value contaminates at most three modules. Assign the four
differences of that identity greedily to four distinct modules.
Repeated values are allowed. Comparing the lower and upper **total**
of these four modules gives a gain of two. Remove the four and
repeat. The stated threshold gives \(B\) disjoint groups, leaving
the original reserve proof unchanged.

## A second proof of the local port test

Here is a smaller verification with stronger arity information.
Arity \(b\) means a difference of two sums of \(b\) available prices
equals two. All the signed lower bounds of the exit statement are
preserved. For circumference \(m\ge22\) arity **two** suffices
using only the prohibitions at distances two and six. For
\(m\le21\) the independent enumeration below proves that arity
two suffices except for the five single-chord gap types
\((4,10),(5,6),(5,8),(6,11),(6,12)\). Only \((4,10)\) and
\((6,12)\) can require arity four.

Use the shortest chorded cycle classification in the exit paper.
Write \(A,B\) for the two arcs of a chord \(UV\), of lengths \(a,b\)
and indexed from \(U\). Ports on opposite arcs have arity two by
the four paths through the chord and around the circle. Under
failure, any eligible pair with a two- or six-edge path has
opposite mark states. The following argument applies when
\(a\ge4,\ b\ge5\) and all sites displayed are ports. The sequence
\[
        B_1,\ A_1,\ B_{b-4},\ A_{a-2},\ B_3,\ A_3
\]
has successive passage lengths \(2,6,6,6,6\). These use the common
end \(U\), the chord, the common end \(V\), the chord, and the
common end \(U\), respectively. The complementary choices have
lengths \(m-2,m-4,m-6,m-4,m-6\). Thus each pair has the required
signed margin. Alternation forces \(A_1,A_3\) to agree, \(B_1,B_3\)
to agree, and one of these two pairs to be marked. Both pairs have
distance two, a contradiction. Nonconsecutive repetitions in the
list cause no problem.

For one chord, a gap of length three would give a square. Thus
the preceding argument suffices unless there is a gap of length
two. In that case \(b\ge20\) on the longer arc. The sequence of
indices
\[
                     b-4,\ 1,\ b-3,\ 2,\ b-2
\]
has a six-edge route for every successive pair, through the chord
or the two-edge gap. Using the other of these options changes the
price by one, so arity two holds. The direct distances are at least
\(b-5\ge15\). Its two end indices, also eligible, differ by two.
Alternation is impossible.

For crossed chords name the successive corners \(U,W,V,X\) and
their gap lengths \(p,q,r,s\), with \(A\) through \(W\) and \(B\)
through \(X\). We can use the first sequence whenever
\[
        p,s\ne3,\qquad q\ne2,\qquad r\ne4,\qquad r+s\ge5.
\]
These are exactly the port checks needed in addition to the usual
gap lower bounds. Opposite gaps cannot both be three, since they
and the chords would give an octagon. Two gaps of three may thus
be placed at \(q,r\). If there is one gap of three put it at \(q\).
Its neighbors cannot be four by octagon exclusion, and reversing
while keeping \(q\) fixed interchanges its two neighbors. Failure
of \(r+s\ge5\) in both orientations would give total order nine.

With no gap three, some gap is at least six. If it has a neighbor
of length at least four, put that gap at \(r\) and that neighbor
at \(q\). Otherwise put the long gap at \(q\), with \(p=r=2\).
This works unless \(s=2\) also. In the latter case reorient with
\(p=q=r=2\) and let \(x,y,z\) be their successive sole ports.
The pairs \(xy,yz\) have length two and \(xz\) has length six via
\(x,U,V,y,W,X,z\). The other circular choices have length at least
\(m-4\). Each pair lies across some chord and their three mark
states cannot be pairwise opposite.

For \(m\le21\), [the independent checker](audit_chorded_ports.py)
represents the chord endpoints as a weighted two-vertex multigraph
or \(K_4\). A route exiting two different port gaps uses one stub
from each and a simple path omitting the two gaps in that weighted
graph. The middle path may have length zero. On one gap use its
direct segment or the two outside stubs and a path omitting that
gap. These are all simple physical paths. The checker enumerates
legal markings as independent sets and forms the first four sumsets
directly. It uses neither the original implication graph nor its
path enumerator.

With forbidden lengths \(2,6,14\) the [receipt](audit_chorded_ports.txt)
records 49 single-chord
patterns with 10,103 legal markings and 149 double-chord patterns
with 11,238 legal markings, up to dihedral normalization of the
gap lists. All the latter allowed even arity one. With only
\(2,6\) prohibited and arity up to four the only failure at the
stated margins was \((6,11)\). These counts are finite
computations. The reduction for larger circumference is written
above and does not depend on the computation.

## Finite proof with an effective threshold at any fixed maximum degree

Here is a consequence of auditing the reverse search and the
physical identification step together. For **any** integer
\(D\ge3\) there are effective \(A_D,C_D\) giving the chorded
quota for maximum degree at most \(D\). This argument uses the
bounded-degree explicit priority estimate, the short-ear argument
and the cycle deletion lemma. It avoids the local limit for fixed
\(D\). The constants grow with \(D\), so this does not replace the
arbitrary-degree theorem.

First seek one chorded cycle of bounded length in a nonempty
dyadic-free graph of order \(n\), maximum degree at most \(D\) and
at most \(d\le\tau n\) vertices of degree below three. We choose
\(\tau\le 1/1000\) later. Take a dyadic \(g\ge2^{48}\) with
\[
  \sum_{t=g,2g,4g,\ldots}6(2Dt+1)2^{-t/256}<0.001.
\]
For example increase \(g\) until twice the first summand is below
0.001, since the ratio is below \(1/2\). A maximal packing of
cycles of length at most \(g\) covers at least \(n/(100D)\) sites.
Otherwise the remainder of girth above \(g\) has total deficit at
most \(3d+D n/(100D)\), below 0.05 times its order, contradicting
the bounded-degree deletion argument. This gives at least
\(\lambda_0 n\) disjoint cycles with \(\lambda_0=1/(100Dg)\).

Assume there is no chorded cycle of length at most \(3L\), fixing
the other constants before \(L\). Perform the short-cycle split
of §7 of the absolute proof using length cutoff \(L>g\). Then
\(|X|\le Dn\). Call the bivalent **copies** marks for this search.
The unmarked induced graph in \(X\) has girth above \(L\) by the
short-ear argument. Each component of order at most \(L\) has at
least three marks by the same rank count. A useful additional fact
is that every connected subgraph on at most \(L\) copies projects
injectively. A path in it between two different copies of one site
would project to a closed trail of length below \(L\). Decompose
the trail into short cycles. These lift using exactly the same
edge labels and make the path even, which is impossible.

Start the search of §2 of the subcubic proof with the lifted
cycles, retaining **physical** disjointness. At a stage there are
at least \(\lambda n\) cycles of length at most \(H\) with a common
upper bound on their mark counts. Initially \(H=g,\lambda=\lambda_0\)
and that upper bound is \(g\). Set
\[
   r=2H+2\lceil\log_2(8D^2/\lambda)\rceil+4,\qquad
   j=\lceil(r+H)/2\rceil,\qquad L>3r+2H.
\]
Every cycle has a mark \(x\). Choose \(y\) at circular distance
\(\lfloor(|C|-1)/2\rfloor\) on that cycle. A marked \(y\) supplies
the switch immediately. Otherwise choose **one** noncycle edge
at \(y\) and search by that edge through depth \(r\) for another
mark or a return to the cycle. A path to an exterior mark gives
the switch. A return has two unmarked ends because a mark uses
both its edges on the cycle. Its two new cycles partition the old
marks and each contains a mark. Continue with one new cycle of
strictly smaller mark count. Both kinds of output contain \(y\).

To count failures, use **probabilities** instead of numbers of
paths. From a failed \(y\) send one unit down the prescribed edge,
at each later step choosing uniformly among nonbacktracking
continuations until depth \(r\). All these walks stay unmarked
and are simple by the girth restriction. A walk ending at \(w\)
has probability
\[
                 \prod_{i=1}^{r-1}(\deg_X v_i-1)^{-1}.
\]
The same walk in reverse under a uniform first step from \(w\)
has probability smaller by the factor \(\deg_X w\).

For fixed \(w\), each reversed prefix of length \(j\) has **at most
one** extension to such a reversed walk. Indeed the reversed walks
are in a tree to depth \(r\) by unmarked girth and their ends \(y\)
are different. A branch at depth at least \(j\) would give a path
from one \(y\) to a different \(y'\) of length at most \(2(r-j)\)
using its prescribed first edge. Append a path on the other
cycle to its mark. Erasing loops preserves the first edge since
the other cycle avoids \(y\). This gives success or a return in at
most \(2(r-j)+H\le r\) steps. Each forced suffix of length \(r-j\)
has conditional probability at most \(2^{-(r-j)}\), all its
departure sites having degree at least three. One can stop the
reverse walk upon reaching any mark. Summing first over prefixes,
then over \(w\), gives at most
\[
      2^{-(r-j)}\sum_w\deg_X w
            \le |X|D\,2^{-(r-j)}<\lambda n/8
\]
failed starts. This is the step that allows arbitrarily nonuniform
branching. The sum itself is at most twice the original edge count
regardless of \(D\). The subsequent disjoint thinning still uses
the fixed degree bound.

Keep at least \(\lambda n/3\) outputs of one kind. Each contains
its original distinct \(y\) and has at most \(H+r\) sites. Greedy
physical disjointness is possible with new constants
\[
       H'=H+r,\qquad \lambda'=\lambda/(4D^{2H'+1}),
\]
because all conflicting start sites are in a physical \(2H'\)-ball.
After at most \(g\) such steps the decreasing-mark option is
exhausted. Use the constants \(h,\lambda_*\) after \(g\) steps as
worst bounds for the resulting disjoint switches.

Choose an integer \(u>\max(10h,24D/\lambda_*)\) and seek a third
mark in \(X\) within distance \(u\) of each switch subgraph.
The unsuccessful subgraphs have disjoint radius-\(\lfloor u/3\rfloor\)
neighborhoods in \(X\). Otherwise one could reach one of the
other subgraph's two distinct marks within \(u\). Each such
neighborhood has at least \(u/4\) sites since a component that
small would already supply three marks. Here require \(L>u+h\).
Thus fewer than half fail. Append a path to the third mark in the
other cases and retain a physically disjoint family greedily as
above. We have at least \(\gamma n\) connected seeds of order at
most \(B\), where
\[
                B=h+u,\qquad
                \gamma=\lambda_*/(3D^{2B+1}).
\]
All their preimages in \(X\) are already specified and project
injectively by the path observation. This supplies the property
for which 2-connectivity of the seeds was used in the absolute
proof.

Now use the exact role and tree construction of §§7–8 of that
proof, including all free edges. A chosen bivalent copy has an
extra role unless its physical site is low. Thus at most \(d\)
seeds require an exception for their three contacts. We may keep
them in the contraction, still treating each contracted seed as a
terminal. At most \(e=Dn/L+d\) terminal roles are omitted. A large
component with at most one terminal costs at most one, and a small
one with at most one terminal needs a physical low site. A component
whose terminals all collapse into a single seed costs no outside
role. The short-circuit argument uses only that all positive turns
chosen inside the seed use the specified copies in \(X\). Thus the
physical quotient has girth above \(L/B\), at least
\(\gamma n-d-e\) good vertices, at most \(e+2d\) vertices of
degree below two, and maximum degree at most \(DB\).

Take \(\alpha=\gamma/2,\ \tau=\min(1/1000,\alpha^3/10^6)\).
In addition to the previous requirements take
\(L>10^6D/\alpha^3\) and \(L>BG_0\) for the explicit threshold
in §6 of the priority theorem with parameters \(B,\alpha,DB\).
The quotient order \(n'\) is between \(\alpha n\) and \(n\),
the good count is at least \(\alpha n'\), and \(e+2d\) is below
\(\alpha^2n'/10000\). The priority theorem now contradicts dyadic
avoidance. This proves the assertion on one chorded cycle.
Applying it after removal of an arbitrary hitting set \(Z\) costs
at most \(D|Z|\) additional low sites. One may take \(A_D=3L\)
and \(C_D=1+D/\tau\).
