# A finite mesh bound for the feet of a component

Let W be a finite connected simple graph, with extra edges from W to
a finite nonempty set of labels, distinct real numbers in their usual
order. Each label occurs, and multiple **sites** of W may use the same
label. The graph including labels is simple. There are no label-label
edges here. An ear goes from one label to a different label, internally
in W. All paths are simple and lengths count actual edges. Suppose

* every nonempty subset of W has at least three outside neighbors,
  counting different labels as different neighbors and counting
  a repeated label just once,
* each ear between x and y has length p satisfying

      |x−y| − h ≤ p ≤ 2|x−y| + h,                         (1)

  for some h≥1,
* the tail comparison below holds with the same h.

**Conclusion.** Every gap between consecutive labels is at most 120h.

## Tails

At a nonbridge block B of W a port u is a vertex of B with a label
edge or an edge to W outside B. A tail at u is either one label edge
or an edge into a component A of W−B followed by a path there and
a final edge to a label x. Such A has no other attachment in B.
Also allow the same definition at a single vertex u using components
of W−u. Fix the direct edge in the first case, and in the second
fix A and x. Among these tails require that

    longest ≥ 2 shortest − h.                                (2)

There is no condition for an empty choice. It suffices to apply (2)
when tails at distinct ports of B or in distinct directions at u
can be joined to form ears, and then only for the tails in those
comparisons. The two tails are internally disjoint for **all** the
choices being compared.

For example suppose the [hereditary site estimate](site_deficit.md)
holds and each W vertex has degree at least three including label
edges. If there are k label edges one can use 5(k+2) for the error
in (2). Keep A, u, x and just the edges of A and those going to
u or x from A. Only u,x and the endpoints of label edges can
lose incidences. This gives the bound even for shared label hosts.

## A coordinate on the interior

Temporarily split each label into individual leaves with the same
number, one per incidence. Extend the coordinates into W by

    f(v) = min over leaves a of (label(a) + dist(a,v)).

This is 1-Lipschitz. At each leaf labeled x we have x−h ≤ f ≤ x
by (1), also using that a leaf with the same label cannot improve
on x. Thus every available tail from u to x has length at least
|f(u)−x|−h. For two different labels x,y accessed from different
ports u,v of a common nonbridge block, **every** u–v path in that
block of length l satisfies

    l + 2|f(u)−x| + 2|f(v)−y| ≤ 2|x−y| + 7h.              (3)

Use the two longest tails in (2) and the upper bound in (1).
The same inequality holds with u=v and l=0 for two different
directions there. In particular in a block for ports allowing distinct labels

    l ≤ 2|f(u)−f(v)| + 7h.                                  (4)

## Three ports

Join each port of B to all the labels accessible by its tails.
This bipartite graph has a matching of size at least three.
Indeed a cover of size at most two by ports and labels leaves
the rest of B together with all branches at the remaining
vertices behind just that cover. This violates the first hypothesis.
Apply the bipartite matching theorem. Any two ports that admit
distinct labels can be included among three matched ports by
augmenting from their two edges. Augmentation preserves the
matched **ports**, though it may change their labels.

For three such ports with coordinates a≤b≤c take a common cycle
or a theta with one port on each open arm in B. These alternatives
follow by taking a cycle through two and, for a third outside,
a two-fan to the cycle, as in the [three-port proof](three_port_total_detour.md).
The sum of the two longest paths for the pairs (a,b),(b,c) is
at least 3(c−a).

* On a common cycle use the complementary arcs. The direct
  arc from a to c avoiding b counts twice, and the other two
  count once. Apply the Lipschitz bound.
* In a theta let A,B',C be the arm lengths in the port order.
  For each adjacent pair average the two routes using the
  whole opposite arm. The sum of the two averages is
  3(A+C)/2+B'. The two direct routes from a to c through the
  respective poles have total A+C≥2(c−a).

By (4) the same sum of maxima is at most 2(c−a)+14h.
Hence c−a≤14h. In particular any pair with distinct accessible
labels has **every** internal passage of length at most 35h.
This bound applies also to the original pair before augmentation.
Any two ports differ in coordinate by at most 28h, since in
the remaining case both have only the same single label and one
can compare each to a port seeing another label.

## Locating the middle of a gap

Suppose a gap has midpoint m and length greater than 120h.
On an ear joining the two labels choose an interior site w
with |f(w)−m|≤1, by the unit Lipschitz bound. No label leaf
comes this close.

If either of the two edges of this ear at w belongs to a
nonbridge block B, its traversal of B has different entrance
and exit ports, admitting the two distinct end labels. Indeed
the ear cannot leave B and re-enter without repeating a vertex.
The traversal has length at most 35h. One can choose the **nearer**
of its ends, within 35h/2. Thus every port has coordinate within
1+35h/2+28h of m. Choose three matched ports. Two labels are
on the same side of the gap. If x<y are both below the gap then
each of the two port coordinates is at least y+13h. Consequently
the two absolute distances on the left of (3) before doubling
sum to at least |x−y|+26h, impossible. The case above the gap
is symmetric.

Otherwise both traversal edges are bridges of W, since a label
edge at w is impossible by its coordinate. The two bridges lead to
different components of W−w, and there is a third direction.
Indeed w has at least three neighbors. A third edge cannot lead
into either of the bridge components since that would put
the bridge on a cycle. Every component of W−w has at least two
different labels, by the first hypothesis. There are at least three
labels overall by applying that hypothesis to W itself. Hence there are three
directions at w admitting distinct labels by the matching
theorem, since every direction has at least two choices and
their union has at least three. Now (3) at w for two labels on
the same side gives the same contradiction. This completes the proof.

The first hypothesis matters. A long two-terminal piece behind
two contacts need not supply three different accessible labels.
The estimate does not infer a third outlet merely from minimum
degree at interior sites.

## A version with lost incidences

Keep (1), (2), dropping the first hypothesis entirely. Call a
site of W live if it has a fan to three distinct labels, with
arms in W up to the last edge and meeting only at their common
start. Take the graph induced by the live sites, with the tests
for liveness performed **before** this restriction.

**Partial mesh lemma.** The feet of any one surviving connected
component cannot straddle a gap greater than 120h between
consecutive labels of the **original** W.

Use an ear through the surviving component straddling such a
gap. Its own feet need not be consecutive. Choose w at the
midpoint as before. In the original W take a fan at w. If its
three directions are different components of W−w or single
label edges, use (3) for two on the same side. Each of these
two can be lengthened independently while fixing the respective
component and label. This is impossible as before.

Otherwise two arms start in the same component of W−w. Their
first edges lie on a common cycle through w, hence in a common
nonbridge block B. These arms exit B at distinct ports to
their different labels. The third arm either exits through
another port or uses w itself as a third port. This gives a
matching of size three, precisely what the three-port argument
needed. Here use only ports with at least one accessible label.
If w is not such a port, the surviving ear necessarily traverses
B through w between ports admitting different labels. An ear
edge at w outside B would itself lead to a label avoiding the
rest of B. Thus w either is a port admitting a label or is
within 35h/2 of one. The three-port bounds apply in the original
W and give exactly the same contradiction. In particular the
fan need not be retained after deletion.
