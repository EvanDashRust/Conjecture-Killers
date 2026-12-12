# A unit change in a terminal passage

Here and below all paths and cycles are simple.
There is a sharp distinction between a single edge
prescription and two.

**Lemma.** Let \(R\) be finite, simple and 3-connected,
and \(e=ab\) an edge. If \(R-e\) is nonbipartite,
two \(a,b\) paths avoiding \(e\) differ in length by
exactly one. The converse is immediate by parity.
No degree bound or cycle exclusion is used.

At least one of \(R-a,R-b\) is nonbipartite, since
their common part is connected, so two bipartitions
would agree there up to interchange and would color
all of \(R-e\). Say \(R-b\) contains an odd cycle.
Decompose it by [peripheral cycles missing \(b\)](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided).
At least one summand \(C\) is odd. Write its length
as \(2h+1\). Every vertex on it has a neighbor in
the connected complement by inducedness and degree.

If \(a\) is on \(C\), link \(b\) through the complement
to a point at separation \(h\) from \(a\), and use
either arc. Otherwise link \(a,b\) disjointly to
distinct vertices of \(C\), stopping at first contacts.
The portions in the complement together with \(e\)
make a tree. Extend to a spanning tree of the complement
and delete \(e\). Label each vertex on \(C\) by a
side on which it has a neighbor, retaining the links'
choices at the two hits. Both labels occur. The graph
on \(C\) of pairs at separation \(h\) is connected
since \(\gcd(h,2h+1)=1\). A pair with different labels
gives disjoint links to \(a,b\) via the separate
trees and two arcs of lengths \(h,h+1\).

## Two-terminal consequence

Use the [one-defect minimum](terminal_comparison.md)
\(N\) with infinity allowed. Every connected dyadic-free
graph below \(N\) with two distinct specified terminals
of degree at least two, all other degrees at least
three, has two consecutive terminal lengths. The same
holds for every nonbare piece in the
[finite two-contact decomposition](canopy.md#path-choices-in-the-decomposition)
under the local comparison hypotheses there.

Indeed use the [block chain and rooted decomposition](terminal_progressions.md#assembling-the-finite-graph).
Choose a nonbridge block, descend to a deepest
nonbare piece, and fix the other passages. Its
skeleton must be rigid. A bare series would have a
bivalent interior vertex, and a bare parallel bundle
would repeat an edge. With parent edge \(e\) the
physical piece \(R-e\) is 2-connected and has both
terminal parities by the two comparisons, so it is
nonbipartite. Use the lemma. Both passages extend
by the very same choices at each ancestor. Reversing
a passage if necessary never changes its length.
The identical proof applies starting at any nonbare
link. In particular \(l\) such links on a single
open skeleton route give \(l+1\) **consecutive**
terminal lengths by independent choices.

In a [minimum graph](terminal_comparison.md) this
gives two consecutive cycle lengths through a genuine
defect. In the no-defect case it gives two consecutive
cycle lengths through **each edge**. Indeed that graph
is cubic and 3-connected by [reassembly](serial_reassembly.md).
It is nonbipartite by the comparisons on deleting
a vertex, which give both parities for a pair of its
neighbors. If deleting an edge made it bipartite,
the two degree sums modulo three would force the
ends to lie on opposite sides, making the original
graph bipartite as well. Use the lemma directly.

## A progression in the presence of one expansion

In the growing 3-connected skeleton case of
[terminal progressions](terminal_progressions.md)
suppose there is **at least one** nonbare link
besides the parent \(e\) in every skeleton. Then
there are arbitrarily long intervals of consecutive
integers in the expanded terminal lengths, even when
the nonbare links have vanishing density.

If a cycle through \(e\) can use arbitrarily many
such links we are done by the unit changes. Thus
on any contrary sequence the number it can use is
bounded. By the [marked-edge theorem](many_marked_edges.md)
the total number of such links is sublinear.
Choose one \(f\). There is a cycle \(Z\) of sublinear
length in the skeleton through \(e,f\). Indeed link
the two ends of \(e\) disjointly to the two ends of
\(f\) in either pairing, allowing a common endpoint
as a trivial path. Use the short residual augmentation
proof in \(R-e\) as for [links to a cycle](terminal_progressions.md#short-paths-of-prescribed-parity-in-a-large-skeleton).
Existence follows from 2-connectivity, and no such
linkage can use \(f\) since both ends are occupied.

Take a region with long step-two runs between every
boundary pair away from \(Z\) and all exceptional
endpoints, as in [the parity proof](terminal_progressions.md#rerouting-with-a-fixed-parity).
Take three disjoint links between the region and
\(Z\). Two hits on \(Z\) are in the same component
of \(Z-\{e,f\}\), deleting the two edges only.
Substitute between them using the two links and
the entire run in the region. This retains both
edges. Open at \(e\), expand \(f\) using its two
consecutive lengths, and fix all other expansions.
The two translates of the step-two run interlace,
giving the conclusion. If \(e,f\) are adjacent
the component at their common end is a singleton,
which causes no problem.
