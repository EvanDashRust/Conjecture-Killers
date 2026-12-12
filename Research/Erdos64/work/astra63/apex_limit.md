# A local limit after deleting a small set of vertices

All graphs are simple and undirected. Dyadic lengths are powers
of two at least four, and paths and cycles are simple. The rank
of a finite connected graph is its size minus its order plus
one. A block below means a maximal 2-connected subgraph on
at least three vertices. We represent bridges by ordinary
edges.

## Hypotheses and conclusion

Fix a positive integer \(r\). Let \(G_i\) be 2-connected
dyadic-free graphs on \(n_i\to\infty\) vertices with
\(o(n_i)\) vertices of degree below three. Let
\(|X_i|=o(n_i)\). For each fixed \(s\), suppose eventually
\(X_i\) hits all 2-connected subgraphs of rank \(r\) and
order at most \(s\). Suppose also, passing to a subsequence
if necessary, that
\[
                \sum_{x\in X_i}\deg_{G_i}x\ge \beta n_i
                  \quad\text{for some }\beta>0.             \tag{1}
\]

Enlarge \(X_i\) to a hub set \(Y_i\) of order \(o(n_i)\)
by including all vertices above a slowly growing degree
threshold. In \(F_i=G_i-Y_i\) mark the neighbors of hubs.
The construction below gives a locally finite unimodular
random rooted physical graph \((F,o)\), a subsequential
local weak limit from uniform vertices of \(F_i\). Almost
surely, throughout the component of the root,

* every vertex has at most one mark and degree at least
  three counting its mark as one extra edge,
* \(F\) and the graph obtained by joining all marks to one
  fresh apex have no dyadic cycle,
* all blocks are finite of rank below \(r\).

Moreover \(\mathbb E\deg_F(o)<\infty\) and the root has a
mark with probability at least \(\beta\). The apex only
encodes the forbidden path lengths. It is not included
in the rooted graph.

**Additional local comparison assumption.** In the argument
for infinitude, the core and the power costs below we assume
that the following bounded comparisons, whenever they have
minimum degree at least two and at most one bivalent, must
contain a dyadic cycle. Use a finite connected physical
subgraph \(S\) of \(F\), either a whole component or with
only one possible contact \(u\) to its exterior. Use \(S\)
itself, or join the marks (omitting \(u\) in the contact
case) to a fresh apex, or join those marks directly to
\(u\) when these edges are new. In the first two cases
allow deleting \(u\) if it is a leaf. It suffices to make
this assumption almost surely for each fixed order bound
on \(S\), using induced \(S\) only.

The definition of the [one-defect minimum](terminal_comparison.md)
\(N\) justifies each comparison of order below \(N\).
At finite \(N\) **the assumption above is additional** for
larger comparisons. Equivalently for this proof, on the
finite sequence one may assume for each fixed bound that
the fraction of vertices lying in a fragment giving a
dyadic-free comparison of the indicated kind tends to zero.
These bounded witnesses are visible in finite balls. If
the assumption fails in the limit, a fixed bounded witness
occurs with positive rooted probability, using mass transport
to see it at the root if necessary.

Under this assumption the incidence tree of \(F\) has
a nonempty infinite core of vertices on double rays. We
obtain a stationary reversible nonbacktracking walk law
on this core with positive probability of a mark at the
current vertex or projecting there from a finite attached
branch. All decorations, including the actual finite pieces
and attached branches, are retained. This does not assert
that a mark must lie directly on the core, or that the law
is ergodic.

## Choosing the thresholds

By [Liu and Montgomery, Theorem 1.1, as used in hub packing](hub_links.md)
there is an absolute constant \(C\) such that every
dyadic-free finite graph, including every subgraph here,
has total degree at most \(C\) times its order. Indeed the
interval of even cycle lengths at sufficiently high average
degree contains a dyadic.

Write \(p_{i,d}\) for the proportion of vertices of \(G_i\)
of degree \(d\). Pass to a subsequence with \(p_{i,d}\to p_d\)
for every \(d\). Then \(\sum d p_d\le C\). Choose integers
\(T_i\to\infty\) so slowly that
\[
           \sum_{d\le T_i}d|p_{i,d}-p_d|\longrightarrow0 .
\]
Set \(Y_i=X_i\cup\{v:\deg_{G_i}v>T_i\}\). Its size is
\(o(n_i)\). The original degrees on vertices of \(F_i\)
are uniformly integrable under uniform rooting there, since
for each \(L\) the normalized total above \(L\) has limsup
at most \(\sum_{d>L}d p_d\). In particular the degrees
in \(F_i\) have the same uniform integrability property.

A useful consequence is that any \(o(n_i)\) vertices of
\(F_i\) have \(o(n_i)\) total degree there, by truncating at
a fixed \(L\) and then letting \(L\) grow. Their neighborhood
of any fixed radius still has order \(o(n_i)\), by iteration.

## Marks and path packing

For each fixed power of two \(d\ge2\), take a maximal
family of length-\(d\) paths between distinct hubs, internally
in \(F_i\), with disjoint interiors. Hub ends can be reused.
Two paths between the same pair would give a cycle of length
\(2d\). The resulting simple graph on the hubs is dyadic-free
because a cycle lifts to a simple cycle with its length
multiplied by \(d\). Thus the union \(B_{i,d}\) of the interiors
has order at most \((d-1)C|Y_i|/2=o(n_i)\).

Every vertex of \(F_i\) with at least two hub incidences
belongs to \(B_{i,2}\). Give a single Boolean mark to each
vertex with any hub incidence. There is no loss of positive
density from counting a vertex just once. Indeed \(G_i\)
induced on \(Y_i\cup B_{i,2}\) has \(o(n_i)\) edges by the
same absolute bound. In (1) the contributions from edges
internal to \(Y_i\) and those to \(B_{i,2}\) are therefore
\(o(n_i)\). This leaves at least \(\beta n_i-o(n_i)\)
distinct marked vertices.

If a path of length \(d-2>0\) between distinct marks avoids
\(B_{i,d}\), extend it by one hub edge at each end.
Different hubs contradict maximality of the packing.
Coincident hubs give a physical dyadic cycle. Thus no such
path occurs away from \(B_{i,d}\). These tests are applied
at each fixed length separately.

## Uniform rooting

Root \(F_i\) at a uniform vertex and retain its marked
component. Its ball laws are tight at every fixed radius.
For detail, for an arbitrary set of relative size \(x\),
the relative size of its closed neighborhood is at most
\[
             (L+1)x+
        |V(F_i)|^{-1}\sum_{\deg_{F_i}v>L}\deg_{F_i}v .
\]
Consequently this neighborhood proportion tends to zero
uniformly as \(x\downarrow0\), by uniform integrability.
Iterate at a fixed radius and apply to the set above a
degree cutoff tending to infinity. With arbitrarily high
probability all degrees in the ball are bounded by a fixed
constant, allowing only finitely many marked ball types.

Diagonal extraction and consistency of the limiting ball
laws give the locally finite connected rooted limit \(F\).
For each nonnegative measurable isomorphism-invariant
transport \(f\) on graphs with two distinguished vertices,
the uniform root law satisfies in the limit
\[
 \mathbb E\sum_x f(F,o,x)=\mathbb E\sum_x f(F,x,o).          \tag{2}
\]
Indeed this holds in the finite graphs by double counting.
Pass first for bounded local tests supported on pairs within
fixed distance \(k\), requiring that both radius-\(k\) balls
have size at most a fixed cutoff, so both sums are bounded
local observables. A monotone class argument gives equality
of the two finite measures on this restricted pair space.
Then increase the cutoffs and \(k\). This is unimodularity.

Uniform integrability gives finite expected degree, and the
mark probability bound passes directly. Almost surely every
fixed-radius ball avoids the effects of multiple hub edges,
the initially deficient vertices, and the interiors of each
fixed packing, by the neighborhood bound. More precisely
the probabilities of the corresponding local violations
tend to zero. Taking countably many radii and lengths gives
the degree and apex constraints throughout the limit. The
ordinary cycle exclusion passes directly. No finite
2-connected graph of rank at least \(r\) occurs, since
it contains a 2-connected subgraph of rank exactly \(r\)
by starting with a cycle and adding ears one at a time.
An as yet unused edge on the current vertices is an ear,
and each remaining outside component has at least two
distinct neighbors on the current subgraph.

## Passing to the incidence tree

Maximal 2-connected subgraphs of \(F\) are finite. In
fact an infinite 2-connected subgraph would also permit
\(r\) to be reached by the same ear construction, using
finite paths within the outside components. A cycle can
be extended to a maximal finite block since any strict
2-connected enlargement increases rank. Two blocks sharing
at least two vertices have 2-connected union and therefore
coincide. Edges not in these blocks are bridges.

Let \(T\) have all physical vertices of \(F\), the ordinary
bridge edges, and a new center joined to all corners of
each block. Decorate each center with the actual block
on its neighbors. This construction is measurable and
equivariant. For instance membership in a finite 2-connected
subgraph and existence of any larger such subgraph are
countable searches on finite balls. We form blocks in the
limit itself. A long cycle in a finite approximant need
not survive as a block.

The locally finite graph \(T\) is connected and acyclic.
An incidence cycle cannot use a bridge, since the rest
would give a bypass. A cycle of stars would make the union
of its blocks 2-connected. After one deletion the remaining
listed joints stay connected around the cycle with at most
one joint missing, and every participating block stays
connected to them. This contradicts maximality.

We describe the root change explicitly. For \(x\in T\)
put weight \(p(x,v)\) on the physical vertices \(v\),
concentrated at \(x\) if physical and uniform on its
corners if a center. Thus \(\sum_v p(x,v)=1\).
Define
\[
 \mathbb E_T a(T,o_T)
   = Z^{-1}\mathbb E\sum_{x\in T}p(x,o)a(T,x),\qquad
 Z=\mathbb E\sum_x p(x,o).
\]
Here \(1\le Z\le1+\mathbb E\deg_F(o)<\infty\).
This law is unimodular. For a transport \(f\) on \(T\)
apply (2) between physical \(u,v\) to
\(\sum_{x,y}p(x,u)p(y,v)f(T,x,y)\).
We have \(\mathbb E_T\deg_T(o_T)<\infty\), since a center
of order \(s\) contributes \(s/s=1\) per corner before
normalization and each corner belongs to at most its
physical degree many blocks. Marks occupy physical nodes
with probability at least \(\beta/Z\).

## Finite sides and the number of ends

From now on use the additional comparison assumption.
A finite component of \(F\) is impossible. With zero or
one mark it already has at most one bivalent and no smaller
degree. With two or more marks adjoin the apex, giving the
same degree condition. Both possibilities are dyadic-free.

Let \(S\) be a nontrivial finite connected induced subgraph
with only one possible external contact \(u\). Then
\[
             1\le |(V(S)-\{u\})\cap M|\le2 ,                \tag{3}
\]
where \(M\) is the mark set. With no interior mark use
\(S\) itself. With at least three, attach the fresh apex
to all the interior marks. In both cases every vertex
other than \(u\) has degree at least three. If \(u\)
is a leaf, remove it, leaving just its neighbor possibly
bivalent. These are forbidden comparisons.

Almost surely \(T\) has at least two ends. Otherwise, in
an infinite one-ended \(T\), follow a ray to its unique
end. At successive physical joints \(u\) far out on this
ray take the joint and all components of \(T-u\) except
the one containing the forward tail. Those other components
are finite by local finiteness and uniqueness of the end.
Their physical vertices with \(u\) form a finite connected
induced side as in (3). Indeed each block on this side is
included whole and only \(u\) can have neighbors outside.
The interiors of these sides eventually cover any given
finite set of physical vertices. Thus (3) would leave
a nonempty set of at most two marks in the entire infinite
tree. This has probability zero by unimodularity. On that
event each vertex can send one unit uniformly to the marks.
Expected outflow would be positive and finite if the event
had positive probability, while inflow at the root is
either zero or infinite.

## Stationarity on the core with all attachments

Let \(K\subseteq T\) be the union of all double rays. It
is an infinite connected subtree of minimum degree two.
Equivalently a vertex belongs to \(K\) when at least two
components after its deletion are infinite. The path
joining two such vertices also has this property. Every
component outside \(K\) attaches by a unique edge and is
finite, since an infinite one would give a ray extending
the core into that component. Denote nearest projection to
\(K\) by \(\pi\), and keep the full attached components as
decorations. Thus \(m(x)=|\{y\in M:\pi(y)=x\}|\) is finite
at every \(x\in K\). Put \(m(x)=0\) off \(K\).

Mass transport, sending each mark to its projection, gives
\[
             \mathbb E_T m(o_T)
               =\Pr_T(o_T\in M)\ge\beta/Z>0 .               \tag{4}
\]
In particular the core has positive root probability. Write
\(d_K=0\) off \(K\) and use its ordinary degrees on \(K\).
Then \(0<\lambda=\mathbb E_T d_K(o_T)<\infty\). Root at a
directed core edge by the law
\[
 \mathbb E_{\to} f(T,V_0,V_1)
    =\lambda^{-1}\mathbb E_T
                \sum_{y:\,o_Ty\in E(K)} f(T,o_T,y).
\]
It is symmetric under swapping the ends by (2) in the tree
law. Given the current directed edge, continue uniformly
on the other core edges at the arrival vertex. This preserves
the law. Indeed swapping the ends first, the incoming
neighbor at the current root is uniform on its core
neighbors, and averaging over it gives the same uniform
outgoing distribution. The resulting two-sided stationary
walk has reversible windows, since either direction uses
the same factors \(1/(d_K-1)\) at internal vertices.
It is a double ray, with all physical block and branch
decorations available at every time. By (4)
\[
          \Pr_{\to}(m(V_0)>0)>0.
\]
This is a positive stationary probability, with no
finiteness claim for the mean of \(m\) after degree bias.

## Power costs at the actual physical joints

For clarity, a projected mark at a center can be based at
a corner of the block outside the core. For a physical
core vertex \(u\), take \(S_u\) consisting of \(u\) and
the physical vertices of all finite components attached
there off \(K\). For a core center and an off-core corner
\(u\) of its block, take \(S_u\) to be the physical
vertices on the \(u\) side of the incidence edge from the
center. These finite groups partition the physical vertices.
In the second case the original block at the center meets
the group in \(u\) only. The induced subgraphs are connected
and all exterior contacts are at \(u\).

Whenever such a group contains a mark there is an arm
from \(u\) to the apex, internally within the group,
of cost a positive power of two, allowing one or two.
Indeed a mark at \(u\) or an adjacent mark gives these
short costs. Otherwise join \(u\) directly to all marks
of the group as in the [joint fusion argument](apex_line.md#fusing-onto-the-joint).
This gives a simple graph with degree at least two at \(u\)
and at least three elsewhere. A forced dyadic cycle uses
a new edge. Two new edges would give a path between marks
forbidden by the apex constraint. One gives the desired
arm by replacing that edge by the mark edge to the apex.
The cost is at most \(|V(S_u)|\).

Different groups supply arms with disjoint physical supports.
Any physical route between their base vertices using only
core bridges and core blocks and meeting the two groups
only at their bases cannot have length which, together
with the two arm costs, is dyadic. This follows by simple
concatenation through the apex. The comparison does not
assign a length to a formal star spoke. A transit through
a center still has to use an actual path in its block.

In particular a physical core vertex of core degree two
with both incidences ordinary has an arm. A nontrivial
group has an interior mark by (3), and in a singleton group
the degree condition forces the vertex itself to be marked.
The same argument gives an arm at every bivalent corner
of a core block which is outside \(K\). In a block \(P\)
of rank \(j<r\), at most \(2j-2\) corners are not bivalent
by summing degree minus two. Hence if its center is \(c\),
at least
\[
                 |V(P)|-d_K(c)-(2j-2)
\]
distinct off-core corners carry arms. Each such group
contributes at least one mark to \(m(c)\).
