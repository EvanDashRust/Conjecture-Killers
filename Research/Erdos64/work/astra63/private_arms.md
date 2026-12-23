# From saturated pieces to adjustable arms, with no degree bound

Here and below graphs are finite, simple and dyadic-free. A dyadic
is a simple cycle of physical length \(2^j,\ j\ge2\). Let A be one
of the following.

* The sites of a path P of m vertices between two specified ends,
  longest among paths **of its own parity** between them.
* The union of an optimal packing of at most h paths, maximizing
  the number m of covered sites. Trivial paths are allowed.

Let \(S\subseteq V(G)-A\). We give a bound on disjoint supports
from distinct tips of A to private connected pieces which, apart
from one joint, have full degrees. No degree bound on S or on
the remainder is assumed.

## A parity detail in the arm estimate

The [private arm count](ui_scales.md) gives, for arms with the
options specified there and long price at least R,
\[
        2|S|+O(mR^{-2/9}\log^{17/3}(2R)).
\]
It applies directly to the packing. In the first case the same
bound holds with \(4|S|\) instead. Indeed at each point of S
separate the arms by the parity of long price plus tip position
along P. Work in the two classes separately. All comparisons are
between returns formed by pairing arms at the **same** point in
one class. Thus every return at the long prices has even gain.
In particular its two tips are separated by at least the sum of
the two prices. Drop points with a single arm in this class,
charging one of the two leftover allowances per point in that
class. All remaining long prices are at most m. Every one- and
two-reversal comparison in the proof keeps the endpoints and
changes length evenly. There is only one path, so the number
of physical bins at every scale used is still \(O(m/D)\).
Projection cycles have no prescribed-parity restriction. These
checks cover each use of packing optimality there. The leftover
count is per class **over all scales** for each point, including
the single-arm case.

## The pieces

A support consists of a link from a tip of A to a joint x (possibly
that tip itself), and a connected W disjoint from A, S and the link,
with at least one edge to x. All neighbors of W outside W lie in
\(\{x\}\cup S\). The link meets A only at its tip and misses S.
Supports are vertex-disjoint, including tips and joints. Assume

1. Every vertex of W has degree at least three in G.
2. Every nonempty subset of W with at most one outside neighbor
   in the graph on \(W\cup\{x\}\) has a neighbor in S.

For example both hold when the vertices of W have all incidences
of a 2-connected host of minimum degree three, with at least two
sites of A. The second also holds if a failure after restoring
the sole outside neighbor and possibly pruning a leaf would give
a forbidden smaller one-defect graph. The outside neighbor in
that case can cost at most one defect after pruning. Call a site
of W marked if it has a neighbor in S. Use the graph D on
\(W\cup\{x\}\) with all its edges, keeping x unmarked for this
test. Write l for the length in edges of the link.

**Estimate.** For sufficiently large R, the number of supports
for which \(l\ge R\) or D contains a simple path longer than
\(8R^2\) is
\[
             O\big(|S|+mR^{-2/9}\log^{17/3}(2R)\big).        \tag{1}
\]
The remaining supports are allowed to have arbitrarily high
degrees at this stage.

Discard a support if any site of W sees two S sites, or if two
different marks have a two-edge path in D. Each discard gives a
path of length two or four between two distinct sites of S with
private interior. Equal ends in the second test would make a
square. Thus only \(O(|S|)\) supports are discarded, by the
[equal-price argument](many_hub_fans.md#charging-witnesses-on-different-hubs).
Every vertex of W now has degree at least two in D, and each
bivalent in W is marked.

Root the block and cut-vertex tree of D at x, including bridges
as blocks. Equivalently use the incidence tree of all vertices
and blocks, and always travel away from x. A last block is one
with no further block beyond it. A last bridge would give a
leaf in W, so each last block is 2-connected. Write v for the
entrance to that block, possibly x. All bivalents there besides
v are marked. There is at least one other marked site there,
meaning one distinct from v, by assumption 2 on its interior.

In that block take as distinguished vertices v and all marked
interior sites. By [the movable endpoint theorem](movable_marks.md)
v has two paths differing by one or two to some distinguished
\(w\ne v\). Indeed the only connectivity exception is a cycle
of length 2 modulo 4, and even there v would have a partner in
its class. Here the cycle exception would also give two marks
at path distance two. Fix that site w and **one actual** edge
from it to S. Choose independently a longest passage between
the entrance and exit in each preceding block on this route,
and a longest v,w passage at the last block. Use the link and
the chosen S edge. This gives a long price b, and the two
options in the last block give \(p+\{0,1\}\) or \(p+\{0,2\}\)
with largest price at most b. These are simple paths to the
same actual destination, confined to the support except for
that destination. Take a route maximizing b over last blocks.

To check that this b suffices, let \(b_i\) denote the individual
longest passage lengths on any one such block chain. In each
nonbridge block its circumference is at most \(2b_i\) by two
disjoint links from the two passage ends to any cycle, trimmed
at first contact, and the longer cycle arc. The [elementary vine
bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits)
then bounds the length of any path in that block by \(4b_i^2\),
also true for a bridge. The blocks used by any simple path
in D lie in the union of two root-to-last-block chains, by
the tree property. Its intersection in edges with each block
is a single interval, since leaving and re-entering would
repeat a cut vertex. Hence its length is at most \(8b^2\),
by summing separately on those chains and using
\(\sum_i b_i\le b\) for each. Thus the supports counted in (1)
supply the required arms with \(b\ge R\). Apply the arm estimate.
No marks have been identified in this construction.

## Tight orders, and a stronger conclusion with two defects

For fixed R and D with longest path at most \(8R^2\), identify
the S ends of edges from W to one fresh vertex y, adding no
edge xy. At least one such incidence exists by assumption 2.
The resulting connected graph I has all degrees on W unchanged.
Apart from the already discarded duplications, this is simple.
If I has a dyadic, opening it at y gives a passage between
distinct actual S sites of that length, with interior in D.
Its length is at most \(8R^2+2\), so this costs only
\(O(|S|\log(2R))\) more supports. For this conclusion we bound
length by a **path in D** and do not need a bound on the
number of sites of D.

All other I are dyadic-free with at most two sites of degree
below three. All simple paths in I have length at most
\(16R^2+2\), by cutting at y. By the [depth-first tree
argument](large_congruent.md#degrees-and-the-short-diameter-test)
there is a bound \(K_R\) on their orders, **provided** one may
exclude bounded one-defect comparisons. Here a one-defect graph
has minimum degree two with at most one bivalent. More precisely,
the use of this exclusion to prove the bound involves only orders
bounded in terms of R. In the tree, bound the orders of the child
subtrees first by induction on remaining height. At a given node
at most two children contain a low-degree site. For each other
child replace the ancestor stack by one vertex, or omit it if
there is just one incidence. Unless there is a duplicate, a forced
dyadic opens to a power path between different stack sites. In
the one-incidence case the child would already give a forbidden
comparison. A duplicate supplies price two. Each comparison uses
at most the child bound plus one sites. No two children can give
the same pair and price. This bounds their number and completes
the induction. Alternatively when working below a one-defect
minimum, all comparisons have order at most that of I.

Consequently for \(|S|=o(m)\) the sizes of D and lengths of the
links are tight **in units of support count divided by m**, under
the bounded comparisons. Explicitly for each \(\epsilon>0\) a
fixed bound suffices for all but \(\epsilon m\) supports eventually.
This is no bound on mean order. The number of duplications or
dyadic-producing identifications, even with unbounded prices,
is \(o(m)\) by first bounding the long-path exceptions in (1)
and then using the bounded-price charge.

If |S|=o(m) and bounded **two**-defect comparisons are also excluded then
the number of all supports is \(o(m)\). In I prune x or y
if it is a leaf, or both when necessary. These sites are
nonadjacent. Each costs at most one deficiency unit since its
only neighbor was in W and the two retained or pruned terminals
cost at most two in total. A leaf caused by both losses at one
site can be pruned again. The remainder is nonempty, since
each W site had at least two neighbors in D and a common leaf
neighbor would have a remaining W neighbor. This yields a
dyadic-free graph of order at most |I| and minimum degree at least two with
at most two bivalents. In fact if comparisons up to \(|I|\)
are available no order estimate on D is needed for this last
deduction.

In particular at the [two-defect minimum](../shore_push/UnrestrictedPoleCuts.md),
whenever \(|I|\) would be smaller than that minimum, (1)
and the bounded-price charge directly give
\[
    \#\text{supports}
      =O\big(|S|\log(2R)+mR^{-2/9}\log^{17/3}(2R)\big).
\]
Take R a large constant times \((2+m/|S|)^6\) when S is
nonempty. The result is \(O(|S|\log(2+m/|S|))\), independently
of the ambient order or the number of paths in the packing.
For S empty there are no such supports by assumption 2.

See also [the separate audit of the piece proof](private_arms_review.md).
In the depth-first argument root at y and treat both x and y
as exceptional even when their degrees are high. This makes
every tested child physical, so at most one added vertex has
to be removed to obtain a subgraph of G.

The use of exterior S is essential in the arm estimate. See
[the separate review and the on-path example](ui_review.md).
All the arguments here are written, with no formal certification.
