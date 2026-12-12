# Packing bounded subgraphs with many independent cycles

Graphs here are finite, undirected and simple. Dyadic means
a physical simple cycle of length a power of two at least four.
The rank of a connected graph is its number of edges minus its
order plus one. As before \(N\) is the least order of a
nonempty dyadic-free graph with at most one degree-two vertex,
all others of degree at least three. Allow \(N=\infty\).

**Theorem.** For every positive integer \(r\) there exist
\(a>0\) and an integer \(b\) with the following property.
In a 2-connected dyadic-free graph \(G\) of order \(n>b\)
with at most \(an\) bivalents, at least one of these holds.

1. There are at least \(an\) pairwise **edge-disjoint**
   2-connected subgraphs of order at most \(b\) and rank
   exactly \(r\).
2. There are at least \(an\) pairwise **vertex-disjoint**
   2-connected subgraphs of rank below \(r\) and order
   at most \(2r-2\), each with precisely two contacts and
   all other vertices of degree at least three in the
   subgraph, each failing the test below. A contact has some incident edge of \(G\) outside
   the subgraph.

For the second alternative take the lengths of all simple
paths inside the subgraph between its contacts. With minimum
\(d\) and maximum \(M\), the test is
\[
                   M\ge 2d+2,\qquad
           \gcd\{\ell-d:\ell\text{ is a length}\}=1.        \tag{1}
\]
This statement uses the written physical expander theorem
through the bounded-degree result. By the
[two-link calculation](two_link_sites.md#the-density-bound-on-each-cycle),
which also uses the computer-assisted two-edge margin,
a witness to the second alternative implies \(N\le 2r-4\).
Thus for a graph attaining finite \(N\) sufficiently large
in terms of \(r\), the first alternative holds. Indeed it
is connected, and at a cut vertex take a component free
of bivalents. Restoring the cut vertex gives a smaller
obstruction if it has degree at least two there. If it has
degree one, use the component alone.

The new feature here is that no partition, girth, maximum
degree or specific rank pattern is assumed. The constants
depend on \(r\). This does not exclude an obstruction of
any specific order.

## Merging and then breaking up the large pieces

Negate the theorem and take a sequence with \(n\to\infty\),
\(o(n)\) bivalents, a set of \(o(n)\)
vertices hitting all witnesses of the type in alternative 2,
and a set of \(o(n)\)
edges hitting all 2-connected subgraphs of rank at least
\(r\) up to a size tending to infinity. Indeed at size bound
\(b=i\) take \(a=i^{-4}\) and use every edge in a maximal
edge packing, and every vertex in a maximal packing
of the second type. Use \(O(n)\) for the total physical degree by
[Liu and Montgomery](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf),
Theorem 1.1.

Delete the hitting edges. In what remains start with ordinary
edges and use the [incidence representation](bounded_edges.md)
with a star to all vertices of each 2-connected piece.
While the incidence graph has a simple cycle shorter than
\(t=t_i\to\infty\), merge all pieces and ordinary edges
participating in it into a single piece. Choose \(t\) so
slowly that \((2t)^{r+1}\le i\) eventually.

The union is 2-connected. It has a cyclic list of distinct
joints with consecutive joints joined by an ordinary edge
or by a piece. On deleting a vertex every old piece remains
connected, and the surviving listed joints remain connected
around the list, possibly with one joint lost. Every
surviving piece contains a surviving listed joint. The
two-joint case has at least one piece since there are no
parallel ordinary edges. Its union too has order at least
three. The new rank is at least one plus the sum of the
old ranks. Indeed adding edge and vertex counts in this
cyclic union saves at least one vertex per listed joint
compared to disjoint parts, counting an ordinary edge as
rank zero. Additional intersections only help.

Thus along each line of descent rank increases strictly at
a merge. Up to and including the first attainment of rank
at least \(r\), depth is at most \(r\), and each merge
combines at most \(t\) parts. Hence this first attainment
would be within the forbidden size bound. The process
terminates since every merge reduces the number of parts.
All pieces now have rank below \(r\), with incidence girth
at least \(t\).

Pass to a subsequence on which, for each fixed \(s\), total
order of pieces of order \(s\), divided by \(n\), tends to
\(p_s\). These numbers are summable since a piece has at
least as many edges as vertices. Put \(T_B=\sum_{s>B}p_s\).
There might be mass escaping to unbounded orders.

For a fixed integer \(A\ge3\), turn every piece of order
greater than \(A\) into an ordinary spanning tree by deleting
its remaining edges outside that tree. Denote the resulting
physical graph with this partition by \(J_A\). Include
the hitting edges when counting all deletions from \(G\)
to \(J_A\), say \(u_A\) in number. Then
\[
        \limsup_{i\to\infty} u_A/n
          \le r\sum_{s>A}p_s/s\le rT_A/A.                 \tag{2}
\]
Indeed each tree costs fewer than \(r\) edges, and pieces
larger than \(S\) number \(O(n/S)\) uniformly. A short
incidence cycle compresses back to a cyclically
nonbacktracking walk of at most twice its length by
replacing maximal tree runs by the two old spokes.
It cannot lie in a single tree. Thus the girth is at
least \(t/2\).

The physical deficiencies in \(J_A\) number at most
\(2u_A+o(n)\). At most \(2u_A\) pieces have fewer
than two contacts there. Indeed each such piece must
have a private vertex touched by a deletion, since
otherwise the original 2-connectivity and \(n>A\)
would give at least two contacts. Private vertices
belong to just one piece.

## Controlling high degrees without a uniform piece size

For each \(\eta>0\) we claim there is a fixed \(D_0\) with
\[
               \limsup_i n^{-1}
       \sum_{\deg_G(x)>D_0}\deg_G(x)\le\eta .             \tag{3}
\]
Simply using the bounded-piece result at \(A\) would ask
for an arbitrarily small error depending on \(A\) in (2).

Run [the blind-direction proof](bounded_edges.md#high-vertices-and-paths)
in \(J_A\) with \(b=A\). All parameters are fixed before
taking \(i\to\infty\), so girth suffices. Keep its notation
\(H=2^l,K,p,D,X,Z,F,m,q,\alpha\). Write \(U\) for the
excluded set called \(B\) there, and \(f\) for the sum of
the numbers of physical deficiencies and pieces with fewer
than two contacts. Then
\[
 \begin{split}
   \sum_{z\in Z}\deg_{J_A}(z)&\le O_{A,K}(n/p)+2f,\\
   |U|+d_F(U)&\le O_{A,K}(n/p)+O(A f).
 \end{split}
\]
Use actual degrees on \(Z\) in place of \(D|Z|\) when
charging ordinary edges to hubs, since deficient vertices
have degree at most two. Each affected original piece
contributes at most \(O(A)\) centers and total star degree
by the block forest, with an absolute constant. Each
deficient joint affects at most two original pieces.
If \(m=0\) all surviving joints and centers would be
excluded. The excluded centers arise from at most
\(O_{A,K}(n/p)+O(f)\) affected originals and even counting
all their deleted private vertices costs
\(O_{A,K}(n/p)+O(Af)\). This is impossible for the choices
below.

Fix also \(3\le B\le A\). Call stars small if the original
piece has order at most \(B\), medium otherwise. Total
medium star degree even before deletions of hubs and private
joints is \(O((T_B+o_i(1))n)\) by summing original orders
from \(B+1\) to \(A\). The physical edges of medium
originals have the same bound with constant depending on
\(r\) by the rank bound. Charge directly all hub incidences
inside medium originals, and all ordinary hub edges
recorded at a medium star via a deleted low joint off
\(Z\), at most one per such joint.

Use [the mark count](bounded_edges.md#counting-the-marks).
Small marked stars outside \(U\) number at most
\(2m\alpha\), and small stars cost \(O(B)\) per mark or
excluded center. For marked joints still use the event
of **no star** in the window. At a visit to a small star
the blind departure probability used in that proof is
at least \(1/B\), giving the old estimate with \(B\)
in place of \(b\). Count all visits to medium stars in
the window directly by stationarity. After multiplication
by \(2m\) these cost at most \(O(H(T_B+o_i(1))n)\),
with no factor \(B\). Each marked joint off \(U\) costs
only one ordinary hub edge.

Combining, the limsup of total physical degree of hubs in
\(J_A\), divided by \(n\), is at most
\[
 O_r\big(2^{-l/2}+H T_B+BH^2/K\big)
       +O_{r,B,H,K}(T_A)+ O_{A,K,H}(1/p).
\]
Here \(m=O(n)\), \(2m q=d_F(U)\) and \(Af/n\) has
limsup at most \(4rT_A\). Take \(l\), then \(B\), then
\(K\), then \(A\), then \(p\) large in that order. Since
\(D\le2^{p+1}\), take \(D_0=2^{p+2}\). On restoring the
deleted edges a vertex above \(D_0\) that was not a hub
has final degree at most twice its restored incidence
count. Thus at most \(4u_A\) extra total degree needs to
be paid. This proves (3).

## Branching and physical parity

Count incidence vertices of degree at least three in
\(J_A\) after discarding private joints. Let their number
be \(v_A\). We prove
\[
              \liminf_{A\to\infty}\liminf_{i\to\infty}
                             v_A/n>0 .                    \tag{4}
\]
Otherwise take \(A\to\infty\) and a diagonal subsequence
with \(v_A=o(n)\), \(u_A=o(n)\), and the sum over \(s\le A\)
of the absolute errors in the normalized size counts
from \(p_s\) tending to zero. This is possible by (2)
and convergence for each fixed finite list of sizes.
Thus any \(o(n)\) retained pieces have total order \(o(n)\)
by summability, and total edge count \(o(n)\) by rank.
By (3) any \(o(n)\) joints have total physical degree
\(o(n)\).

Call a retained piece good if it has precisely two contacts
in \(J_A\) and every private joint has degree at least three
and is untouched by deletions. Also require
the entire piece to miss the vertex hitting set for
alternative 2. There are only \(o(n)\)
other pieces. Indeed a center either branches, has fewer
than two contacts, or has a private joint witnessing the
exception, or the piece uses one of the \(o(n)\) edges
incident with the vertex hitting set. A good piece has
at most \(2r-2\) vertices by
summing degrees minus two in it. Its contacts are still
exactly the same in \(G\). Thus (1) holds on every good
piece eventually.

Write \(h\) for the number of good pieces and \(e\) for
the number of ordinary edges of \(J_A\). We have
\[
               e\le h+o(n),\qquad h=\Omega(n).
\]
Except at branching joints and physically deficient joints,
each endpoint of an ordinary edge has exactly one ordinary
incidence and is a contact of some piece. Exceptional joints
cost \(o(n)\) incidences, and bad pieces have total order
\(o(n)\), proving the first bound by counting endpoints.
The second follows since \(G\) has at least \(n\) edges,
and only \(o(n)\) lie neither in good pieces nor among
the ordinary edges. Thus the number \(w\) of all edges
of \(G\) outside good pieces is at most \(h+o(n)\).

Consider a physical simple cycle in \(G\) not contained
in one good piece. Let \(j\) be the number of good pieces
whose edges it uses, \(z\) its number of outside edges.
Each used good piece supplies one contact-to-contact
path, since the two contacts are the only ways in and
out and the cycle is simple. Vary all those paths
independently. The lifted cycles remain simple since
the interiors are private, the contact vertices stay
fixed and all pieces are edge-disjoint. With \(L=\max(3,2r)\)
we obtain
\[
                        z\ge 2j-4L^3.
\]
Indeed this is trivial for \(j<2L^2\). Otherwise the
maximum length minus twice the minimum is at least
\(2j-z\) by (1), and the
[interval lemma](menu_switches.md#an-interval-from-independently-varied-turns)
gives an interval with total end loss at most \(2L^3\).
If \(2j-z\ge4L^3\) that interval would contain a power
of two at least four.

Unless the cycle uses a deleted edge, in fact \(z\ge3j/2\)
eventually. For \(j>0\) compress maximal runs in each
piece into two spokes. The result is cyclically
nonbacktracking since endpoints of a run are distinct
and consecutive runs have different parts. Its length
is at most \(2(j+z)\) and at least \(t/2\). Hence
\(z<3j/2\) would force \(j\to\infty\), contradicting
the previous inequality.

Now choose a uniform random even edge set in the **original**
graph \(G\). Decompose into edge-disjoint simple cycles,
ignoring cycles internal to one good piece. The sum of
the \(z\)'s counts all selected outside edges. At most
\(u_A\) cycles use a deletion, so
\[
               \sum z\ge (3/2)\sum j-4L^3 u_A .
\]
Each edge is selected with probability one half by toggling
a cycle through it. Also at one chosen contact of each
good piece the parity of the selected edges of that piece
there is uniform. Indeed an edge inside and one outside
at that contact lie on a common cycle since deleting the
contact leaves \(G\) connected. Toggle that cycle. Odd
parity forces a traversal of the piece in any decomposition,
as internal cycles contribute even parity. Hence
\[
             w/2\ge 3h/4-4L^3 u_A,
\]
contradicting \(w\le h+o(n)\). This proves (4).

## Conclusion

Choose \(\rho>0\) so for all sufficiently large fixed
\(A\) and then all sufficiently large \(i\) we have
\(v_A\ge2\rho n\). Take the tolerance \(\delta=\rho\gamma/8\)
from the [bounded-degree finish](bounded_edge_finish.md),
independent of both \(A\) and the degree bound. Choose
\(A\) fixed so large that the number of physical
deficiencies and pieces with fewer than two contacts
together is at most \(\delta n/2\) eventually, by (2).
By (3) we can delete all ordinary edges and whole pieces
of \(J_A\) touching vertices above a fixed physical degree
bound with arbitrarily small linear loss in incidence
edges and affected physical vertices, now that \(A\) is
fixed. Keep all physical vertices. As in the
[restoration count](bounded_edges.md#applying-the-bounded-degree-result),
each newly private joint costs just one more contact.
Leave at least \(\rho n\) branching vertices and at most
\(\delta n\) exceptions of each kind. Girth still tends
to infinity, so the bounded-degree finish gives a dyadic,
the final contradiction.

One can require rank exactly \(r\) in alternative 1 by
starting with any cycle of each witness and adding open
ears until the desired rank is reached. A remaining edge
between present vertices is an ear, and any outside
component attaches at two distinct vertices by
2-connectivity. Each ear increases rank by one and
preserves 2-connectivity.
