# Positive measure of the limiting terminal differences

Let G be finite, simple, dyadic-free and below the
[one-defect minimum](terminal_comparison.md). For distinct connected
terminals s,t write m for the maximum length of a simple s–t path.
Use physical lengths. Let z be the number of vertices of degree
below three. Take a growing sequence with m→∞ and z bounded. There
is no requirement on maximum degree or on the order relative to m.

Let A be **any** Hausdorff subsequential limit in [0,1] of the
sets of attainable savings divided by m,

    { (m−length(Q))/m : Q a simple s–t path }.

**Claim.** The compact set A−A has positive Lebesgue measure. Thus
A cannot have lower box dimension less than 1/2. In particular an
asymptotic description by any fixed finite number of lengths, or
even a countable compact set of lengths, is impossible.

The same proof works with z unbounded if z=o(m) and the total
number of distinct feet counted across the deficient components
off a chosen longest path is o(m). The result uses the
[site inequality](site_deficit.md) with its computer-assisted
dependencies. All orders and instances are as in that comparison.
More generally one can assume explicitly the hereditary site
inequality, the absence of a one-defect subgraph, the ordinary
two-pole power comparison (including internal pieces used below)
and the single-apex comparison on each
full exterior component.

## A fixed fraction on the hull of any full component

Use a longest path P with positions 0,...,m. A connection is a
chord or one connected component W off P together with its contacts.
Call it full if a chord or if every site inside W has degree at
least three in G. A full W has at least two different feet, by
the order comparison. Its hull is the interval between extreme
feet, of length S.

Each full connection admits a substitution on its hull saving at
least S/10. Here we may use a smaller subinterval and leave the
rest unchanged. A chord saves S−1. Otherwise take a longest ear
through W joining the extremes x,y, of length S−δ. Let M be the
maximum saving from ears joining these same extremes. Apply the
[contact argument](two_band.md#a-contact-estimate-allowing-arbitrary-multiplicities)
to the chosen ear. All other feet are inside [x,y], so no
external-label estimate or two-band hypothesis is needed.
In fact at most δ+1 internal sites can be exposed. An approach of
length t to index p from label j has t≤j−x−p≤δ−t. Choosing the
least available label makes approaches with different assigned
labels disjoint. Joining two of them by the ear section shows
that the integer differences j−x−p are strictly ordered across
labels and distinct within each label. Keep the chosen ear and
the components off it inside W with no other foot than possibly
x,y. This costs k≤δ+3 units of deficit. Any x–y path here costs
at least S−M, and the maximum is S−δ. Thus

    S−δ ≥ 2(S−M)+1−3(δ+3)/2,       2M ≥ S−δ/2−7/2.

Using δ≤M gives M≥(2S−7)/5, enough for S≥5. For small S use the
[power-ear comparison](terminal_length_count.md#a-strictly-positive-saving-at-a-power-price).
Its saving is a positive integer somewhere in the hull.

Assume henceforth for contradiction that A−A is null. In particular
A is null because 0∈A. The number of distinct physical lengths is
then o(m), by covering their scaled integer points by disjoint
half-open intervals of length 1/m inside shrinking neighborhoods
of A. By the [foot count](terminal_length_count.md#one-component-cannot-take-too-many-positions),
each connection has o(m) feet uniformly. The nonfull components
together see only o(m) P sites under our assumptions.

For every sequence ε→0, the union of the full hulls of lengths
at most εm contains only o(m) sites. Otherwise, by greedily
selecting disjoint closed intervals in decreasing length, obtain
total length Ω(m) in disjoint such hulls. Indeed each rejected
interval is in the triple of a retained one and lengths are at
least one. Use the saving above on each. These substitutions are
independent, since the hulls are disjoint and different connections
have disjoint interiors. Successive prefix savings go from zero to
Ω(m) with largest step o(m), putting an interval in A. This is a
contradiction.

## Crossing an individual fixed ear

For interlacing ears with endpoints a<x<b<y, disjoint interiors,
and individual savings α on [a,b] and β on [x,y], the reversal
has saving H=α+β−2(b−x). Thus

    2x = H−β−α+2b.                                                (1)

Fixing the first ear fixes α and b. Hence the inner tip x lies
in a translate of half the difference of the terminal saving set.
The same conclusion holds for a moving inner tip crossing the
other way by reflection. Only the **moving tip inside the fixed
interval** is charged. No bound on arm costs or the degree of the
other tip is used.

We detail the limit argument. Assign to every eligible internal
site of P one full connection incident there, arbitrarily. Only
o(m) sites are ineligible since any site of degree at least three
has a chord or an exterior neighbor. Sample a uniform eligible
position X and record it and the compact set F of **all** its
assigned connection's feet in scaled coordinates. Pass to a weak
limit on [0,1] times the Hausdorff space of nonempty compact
subsets of [0,1]. Then X is uniform, X∈F, and diam F>0 almost
surely by the small-hull assertion. The latter follows by choosing
successively smaller positive cutoffs if there were mass at zero.

After further subselection take also the Hausdorff limit of
all triples (a,b,α) of scaled endpoints and saving of one ear,
over all full connections. Call this compact set E. Every pair
of different feet in any limiting F occurring in the support
gives an endpoint pair in E, by connectivity and compactness.
These choices need not be simultaneous within a connection.

Fix any triple in E with distinct ends and fix an approximating
ear along the subsequence. Only o(m) eligible sites are assigned
its own connection by the uniform foot bound. For every other
assignment whose sampled tip is inside this interval and has
another foot strictly outside, use any ear between these two feet.
Its interior misses the fixed one. By (1) the sampled position
lies in one of two translates of half the scaled difference set,
depending on the direction. These sets converge into translates
of (A−A)/2. The positions have uniform limiting marginal and
both translates are null. Equivalently couple convergent samples,
or restrict first to strict crossings a fixed distance from
the boundaries. The probability of such a crossing tends to
zero. Taking a countable dense set of fixed triples in E gives
the following simultaneous assertion almost surely:

    If a<X<b for an endpoint pair in E, all of F lies in [a,b].     (2)

Indeed a violation is strict in the fixed endpoints and persists
on an open neighborhood in E. The countable test avoids choosing
a fixed approximating ear depending on the sampled position.

## Only one possible partner, with a diffuse separation

If F contains points X<y<z, then almost surely this contradicts
(2) by comparing with a second sample. To be precise, restrict to
three bounded, separated rational intervals in increasing order
containing X,y,z. If this event has positive probability, choose
two independent samples from that event. Their first coordinates
are distinct almost surely. For the smaller X take the pair from
it to the middle interval. The larger X lies inside and has a
partner in the third interval outside. This violates (2). The
case with two partners to the left follows by reflection. With
one on each side take the pair from the leftmost interval to the
larger X. The smaller X lies inside with a partner farther right.
By countable exhaustion F has exactly two points almost surely.

Write S₀=diam F. Its law is absolutely continuous. Indeed restrict
to any event where X and its other point Y lie in two fixed
separated rational intervals, with X to the left. In independent
samples, X<X' implies Y≥Y' almost surely, again by (2). Thus the
difference of the two spans has magnitude at least |X−X'|. The
same holds with X on the right. On each event the mass of spans
in an interval of length h is at most h in the original law.
In fact the corresponding X coordinates have essential diameter
at most h by the two-sample comparison, and X is uniform. This
proves the assertion by countable covering of the two-point
configurations. It allows many samples to have the very same Y.

## A long passage between two small groups

Here is the deterministic comparison needed to use (2).
Suppose a full W has its feet in two nonempty groups L,R of
diameters at most h in path coordinates. A single foot can have
many incidences. There is a passage between groups through W
of length within 10(h+1) of zero or of a positive power of two.

For each group of **at least two different feet**, let U be all
its neighbors in W. Make the incidence tree of W using nodes for
all its vertices and a center for each block, including each
bridge as a block. Take the subtree spanning U. Keep the vertices
of W in all blocks whose centers it uses, or the one vertex of U
when U is a singleton. Call the resulting connected set C. It
contains U, and each component off C in W attaches to a single
vertex of C. These facts follow from the tree description, including
the vertices in each retained block not on the spanning subtree.

Every vertex of C is on an ear of length at most h between different
feet of that group. In a retained block, the branches from its
center in the tree partition U with at least two nonempty parts.
We can take members in different parts with **different** foot
labels, since the union of the labels has size at least two. Link
them to the corresponding block sites inside their respective
branches. Any chosen block vertex can occur on a simple passage
between the two sites by 2-connectivity, or directly for a bridge.
Append the two contact edges. The resulting ear has length at most
the separation of its feet by longestness of P. For a singleton U
this is the two-edge ear. In particular any vertex of C can be
reached from some foot within h by a path in C after the first edge.

If both groups have such sets and these meet, join through a common
site and erase loops. Otherwise, for disjoint sets C_L,C_R the
component off C_L containing C_R has a single attachment u in C_L,
and conversely there is an attachment v in C_R. Retain u,v and the
parts between them. Explicitly keep all components of
W−(C_L∪C_R) adjacent to both sets, with their incidences, and any
edge uv. Every such component meets the sets only through u,v,
and has no contacts on P. It retains all degrees of its interior.
There is at least one route by connectivity. If uv exists, its unit
price suffices. Otherwise this physical two-pole has a power price:
a common neighbor gives two, and in its absence identifying u,v
retains degrees everywhere else and leaves at most the merger
bivalent. A forced dyadic opens to a u–v path. Prepend and append
the short accesses within the two disjoint sets. There is no
interior intersection.

If L is a singleton foot a and R has a set C, a direct incidence
of a to C gives a short route. Otherwise choose **one** component
of W−C with an incidence to a. It has one attachment v to C, and
all its incidences leaving it go to a or v. Use the same two-pole
argument there and continue in C. The symmetric case is identical.
With both groups singletons, W itself with the two feet offers
a power price. Chords can always use price one. This proves the
deterministic comparison. In particular we never assume that two
different incidences of the same foot can be used as distinct
terminals.

## Contradiction

Pass to a further subsequence with the fractional part of log₂ m
converging to θ∈[0,1]. Every subsequential limit of powers at most
m divided by m belongs to the fixed countable set

    T = {0} ∪ {2^(j−θ) : j an integer}.

For each two-point configuration in the support, approximate
by actual assignments. The feet lie in two groups of diameters
o(m), with all cross separations S₀m+o(m). The deterministic
comparison supplies an ear with limiting normalized cost in T,
taking a further subsequence per configuration if necessary.
Its saving is in A in the limit. Consequently S₀ belongs to
A+T almost surely. This is null, in contradiction to the absolute
continuity of S₀. This proves the claim.

The box-dimension statement follows by covering A by intervals of
length ε. If their number were o(ε^(−1/2)) along any sequence,
the pair differences would cover A−A by intervals of total
length tending to zero.

**What is missing.** A−A records differences of separately
attainable terminal lengths. Its positive measure neither asserts
an exact difference in a finite graph nor makes two paths usable
simultaneously. This is a restriction on the shape of terminal
spectra, not a solution of the missing D−2 problem.
