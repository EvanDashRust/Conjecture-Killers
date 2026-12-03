# A unit change at a specified deleted edge

Let F be finite, simple, cubic and 3-connected, with edge e=st. If
F−{s,t} contains an odd cycle, two simple terminal paths in H=F−e
have consecutive lengths. The physical change takes place on a single
odd cycle Z, possibly separating s from t in H. No minimum-order
assumption is needed.

**Odd rim away from both ends.** Among odd cycles Z avoiding s,t,
maximize the order of the component A of F−V(Z) containing e. Regard
chords and exterior components as Z-bridges. In a cubic graph every
site of Z is a foot of exactly one bridge. If there are several
bridges, their interlacement graph is connected: partition the feet
in cyclic order by bridge, joining two parts when two feet from each
alternate. Distinct connected components of this partition have
nonalternating unions (draw the convex hull of each part on a
circle). Some component is a consecutive interval, as follows by
choosing a part of the resulting noncrossing partition of minimum
linear span. Its first and last sites separate the inside from the
outside. A component-bridge has at least three feet by
3-connectivity; a two-foot chord on consecutive rim sites is
impossible by simplicity. Thus this separation contradicts
3-connectivity. See the more detailed argument in SeparatingRimSwitch.md.

In particular if there is any bridge other than A, one interlaces A.
Take a path in that bridge between two of its feet so each of the
complementary open Z-arcs contains an A-foot. Add the path to either
arc. The resulting two simple cycles have total length congruent to
|Z| modulo two. Exactly one is odd. Both avoid s,t and their deletion
leaves A connected to a newly freed foot on the unused open arc.
This contradicts maximality. Hence Z is induced and F−Z connected.
The same argument expresses the cycle space of F−{s,t} as spanned
by these endpoint-avoiding peripheral cycles, by replacing each
cycle by the binary sum of its two improvements and inducting on
the number of vertices outside its main component.

**Primitive shifts.** Write h=|Z| and index the sites cyclically.
Suppose first that e is not a bridge of F−Z. There is a physical
s–t path P avoiding Z. Each rim site can link to P off both Z and
P. Two distinct rim sites can be independently linked to P unless
they belong to the same parallel class of the matroid of disjoint
links. Concretely this is the linkage matroid with sources the
sites of Z, sink set V(P), and all transit through other Z sites
forbidden. It is loopless. There are three independent links by
vertex Menger in F (P has at least three sites and e cannot occur
in a truncated link). In particular the parallel classes are
nonconstant. For any 1≤j<h coprime to h some pair of sites at
cyclic displacement j lies in different classes. Two disjoint
links to P and the complementary Z-arcs give simple s–t paths
whose lengths differ by |h−2j|.

If e is a bridge in F−Z, its deletion leaves two components S,T
containing s,t respectively. Each has a rim contact because H is
connected. Every rim site has precisely one external neighbor;
color it according as that neighbor lies in S or T. A primitive
shift j again joins two different colors somewhere. Join the first
site to s in S and the second to t in T via their exterior edges,
in opposite order if needed. These two arms are disjoint and
meet Z just at their ends. The two Z-arcs give exactly the same
difference |h−2j|. This argument covers the case where every
terminal path meets the chosen odd cycle.

Taking j=(h−1)/2 gives the asserted step one. Taking j=1 gives
spread at least h−2. For every odd positive q≤h−2 coprime to h
there is a pair differing by q. Different pairs can have different
starting lengths. More generally any j outside the stabilizer of
the word of classes or colors works.

In a minimum ordinary two-pole with cubic interior the completion
is 3-connected (UnrestrictedPoleCuts.md) and at least three
vertices are needed to meet all odd cycles (SixDeficitTransversal.md,
which uses the archived finite checks in the minimum case). The
unit change therefore occurs in its actual terminal spectrum.
Likewise every genuine shore or serial block satisfying the stated
completion and odd-cycle conditions supplies its own unit change.
If k such blocks are in series, fixing the two choices in each
independently supplies k+1 consecutive terminal lengths. This
argument does not place that interval at a given dyadic scale or
turn an arbitrary globally least counterexample into a cubic graph.
