# A path immediately below the two-edge margin

Use the [two-edge margin](detour_margin.md). Let \(N\)
denote the least order of a finite nonempty simple graph
with minimum degree at least two, at most one bivalent
vertex and no dyadic cycle. Allow \(N=\infty\).

**Computer-assisted theorem.** Let \(X\) be connected,
finite, simple and dyadic-free, with distinct bivalent
vertices \(s,t\) and every other vertex of degree at
least three. Require \(|V(X)|\le N\). The
bivalent assumption can be weakened to degree at
least two if \(|V(X)|<N\), since then both terminals
must be bivalent. Write \(d,b\) for the minimum and
maximum lengths in edges of simple \(s,t\) paths. Then
\[
    b=2d+2 \quad\Longrightarrow\quad
    2d\text{ or }2d+1\text{ is a simple }s,t\text{ length}.
\]
In particular this applies after deleting the sole defect
of a graph attaining \(N\), or deleting any edge from a
cubic graph attaining \(N\). Such a graph has no bridge,
since either shore would already be a smaller graph
with at most one bivalent. No hypothesis about the
existence of a specific return from \(s\) to \(t\) is used.

## Getting to two disjoint pairs

Assume a violation, with both deficits one and two absent.
Choose one of least order among all such connected graphs,
before imposing any block or mark conditions.
There is no component hanging off the terminal block chain
at a single vertex. Such a component and its attachment,
pruning that vertex if it has degree one there, would be a
smaller graph with at most one bivalent and minimum degree
at least two. With \(k\) nonbridge blocks on the chain
there are at most \(k-1\) bridges, so the margin gives
\(b-2d\ge 2k-(k-1)\). Thus \(X\) is 2-connected and
\(d\ge7\) by [spread nine](disjoint_core.md#a-strict-spread-threshold).
For every private two-contact piece off the terminals,
or incident to them with ordinary interior degrees,
2-connected completion by the contact edge and nonempty
interior, the same count with at most \(k+1\) bridges
gives maximum at least twice minimum. In particular a
nonbare arm has minimum \(a\), maximum
\(2a-1+\sigma\) with \(\sigma\ge1\) and
\(a+\sigma\ge10\).

If deleting \(s,t\) disconnects, there are two pieces,
each restored with both terminals as leaves. Both minima
lie in \(\{d,d+1\}\) by the two-contact bound.
For nondyadic \(d\) let \(P>d\) be the next power.
When \(d\le P-2\), identify the leaves of either piece.
This forces length \(P\) in each, since the individual
graphs are smaller with at most one bivalent and
\([d,2d+2]\) contains only that dyadic. At \(d=P-1\)
first strip one leaf on the piece opposite a minimum
\(d\), then identify. This forces length \(P+1\)
before stripping. All identifications are simple by
distance. Either way the two pieces give a dyadic cycle.
When \(d\) is dyadic the minima cannot both equal \(d\).
Identify the leaves on the longer-minimum piece. This
forces \(2d\), the forbidden deficit two.

Thus deletion is connected. Apply the
[pruning construction](core_detour.md#core-and-arms).
There are two marks on each side since the terminals
are bivalent and the graph is 2-connected.

* With one common mark the
  [common-mark argument](one_defect_fork.md#one-common-mark-is-impossible)
  through its reduction to a triangle applies by the
  one-deletion condition and the two-contact bounds.
  In its notation \(p=0\) after reflection, and all
  arms are nonbare. Thus the length-two core route
  from \(i\) to \(x\) attains the upper crossing
  bound \(2p+4-\sigma_i-\tau_x\), which is at most
  two. With the maximum arms this gives \(b\), and
  using the edge instead gives \(b-1\).
* With [two common marks](one_defect_fork.md#two-common-marks)
  the core is a single edge. A bare side gives a
  predecessor of the longest path. Otherwise all four
  arms are nonbare, with equal minima within each side
  and all surpluses one or two. The four paths using
  maximum arms, two direct and two crossed, have range
  at most three and include \(b\). They must all be
  congruent modulo three. Yet the crossed sum exceeds
  the direct sum by two.

Suppose the marks are disjoint but the core has a cutvertex
or has no interior separating pair. Use
[the four-mark reduction](fork_blocks.md#disjoint-marks-without-a-separating-pair)
only through \(z_i,z_j\le3\). This part uses no
gap condition. The [selection at a cutvertex](critical_chart.md#selection-and-the-cutvertex-case)
gives the same charts, and the comparison on two
surplus-one arms has room because it omits the other
arm's interior. Thus one side has bare arms, say at
\(t\), and the other has two nonbare arms with marks
\(i,j\). The crossing upper bounds are at most
\(2\cdot3+4-1=9\).

Keep the core and the bare arms including \(t\).
This graph is 2-connected by the one-deletion property,
and only \(i,j,t\) can be bivalent, since each port
has at least two core incidences by the charts.
The longest \(i,t\) path has at most ten edges.
By the [one-spare theorem](spare.md) both the \(i,t\)
and \(j,t\) maxima have their immediate predecessors.
Prepend the same maximum arm as in a longest \(s,t\)
path to get \(b-1\), impossible.

## The budget and the first regions

We have a 2-connected core with two disjoint mark pairs
and an interior separating pair. Use the
[separator budget](gap_transport.md), replacing \(E\)
by \(\{0\}\cup\{3,4,\ldots\}\) throughout. The proof
uses only that all deficits belong to \(E\), the
monotonicity of the least allowed translate and the
corresponding extension and joining inequalities. Use
half weights. Thus a long length receives \(3/2\)
extra if its family contains either immediate predecessor
at distance one or two, and zero otherwise. Clean minima
are unchanged. The budget is four.

At either end without a rung the first step gives
**\(O>2\)**. Here are the details, using just the
local numeric bounds of the earlier arguments.

**Disjoint.** In the [nonbare comparison](gap_disjoint.md)
inequalities (1) still hold by extending whole families.
With two nonbare arms the new surplus sum \(S\ge2\)
gives \(\Psi\ge S+2\) and \(\Phi\ge S\). Equality
\(\Phi=S=2\) is impossible just as there. Both arm
surpluses must be one with no adjustment, and the
prescribed-input equality graphs give a predecessor in
every unrestricted crossing family. With just one
nonbare arm, \(\Psi>5\) and \(\Phi>4\) there use
only the ordinary lower bounds and still hold.

With two bare arms use [the two-gap proof](bare_two_gaps.md)
for \(\Phi>2\). Suppose \(\Psi\le3\). As in the bare
unrestricted proof, \(U_x+U_w\ge3Z-4\) for the two
exits, so \(Z\le7\) and \(U_x+U_w\le17\).
An ordinary maximum is at most eight. The one-spare
table applies to the prefix including \(s\). In either
seven-site row \(Z\le5\), since at most one distance
is three and none of the shortest paths uses the other
exit. Each adjusted maximum is \(6+3/2\), giving
\(\Psi\ge5\). In the eight-site rows \(Z\le6\)
and both values are \(7+3/2\), again impossible.

**Active.** Use the [active proof](fork_active.md)
with its ordinary symbols \(D,B,M,N,P\) local to that
interval. For two bare arms the exterior two-edge path
already gives \(O\ge5\) with ordinary maxima.
Otherwise the incoming ordinary \(H_0\ge-1\). With
hats for the present adjustment, we have
\[
 \widehat M+\widehat N\ge2D+6,\quad
 \widehat N+\widehat B\ge2D+4,\quad
 \max(M,\widehat N+P)\ge2D+4 .
\]

Indeed \(M,N\ge D+2\). If \(M+N<2D+6\),
the fan argument gives direct links and the one-spare
case, with a predecessor at both maxima.
The [strict comparison](strict_active.md) gives
\(N+B,N+P\ge2D+3\). At equality in either, the
[moving-path](fork_active.md#comparison-with-the-moving-paths)
or [suffix](fork_active.md#the-suffix-through-the-moving-input)
proof gives a predecessor at \(N\), or \(M\ge2D+7\)
in the latter case. This suffices for all three bounds.
Extending a fixed ordinary incoming clean path by each
interval family as in the
[output proof](fork_active.md#charging-the-output) gives
\(\Psi'\ge H_0+6,\ \Phi'\ge H_0+4\), hence \(O'>2\).

## The end steps

By the choice of \(X\), a smaller
block with the same degree, cycle and gap conditions is
therefore unavailable. The [extreme-rung proof](rung_two_gaps.md)
rules out either end starting with a rung, including the
possibility that both sides use the same region immediately
after a triangle. The first steps are thus distinct by the
interior pair. The two established bounds give
\(4\ge O_L+O_R>4\), proving the theorem.

In the genuine defect branch write \(g=d+2\) for the
shortest cycle through the defect. If the longest there has
length \(2g\), there must also be one of length
\(2g-1\) or \(2g-2\). At an edge of a cubic minimum
with shortest cycle \(g=d+1\), equality in the bound
\(2g+1\) for the longest through that edge forces a
cycle through it of length \(2g\) or \(2g-1\).
The alternatives need not include a dyadic length.
