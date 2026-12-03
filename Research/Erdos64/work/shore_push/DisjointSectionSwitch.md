# The total length of two disjoint routes in a cubic section

Let K be a finite simple 3-connected cubic graph with designated edge
lr. Delete l,r, making a section B with two entry sites (the remaining
neighbors of l) and two exit sites (the remaining neighbors of r).
An entry can coincide with an exit. A through system consists of two
vertex-disjoint simple paths joining the two entries to the two exits
in either pairing. A path of length zero at a shared site is allowed.
Its weight is the TOTAL number of physical edges on the two paths.

**Theorem.** If B has no C4 and no C8, either K=K4 or the through systems
of B have at least two distinct weights.

There exists a through system by 3-connectivity: take two internally
disjoint l–r paths besides lr. Suppose all through systems have the
same weight; fix their two paths P,Q, both ordered from entry to exit.
Every site on either path has one unaccounted incidence, using the
cap incidences in this count at the path ends. No extra edge can
join distinct sites of the same path: that chord would shorten it.

Consider a connected component C outside both paths in B. It has at
least three attachments, by 3-connectivity of K, all at distinct
feet on the paths. For any two feet on P, every detour between them
through C must equal their separation on P: replace the intervening
segment keeping Q intact. In particular, if feet occur at i<j,
the distance between their neighbors inside C is j−i−2. Three
feet i<j<k on one rail contradict the triangle inequality since
k−i−2 > (j−i−2)+(k−j−2). The same holds on Q. Thus C has three
or four attachments. Two same-rail feet cannot have the same
neighbor in C: their length-two detour and required two-edge
rail segment form a square. This excludes the singleton component.

A nontrivial three-edge shore in a cubic 3-edge-connected graph has
three distinct inside ends. A double incidence at one end would let
us remove that cubic site from the shore and leave a cut of size
at most two. The shore has no bridge, as both shores of an internal
bridge would need at least two of the three outside incidences.
Thus the induced side is 2-connected, with distinct three terminals
of degree two and all other vertices cubic. Between any selected two
terminals it has two simple paths differing in length by one or two.
For a triangle this is explicit; otherwise use [Chiba, Ota and
Yamashita, Theorem 3](https://arxiv.org/pdf/2008.09783#page=3)
with the third terminal exceptional. Consequently C cannot have
three attachments: two are on the same rail.

For four attachments any internal bridge splits them 2:2, and both
resulting shores are three-edge shores in K. A nontrivial side would
provide two different detours between same-rail attachments: either
both contacts are in that side, or vary the path to its bridge
terminal and extend across the bridge to a same-rail contact.
Thus if C has a bridge it is an isolated edge with one P and one Q
contact per end. On each rail its two feet are three positions apart.

Otherwise C is 2-connected. Its four contact vertices are distinct
since a repeated attachment would leave internal degree one. Call
the P pair a,b and the Q pair c,d. Inside C all a–b paths have
one length D, and all c–d paths one length E. By 2-connectivity
every site v lies on an a–b path and hence
dist(a,v)+dist(v,b)=D. Using routes via a or b gives E≤D, and
symmetry gives E=D. Two internally disjoint a–b paths cannot have
their interiors connected off a,b: at a connector of length h>0 the
two alternative crossed routes have total length 2D+2h. C−{a,b}
therefore has exactly two components, using degree two at a,b and
2-connectivity. If c,d were in one, link {c,d} disjointly to {a,b}
using 2-connectivity, trimming at their first contacts there. These
links lie in that component and together with the a–b path through
the other yield a c–d route of length at least D+2. Contradiction.
Symmetrically removing c,d separates a,b. Each component after all
four deletions can have neighbors in at most one of a,b and at most
one of c,d. It has no other neighbor in K, contrary to 3-connectivity.
Only the four vertices remain, giving the forbidden C4.

We have proved for EVERY through system under the rigidity assumption
that all exterior components are isolated edges of the indicated form.
It follows that the sites of P and Q match bijectively by private rungs
of length one or two. A long rung uses one vertex of an exterior edge,
whose other end is the middle of its uniquely paired long rung. The
two partner sites on each rail are three positions apart. Write π for
the permutation matching the ordered top sites to the ordered bottom
sites, and λ_i∈{1,2} for rung length.

For an inversion i<j, π_i>π_j, switch the two through routes using
these two rungs: a top prefix goes to the bottom suffix at π_i
and the bottom prefix at π_j goes to the top suffix at j. The routes
are vertex-disjoint including their rung interiors. Rigidity requires

    (j−i)+(π_i−π_j)=λ_i+λ_j.

If the two lengths agree, the rectangle made of those rail segments
and two rungs has length 4 or 8. Thus all inversions are mixed and
their gap sum is three. Such a permutation is a direct sum of
singletons, 231 and 312. Indeed the smallest image must be at
position 1,2 or 3; in position 2 the prior value must be 3 and 2
must follow in position 3. In position 3 the preceding values must
be 2,3 in that order. Peel the resulting prefix and repeat. In each
nontrivial triple the neighboring noninverted twins have the same
rung length (both invert against the third). Two unit rungs there
would make a square. Hence both are long with the same displacement
+1 in 231 or −1 in 312.

If long rungs at i,i+3 use the same exterior edge, replace that
length-three top segment by the two occupied middle vertices and
their edge. The two old intermediate top sites are now adjacent
unvisited vertices. If either previously had a long rung, its
middle is a third still-unvisited vertex in their component, which
is impossible by the classification applied to the new through
system. Thus both intermediate sites were short. Long partner rungs
preserve displacement, since their top and bottom gaps are three
and they cannot be inverted. In the earliest triple of a given
type the first of its consecutive long twins cannot have an earlier
partner of the same displacement; only triples of that type supply
such a long site. A forward partner is also impossible since the
next site is long. There are no nontrivial triples. With π the
identity, the two intermediate short rungs of any long partner
pair form a square. With all rungs short two successive sites again
give a square. Thus only one site on each rail remains, joined by
one edge, and K=K4.

## Use in the physical shore

For the actual successive two-edge cuts of `MinimumSupportChain.md`,
all section interiors avoid C4 and C8 because their edges are in the
uniformly physically represented decoder. For any chosen pair of end
sections, take a simple path joining the two right tips in the first
and a simple path joining the two left tips in the last. In every
strictly intermediate section choose ANY through system independently;
include both physical joins at every intervening seam. The result is
a SINGLE simple cycle: the systems give two disjoint strands across
the strip in some permutation, and the two end paths connect both
ends. In particular, let W_i denote the set of total through lengths
in section i. All the lengths

    a_i + b_j + 2(j−i) + W_(i+1) + ... + W_(j−1)

occur as physical simple cycles (double them in the original bipartite
incidence shore). Each non-K4 middle supplies a genuine independent
positive increment. Two consecutive K4 sections give a square across
their common seam, so rigidity cannot persist even along two consecutive
sections. The proof of the theorem does not bound the positive
increment. The exact power-of-two intersection still needs an arithmetic
or geometric argument, and the whole decoder can have no such cut.

The exploratory `paired_beads.py` enumerated all through systems with
their vertex masks for 3-connected cubic inputs of orders 4–14 in the
recorded graph6 lists. This supported the choice of claim; the proof
above covers arbitrary order without those enumeration results.
