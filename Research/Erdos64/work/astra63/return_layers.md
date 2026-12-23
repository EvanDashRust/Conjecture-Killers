# Counting the core when long returns are blocked

This finite reduction has a sequence formulation. It allows
arbitrary vertex degrees and does not bound the **mean** order
of the pieces attached to the core.

Let G be a finite simple dyadic-free graph, P a path on m vertices
between specified ends, longest among paths of its own parity
between those ends, \(A=V(P)\). Assume \(|G|<N\) for the
[one-defect minimum](terminal_comparison.md), infinity allowed.
Take \(X\subseteq V(G)-A,\ T\subseteq A\) with \(s=|X|=o(m)\)
and \(|T|=o(m)\) along a sequence with \(m\to\infty\). Include
in X all sites off P of degree below three, and in T all such
sites on P. For a fixed L≥2 suppose

> In G−X every return between distinct sites of P with interior
> nonempty and off P, and **at least one end** outside T, has
> length at most L.

Lengths count physical edges. The order condition is used only for
comparisons. One may equally assume the indicated comparisons
where they are used.

## The core and its private branches

Keep A and every component of \(G-A-X\) with a neighbor in
\(A-T\). Call this induced graph Q. Every site of Q outside T
retains all its incidences in G except possibly those to X. In
particular we retain all edges from kept off-path sites to T.

Let D be the induced subgraph of Q on A and all sites of returns
in Q. Every component W of Q−D has exactly one neighbor x in D.
Indeed every site of D off A has two disjoint arms apart from
their common start to distinct members of A. Consequently from
any two distinct sites of D we can link disjointly to A in D,
allowing trivial paths. After one deletion at least one site can
still reach A. Use Menger including end deletions, and trim at
first hits of A. Two different neighbors of W would thus give a
return through W. Every W reaches D by the choice of Q. Call x
the joint of W.

The piece on \(W\cup\{x\}\) satisfies both [private arm conditions](private_arms.md#the-pieces)
with S=X. All degrees in W are full counting edges to X. If
a nonempty subset of W missed X and had at most one outside
neighbor in the piece, restoring that neighbor if needed and
pruning it if a leaf would give a forbidden one-defect graph.
In particular W has a neighbor in X.

### Bounded simple paths off A in D

Every return in Q has length at most \(2L\). For a return between
two T sites, its interior lies in a component having a neighbor
of a site \(a\in A-T\). Approach from a through the component to
the first hit of the return's interior. Continue along the longer
side. This gives a return from a using at least half the old length.

We deduce a bound \(k=k(L)\) on the number of vertices of any
simple path in \(D-A\). In a component C of \(D-A\) every cycle
links disjointly to distinct sites of A by the same deletion test.
The longer cycle arc gives circumference at most \(4L\). Inside
any block the [elementary vine estimate](vine_triples.md#a-vine-and-the-path-intervals-it-omits)
bounds path length by \(16L^2\), also true of bridges.

Use the tree with a node for each vertex and each block of C,
including bridges, joined by membership. A vertex seeing A is a
contact, labeled by all its A neighbors. Two distinct labels occur
since every site is on a return. Two different contacts bearing
different labels have tree distance at most \(4L\). A path in C
between them extends to a return and gives a tree walk of twice
its length. Any two contacts are thus at tree distance at most
\(8L\), via a contact of a different label if necessary. The
minimal subtree joining the contacts contains every block node
in a multiblock component, since every end block has a contact
away from its joint or its interior could not occur on a return.
The block nodes visited by any simple path are consecutive on a
tree path. There are at most \(8L+1\) of them, also covering
the single-block and singleton cases. Hence we may take
\(k=1+(8L+1)16L^2\).

## Separating the long branches

For each x in D let \(w(x)\) be the maximum length of a simple
path in any of its pieces on \(W\cup\{x\}\), zero when there
is none. Such a path need not start at x.

For \(j\ge j_0\) with \(j_0\) a sufficiently large fixed integer,
write
\[
 B_j=\{x:w(x)>8\cdot4^j\},\qquad
 g(j)=2^{-2j/9}(1+j)^{17/3}.
\]
There is a set \(C_j\subseteq V(D)\), possibly meeting A, with
\[
 |C_j|=O(s+mg(j)),\qquad
 D-C_j\text{ has no path from A to }B_j.                      \tag{1}
\]
Use Menger with end deletions and trivial paths. For a disjoint
linkage trim each link to its last A site. Choose the witnessing
piece at its destination. These supports are disjoint since the
links are in D and the pieces are private outside D. Apply
[the arm estimate](private_arms.md) at \(R=2^j\). Its actual
destinations are in X **off** P even if \(C_j\) meets P.

Choose \(J\to\infty\) so slowly that
\((1+s)(1+J)^{k+3}=o(m)\). For \(j_0\le j\le J\) take
\[
 Z_j=\bigcup_{i=j}^J C_i,\qquad
 U_j=\{\text{sites reachable from }A-Z_j\text{ in }D-Z_j\}.
\]
The \(U_j\) are nested increasing, with \(w\le8\cdot4^j\) on
\(U_j\), and
\[
              |Z_j|\le C\big((1+J)s+m g(j)\big)               \tag{2}
\]
by exponential summability, increasing \(j_0\) if necessary.
In particular \(|Z_J|=o(m)\).

## Counting the layers

Take \(R_{j_0}=U_{j_0}-A\). For \(j>j_0\) count separately
the at most \(|Z_{j-1}|\) sites of \(U_j\cap Z_{j-1}\), and put
\[
              R_j=U_j-(U_{j-1}\cup Z_{j-1}).
\]
This is disjoint from A, since every A site missing \(Z_{j-1}\)
is in \(U_{j-1}\). Each \(R_j\) has all its outside neighbors
in D in \(Y_j=Z_{j-1}\) when \(j>j_0\), and in
\(Y_{j_0}=Z_{j_0}\cup A\) initially. Indeed \(U_j\) can see
outside itself only via \(Z_j\), and there is no edge between
the accessible and inaccessible sides of the preceding cut
away from \(Z_{j-1}\).

Use a depth-first forest on **just** \(D[R_j]\), of height
at most k in vertices. Peel by depth, moving the peeled sites into
a boundary set initially \(Y_j\cup X\). At every round each
remaining subtree forms a component off this boundary after
restoring to its sites **all** their private branches. Distinct
subtrees are separated since undirected depth-first search has
no edge between incomparable vertices. Detached branches at
already peeled sites are irrelevant. All sites in such a restored
component have degree at least three counting the boundary edges.
Any simple path there has length at most \(k+16\cdot4^j\). Only
the first and last private branches can be used since a branch
has just one joint.

With u current boundary sites the components therefore number at
most \(O_L((1+j)u)\). Apply [the boundary comparison](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order).
A double incidence gives price two, and otherwise identifying
the boundary neighbors to one fresh vertex forces a dyadic
through it. A single incidence could simply be omitted, giving
a one-defect graph. The comparison order is at most \(|G|\),
and coincident ends of an opened dyadic are impossible. At
each price, disjoint interiors give only \(O(u)\) paths by
physical lifting. There are \(O_L(1+j)\) prices by the simple
path bound.

At most one core site per current component is peeled in a round.
Thus
\[
                  |R_j|\le C_L(1+j)^k(|Y_j|+s).               \tag{3}
\]
The exponent k was fixed before j grew. By (2), the extra
sites counted separately and (3) give
\[
 |U_J|=O_L(m),\qquad
 \lim_{b\to\infty}\limsup
    \frac{|\{x\in U_J:w(x)>b\}|}{m}=0.                        \tag{4}
\]
Indeed the terms involving \((1+J)s\) sum to \(o(m)\), and
\(\sum_j(1+j)^k g(j-1)\) converges. For the tail bound discard
the first fixed number of layers whose w is bounded. This uses
no bound on the mean order or number of branches at a joint.

## What can be retained

The induced **bare** graph on \(U_J\) contains all but
\(o(m)\) sites of P, and has order \(O_L(m)\). Every site
reaches a surviving P site within k edges in this graph. This
follows by trimming the defining path to its first A hit, as
its vertices before the hit form a path in \(D-A\). A bare
site seeing something outside \(U_J\) in D sees \(Z_J\).

Record direct marks from edges to \(X\cup Z_J\) and, wherever
there is a private branch at a retained site, retain one such
branch W with all of its vertices, edges to its joint, and marks
for its X incidences. The branch has a mark. A single choice
suffices to supply one incidence at the joint. Before deletion
of \(Z_J\) each nonterminal core vertex had at least two neighbors
in D from its P section or a return. If needed, two edges into
\(Z_J\) must be counted separately until we exclude the rare
collisions. Ignore service at T and the two path ends.

The retained branch labels are tight in **order** under uniform
bare rooting. To see this, first bound w using (4). At each
joint with \(w\le b\), a duplicated X incidence on one W site
or a dyadic in the branch with its X ends folded gives a path
of power price at most \(b+2\) between distinct X sites.
Different joints give disjoint interiors. Thus this costs
\(O_b(s)=o(m)\) labels. Every other folded graph has at most
two sites of degree below three, and longest path at most
\(2b+2\). The [depth-first comparison](private_arms.md#tight-orders-and-a-stronger-conclusion-with-two-defects)
bounds its order by a constant depending on b. It uses only
small one-defect tests. Equivalently the comparison fits below
N since even the whole folded graph has at most \(|G|\) sites.

The reduction supplies a uniformly sampled bare graph of linear
order with tight finite decorations. It does not bound the total
order of the decorations. See [the stationary deduction](long_return_cut.md)
for the application to the deleted-root problem.
