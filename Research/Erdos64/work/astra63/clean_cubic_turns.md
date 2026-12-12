# Lengths outside a prescribed cubic edge

Take the [least graph in the one-defect comparison](terminal_comparison.md#exact-reduction)
with its stated tie-breaks, in the branch with no
bivalent vertex. Call it \(H\). It is
[3-connected cubic](serial_reassembly.md#the-branch-without-a-bivalent-vertex).
Write \(X=H-\{u,v\}\) for any edge \(uv\). All
lengths are measured on physical simple paths.

**Claim.** If \(uv\) lies on no triangle, let \(a,b\)
be the other neighbors of \(u\), and \(c,d\) the
other neighbors of \(v\). For **every** distinct pair
of these four vertices, including pairs on the same
side, the lengths in \(X\) have minimum \(l\) and
maximum \(B\) with
\[
                          B\ge 2l-1.
\]
There are two lengths differing by one or two,
and the gcd of all length differences is one.
The paths may use the other sockets internally.

For example, at a vertex \(u\) and a prescribed pair
of neighbors \(a,b\), these are paths in \(H-u\)
avoiding its third neighbor \(v\). When \(uv\) is
on a triangle the same conclusions hold for \(a,b\)
in \(X\), with the bound strengthened to \(B\ge2l\).

In the nontriangle case let \(m,M\) be the minimum and
maximum of **total length over two vertex-disjoint paths
crossing** between \(\{a,b\}\) and \(\{c,d\}\),
either pairing allowed. For either same-side pair
with its own \(l,B\) as above,
\[
 B\le2l\quad\Longrightarrow\quad
                    m\le l-3\quad\text{or}\quad M\ge2l-1. \tag{1}
\]
No two chosen individual length witnesses need to be compatible.
The alternatives in (1) themselves involve actual simultaneous
paths. No assertion that their total hits a prescribed power
shift follows.

## A nontriangle edge

There are four distinct sockets and no edge joins
opposite sides by square exclusion. The graph \(X\)
is connected, of order below \(N\), with just the
four sockets bivalent and other degrees three. For
any chosen pair, in the chain between them, every
off-chain component must contain **both** unused
sockets, or be impossible. Indeed if it missed one
whole side, its attachment and the opposite hub would
separate \(H\). The chosen terminals are on the chain.
In particular at a same-side pair the chain includes
all of \(X\). For an opposite pair an off-chain
component uses up both unused sockets and can cause
at most one bivalent on the chain, at its attachment.

Apply [the site inequality](site_deficit.md) with
\(k=2\). A pure bridge chain would just be an edge,
impossible for opposite sockets and also for same-side
sockets since all four belong to that chain. Thus
[the fixed-pair theorem](fixed_two_spare_step.md)
applies in a nonbridge block and extends by fixed choices.

Each nonbridge block on the chain is nonbipartite.
With at most three bivalents this follows by the
[order comparison](spare_detour.md#connected-graphs-and-three-exterior-incidences).
With four, a bipartition must have two bivalents
in each part by equality of the degree sums modulo
three. Such a bipartite graph of degrees two and three
below \(N\) is excluded by the
[two-deficient-per-side projection](../structural/2026-11-29_three_bipartizing_edges.md#two-deficient-vertices-on-each-side),
including the singular case. As in
[the projection check](terminal_comparison.md#maximum-cuts-of-an-extracted-four-pole),
a smaller one-defect output suffices directly. Thus a
nonbridge block gives both parities by disjoint links
to an odd cycle. Together with the small difference
this proves the gcd claim.

Equality \(B=2l-2\) in the site inequality would
require one block with both extra bivalents in its
interior and no other chain block. No off-chain
component can therefore occur, and the block is \(X\)
itself. The [four-bivalent equality reduction](four_bivalent_equality.md)
allows only the chorded hexagon or a paired construction.
In the former the bivalents include a three-vertex
path, impossible without an edge between opposite
sides. Each of the two pieces in the latter construction
has its two specified ends bivalent within the piece
by cubicity, and one more bivalent. This contradicts
[the cubic equality classification](cubic_three_margin.md)
since its specified distance is at least seven.
This proves \(B\ge2l-1\).

## The simultaneous alternative

There are disjoint crossing paths by Menger. A single
blocker in \(X\), possibly a socket, would preclude
a \(u,v\) path away from that blocker and the edge
\(uv\), contrary to 3-connectivity. Now in \(H-u\)
every \(a,b\) path either lies in \(X\) or uses
\(cv,vd\), the latter exactly when it uses two
vertex-disjoint crossing paths in \(X\) and these
two edges. Conversely such paths concatenate simply.
Thus in \(H-u\) the shortest and longest lengths are
\[
                   \min(l,m+2),\qquad \max(B,M+2).
\]
This is a 2-connected cubic three-pole of order below
\(N\). Its \(a,b\) paths omit lengths two and six,
by closure through \(u\). These exclusions rule out
the equality cases of [the cubic estimate](cubic_three_margin.md).
Consequently
\[
             \max(B,M+2)\ge 2\min(l,m+2)+1,
\]
which gives (1). Reflection works with the same
\(m,M\) on the other side.

## A triangle at the deleted edge

Suppose \(a\) is the common neighbor of \(u,v\).
Let \(x\) be the neighbor of \(a\) outside their
triangle and \(c\) the outside neighbor of \(v\).
The sites \(x,b,c\) are distinct by square exclusion.
The graph \(Y=X-a\) is connected since \(X\) is
and \(a\) is a leaf there. It has just three bivalents
\(x,b,c\), and other vertices cubic.
All \(a,b\) lengths in \(X\) are the \(x,b\)
lengths in \(Y\) plus one.

By [the connected one-spare estimate](spare_detour.md#connected-graphs-and-three-exterior-incidences)
the \(x,b\) lengths have gcd of differences one and
maximum at least twice the minimum. A nonbridge block
of their chain gives a difference of one or two as
above. Equality of the maximum with twice the minimum
requires that the chain be one nonbridge block with
one spare inside, by the connected block count.
No off-chain component can occur. Indeed it could
exit to the deleted triangle of \(H\) only via \(c\),
so deleting \(v\) and the attachment would disconnect
\(H\). The [cubic classification](cubic_three_margin.md)
therefore gives either lengths one and two, or all
lengths three through six. Adding one gives two or
six among the \(a,b\) lengths in \(X\), forbidden.
Thus the maximum in \(Y\) exceeds twice its minimum.
Restoring \(ax\) proves the final bound and the
difference and gcd statements.

The leastness hypothesis here is in the enlarged
one-defect class with the stated tie-breaks. The
claims use the computer-assisted detour results and
do not give a reduction from arbitrary counterexamples
to cubic ones.
