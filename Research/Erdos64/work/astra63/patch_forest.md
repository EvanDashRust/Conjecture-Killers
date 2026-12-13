# Closing three arms at the actual hubs

Let \(G\) be a finite simple graph, \(Y\) a set of \(s\)
vertices called hubs. No connectivity or degree condition
is imposed. A patch has a connected vertex set in \(G-Y\),
and three arms ending at actual hubs \(y_1,y_2,y_3\),
which can coincide. The patches under consideration have
disjoint vertex sets off \(Y\). All paths and cycles are
simple and all lengths count physical edges. By a run
of \(m\) steps in even lengths we mean
\(m+1\) even integers with successive differences two.

More precisely a patch has a tree \(A\) in its vertex
set. Each arm has a menu of paths from its hub to a fixed
site \(v_i\) of \(A\), meeting \(A\) only at this site.
All vertices except the hub lie in the patch. The interiors
of different arms are disjoint for all choices. Require
different arms to use distinct hub edges, so even if
\(y_i=y_j\) and \(v_i=v_j\), their union is a simple
cycle. It suffices for each arm to have a private nonempty
interior off \(A\). This is the form obtained by using
three disjoint configurations with tip edges into a tree,
as in [the one-escape construction](compact_spine.md#a-finite-configuration).
Call all paths from two arms together with the intervening
tree path a passage. For coincident hubs this means a cycle
based at that hub.

## A forest paid for just by the hubs

Suppose each arm has lengths including
\(a_i+\{0,2,\ldots,2m\}\), \(m\ge1\), with no restriction
on the parities of the \(a_i\). For \(p\) patches, all but
at most \(s\) of them supply a run of \(2m\) steps in
even cycle lengths, using that patch and a single common
exterior forest. More generally if the three step counts
are \(m_1,m_2,m_3\ge0\), the sum of the two smallest
counts is guaranteed. The exterior may be long.

Indeed take the bipartite incidence graph on the hubs
and the patches, using just the designated incidences
and ignoring duplicates within a patch. Take a spanning
forest preserving its connected components. Every patch
has degree at least one. There are at most \(s\) patch
vertices of degree at least two, since summing degree
minus one over the patch vertices gives \(s\) minus the
number of forest components. Delete the degree-one patch
vertices. The remaining forest still connects in one
component **all three** hubs of each deleted patch.

In the physical graph use the retained patches to
realize these connections. Each such patch is connected
and has the stated edges to the hubs. Choose a spanning
tree of each resulting physical component, including
isolated hubs, to get the exterior forest. It misses
every deleted patch off the hubs. If patch orders are
at most \(B\), this single forest uses at most
\((B+1)s\) physical vertices.

For a deleted patch root its tree \(A\) and the common
exterior tree containing its hubs. To arm \(i\) assign
the parity of \(a_i\) plus the depths of \(v_i\) and
\(y_i\) in their respective trees. Two labels agree.
Use those two arms, the tree path in \(A\), and the
exterior tree path between their hubs, trivial if the
hubs coincide. Their union is a physical simple cycle,
of even baseline length since tree distances have the
parity of sums of depths. The two menus add independently
to give the claimed run.

In particular if \(s>0\) then batches of \(2s\) patches
give \(\lfloor p/(2s)\rfloor\) runs whose entire supports
are pairwise edge-disjoint. Use one run per batch, taking
each exterior forest only within its own batch and the
hubs. The different supports may share hubs.

## One designated passage per patch

Here one can use just a single designated pair of hub ends
per patch, possibly the same hub twice. Assume all options
are simple paths between those ends with **nonempty**
interiors private to the patch, or simple cycles at one
hub otherwise. They meet no other hub.

Use one projected edge per patch on \(Y\), allowing loops
and multiplicities. Every projected simple cycle of
length at least three lifts using arbitrary independent
passages. So does a parallel pair between distinct ends,
using those two edges, and a loop already gives its
physical cycle. This yields two elementary tests.

* If each passage has lengths \(L,L+1\), where \(L\)
  may vary, a projected cycle of length \(t\) gives
  \(t+1\) consecutive physical lengths. For \(t\ge2m+1\)
  these include a run of \(m\) steps in even lengths.
  Hence in the absence of such a run the underlying
  simple graph has fewer than \(2ms\) edges when \(s>0\).
  Indeed a subgraph of minimum degree \(2m\) has a cycle
  of length at least \(2m+1\), using an endpoint of a
  longest path. Otherwise delete vertices successively
  of degree less than \(2m\) and count their edges.
* If each passage has **even** lengths \(L,L+2\), a
  projected cycle of length \(t\) gives a run of \(t\) steps directly. The same simple edge bound suffices.
  With three arms, each having a pair of lengths differing
  by one or two, choose two whose shorter lengths plus
  the depths of their sites in \(A\) have equal parity.
  Their passage has this even baseline. Increase by two
  using one step of two if present or both steps of one.
  For a single designated passage of step two with
  unrestricted baseline parity one may instead keep the
  more frequent baseline parity among the simple edges
  and then keep a bipartite subgraph with at least half
  those edges by a random cut. All cycles there have even
  baseline, giving the same bound up to a factor four.

Thus in the absence of a run of \(m\) steps in even
lengths, except for \(O(ms)\) patches all projected edges
can be organized as loops or disjoint pairs of parallel
edges. In each nonloop multiplicity class pair the edges,
leaving at most one unused. The physical runs coming
from these individual loops and pairs have disjoint
supports off \(Y\) and are edge-disjoint. If a passage
already has an even run of \(r\) steps, a loop gives
\(r\) steps and each parallel pair gives \(2r\) steps.
In particular three arms each with a step-two run of
\(m+1\) terms of either parity give an even passage
run of \(2m\) steps, by the two equal labels using only
the internal tree. With unit-step intervals of
\(r+1\) terms on each designated passage, a loop gives
an interval of \(r+1\) cycle lengths and a parallel
pair gives \(2r+1\). A single small change alone need
not supply a long run on a loop or parallel pair.

## Bounded lengths in a dyadic-free graph

If \(G\) has no cycle of length a power of two at least
four, assume each designated passage above has a pair
of lengths \(L,L+h\le M\), with \(h=1\) or \(2\) and
\(M\) fixed. Then the underlying simple hub graph has
at most \(C(M)s\) edges, **independently** of any
hypothesized bound on even runs or circumference.

Choose one representative of each distinct nonloop
pair, coloring it by \((L,h)\). The gcd of the two
lengths is one or two, so the
[cycle selection from Liu and Montgomery](hub_links.md#packing-paths-of-a-given-number-of-links)
applies to each color. Explicitly,
[Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf)
gives every even cycle length in
\([(\log l)^8,l]\) for some \(l\) tending to infinity
with average degree. For \(l\) sufficiently large take
a dyadic \(D\) in \([Ll/4,Ll/2]\), then choose an even
integer \(t\) in \([D/(L+h),D/L]\). This interval has
length tending to infinity and lies in the indicated
range. Then \(D=tL+hu\) for an integer \(0\le u\le t\),
since \(h\mid D-tL\). A projected cycle of length \(t\)
in this color would give a physical dyadic. This bounds
the average degree of each color and proves the count.

Consequently in the dyadic-free case, for bounded patches
with a step-two run of \(m+1\) terms on each of the three
arms, at least \((p-C(M)s)/2\) runs of \(2m\) steps
in even cycle lengths have edge-disjoint supports, each
using at most two patches and at most two hubs. One can
take \(M=B+1\) since a designated passage uses at most
all \(B\) sites of one patch and two hubs. All cycle
lengths obtained are at most \(2B+2\). There is no
avoidance requirement on any paths connecting the hubs
elsewhere, since those paths are never used.

## Sampling in the one-ended marked case

Consider a sequence of dyadic-free graphs of order \(n\),
with \(s=o(n)\) deleted hubs, admitting a locally finite
uniform-root limit off the hubs. Retain the marks for
lost incidences. Suppose with positive probability the
component has at least one mark and consists of a single
one-ended infinite 2-connected block \(B_0\) with finite
groups at its vertices. If the change gcd of the block
is one or two, then for every fixed \(m\) there are
\(\Omega(n)\) edge-disjoint supports of runs of \(2m\) steps in even cycle lengths, with a common bound on
all lengths along the convergent sequence.

Here the hypotheses include the unimodular marked law
and disjoint-escape recurrence used in
[the one-escape extension](one_end_marks.md#concatenation-with-only-one-escape).
Start at any marked incidence, using a path in its group
to its base on \(B_0\). At the base retain an escape.
Extending by the one-escape construction and repeating
batches of changes gives the desired step-two menu,
subsampling for gcd one. Only **one** starting incidence
is needed per menu, for either gcd. Use the
[disjoint configuration construction](compact_spine.md#a-finite-configuration)
with three copies and any tree joining the attachment
sites in the common exterior component. This step needs
one-endedness and recurrence. It works for any number
of disjoint rays to the end. No use is made of the
finite hosts' connectivity, the parity of different
starting arms, or a reference cycle.

For some finite radius \(r\) the presence of the three
menus and tree in that radius has positive probability.
Only the finite menus, tree and designated marks are
tested. The hubs' identities need not be visible.
By local finiteness one may also bound the order of
the radius-\(2r\) ball by some constant \(B\) while
retaining positive probability. In the finite graphs
there are therefore linearly many roots with this
event. Each chosen root rules out at most \(B\) others
whose radius-\(r\) balls can meet its own. Greedily
select linearly many disjoint patches of order at most
\(B\). At their marks take actual incident edges to
deleted hubs. Within each patch the three menus use
distinct disjoint configurations before their tip edges
to the tree, so the required private interiors and
distinct hub edges are present even when hubs coincide.
The preceding bounded-length conclusion proves the
assertion. In particular, a forest through all hubs
in the full graph with any prescribed order bound is
unnecessary.
