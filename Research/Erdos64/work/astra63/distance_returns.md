# Prescribed visits in a minimum two-defect graph

Let G attain the [two-defect minimum M](../shore_push/UnrestrictedPoleCuts.md),
minimizing edges second. Thus G has two nonadjacent bivalents s,t
and \(G+st\) is 3-connected. All graphs here are simple. A dyadic
is a simple cycle of physical length \(2^j,\ j\ge2\).

Let A be the vertex set of either of the following in G.

1. A path longest between its two fixed ends in its own parity.
2. A packing of at most h disjoint paths of maximum total order.
   Trivial paths are allowed.

Write \(m=|A|\) and \(h=1\) in case 1. Let B be any set disjoint
from A. Count A-returns with interior off A visiting B. Each
return must have different ends. Require disjoint interiors,
distinct starting sites and no start used as an arrival in the
packing. Arrivals may repeat. Denote the maximum count by r.

**Conclusion.** For each fixed positive integer R there is a
positive constant \(c_R\) such that, if every site of G lies
within R edges of \(A\cup B\), then
\[
                        h+r\ \ge\ c_R m.                         \tag{1}
\]
In particular take B to be all sites of G at distance at least
R from A. There is no maximum-degree or ambient order ratio
restriction. Taking B to consist of all sites at distance
**exactly** R works as well by first applying the preceding
choice and observing the first hit.

There is a more useful criterion replacing radius below.
All inequalities with absolute thresholds here arise by contradiction
for families satisfying the stated comparison and connectivity
conditions, with the comparisons required at all smaller orders.
We never posit a varying list of distinct global minima. This is
a written argument drawing on earlier limit theorems. It has no
effective thresholds or formal verification. The version below
does not use the computed detour margin.

## Two local consequences of the comparison at M

Consider arbitrary induced regions \(U\) in G with
\[
   n=|U|\to\infty,\qquad S=N_G(U)-U,\qquad |S|=o(n).
\]
Neither terminal need be excluded. We use these two facts.

* A packing in U with \(o(n)\) paths cannot cover a positive
  fraction of U. Here the paths need not be optimal.
* For each fixed R, all of U cannot be within distance R of S
  in G. The same holds with any \(o(n)\) additional targets.

For clarity, put the terminals in S, removing them from U when
needed. This causes at most two breaks in the packing. With
extra targets one can similarly transfer them all to S. Use the
[fixed-radius proof](hub_donors_review.md#a-degree-free-bound-for-a-fixed-radius)
for the second assertion. We give the common verification of
the limit inputs, also useful below.

By the [high-degree truncation](apex_limit.md#choosing-the-thresholds)
move a further \(o(n)\) sites of U into S, taking a subsequence
so the remaining degrees in U are uniformly integrable. Mark
each remaining vertex with an actual incidence to S. Multiple
incidences per vertex cost \(O(|S|)\) vertices by the price-two
test. Likewise every disjoint family at a fixed dyadic length
between S sites with interiors in U has \(O(|S|)\) members
(disjointness of interiors suffices). This follows by
[equal-price lifting](many_hub_fans.md#charging-witnesses-on-different-hubs).
In particular, use all sites of a maximal such family to hit
every occurrence at that price. Every fixed neighborhood of
exceptional sites and these hitting sets vanishes at the uniform
root by uniform integrability. Thus the subsequential unimodular
limit has finite expected degree, minimum degree at least three
counting a direct mark once, and passes dyadic exclusion even
with one apex joined to all marks. A cycle through the apex
would come from a fixed physical path between marks. The choice
of the same hub would give a physical cycle, and different hubs
give one of the excluded fixed-price paths.

No nonempty finite connected set lies behind at most one site
in this limit. Use the [two-defect comparison](hub_donors_review.md#a-degree-free-bound-for-a-fixed-radius)
on the set with that optional neighbor and its direct marks.
The comparison order is bounded independently of n for a fixed
finite witness. No unmarked nonempty finite set lies behind
at most two sites, by transfer of every incidence and the
3-connected completion. These statements hold on the whole
component by visibility. In particular it is infinite.

For the first assertion retain directed edges of the packing,
including only surviving edges. There are \(o(n)\) endpoints
and breaks, so the limit has a disjoint system of oriented
double rays with positive probability of a root on one.
The [marked case of the hub argument](one_hub.md#uniform-rooting)
excludes such lines when the component has any mark, using the
two finite tests just proved. It applies with finite expected
degree. For the [unmarked case](one_hub.md#unmarked-components)
take the induced graphs on sites far from marks as in that proof.
Their inner boundary is sublinear. Use \(G+st\) as host, all
sites of these graphs having their host incidences except at
that boundary. The [integrable splitting argument](integrable_ends.md)
applies to the physical dyadic-free subgraphs, and uses the host
only for the damage test. This gives the same exclusion for
unmarked components by the [degree-tail argument](degree_tails.md#a-path-relative-statement-without-a-maximum-degree-bound).
This proves the first assertion.

## A large part attached to the path packing

Suppose \(h+r=o(m)\). We construct a region U with
\[
  U\cap B=\varnothing,\qquad |A-U|=o(m),\qquad
                 |N_G(U)-U|=o(m).                              \tag{2}
\]
The control is of actual outside neighbors, even when a
deleted vertex has many incident edges into U.

Apply [the two prescribed-visit cuts](oriented_returns.md#visits-to-a-prescribed-set)
to get \(X\) off A and \(T\) on A, total size at most \(3r\),
so every A-return visiting B in \(G-X\) has both ends in T.
Add s,t to X or T according to membership. As in
[the core construction](return_layers.md#the-core-and-its-private-branches),
form Q on A and the components off \(A\cup X\) touching \(A-T\).
Take D induced on A and all sites of returns in Q. The proof
of the unique-joint property there uses only the two links from
each interior site of a return. Thus every component W of Q−D
has just one neighbor x in D. Each site in Q outside T retains
all its original neighbors except possibly sites of X.

In fact D misses B. Otherwise take a return in Q visiting B,
necessarily between T sites. From some \(A-T\) site approach
the return through its off-A component, stopping at the first
contact with its interior. The side of the return containing
the B visit, possibly at the contact, gives a forbidden return
with a fresh tip. No route may run through a T site internally.

Let C consist of the joints x in D with a nonempty W. For any
disjoint linkage between A and C in D, trim each link at its
last hit on A, including trivial paths when appropriate. Take
one W for each final joint. These are [private supports](private_arms.md#the-pieces)
to the set X **off A**. Full degrees on W hold since both
defects were covered. Every nonempty subset of W behind at
most one neighbor inside \(W\cup\{x\}\) must see X. Otherwise
it is behind that neighbor in the host as well, with other
sites of A surviving. The comparison using one fresh vertex
has order at most \(|W|+2<M\) since W avoids A. Thus the
[two-defect estimate](private_arms.md#tight-orders-and-a-stronger-conclusion-with-two-defects)
bounds the linkage size by \(O(|X|\log(2+m/|X|))=o(m)\),
taken as zero for \(X=\varnothing\).

By Menger take a hitting set Y in D of size \(o(m)\) for the
A-to-C paths, allowing cuts at either end. Add T to Y. In D−Y
take the union U of components reaching \(A-Y\). Then \(A-Y\)
is contained in U and U contains no joint. Thus U loses no
neighbors to private pieces, and its entire exterior boundary
is contained in \(X\cup Y\). This proves (2).

The original packing restricted to U loses \(o(m)\) sites and
has \(o(m)\) pieces. Thus by the first local consequence
\[
                             |U|/m\longrightarrow\infty.         \tag{3}
\]
Any fixed-radius route to \(A\cup B\) can be stopped on reaching
A or first leaving U. This contradicts the second local consequence
since \(|A|=o(|U|)\). This proves (1).

## A more flexible criterion

In place of the fixed-radius assumption it suffices that there
is a fixed C such that every region \(U\subseteq V(G)-B\)
satisfies
\[
                        |U|\le C(m+|N_G(U)-U|).
\]
In fact one only needs to exclude (2) and (3) together.
As another example the proof works if the packing is already
chosen, then B is chosen arbitrarily to hit every occurrence
outside A of certain bounded adjustable regions. See the
[patch argument](thick_patches.md#prescribed-visits) for the exact regions required.

Both (2) and (3) are necessary for a proposed failure. The
actual loss budget relevant to the order estimate is the
number of exterior **vertices**. A missing edge at each of
many inside sites can have a single common destination.
The prescribed-visit statement allows repeated arrivals. It
does not give a comparable number with all ends distinct, nor
a positive density uniform in the radius. These are significant
limitations even at M. In the one-defect minimum the estimate
discarding all joints needs another argument.
