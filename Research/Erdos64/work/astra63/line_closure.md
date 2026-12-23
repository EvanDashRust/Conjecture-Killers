# Closing a line law at the two-defect comparison

A dyadic is a simple cycle of length \(2^k,\ k\ge2\). Graphs are
simple, all displayed path lengths count actual edges, and all paths
are simple. This note gives a written implication from the localization,
line and detour results. It uses no maximum degree bound.

## The finite assertion

There is an absolute C with the following property. Let X be finite
and dyadic-free, with a set Z of sites such that

1. Every nonempty set disjoint from Z with at least three sites in
   its complement has at least three distinct outside neighbors.
2. There is no dyadic-free nonempty simple J of order **less than**
   \(|X|\) of minimum degree at least two with at most two bivalents
   such that deleting at most one vertex of J leaves a subgraph
   of X. Subgraphs need not be induced.

Then
\[
                            m\le C(h+|Z|)
\]
for the maximum order m of a packing of at most \(h\ge1\) disjoint
paths. Also take \(h=1\) for a longest path between any two prescribed
distinct ends, without a parity constraint. Singletons are allowed
in packings. Condition 2 is a comparison on the actual graph, not
a statement about all graphs of smaller order. See below for its uses.

In particular at the [two-defect minimum](../shore_push/UnrestrictedPoleCuts.md)
M, minimizing edges second, the longest path has bounded order.
Here X is the minimum graph, Z its two bivalents and condition 1
follows from the 3-connected completion. Its order is then bounded
by the [depth-first argument](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order)
with the [component comparison](hub_donors_review.md#degree-free-partial-absorption-at-the-two-defect-minimum).
This gives **no evaluated bound** and no exclusion of an unknown
finite M. If such an M were finite the assertion about M alone would
admit a vacuous threshold. The graph-level inequality and its
comparison hypotheses are important.

## A common limit argument

Negate the finite assertion, so \(m\to\infty\), \(h+|Z|=o(m)\).
Use [localization](path_localization.md) and the
[transfer to a path root](line_tight.md). In all uses of condition 2
in the finite argument, bounded tests are available eventually.
The unbounded tests needed for localization are the folds in
[the joint argument](r1.md) of a private leaf block at its marked
incidences. Removing the fresh vertex leaves a physical subgraph.
The block misses the other path sites, so the fold has smaller
order. Bounded comparisons made on a graph after adjoining a common
apex use just that one added vertex, as in
[fragmentation](fragment_m.md) and [the third escape](thick_patches.md).
For projected graphs the hereditary linear bound suffices throughout,
including in place of the stronger degeneracy-two observation in
the power classes of the joint argument.

Here is a slightly more general version needed a second time.
In a finite sequence use a path system on m sites with \(o(m)\)
breaks. Assume the same finite conditions and the conclusions of
localization for these sites, for every fixed positive tolerance.
Allow \(o(m)\) additional forbidden vertices, including any original
exceptions. Require local longestness only in the following sense.
A substitution on any one path interval by a longer path disjoint
from the rest of the system and from the forbidden sites is impossible
when both the interval and the replacement avoid the forbidden sites.
The original paths may meet forbidden sites. Include all such sites
in the common removal in the transfer, together with Z.

The transferred law has at most two ends, with the two levels of
flags and the transport bounds of the transfer. It has a nonempty
system of oriented lines with mass transport on their union.
Any bounded violation of local longestness missing all remaining
line sites transfers back to the finite paths, since all its sites
survive the removal, including the old interval. There are no
unmarked finite nonempty sets behind at most two sites, and no
finite nonempty sets at all behind at most one site. Adjoining one
common apex to all direct marks gives no dyadic. In addition,
almost surely **every** finite instance of condition 2, with no
order restriction, holds on the physical limit graph. A finite
witness left after removing one vertex is visible in some finite
ball since we work in the connected root component. Such a pattern
in the limit would embed in some original X of larger order.
Countably many patterns suffice.

### Marks and two ends

The [common end argument, section 2](marked_hier.md#2-a-common-end-argument)
excludes all direct marks. Here are the degree details. Use the
line version of the transport, including its integrable first-hit
gaps. For a finite separating witness, bound its **sum of degrees**
as well as its order and line visits on the positive-probability
event, by countable exhaustion. Thus the two outer guards in the
finite cap calculation each have a bounded number of contacts.
This replaces the product of a degree and an order bound there.
The one-ended direct-mark change theorem uses local finiteness.
For thinning fixed supports on the line restrict to starts with
bounded order of the doubled viewing ball, retaining positive
frequency by exhaustion. Each kept support intersects only boundedly
many others. No other uniform degree bound is needed in section 2.

Now there is no finite nonempty set behind at most two sites, and
the minimum degree is at least three. Cutvertices are impossible.
They would separate two infinite directions and, by the cutvertex
argument in that section, run in both directions with finite gaps.
Any nonempty open gap between consecutive cutvertices violates
the two-neighbor exclusion. Just bridges violate minimum degree.

Apply [the two-ended line argument](line_root_two_ends.md) in the
case of no finite pieces behind pairs, as in [the unmarked proof](one_hub.md#unmarked-components).
To make clear why no further comparison is required, three
longitudinal tracks use no nonbare expansions. For just two, take
the finite bands with integrable **minimum through total** of the
line argument. Every link off the decomposition path is bare by
the same finite-piece exclusion. A rigid node with disjoint marks
gives a small change by [the two-mark step](two_mark_step.md).
With a common socket, delete it. The remaining 2-connected graph
has clean internal bivalents by their physical edges to that socket.
Use [clean strands](clean_strands.md) with zero exceptions. It is
not a path, so the through differences have gcd one or two. These
choices compose at the other nodes by the running intersection
argument. A recurring finite band with such a menu is impossible
by the [phase and menu argument](three_tracks_unit.md#repetition-and-a-fixed-edge)
with both capping bands of one fixed recurring finite type and the same phase, so the cap costs stay bounded. Use integrable minimum totals elsewhere and an intermediate
guard for a cap. See [the independent review](line_closure_review.md) for a direct derivation. In detail, retain positive frequency of a fixed
finite band with two-terminal through choices, shifting from its
minimum total. The two sockets on each seam are fixed. A spanning
tree containing the two reference paths in that connected band
supplies the end caps with the stated parity. Alternatively the
retained intermediate guard joins the paths, giving two connected
caps after trimming. One can take a connected subgraph of the band
containing both paths even when the band has other components.
Every pair of through paths meets the intermediate guard. This
is enough for the tree argument. At intermediate bands one uses
both paths in full, including a possible exchange of sockets.
The admissible adjustments generate all sufficiently large even
numbers, up to a linear budget. This only requires a gcd menu.

Thus only series and parallel nodes remain. Concatenate at seams
as in the two-ended argument. Each parallel resource is a physical
edge. Between successive resources the advance along the two rails
is one or two. Indeed consecutive bare steps on one rail without
an intervening rung make a bivalent, and a seam with a rung is
itself a resource. There are unboundedly many advances in both
directions. An advance of two or two consecutive advances of one
give a physical square with the two bounding rungs, including
when one rail stays at the same site. This excludes two ends.

### The first bound on speed

We are left with a one-ended 3-connected graph, since deleting
two sites can leave no finite component. The
[unmarked line proof](line_unmarked.md) applies using the joint
flags and line transport. There is exactly one line L. At a root
on it, almost surely for an invariant random real v,
\[
  0<v\le 1/2,\qquad
  d(L_i,L_j)=v|i-j|+o(n) \quad(|i|,|j|\le n)
\]
uniformly. Its exterior components W are all finite by the
[tripod argument](tripod_line_review.md). In particular there
are components with extreme feet \(a\le0\le b\), \(n=b-a\to\infty\),
with \(o(n)\) distinct feet. In fact a path around a growing
central interval, using one end, has an excursion between opposite
tails. A chord of that span contradicts positive speed. Take the
full component of the excursion and its **extreme** feet. The
number of distinct feet follows by truncating incident component
orders along the line.

For the half bound join every actual foot of such a W
to W by **all** its incidences, without the line edges. The
[detour bound](marked_detour.md) applies with all feet charged.
No simple path between the extremes there exceeds n edges, since
it can replace the entire interval even if it visits other feet.
Every such path has at least \(vn-o(n)\) edges. The factor of
two in the detour bound gives \(v\le1/2\). This step has not
used a comparison on paths forbidden to visit other feet.

By [ambient tiling](ambient_tiles.md) with the locally finite
modifications in the unmarked proof, we have two conclusions.

* In a realization and on intervals of span \(S=\Omega(n)\)
  within \([-n,n]\), every length congruent to S modulo two in
  \([vS+\epsilon n,S-\epsilon n]\) is available avoiding the
  rest of L and one varying W with \(o(n)\) feet there.
  If the realization is nonbipartite, either parity is available.
  Indeed [the stationary changes](line_speed.md#stationary-ingredients)
  include a step of one in that case. Reserve one such disjoint
  bounded change in addition to the step-two supply. It fixes
  the parity at bounded cost, or just use step-one reserves.
* For any of the convergent finite sequences in the common
  argument with just **one** designated path of length p, every
  length of the path parity in
  \[
                [p/2+\epsilon p,\ p-\epsilon p]                 \tag{1}
  \]
  is available between the same ends for all sufficiently large
  p. Indeed the average speed in the tiling proof is at most
  one half. The finite paths here are the original paths. The
  local tiling and reserve tests are made in the graph after
  removal, requiring the entire tested order window to survive
  intact. Fixed-width losses from breaks cost \(o(p)\) starts.
  Leave the path unchanged where a tile fails. Every replacement
  avoids the removed sites and all path sites outside its interval.
  Thus no new visit to a removed site is made, and one may
  protect the first and last edges as well. All concatenations
  remain simple.

Each statement is for fixed positive tolerances, which can be
chosen rational. A contrary sequence for (1) admits a convergent
subsequence with all the common decorations, so the statement
also applies without specifying the limiting law. We have used
only the non-strict bound to this point.

## Longest excursions and their tails

Fix a typical realization and take the components W with extreme
feet a,b above. Use [the weighted localization lemma](external_path.md).
Here is why its hypotheses hold for this application. Enlarge W
by the physical line interval \([a,b]\), retaining all its chords
and every other exterior component having all its feet there.
This is finite by local finiteness and the finiteness of the
components. Only \(o(n)\) sites in this graph lose incidences.
Indeed for a fixed J, apart from \(2J+2\) end sites a loss on
the line requires a chord or an incident component reaching a
foot more than J positions away. The conditional frequencies
of such sites decrease to zero by stationarity and local
finiteness. Subtract prefix averages on both sides of zero.
Condition 1 holds away from the losses, and all comparisons
hold on finite subgraphs of this realization.

Any proper ear in W between distinct feet, preceded and followed
by the appropriate two flanks of \([a,b]\), is a simple path
between a and b. Every competing path there has length at most n
by local longestness, even if it visits the feet in another order.
Consequently **any** subpath of such an ear of length \(\Omega(n)\)
has localization at its own scale. Intersect each localizing set
with W and use as graph W with its actual feet Y as above.
Only the \(o(n)\) feet can be new external boundary sites.
Charge Y as damaged and forbidden. We did not bound the number
of edges from W to Y.

Apply this first to a longest proper ear between fixed distinct
feet. Then apply it also to the following tails, exactly in the
comparisons of [the mesh lemma](exterior_mesh.md). Fix a vertex u
and a component A of \(W-u\), and prescribe the final foot x.
Consider a longest tail from u through A internally and ending
at x. Require a complementary arm to a different foot disjoint
from A and meeting this tail only at u. Such an arm is automatic
in those mesh comparisons, through another port of the block
and its tail or in a different direction at u. In the block
description the outside branch attached only at u is also a
component of \(W-u\). A direct edge tail needs no estimate.

The tail extends to a proper ear as required. For the common
argument also forbid u and protect the first and last edges.
Any change avoiding u and Y, retaining the first edge, stays
in A until the final edge by the very definition of a component.
Thus local longestness holds and all the substitutions in (1)
are legal. The same check for a longest proper ear just uses
avoidance of Y. This uses no coupling between the original law
and the new path-root law. If d and p are the minimum and maximum
lengths for a tail in these comparisons, then uniformly
\[
                             p\ge2d-o(n).                      \tag{2}
\]
In fact a violation by a fixed fraction of n implies
\(p=\Omega(n)\), and (1) gives an admissible length strictly
less than d for sufficiently small fixed tolerance. The same
subsequence argument gives (1) for the longest proper ear with
\(p=\Omega(n)\).

## Excluding equality

Suppose \(v=1/2\) in such a realization. Give the actual feet i
coordinate \((i-a)/2\). Every proper ear of price p between
coordinates x and y obeys
\[
                      |x-y|-o(n)\le p\le 2|x-y|.
\]
The estimates are uniform by speed and local longestness.
Every nonempty subset of W has at least three neighbors outside
it counting actual feet, by the unmarked condition. Use (2)
in the [finite mesh lemma](exterior_mesh.md) with a common
\(h=o(n)\), at least one. The gaps in **original** line indices
are therefore \(o(n)\).

For completeness, take a spanning tree of W, adding each foot
as a leaf by one of its actual edges. Color a leaf by tree depth
plus line index modulo two. In scaled line coordinates on
\([0,1]\) the two colors have subsequential closed Hausdorff
limits covering the interval, allowing an empty color. One
contains an interval of positive length, so we can follow a
single color across span \(T=\Omega(n)\) with successive index
gaps \(o(n)\). Starting at its first leaf i use the function
\[
                f(j)=d_{\rm tree}(i,j)+3(j-i)/4.
\]
It begins at zero, ends above \(T\) for large n, and jumps by
\(o(n)\) since the tree path between consecutive leaves is a
proper ear bounded by their index gap. Take a dyadic D between
\(T/4\) and \(T/2\). On first crossing, \(f(j)=D+o(n)\) and
\(S=j-i=\Omega(n)\), since \(f(j)\le7S/4\). The tree price
has the parity of S. Closing it by the available substitution
of length \(D-d_{\rm tree}(i,j)\) on L, avoiding W, gives a
physical dyadic. This is the [mesh crossing](sparse_ends.md#crossing-a-dyadic)
with both colors retained. Hence almost surely \(v<1/2\).

## The final strict inequality

Take a longest **proper** ear through W between a and b of price p.
We have \(vn-o(n)\le p\le n\). By (1) and the substitutions
on L avoiding W, for fixed sufficiently small \(\epsilon>0\)
we can form cycles of every even length in
\[
            [p/2+vn+3\epsilon n,\ p+n-3\epsilon n].          \tag{3}
\]
Indeed take the grid of the parity of p in
\([p/2+\epsilon n,p-\epsilon n]\) and add the grid of that
same parity in \([vn+\epsilon n,n-\epsilon n]\), allowing for
rounding. In the bipartite case \(p\equiv n\pmod2\), and in the
nonbipartite case the extra parity choice on L was proved above.
The two interiors are disjoint because the first lies in W
and the second misses W. Each sum is the length of **one cycle**.
Choose \(9\epsilon<1-2v\) and also \(10\epsilon<v\). The upper
endpoint of (3) exceeds twice the lower. This forces a dyadic.

Thus no first limiting law is possible, proving the finite assertion.
The scale argument stops after the second application. It uses only
the non-strict half bound on the second law, so there is no circular
appeal to the conclusion. In particular it does not argue from
asymptotic minimum order alone that all finite orders are settled.

## Shorter finish using only whole ears

There is an alternative [three-arm proof](weights_review.md).
It uses the same localization and half bound, but applies (1)
only to whole longest proper passages. The longer version above
also supplies (2) and has a [separate review](mesh_end_review.md).

For any macroscopic gap S between any two feet, not necessarily
consecutive, let p be the longest proper price. Use (3) with
S replacing the span n, keeping the error \(3\epsilon n\).
The strict case is as before. At equality \(v=1/2\), ambient
speed and (1) imply \(p=S+o(n)\) since the shortest proper
price is at least \(S/2-o(n)\). Thus the interval from S to
\(2S\) misses dyadics except within sublinear distance of its
ends. Apply this to the extreme span n first. Along a convergent
subsequence of largest dyadics at most n divided by n, the
limit must be one half or one. Every positive limiting foot
separation divided by n must therefore be a power of two with
integer exponent. For an interior limiting position t both
\(t,1-t\) must be powers of two, so \(t=1/2\). All the feet
are within \(o(n)\) of the two extremes and their midpoint.

Choose w on a proper passage across the extremes at ambient
distance \(\lfloor n/16\rfloor\) from the leftmost foot.
Its three disjoint arms to distinct feet, meeting only at w,
exist by the three-neighbor property in W and Menger. According
to the three possible clusters the arm lengths are at least
\(1,3,7\) times \(n/16\), respectively, up to \(o(n)\).
This follows by comparing ambient distances from the leftmost
foot. Two arms reaching the same cluster give a proper ear
longer than its span. Hence all three clusters occur. The last
two arms give a price at least \(10n/16-o(n)\) for a span of
\(n/2+o(n)\), again impossible. This is independent of the
tail comparison and the matching details of the mesh proof.
