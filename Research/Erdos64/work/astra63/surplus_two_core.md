# Common marks in a smallest surplus-two graph

Let \(H\) have the globally least narrow order \(N+2\)
of the [detour margin](detour_margin.md), assuming it
is finite. There is no connectivity assumption beyond
the definition of a narrow graph. Consider a
connected dyadic-cycle-free simple graph \(Z\) of order
smaller than \(|H|\), with distinct terminals \(s,t\) of
degree at least two and all other degrees at least three.
Suppose its minimum and maximum simple terminal lengths
satisfy \(b=2d+2\). Assume every proper connected subgraph
meeting these degree conditions, allowing new terminals,
has maximum at least twice distance plus three.

**Claim.** The graph \(Z\) is 2-connected with connected
terminal deletion. In the [pruned core](core_detour.md#core-and-arms)
either the marks are disjoint with a 2-connected core and
an interior separating pair, or the core is an edge \(xy\)
and both mark sets are \(\{x,y\}\). In the latter case
there is a bare terminal triangle \(t,x,y\) after reflection.
The other two arms have common dyadic minimum \(m\ge8\)
and maxima \(2m+1\) or \(2m+2\), with at least one of
the latter. Thus \(d=m+1\). This one-sided fork has
a terminal path one shorter than its maximum.

## Private pieces and parallel components

The [block argument](smallest_critical.md#the-underlying-graph)
applies. A component hanging off the terminal block chain
at one vertex, with that vertex and a fresh triangle there,
would give a smaller narrow graph. With \(k\ge2\)
nonbridge blocks along the chain and at most \(k-1\)
bridges we would have \(b-2d\ge3k-(k-1)>2\).
Thus \(Z\) is 2-connected. The
[nine-edge spread](disjoint_core.md#a-strict-spread-threshold)
gives \(d\ge7\).

For any proper two-contact piece with 2-connected completion
by the end edge and all interior degrees at least three,
write \(a\) for its minimum and \(B=2a-1+\sigma\) for
its maximum. A bare edge has \(\sigma=0\). Otherwise
there is a chain of \(k\ge1\) nonbridge blocks and
\(\ell\le k+1\) bridges. The completion prevents hanging
components and the degree conditions exclude successive
bridges. Thus
\[
            \sigma\ge3k-\ell+1\ge2k,\qquad a\ge10-\sigma .
\]
The second bound uses spread nine. In particular
\(\sigma\le3\) forces a single nonbridge and at least
one compulsory leaf edge, with two such edges if \(\sigma=2\).

If deleting \(s,t\) leaves two or more components,
restore the terminals to each component separately.
Each is such a piece with \(a\ge d\) and
\(2a+1\le B\le2d+2\), hence \(a=d,\sigma\le3\).
For dyadic \(d\), two minima close a dyadic cycle.
Otherwise take the next dyadic \(P>d\). For \(d\le P-2\)
the [fusion comparison](core_detour.md#two-arms-on-the-same-side)
on each piece supplies \(P\), the only possible dyadic
in \([d,2d+2]\). At \(d=P-1\) first strip one
compulsory leaf edge from one piece and fuse the new
ends. Their distance is \(d-1\ge6\), so the merger is
simple. The new dyadic forced by attaching a triangle
at the merger opens to a length in \([P-2,2P-1]\),
hence \(P\). Restoring the leaf gives \(P+1\) opposite
the other minimum \(P-1\). All comparisons omit the
interior of another piece, giving ample room in \(H\).
Thus terminal deletion is connected.

## Common marks

Prune as in the core proof. For left and right mark
sets \(L,R\), use \(a_i,\sigma_i\) and \(b_j,\tau_j\)
for arm minima and surpluses. Every simple crossing of
length \(h\) obeys
\[
 z_{ij}\le h\le2z_{ij}+4-\sigma_i-\tau_j,\qquad
                   z_{ij}=d-a_i-b_j .                       \tag{1}
\]
If a side has more than two marks then any common mark
is a leaf of the core, since otherwise deleting its arm
on that side contradicts the assumption on proper subgraphs.

The [one common mark proof](critical_common.md) carries
over as follows. With sole common site \(x\) the trivial
crossing gives \(\epsilon=-z_{xx}\ge0\) and
\(\sigma_x+\tau_x\le4-2\epsilon\). At least one arm
is nonbare by distance, so \(\epsilon\le1\). For other
marks \(i,j\) put \(p=z_{ix},q=z_{xj},M=p+q+\epsilon\).
We have \(p,q\ge0\), since a negative value and a
positive-length path force both corresponding arms
bare, giving \(d-2>0\).

Whenever the two respective maxima from \(x\) to \(i,j\)
are both at least \(M+1\), their upper bounds are
\(2p+2,2q+2\). Indeed if \(\sigma_i+\tau_x=0\)
then \(a_i=b_x=1,\ p=d-2\) and
\(q=1-\epsilon-b_j\le0\). Thus \(q=0\), and the
nonbare left arm at \(x\) bounds all \(x,j\) paths by
two, whereas \(M+1\ge d-1\). Reflect to see both
surplus sums are positive, hence at least two.
These are exactly the conditional bounds in the
[entry and block argument](critical_common.md#entering-a-block),
which uses only these, the lower bound \(M\), the core
properties and two-contact length bounds. It leaves
the triangle \(x,i,j\).

Here \(p+q+\epsilon\le1\). For \(\epsilon=1\) both
arms at \(x\) would be nonbare since \(a_x>a_i\) and
\(b_x>b_j\), requiring total surplus four in a budget
of two. Thus \(\epsilon=0\), and take \(p=0\) by
reflection. The two-edge route from \(i\) to \(x\)
gives \(\sigma_i+\tau_x\le2\), so one arm is bare.
If \(a_i=1\) then \(a_x=1\) and \(\sigma_x\le4\),
forcing that arm bare too by spread. If \(b_x=1\)
then \(q=0,\ b_j=1\) and \(\tau_j\le2\) by the other
two-edge route, again giving two bare arms on a side.
They close a square with the opposite arc of the triangle.

For common \(x,y\), both \(z_{xx},z_{yy}\le0\).
Summing (1) for the two crossed orders gives for every
simple \(x,y\) path
\[
          2h\le8+2z_{xx}+2z_{yy}-\Sigma\le4 ,
\]
where \(\Sigma\) sums the four surpluses and at least
one arm at each site is nonbare. At length two there
is a bare arm at each site, giving either \(d\le4\)
or a square. Thus the only path is a single edge.
There is no third common mark. Further marks would
force this edge to join two leaves, impossible. The
one-deletion property now gives just this edge.

A long crossed route and \(d\le a_y+b_y\) give
\[
                  2(a_x-a_y)+\sigma_x+\tau_y\le3 .
\]
A positive difference requires \(\sigma_x\ge2\),
impossible. Hence the minima agree on each side and
both crossed surplus sums are at most three. A side
containing a bare arm has both arms bare by spread.
Since both sides nonbare would require crossed sums
at least four, exactly one side is bare.

## Phase and missing lengths

Take \(t\) on the bare side and write \(m\) for the
common minimum at \(s\). Then \(d=m+1\) and
\(2m+4=b=\max(B_x,B_y)+2\), since the triangle at
\(t\) supplies one or two final edges from either exit.
Thus each nonbare surplus is two or three with at least
one three, and \(m\ge7\).

Every pair of lengths from opposite arms closes with
offset one or two. Each arm supplies a dyadic length
and a length one or two below a dyadic by the
[two smaller comparisons](core_detour.md#two-arms-on-the-same-side).
The constructions themselves require only the separation
of the endpoints, the interior degrees and room in
the order comparison. Thus they apply even with maximum
\(2m+2\). They add at most three vertices, and
the opposite arm gives ample room. If \(m\) is not
dyadic, take the next dyadic \(P>m\). At \(m=P-1\)
use both minima and offset two. At \(m=P-2\) the
unshifted comparison supplies \(P\) since \(2m+2<2P\).
Use the other minimum and offset two. Otherwise use
\(P\) and the shifted choice on the other arm, necessarily
\(P-1\) or \(P-2\) since \(2m+4<2P\). All are impossible.

Thus \(m\) is dyadic and each arm offers \(2m-1\)
or \(2m-2\). With unequal maxima the longer arm cannot
offer \(2m-2\) opposite the other maximum \(2m+1\).
Hence it offers \(2m-1\), forcing the shorter arm
to offer \(2m-2\). Both arms then lack both immediate
predecessors of their own maxima by the two offsets.
With both maxima \(2m+2\), one arm offers \(2m-2\)
since two choices \(2m-1\) would close. Its opposite
then lacks \(2m,2m+1\).

Retain an arm missing both predecessors. Removing its
compulsory end edges preserves the missing lengths at
the same deficits. The single remaining 2-connected
block has one of the following parameter sets. For
unequal maxima one can always use the first row.

| Arm surplus | End edges removed | Distance | Maximum | Maximum minus twice distance |
|---|---|---|---|---|
| 2 | 2 | \(m-2\) | \(2m-1\) | 3 |
| 3 | 2 | \(m-2\) | \(2m\) | 4 |
| 3 | 1 | \(m-1\) | \(2m+1\) | 3 |

## Disjoint marks

Suppose two marks on each side can be chosen with
only the two whole selected pairs as separators of
size at most two. Use \(p,q\) for their matching sums
of proper minima, labeling so the complementary charts
omit the two entries of \(p\). Summing their traversals
against (1) gives
\[
  \max(p,q)\le p+2q-2\min(p,q)\le8-\Sigma ,
\]
where \(\Sigma\) sums the four selected surpluses.

If a selected arm on each side is bare, their entry
costs at least \(d-2\ge5\), so \(\Sigma\le2\).
All four bare would give both matching sums at least
ten. Hence precisely one is nonbare with surplus two,
and \(d=7\) since the matching sum containing the
two bare endpoints is at least \(d-1\). But then
that nonbare minimum is at least eight by spread.
Opposite a bare arm its \(z\) is at most minus two,
impossible by (1).

Otherwise both selected arms on one side are nonbare.
Subtract two from their surpluses. The upper bound (1)
then has constant two and nonnegative adjusted weights.
Apply the [weighted four-port calculation](weighted_chart.md)
to this fixed quartet. It forces the opposite surpluses
to vanish and supplies a two-edge route between those
bare marks, giving a square. Thus no such quartet exists.
The [cutvertex and selection argument](critical_chart.md#selection-and-the-cutvertex-case)
proves that the core is 2-connected and an interior
separator exists. This finishes the alternatives.
