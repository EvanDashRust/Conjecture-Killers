# Terminal lengths cannot concentrate in two short intervals

**Finite theorem.** In a finite simple graph G with distinct
connected terminals s,t let m be the longest simple s–t length.
Let z count sites of degree below three. Assume the following
hereditary distance comparison on actual subgraphs. For every
finite connected subgraph F with distinct terminals x,y of our
choice, let d,b be its shortest and longest simple x–y lengths and put

    k = (2−deg_F x)₊ + (2−deg_F y)₊
        + Σ_{v in F other than x,y} (3−deg_F v)₊ .

Require b ≥ 2d+1−⌊3k/2⌋. This holds when G is dyadic-free and
of order below the one-defect minimum by [the site inequality](site_deficit.md).
That input uses computer-assisted comparisons. The argument below
uses only the inequality, with no maximum degree, ambient order
ratio, connectivity beyond the terminals, or parity assumption.

Let h≥0 be real. Suppose that for some real q≥0 **every** simple
s–t path length has saving from m in

    [0,h] ∪ [q−h,q+h].                                           (1)

Then

    m < 4000 (1+z+h).                                            (2)

In particular for a long longest terminal path with z=o(m)
one cannot have just two asymptotic lengths on the scale of m.
If also the shortest length is m/2+o(m), there is an intermediate
length bounded away from both extremes by a positive fraction of m.
The proof does not bound all consecutive gaps, control parity or
give an exact dyadic.

## Feet and savings

Suppose m≥4000a with a=1+z+h. Apply the comparison to the component
of the terminals. Its k is at most 3z. Thus the largest saving
is at least m/2+1/2−9z/4, and q≥0.49m.

Use a longest path P with positions 0,...,m. The feet of a
component W of G−P are the different P sites adjacent to it. An
ear between two different feet has all its internal vertices in W
and at least one such vertex. Also allow a chord as its own ear.
A passage of length L between feet at separation S has saving S−L,
since it replaces the intervening path. This must obey (1).
Call a saving in the second interval a jump. The following bound
is independent of the number of incidences per foot. We give it
as a separate consequence, unnecessary in the stronger count below.

    W has at most 3(h/2+2) different feet.                        (3)

Split P into three bins of diameter at most m/3. Within one bin
take f≥2 distinct feet of W and make them pendant leaves of a tree
through W, using one edge per chosen foot. Prune the tree to these
leaves. Visit them in path order by the tree routes. Each route
costs at most the corresponding separation by longestness, so the
sum costs at most the extreme span. The walk uses every edge of
the extreme tree path and traverses the f−2 other leaf edges
at least twice each. The extreme path itself costs at least the
span minus h since a jump does not fit in the bin. This proves
2(f−2)≤h, and (3). All choices are actual paths, with no
simultaneous disjointness assumption on the routes in this walk.

## A contact estimate allowing arbitrary multiplicities

We claim that for two feet x<y of W with S=y−x>32a, some ear
gives a jump. Suppose not. Every x–y ear through W has length in
[S−h,S]. Choose one Q of length L and number it from 0 at x to
L at y. Set δ=S−L≤h. We shall keep most of the degree requirements
on Q while forgetting all feet other than x,y. Simply deleting
their incident edges could lose arbitrarily many degrees in W.

Call an internal index p exposed if a foot j other than x,y can
reach it through W with the approach missing Q except at p.
This includes a single edge. For such an approach of length t,
the two arcs of Q give ears at j of lengths p+t and L−p+t.
Write their savings as α,β. Thus

    2p = L + |j−x| − |j−y| − α + β.                              (4)

Over j<x the absolute-value difference is −S, and over j>y
it is S. The quantity β−α lies within 2h of one of 0,q,−q.
Hence all exterior labels together expose at most 6(2h+1)
indices, counting integer points in the six possible intervals.

For x<j<y, longestness alone gives

    t ≤ j−x−p ≤ δ−t.

Assign each index reachable from an interior label to the
**least such label**. Use one witnessing approach per assigned
index. Approaches for two different assigned labels are internally
disjoint. Otherwise the smaller label could follow the two approaches
through an intersection to the other index, erasing loops and still
missing Q before its target. Thus for p,p' assigned to j<j',
joining the approaches by their Q interval gives an ear through W.
By longestness |p'−p|+t+t'≤j'−j, where t,t'≥1 are the respective
approach lengths. Hence

    j−x−p < j'−x−p'.

Within one label the differences are also distinct. Therefore at
most δ+1 indices are assigned. All told the exposed count is at
most

    6(2h+1) + h + 1 = 13h+7.                                     (5)

Now retain Q and every component of W−V(Q) having **no** neighbor
on P other than possibly x and y. Include all edges between retained
sites except the edge xy if present. Every such component is joined
to the interior of Q since W is connected. All sites retained off
Q keep their original degrees. A Q interior site losing any incidence
is exposed, since a discarded component leads to another foot.
The terminals contribute at most two units together. An internal
site on Q retains degree at least two. Hence the physical connected
subgraph just made has

    k ≤ 2 + 3z + 13h + 7 ≤ 16a.

Every terminal path in it is an x–y ear through W. The comparison
now gives S≥2(S−h)+1−24a, impossible at S>32a. This proves the
claim, including when many contacts share a foot or a host. For
a chord of span >32a a jump follows immediately from its unit cost.

## Two intervals forcing incompatible jumps

Take the two closed index intervals given, up to inward rounding,
by [0.42m,0.46m] and [0.54m,0.58m]. Each contains the tip of a
jump. Indeed otherwise retain that interval, all internal chords,
and all components with a nonempty set of feet contained in the
interval. Any interior site losing an incidence must be within 32a
of an end by the claim. The deficit is therefore at most
3z+2+2(32a+1)≤70a. For interval length T≥0.04m−2 every passage
in the retained graph gives a replacement on P. Hence its maximum
is T and its minimum is at least T−h, as T<q−h. The comparison
gives T≥2(T−h)+1−105a, impossible.

Choose one tip x in the first interval and one tip y in the second.
The two jumps must go respectively to a site v>y and a site u<x,
since each spans at least q−h and there is insufficient room in
the other direction. Their interiors are disjoint. If both use
one W, then x,y would be feet at distance between 0.08m and 0.16m,
larger than 32a yet too small to give a jump. The chord case has
no interior to share.

The order is u<x<y<v. Follow P to u, take the first encountered
ear to y, traverse P backwards to x, take the other ear to v,
and finish along P. This is one simple path. Its saving is the
sum of the two individual savings minus 2(y−x), hence at least

    2(q−h) − 0.32m > q+h.

This violates (1) and proves (2).

**Scope.** At a one-defect minimum H the comparison holds throughout
H−q₀ for the removed vertex q₀ in the terminal reduction. For each
pair of its neighbors z≤3. Without a useful lower bound on m the
numerical estimate can be vacuous. The argument gives no reduction
of the actual minimum to cubic or triangle-free graphs.
