# Long passages between intervals of a path have sparse projections

Use a finite simple dyadic-free subgraph G of a 3-connected H.
Degree is bounded by Δ in G. Assume the
[site inequality](site_deficit.md) on all connected subgraphs
omitting at least one site of G, licensed at order ≤N. Fix
a simple path P of m edges. For two distinct sites x,y on P
and a connected set W off P meeting both by edges, use

    F(W,x,y) = G[W] plus x,y and all their edges into W,
    b_W(x,y) = maximum x–y path length in F(W,x,y).

In particular no P edge or chord between x,y is included. Each
such path is a genuine ear. Call the outside-neighbor sites of
W on P its feet. Vertex sets W in a family are disjoint. They
can have edges between them. Missing incidences in each F are
counted relative to H.

## A simple graph on intervals

Let B→∞, S/√B→∞, and use only choices with S≤b_W(x,y)≤B
and at most C b_W(x,y)^(1/2−δ) sites losing incidences in
F(W,x,y), for fixed C and 0<δ<1/2. Use any vertex-disjoint
intervals of P of diameter ≤εS in path edges, called bins.
Take ε small enough in terms of the constant μ in
[widening a run](widening_runs.md). Form a simple graph on the
bins by choosing a single pair of feet per used W in different
bins, with no repeated bin pair.

**Claim.** Its average degree is o(B^(7/18)), uniformly for these
inputs. P need not be a longest path.

Give an edge the bit x+y+d modulo two, using the P indices of
its feet x,y and the shortest passage d in its F. Give each
bin an independent fair bit and retain edges whose bit equals
the sum of their bins' bits, keeping at least half the edges
for some assignment. Use fixed shortest choices in the
retained representatives for now. Form the physical union of
the paths inside the bins and all these fixed ears.

Fix any ρ>0. A simple physical cycle using q≥ρ√B whole ears
is impossible for sufficiently large B. Indeed each ear is
used once or missed since all its internal vertices have degree
two in this union. Each used W has only this one ear present.
The cycle joins tips by turns along bins, with a common tip
giving a zero-length turn. These turns are disjoint even at
repeated visits to a bin, since the cycle is simple. Substituting
any other terminal paths in the same pieces preserves simplicity.
The graphs F omit P sites for large B, since at least three
bins occur (the bin-pair graph is simple), so the hereditary
comparison covers the entire passage graph in each use.

The sum T of the turn lengths is at most εqS≤εΣb_i.
The minimum choices give even total length because each bin
has even incidence count with multiplicity and each turn
has parity its two indices' sum. With ε≤μ/2, the widening
theorem forces a dyadic, proving the impossibility. By the
[physical projection lemma](projection_cycles.md) with
L=⌈ρ√B⌉ the original average degree is at most O_Δ(L^(7/9)),
including the loss of a factor two. Send ρ to zero for the claim.

## Counting triples even with repeated bin pairs

Now suppose P is longest **of its own parity** between its
ends. Give each W three feet in three different bins, meeting
the price and mark requirements above on all three pairs.
Write v for the number of bins. Then

    number of W = o(v B^(7/18)).                                        (1)

The prices are individual maxima. No simultaneous access
inside one W is assumed.

For each bin pair the corresponding maximum ears in different
W have disjoint interiors. Record the bit of their saving
along P. For any two with that same bit and distinct tips at
each end, the order in the earlier bin must be the **reverse**
of the order in the later bin. Otherwise use both ears and
reverse the intervening part. The saving is the sum of the
two within-bin gaps minus the two prices. It is even and
negative by ε<1, contradicting maximality.

Call a pair heavy if at least 20Δ triples use it. Heavy pairs
cannot strictly interlace in the order of bins. From each of
two interlacing pairs take two maximum ears of the same bit,
with all four W different and the tips in each bin distinct.
This is possible by counting incidences at a tip, since a
given site can belong to at most Δ triples. In each pair the
orders are reversed as just shown. With the eight tips listed
in P order the ears pair 16,25,38,47. The
[four-ear route](square_root_gap.md#reversals-and-four-ears)
    1,6,7,4,5,2,3,8

with the original prefix and suffix loses only four within-bin
gaps and gains the four ears. This is again an even lengthening.

Consequently the heavy pairs form an outerplanar graph, with
O(v) triangles. For example every subgraph on h vertices has
at most 2h edges by drawing the chords on a circle. Peel at
degree at most four and count each triangle at its first
removed vertex. Each bin triple supports O_Δ(1) of the W.
Indeed classify by the three bits. In a class of size >3Δ
two triples have all six tips different. Their tip orders in
two of the three bins must agree, contradicting the reversal
condition.

Thus triples using only heavy pairs number O_Δ(v). For every
remaining W choose a light pair. After retaining one W per
such pair we lose a factor at most 20Δ. The simple graph
claim now gives (1).

## Components with no contact loss

Say W is full if it is a component of G−V(P) with all H
incidences at its vertices retained in G. Suppose m≥2.
Write f_W for its number of distinct feet and B_W for the
greatest of its b_W values. Put

    α=(√5−1)/2,            λ=α−7/18.

Take all full W with

    B/2 < B_W ≤ B,          f_W ≤ C B^κ,                      (2)

where 0≤κ<α/2. The following bound applies apart from **at most Δ+1**
possible exceptional components, chosen once for P at all scales. For
sufficiently large B the number of the remaining W in (2) is

    o(m B^(−λ)).                                             (3)

No exception is needed for ordinary longest P.

Here are the details concerning parity. For every ear through
a full W longer than its P interval, the saving must be odd.
Two such closed intervals in different components cannot be
disjoint since both changes together would lengthen P evenly.
Except possibly for one W all these intervals have a common
site q. Indeed if two are disjoint, they belong to the same
W and every interval from any other component meets both,
so use a site between them. Otherwise use the intersection
of the pairwise intersecting intervals. If none exist there
is no need for q. Set aside also the at most Δ components
touching q. For all other components, all ear prices for feet
strictly on the same side of q are at most their P distance.

For each full W every nonempty subset has at least three
outside neighbors counted in W together with the feet, since
deleting two neighbors still leaves a site of P in the host.
By [the three-foot theorem](vine_triples.md) choose three
distinct feet whose pairwise maxima are all at least
S=c_Δ(B/2)^α. As two lie on the same side, S≤m if there is
any such component. Partition P on each side separately into
bins of ⌊εS⌋ sites with a possible final shorter bin. All three
feet are in different bins. There are O(m/S) bins. For every
chosen pair the graph F loses incidences only at the two
tips or at neighbors of omitted feet, at most 2+Δ f_W sites.
This is O(b_W(x,y)^(1/2−δ)) for some fixed δ>0 by κ<α/2.
Thus (1) proves (3), with the stated λ. If q was unnecessary the
whole path plays the role of a single side.

In particular for κ<λ the number of path sites touching
nonexceptional full W with B_W>K and f_W≤C B_W^κ is at most

    O(m K^(κ−λ)).                                             (4)

Sum f_W using the dyadic scales in (3). The uniformity used
here follows by taking a contrary sequence with B growing
in the simple graph argument. All constants are ineffective.

## From the number of feet to the actual target

Assume m→∞ and o(m) sites in G missing H incidences. For a
component off P, count its distinct feet regardless of whether
it is full. Suppose

    lim as t→∞ of limsup
        (# P sites touching a component with >t feet)/m = 0.    (5)

Then the [tight exterior size condition](beyond_tight.md)
holds. Indeed first pay the quantity in (5) for fixed large t.
The nonfull components and the possible exceptions with ≤t
feet charge o(m) sites, since each nonfull one contains a
site missing an incidence. Use (4) at κ=0 with coefficient t
on the remaining components. For large K this leaves only
components with B_W≤K. Every site of a full component has a
three-fan onto P, hence lies on some ear and is at distance
at most K from one of its feet. Bounded degree and ≤t feet
give a fixed order bound. This proves the tightness assertion.

One can instead assume that the nonfull and exceptional W
touch o(m) sites and that, up to components touching o(m)
sites, all remaining W satisfy f_W≤C B_W^κ for fixed κ<λ.
Use (4) directly and bound f_W by CK^κ for bounded B_W.

With the remaining comparison hypotheses of
[strict interpolation](beyond_tight.md), both versions give
the following. For some γ>0 and every fixed small η>0,
all lengths of the parity of P in

    [(1/2−γ)m, (1−η)m]

occur between its ends, even retaining any prescribed o(m)
path items. Indeed the upper interpolation endpoint u is
at least m and satisfies u≤m+o(m) by maximality in this
parity and the attained interior, so u≥2l+γ₀m gives the
lower endpoint with room to spare. For any positive r=o(m)
of matching parity take η<2γ and the greatest power of two
at most (1−η)m+r. Subtracting r gives a real path length.

For example in a bounded-degree 3-connected dyadic-free
graph with the indicated comparisons, remove one edge of
a longest even cycle and use its remaining path with r=1.
The even cycle cannot grow with (5). At an even terminal
maximum in the [deleted-root problem](terminal_comparison.md)
take r=2 when the host hypothesis holds. The number of feet,
rather than the orders or detour ratios of the components,
is the restriction here. Nothing in this argument forces (5)
on arbitrary graphs. A component with many feet can occur
in many bin pairs and cannot be spent independently for
several legs of the same cycle.
