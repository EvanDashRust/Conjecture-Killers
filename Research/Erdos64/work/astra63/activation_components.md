# A positive density of very wide links is impossible at bounded degree

Use the marked hypotheses of [wide exterior](wide_exterior.md#a-sparse-damage-version). Let $G$ be 2-connected and simple on $n$ sites, with maximum degree at most $D$, $z$ marked sites and $m$ links $F$. Keep the independent circuit tests, all unit-component comparisons, and the marked cut condition of that result. For every fixed $D\ge3$ and $\epsilon>0$ there is a finite $W_0(D,\epsilon)$ such that
\[
             W:=\min_{e\in F}(u_e-\ell_e)\ge W_0(D,\epsilon)
       \quad\Longrightarrow\quad m\le\epsilon n+2384z .
\]
In particular a sequence with $W\to\infty$ and $z=o(n)$ has $m=o(n)$. Here $n$ counts the **unit remainder and the outside anchors**, after the chosen slots are represented by single links. If all nonbare slots are chosen in a bounded-degree skeleton, this is its logical order. No proportional excess over doubling is needed.

## Activating short cycles

For integer $t\ge3$ let $M_t$ consist of the links and all edges on a simple cycle of at most $t$ edges that uses a link. Lengths for this definition count each link just once. Each edge in $M_t$ has a patch, either the edge itself if a link, or one such cycle containing it.

Here is a projection bound. Use pairwise disjoint connected sets of radius at most $R$ in their own subgraphs of $G$, and form a simple graph on these sets by specifying one actual $M_t$ edge for each chosen adjacency. If
\[
                            W\ge10(t+4R),
\]
the projection has at most $K(D,t)$ times as many edges as vertices, with **no $R$ in $K$**.

To prove this, at most $N=D\sum_{i=0}^t D^i$ chosen patches can contain any one site, since their distinct specified edges are within distance $t$ of it. Thin to pairwise vertex-disjoint patches, keeping at least $1/(tN)$ of the edges greedily. Now retain projection vertices independently with probability $1/2$. Keep an edge when its two endpoint sets survive and no other set meeting its patch survives. Some choice retains at least $2^{-t}$ of the thinned edges. Keep a bipartite subgraph with at least half of those.

Take $K(D,t)=2^{t+1}tN K_{10}$, where more than $K_{10}$ times as many edges as vertices force a balanced subdivision of a ten-clique as in [the arbitrary-degree count](arbitrary_bare_loss.md). A violation would give that subdivision in the last projection. Keep four of the ten vertices and use a different one of the remaining six to join each pair via two subdivision branches. This gives a four-clique subdivision with $p\ge4$ projected edges per branch, since the common length for a ten-clique in a bipartite graph is even.

For each internal vertex of the subdivision, inside its set choose a shortest path between its two designated patches, of length at most $2R$. Its open interior misses both, and the set misses every other patch used in the subdivision. On an edge between two such vertices, the two chosen contacts in its patch are distinct. Traverse that patch between the contacts, choosing a path containing a link. This is possible on the cycle, or immediate for a patch consisting of one link. For an edge incident to a branch vertex, travel from the internal contact only to first arrival in the branch set, with no demand for a link. In the branch set use a radius-$R$ tree and its median of the three arrival sites. This yields a genuine subdivision. The trimming at the branch ends and the short connecting paths at the other sets avoid interference even when a patch meets its own two sets many times.

Each lifted branch uses at least $p-2\ge p/2$ links and at most $pt+2R(p+1)\le p(t+4R)$ edges of all kinds. Put $B=p(t+4R)$. Each signed cost is at most $B$. A triangle containing the branch uses at most $3B$ unit edges, so its total link excess is at most $3B$ by the independent circuit test. Thus the branch has lower price at least $pW/2-3B\ge2B$. The [seven-interval contradiction](disjoint_rails_loss.md#seven-intervals) proves the projection bound.

## A gap between successive levels

Fix $0<\alpha<1/10$ so that $15000\alpha\le\epsilon$. We will arrange finite thresholds
\[
                            t<t',\qquad 1\le s<S
\]
with the following properties.

* Deleting $M_{t'}\setminus M_t$ costs at most $\alpha n$ edges. Keep $M_t$ as the active edges. The untouched inactive edges $B_0=E(G)\setminus M_{t'}$ are unit edges.
* In the spanning graph on $B_0$, deleting all edges of components with orders strictly between $s,S$ costs at most $\alpha n$ edges. Call the components with at least $S$ sites large. Every other surviving component has at most $s$ sites and is called small, including isolated sites.

A simple cycle using an active and an untouched inactive edge cannot have at most $t'-t$ edges. Otherwise if its active edge is a link we are done directly, and if not, take the union with its patch cycle. The union is 2-connected since the cycles share an edge. A cycle through the untouched inactive edge and the designated patch link has length at most $t'$, a contradiction.

## Bounded pieces and large inactive components

Temporarily omit the edges of all large components while retaining their vertices. Contract each small component to a site. The remaining intersite edges are active, with multiplicity. This quotient has maximum degree at most $Ds$. Every simple depth-$r$ minor in it can be lifted to the projection bound above with radius at most $(r+1)s$ in $G$. Along a tree path of at most $r$ steps, each visited small component needs at most $s-1$ internal edges. Consequently, for fixed $D,t,s,\alpha$, [weighted shallow deletion](shallow_deletion.md) at density $K(D,t)$ and loss $2\alpha/D$ deletes at most $\alpha n$ active edges to yield bounded tree-depth $d$, as soon as $W\ge10(t+4(r+1)s)$ for the depth required there. Weight each adjacency by multiplicity and retain loops.

Every remaining quotient component has order at most $\sum_{i=0}^{2^d}(Ds)^i$ by the path bound and degree. Undo the small contractions. The current pieces therefore have order at most
\[
                              H=s\sum_{i=0}^{2^d}(Ds)^i,
\]
which does not depend on $S,t'$. A contact of a piece is one of its vertices in a large inactive component.

First count pieces with at least two distinct contacts. In each take a shortest path between two different contacts, so its interior misses every large component. It contains an active edge since no small-component edge is incident to a contact. Partition each large component into disjoint connected sets, each containing at least $S$ sites and having internal radius at most $2S$. For example choose maximal centers pairwise at distance greater than $2S$ and assign each site to a closest center, breaking ties by a fixed order. The radius-$S$ balls are included in their respective sets, proving the count, and a shortest path to the chosen center remains assigned to it.

Each selected contact path joins two such sets. A loop would give a short mixed cycle by a path of at most $4S$ inside one set. Two paths between the same pair of sets also give a short mixed cycle, using at most $8S$ inactive edges to close between distinct contacts and at most $2H$ path edges. Thus neither occurs provided
\[
                                t'-t\ge8S+2H .
\]
The contact paths from different pieces are vertex-disjoint. Retain one active edge on each path and append the two tails to the respective endpoint sets. These enlargements are disjoint, connected and of radius at most $2S+H$. The projection bound with $W\ge10(t+4(2S+H))$ now gives at most $K(D,t)n/S$ pieces with at least two contacts. In total they contain at most $DHK(D,t)n/S$ links, at most $\alpha n$ by taking $S>DHK(D,t)/\alpha$.

For the other pieces use as marks the original marked sites and all endpoints of the three paid deletions, at most $z+6\alpha n$ in total. In a piece with a single contact, mark that contact as well. If such a piece with links had none of the first marks, it would be separated from the rest at that contact alone. This contradicts 2-connectivity since the large component has order at least $S>H$ and a piece with a link has at least two sites. Thus at most $2(z+6\alpha n)$ marks are used on the pieces in this count which have links.

All lost incidences are covered. A shore unmarked in the piece retains its original cut and cannot violate the marked cut property. Every remaining light component is a subgraph of an original light component. Apply the [damaged width theorem](wide_exterior.md#a-sparse-damage-version) in each of these bounded pieces for $W\ge CH$ with C from that theorem. They have at most $2384(z+6\alpha n)$ links together. Only the final paid deletion can have deleted a link. Adding its cost and the earlier many-contact count gives
\[
                          m\le2384z+14306\alpha n ,
\]
as asserted.

## Order of the constants

For fixed $t,s$, compute the required shallow depth, the tree-depth and $H$, then choose $S=S(t,s)>s$ meeting the last size requirement. Starting at $s=1$ iterate $s\mapsto S(t,s)$ more than $D/(2\alpha)$ times. For each candidate pair we have finite $H,S$ before choosing $t'$. Choose $t'=t'(t)$ to cover the maximum required gap $8S+2H$ among this finite list.

Starting at $t=3$ iterate $t\mapsto t'(t)$ more than $D/(2\alpha)$ times. The active edge sets are nested and the graph has at most $Dn/2$ edges. Thus some gap meets the first deletion budget. On its inactive graph the candidate component size bands are disjoint, so some band meets the second budget. Take $W_0$ to dominate all the width bounds for all pairs in the finite construction. This separates the choice of both gaps from the constant tested on the input graph.
