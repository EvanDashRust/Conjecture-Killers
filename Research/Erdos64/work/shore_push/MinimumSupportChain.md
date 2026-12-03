# Compatible closures of a minimum two-row support

Use the hypotheses and physical incidences of `SyndromeTwoPoles.md`.
Choose an inclusion-minimal nonempty set U of ordinary columns whose
binary syndrome has weight at most two. Zero and unit syndromes are
already excluded in the proper shore of a globally least unrestricted
counterexample that is cubic. The two odd rows a,b each have 1 or 3
selected incidences, called tokens. Make J on U with one edge per
normal twice-hit row, omitting the two exceptional rows entirely.
J is simple by square-freeness. A set of two columns cannot have
syndrome of weight two or less: it would have two common rows. Thus
|U|>2 (and it is even).

For nonempty proper S in U let r be the number of odd counts of the
two token types on S. The syndromes of S and U−S have weights
|δ_J(S)|+r and |δ_J(S)|+2−r. Both are at least three. Hence every
cut has size at least two; equality requires r=1. In particular each
column has at most one token. Every two-edge cut separates odd numbers
of tokens. Two crossing minimum cuts have all four corners of cut size
two by submodularity and posimodularity. Two adjacent corners would
then have odd token counts while their union must also be odd. Thus
the bipartitions are compatible. Distinct two-edge cuts cannot share
an edge either: the symmetric difference of their shores would have
two boundary edges and even token count (orient both away from a
fixed vertex). In the rooted inclusion tree of the shores, normal
edges therefore cross at most one tree link. Equivalently this is
the usual tree of three-edge-connected vertex classes with pairs of
normal joining edges. Include the single class if there are no such
cuts.

Add a leaf for each token at its class. Every internal tree vertex
now has even degree by counting tokens in its incident branches.
Pair the incident halfedges at each internal site. This partitions
the tree edges into leaf-to-leaf paths. If one color occurs once,
exactly one path is mixed. With three leaves of each color first
pair two specified a leaves along their unique path and pair the
remaining even degrees. Again just one pair is mixed. Close J by
the matching of token vertices supplied by these pairs. Exactly ONE
added edge crosses every two-edge cut, simultaneously. The resulting
F is cubic and three-edge-connected since every old cut of size two
was repaired. It is simple: parallel edges in a cubic graph of order
greater than two produce a cut of size at most two. It is consequently
three-vertex-connected. Let e be the mixed edge. All edges of H=F−e
have uniform physical length two in the original crossing shore:
each same-color pair uses its own exceptional row; every other edge
uses its private normal row. All these intermediates are distinct.
H is an ordinary dyadic-free two-pole, so its completion cannot have
a decomposition into bags of size at most five meeting in at most
three sites (see the five-bag audit).

The mixed pair can cross at least ceil(T/5) of the T two-edge cuts
of J. After suppressing degree-two vertices in the augmented tree,
its form is a path, a star of degree four or six, or two adjacent
degree-four sites each bearing three leaves. On stars choose a random
leaf of each color; each suppressed arm then has probability at least
1/3 of being used. On a double star with monochromatic triples do
the same. Otherwise the distributions are AAB and ABB. Choose uniformly
from the one minority-to-minority pair across the central edge and
the four minority-to-opposite-color pairs on their own sides. For a
side-local mixed pair, the unused minority on the far side pairs to
the remaining same-color site across the central edge. The other two
pair locally. For the cross mixed pair, both homogeneous pairs are
local. Every tree edge has probability at least 1/5. This argument
also counts subdivisions of tree edges, so it applies to the
original two-edge cuts, not just distinct directions at a branch.

## A bounded physical length switch down a chain

The following applies to any simple cubic three-edge-connected F
and edge e=st. Suppose H=F−e has L distinct successive two-edge
cuts separating s from t, nested in order and with pairwise disjoint
boundary pairs. In particular the chosen mixed edge above provides
such a sequence. Between successive cuts contract the full prefix
and suffix in F each to one vertex, discarding the resulting loops,
while retaining the entire middle, including any off-chain branches.
The result K is cubic and three-edge-connected (lift every cut) with
two cap vertices l,r joined by e alone. Distinct cuts leave a nonempty
middle, and degree parity gives at least two middle vertices. Thus
K is simple, has at least four vertices, and is three-vertex-connected.
The *physical section* is B=K−{l,r}; it is connected. Its entry
vertices are the two neighbors x0,x1 of l other than r, and its exits
are the two analogous neighbors of r. Coincident entry and exit
permit the zero-edge route at that vertex.

Write T_ij for all lengths of simple paths between entry i and exit j
within B. For any fixed entry x the row union has a pair of lengths
differing by 1 or 2. In K−l take roots x,r, with the other entry as
the extra low-degree vertex, and delete the final edge from each path.
K−l is 2-connected and all other sites are cubic. This is the k=2 case
of [Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/pdf/2008.09783#page=3).
For K4 the matrix is explicitly (({0},{1}),({1},{0})) up to permutations.

For K other than K4 choose an exit y distinct from BOTH entries; if
both exits coincided with the entries their removal would separate
{l,r} from any other sites. Put T_i=T_iy and Δ=T_1−T_0. Suppose neither
T_i has a gap of one or two between two of its elements. When x0x1
is absent, suppress l in K−r into the new edge x0x1. This yields
a simple 2-connected graph with only the two exits of degree below
three. Apply the rooted theorem with roots xi,y and other exit the
extra exception. A path that uses x0x1 must use it first. Therefore
each of T_0 ∪ (T_1+1) and T_1 ∪ (T_0+1) has two elements at difference
one or two. Applying the first argument with the sides reversed gives
the same for T_0 ∪ T_1. In Δ there must consequently be at least two
different numbers with absolute value at most three: no single d
satisfies 1≤|d|,|d+1|,|d−1|≤2. When x0x1 is present, each xi has a
path to y avoiding the other entry: delete r and that entry in K,
leaving l a leaf. Prepending x0x1 shows Δ contains both −1 and +1.

Now place two consecutive sections together using their actual two joins,
choosing ANY input in the first section. If a cell in its prescribed row
or the tested column of the second section contains a 1- or 2-switch,
extend it through the other connected section. Otherwise choose the
first row's two alternatives at different join states, with oriented
difference δ of absolute value one or two. The second section supplies
a difference η of absolute value at most three different from −δ.
For K4 take the sign by choosing the exit. The two resulting routes
have identical external entry and exit and length difference
1≤|δ+η|≤5. Each uses exactly one join, and the sections are disjoint.
One additional section restores ANY prescribed outgoing state by
using a common extension. This argument also applies after swapping
the rail labels at any join.

With L−1 physical sections, group successive triples and choose the
state at every block boundary. The prefix and suffix admit routes
to the prescribed states (a connected two-cut shore; at minimum
choose accessible states there). Thus S(H;s,t) contains

    c + {0,d_1} + ... + {0,d_b},   1≤d_i≤5, b=floor((L−1)/3),

when L≥1. All lengths count ordinary edges of H. The same paths in
the decoded crossing shore have exactly twice these lengths. In
particular the spectrum includes an arithmetic progression with at
least 1+ceil(b/5) elements of one step in {1,2,3,4,5}, for b>0.
Independent lengths here can be concatenated because blocks have fixed
states and use pairwise disjoint sections. Neither the initial value c
nor its residue is presently controlled.

Do not infer a bounded-width cap from the widths of individual
three-edge-cut factors. The truncated tetrahedron with a marked
nontriangle edge gives small factors although its full graph has an
octahedral minor. Cap vertices can be artificial and factor edge
lengths need not be physical. The length-switch argument contracts only
the two entire exterior shores to apply the rooted theorem; it then
removes both caps before measuring a physical route.

## A unit rung and a modular restriction

In every actual section, one can choose two disjoint through paths
P,Q joined by a single physical edge. Use three-vertex-connectivity
to find two internally disjoint l–r paths besides lr. Their internal
parts supply the two paths in the section, both nonempty. Minimize
the distance h between their interiors over all such choices.
Connectedness of the section gives a shortest joining path W with
ends p on P and q on Q and no other visits to either. If h≥2, in
K−{p,q} join an interior vertex of W to the first encountered site
of the cycle formed by the two l–r paths. Use the last departure
from W on that connector. Its initial site w is strictly internal
to W. If the target is on the first l–r path, replace the segment
from p to the target by pWw followed by the connector. This
keeps the two l–r paths internally disjoint and gives distance at
most |wWq|<h. A target on the other path allows the symmetric
replacement. A target l or r belongs to either path and is also
permissible. Therefore h=1.

Write the lengths on P before/after its rung as a,b and those on Q
as c,d. With the two exits ordered by the two through paths, the
four respective spectra contain a+b, a+1+d, c+1+b, c+d.
The off-diagonal sum exceeds the diagonal sum by exactly TWO.
In particular the four sets cannot all have constant residues of
the form row_i+column_j modulo any integer m≥3. This construction
does not require that the two alternative crossed paths be disjoint.
They are used separately to test the four entries.

With any input fixed, two consecutive sections permit some fixed
exit with two possible lengths unequal modulo m, for any m≥3.
Otherwise, since the first section reaches both seam states, every
entry of the second matrix would be constant modulo m. Independence
of the sum from the seam state on each fixed exit would make its
row difference the same for both exits, which the rung disproves.
One buffer section restores an arbitrary fixed final state. In
particular p−1 disjoint triples suffice to realize all residues
modulo any odd prime p in one terminal spectrum: independently
choose either of two differing residues per triple; addition of
{0,r} with r nonzero strictly enlarges every proper nonempty subset
of the prime cyclic group.

Concatenate the two strands of every interior section using their
actual joins. At each end use two disjoint paths from the pole to
its two boundary incidences, possible by taking the end of two
internally disjoint s–t paths in H. These paths cross each separating
two-cut exactly once. Connect the two ends of the chain by the
appropriate strand permutations. With r=L−1 actual unit rungs in
order and initial complementary rails of total length W, two
INDEPENDENT copies of H can realize exactly W+2j as a sum of two
terminal lengths for every 0≤j≤r: switch both rails at the same j
chosen rungs in their separate copies. Each route is simple. In a
single copy the selected rung would be shared, so this does not give
two disjoint mate paths. In a single copy, however, any two of the
rungs make a genuine simple rectangular cycle with their intervening
rail segments. At rung positions i<j its length is two plus the
total length along both rails between those rungs.
