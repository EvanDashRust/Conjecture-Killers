# A degree-free geodesic margin except for large three-contact pieces

Use the [geodesic dichotomy](geodesic_dichotomy.md) assumptions.
In particular G is finite connected dyadic-free, of order at most
the one-defect minimum N, in a finite simple 3-connected H.
Let P be an s,t geodesic of length d and b the maximum simple
s,t length. There is **no maximum degree assumption**. All
measurements are in edges. Let z count sites of G losing any
incidence of H.

Here is the exception to be counted. Fix w≥1. Take a connected
vertex set U off P, with all its H incidences retained in G.
Its outside neighbors in H are three different vertices x,y,z'
of G. Require one edge each to y,z' from **different** sites
of U, and either one or two to x. Take G[U] with its edges to x,
and merge the two other exterior ends to one fresh site, keeping
the two edges. Require that this graph be dyadic-free. Finally
require that G[U] contain a simple path of length greater than w.
Let \(q_w\) be the maximum number of these sets with \(U\cup\{x\}\)
pairwise disjoint. The other two labels may repeat, and no
separation condition is imposed on them across records.

**Theorem.** Fix δ>0 and C≥1. If
\[
                     z+q_w\le C d^{1-\delta},
\]
then for all sufficiently large d,
\[
                        b\ge (2+\gamma)d
\]
with \(\gamma>0\) depending only on w,C,δ. In particular this
holds for 4-connected hosts, and for 3-connected hosts in which
every nontrivial three-vertex separation has bounded smaller
side, since the other side here contains P except at most three
sites. More generally when b=O(d) under the same hypotheses we
obtain the [strong sections, isolation and even grid](geodesic_scales.md).

This is a written consequence of the cited structural arguments
and physical comparisons, some computer-assisted. N can be infinite.
All thresholds are uniform with the corresponding finite comparison
tests imposed. No finite exception has been eliminated. The exception
count does not mean that the existence of even one such U would
disprove the original conjecture.

## Objective of the construction

It suffices to assume b≤C' d and prove (L) of
[the transfer argument](geodesic_scales.md) for each fixed α>0.
That argument and the dichotomy preclude any sequence with
\(b\le 2d+o(d)\), giving the claimed multiplicative margin.
We construct sections on P with **external vertex** losses.
They are disjoint and each has the setup of
[the split lemma](geodesic_slots.md). Use a common list S of
outside labels, restricting it in each section to adjacent
vertices outside that section. Count by u its internal marks.
Unmarked sites have all H incidences except possibly actual G
edges to those labels. The terminal core T contains every mark,
and all components off T have longest path length at most w.
Start by trimming G to the terminal core. Every component
removed has one attachment and contains an original loss, by
3-connectivity. Charge its attachment to that loss, so initial
internal marks total at most z. Initially S is empty.

In a section with terminal maximum l every vertex lies within
\(l+1+w\) steps of its P interval, since each core vertex
lies on a terminal path. Every simple path of the section has
length at most \(4l^2+2w+2\). Indeed each block of the terminal
chain of maximum transit \(l_j\) has circumference at most
\(2l_j\) by disjoint approaches from its ports to a cycle.
The [elementary bypass bound](vine_triples.md) gives longest
path at most \(4l_j^2\), also valid for a bridge. Sum using
\(\sum l_j=l\), adding at most two hanging portions.

## A split and restoration of the invariant

At nominal scale D, use k fixed children with k large. Use these
exponents throughout:
\[
       \rho=.01,\quad \beta=.03,\quad \theta=.08 .
\]
All parent intervals have between D/2 and D vertices. A parent
is split only when its l and the extended cycle bound B from the
split lemma satisfy
\[
                  l\le D^{1+\rho},\qquad B\le D^{1+\beta}.
\]
Use k−1 gaps of \(\lceil D^{1-\theta}\rceil\) omitted vertices
and k equal child intervals in vertices, dropping fewer than k
leftovers. In the split lemma \(K=O(D^{.11})\).
Write a for the number of adjacent outside labels off P
and p for those on P, counting distinct sites in each case.
Use the following three bills per parent. Constants may depend
on k,w and the fixed hypotheses.
\[
\begin{array}{ll}
 \text{new off-P labels} & O(D^{.44}),\\
 \text{new P labels}     & O(D^{.92}+(1+a)D^{.22}),\\
 \text{internal marks before trimming} &
       3u+O(D^{.44}+(1+a)D^{.22}).
\end{array}                                                     \tag{1}
\]
The first two bills count the first two deletion types in the
lemma, including gaps and leftovers as P labels. The third type
of deletion needs no new labels. Mark its surviving neighbors
internally. Retain previous surviving marks and mark the restored
rail sites, which gives the last bill. Keep just the components
of the child intervals, restoring every edge within each
component. These are induced subgraphs throughout, including
after the trimming below. A restored P site in one child can
still be an outside label for another. No other incidences
between child components were possible. The list S grows by
union, and the child contacts are a subset of the old parent
contacts and the newly listed sites.

Now consider a child before trimming, with internal marks and
outside labels as above. Discard every hanging component outside
its terminal core that contains a mark, charging its attachment
to one such mark. Keep every other hanging component of longest
path length at most w. Discard all larger components, marking
their attachments x. It suffices to pay once per newly marked x,
choosing just one large component U there. All incidences at U
go to U, x or the outside labels, with no H losses. At least
two distinct exterior labels besides x occur by 3-connectivity
and survival of the interval. If any U vertex sees two of them,
we have a two-edge passage between different labels. Otherwise
fold all outside labels other than x to one new vertex r on
their incidences with U, keeping x and its edges to U. This
is a simple graph of order below N since it misses the other
interval sites before adding r. A dyadic must use r and open to
a physical path of the same price between **distinct** labels.
Coincident ends would already have given that dyadic in G.

Within a child these passages are internally disjoint, including
when they use x, and avoid the child's outside labels internally.
Their prices are powers of two, including two, and at most
\(4l^2+2w+4\) by the parent path bound. At each fixed price
the projection on the child's outside labels is simple and
dyadic-free by lifting parallel pairs and dyadic cycles.
It has at most twice as many edges as vertices since it has
order below N, so every subgraph has a vertex of degree at
most two. Thus the total extra charge across k children is
\[
        O\big((p+a+D^{.92}+(1+a)D^{.22})\log(2D)\big).       \tag{2}
\]
No projection across children is necessary.

If the fold has no dyadic, neither x nor r can have degree
three or more. Otherwise the graph has at most one bivalent
after pruning a possible leaf x, contradicting its order.
The unmarked U would then be precisely an exception of the
theorem. Count one such charge for this x. All these chosen
\(U\cup\{x\}\) are disjoint, even between generations. A
discarded U never reappears. Its x is marked while it survives,
so it cannot be a later charged joint or lie inside a later
unmarked U. Thus the total number of exceptional charges is
at most \(q_w\). The claimed invariant now holds after the split.

## Discarding sections with high passage costs

Let \(D_j=(d+1)/k^j\). Stop at the last J with \(D_J\ge M\)
for a sufficiently large fixed M. Intervals at level j have
at most \(D_j\) vertices. The fraction lost from their nominal
sizes along any surviving branch is at most
\[
                 O_k\left(\sum_{i<j}D_i^{-.08}\right),
\]
since a split subtracts \(O_k(D_i^{.92})\) sites before division
by k. This is small for M large, so all intervals have at
least half their nominal size. There are at most \((d+1)/D\)
at scale D. The total P loss to gaps and rounding at that scale
is \(O_k(dD^{-.08})\).

At each level all terminal maxima sum to at most b by simultaneous
installation on P. Discard parents exceeding the first threshold
for l, losing \(O(dD^{-.01})\) P sites. Every outside label
contacting a remaining F, including one off P, is at distance
at most \(R=D^{1+\rho}+w+2\) from its interval. Such a label
contacts \(O(D^\rho)\) remaining parents, by isometry and the
lower size bound. In particular the totals of a and p over
these parents are at most \(O(D^\rho)\) times the corresponding
current global label counts.

For each of the same remaining parents take as B the largest
cycle length in its test, or zero if none. Enlarge each interval
by \(\lceil 2R\rceil\) positions at both ends, clipping to P.
All P sites of each tested cycle lie inside the enlarged interval.
The enlarged intervals can be colored with \(O(D^\rho)\) colors
so those of each color are disjoint, by their original disjoint
positions and lengths ≥D/2. Within one color the maximizing
cycles are physically disjoint. A shared off-P outside label
would put the original intervals within 2R by isometry, and
off-P outside labels are never restored in sections. On each
cycle take its extreme P sites in P order and the longer arc
between them. All these arcs of one color can replace their
intervals simultaneously, even if they visit other P sites
in between. Therefore \(\sum B=O(bD^\rho)\). Dropping sections
exceeding the second threshold loses \(O(dD^{\rho-\beta})\)
P sites at this scale. Both types of discarded parents are
simply left out of the next generation. They were already
separate apart from the accounted contacts.

## Totals and localization

The global count of off-P labels up to the start of scale D
is \(O(d D^{-.56})\), summing the first line of (1) over earlier
levels. Thus \(\sum a=O(d D^{-.55})\) at that scale. The P
bill there is \(O(d D^{-.08}+d D^{-.33})\). Summing on earlier
levels gives \(O(d D^{-.08})\) global P labels, hence
\(\sum p=O(d D^{-.07})\). Consequently (1) and (2) give
\[
       Z_{j+1}\le 3 Z_j + O(d D_j^{-.06}) + e_j,\qquad
       \sum_j e_j\le q_w
\]
for the total internal marks Z and exceptional charges e.
Choose k with \(\log_k 3<\min(.06,\delta)\). Then
\[
       Z_J\le 3^J(z+q_w)+O(dM^{-.06})
            =o(d)+O(dM^{-.06}).
\]
All label totals and P loss totals are \(O(dM^{-.01})\) or
smaller. At the final level drop large-l sections once more.
Every remaining vertex is within bounded distance, depending
on M,k,w, of P in its section.

Let V be their union. Remove from V all its internal marks
and all sites in the label list S to give U. All exterior
neighbors of U are in this removed set or in S, and (L)'s
P loss and boundary requirements follow by taking M large.
To control order, apply [bounded radius](radius_N.md) to
\(V\cup S\) with boundary consisting of S, the internal marks
and the P sites of V. Every other vertex has all incidences
and is within the indicated bounded distance. The fixed
comparison tests hold for sufficiently large d. This gives
\(|U|=O_{M,k,w}(d)\), finishing (L) and the proof.

The main unresolved point in applying this route to unrestricted
three-connected hosts is that two single contacts may give a
**bivalent** merged vertex at the same time as a second bivalent
at the joint or after pruning it. The physical exclusions on
three-contact sets above do not follow just from comparison with
smaller one-defect graphs. In a near-critical family, for every
fixed w and δ with \(z=O(d^{1-\delta})\), one must have
\(q_w/d^{1-\delta}\to\infty\) if \(b\le2d+o(d)\).
This is a necessary obstruction, not an existence claim.
