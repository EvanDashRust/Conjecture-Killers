# Dyadic terminal costs along an ordinary walk

A dyadic cycle or forbidden arm sum has length a power of two
at least four. An individual arm cost can be **any** positive
power of two, including one and two. Paths and cycles are simple
and all physical lengths count edges.

There are two ingredients. First, a bounded branch touching
the rest only at one joint and at a collection of hubs can
give a single dyadic cost from the joint. Second, a stationary
walk on ordinary edges cannot see many such joints if pairs
of arms cannot close at a dyadic length. Coincident hub ends
are allowed throughout.

## Fusing onto the joint

Use the [one-defect minimum](terminal_comparison.md), denoted
by \(N\) with infinity allowed. Let \(G\) be dyadic-free, let
\(X\) be a set of hubs and let \(S\) be a connected physical
subgraph disjoint from \(X\), with a joint \(u\in V(S)\).
Specify a nonempty family of edges \(y_ih_i\), with
\(y_i\in V(S)\) all distinct and \(h_i\in X\), allowing
repetitions among the \(h_i\). Suppose

* \(|V(S)|<N\),
* every vertex of \(S\) except possibly \(u\) has degree
  at least three counting edges of \(S\) and the specified
  edges,
* no two specified edges to **different** hubs extend a
  path of \(S\) between their low ends to a dyadic path.

Then there is a path from \(u\) to one of the hubs through
\(S\) and a specified edge, with cost a power of two at most
\(|V(S)|\). For \(y_i=u\) take cost one. For an existing
edge \(uy_i\) in \(S\) take cost two. Otherwise add all
edges \(uy_i\) to \(S\). The graph is simple, with degree
at least two at \(u\) and at least three elsewhere. A forced
dyadic cycle uses one or two added edges. Two would open
to a forbidden hub path, or a physical dyadic cycle if the
hubs coincide. One gives the claimed arm by replacing the
added edge by the actual hub edge.

The path exclusion used here follows, for instance, by keeping
\(V(S)\) outside a maximal packing's covered interiors for
each relevant power length between distinct hubs. All
lengths to check are at most \(|V(S)|+1\).

## A finite stationary bound

Let \(F\) be a finite undirected simple graph with at least
one edge. Run the two-sided stationary walk on directed
edges with uniform marginal, choosing a uniform different
outgoing edge and reversing at a leaf. Write \(V_i\) for
the vertex at time \(i\). The directed-edge distribution
is stationary by column sums, and vertex windows are
reversible since the transition factors at interior
vertices agree in reverse.

Use disjoint sets of vertices \(B\) (excluded) and \(M\)
(marked). A clean segment avoids \(B\). Assume every
vertex off \(B\) has degree at least two. Each marked
vertex \(v\) has a fixed cost \(c(v)\le C\), a power
of two. The set \(U\) contains all degree-two vertices
outside \(B\cup M\). These may be joints whose available
costs are too large. Write
\[
  m_i=\{V_i\in M\},\qquad
  p=\Pr(m_0),\qquad u=\Pr(V_0\in U).
\]

Choose an integer \(k\ge1\), a power \(A>2C\) of two
and \(T=2^kA\). Assume \(F-B\) has girth greater than
\(2T\). For every clean simple path of positive length
\(s\le2T\) between marked sites \(x,y\), suppose
\[
                   s+c(x)+c(y)\text{ is not dyadic}.        \tag{1}
\]
This holds when the chosen arms are private off the
ordinary graph and off one another, except possibly at
the hubs, and the paths between distinct hubs of dyadic
length up to \(2T+2C\) are excluded. At a repeated hub
the two arms and the segment would form a physical
dyadic cycle.

Put
\[
       e=\Pr(m_0\text{ and some }V_i\in B,\ |i|\le 2T).
\]
Then
\[
                      p\le 8/k+16u+26e.                      \tag{2}
\]
In particular the term for large costs carried by
degree-two sites has **no factor growing with the walk
radius**. Only visits to \(B\) near a marked time matter,
and one can always use \(e\le(4T+1)\Pr(V_0\in B)\).

### Moving the observation to the end of an arm

Write \(R_j\) for the event that there is a mark at
some \(i<j\) with \(i+c(V_i)=j\) and the interval
\([i,j]\) clean. Let \(L_j\) be its reversal, with
\(i>j\) and \(i-c(V_i)=j\). The contributing index
for either event is unique. Indeed two such marks would
be separated by the difference of their costs. Their
clean segment is simple by girth and the degree condition,
and the sum in (1) equals twice the larger cost, a
dyadic since the costs differ.

By stationarity, summing separately over the disjoint
cost choices at the source gives
\[
                       p-e\le \Pr(R_0)\le p.
\]
More precisely, if
\(E=R_0\cap\{[-T,0]\text{ clean}\}\), then
\(\Pr(E)\ge p-e\). Indeed the contribution at cost
\(c\) here is the probability of a mark of cost \(c\)
at time zero with \([-T+c,c]\) clean. Likewise
\[
                \Pr(R_0\cap L_{-D})\le e
                     \qquad(D=A,2A,\ldots,T),              \tag{3}
\]
where the list consists of powers of two. On \(E\),
the two source marks for \(R_0,L_{-D}\) would have
positive separation \(D-c(x)-c(y)\) in a clean window.
This violates (1), and \(\Pr(R_0\setminus E)\le e\).

### Forced transitions and doubling

For each of those powers \(D\), conditional on \(E\)
and a possible prefix up to time \(-D\), the next
edge is determined. Two different continuations to the
source marks of \(R_0\) give clean arms of lengths
\(D-c(x),D-c(y)>0\) from \(V_{-D}\). They cannot
meet again by girth. Their union is a simple path
contradicting (1) with sum \(2D\).

Include the incoming edge at time \(-T\) in the walk
window. At each forced transition with degree at least
three, the unconditioned transition has probability at
most one half. By the chain rule for relative entropy,
\[
     \sum_{D=A,2A,\ldots,T}
       \Pr\big(E,\ \deg_F(V_{-D})\ge3\big)
        \le \Pr(E)\log_2(1/\Pr(E))\le1 .
\]
Indeed the conditioned law on that window has constant
likelihood ratio \(1/\Pr(E)\) on \(E\). Its expected log
ratio is the sum of the conditional expected log ratios
of the successive transitions and the initial state.
Each term is nonnegative and each forced transition
above contributes at least one bit at the given prefix.
For a null event the displayed inequality is immediate.

Set \(d_D=\Pr(R_0\mathbin\triangle m_{-D})\), where
\(\triangle\) denotes symmetric difference. By the preceding
estimate, stationarity and \(\Pr(R_0\setminus E)\le e\),
\[
 \begin{aligned}
  d_D&=2\Pr(R_0\setminus m_{-D})+p-\Pr(R_0),\\
  \sum_D d_D&\le2+(k+1)(2u+3e).
 \end{aligned}
\]
Reversal gives
\(\Pr(L_0\mathbin\triangle m_0)=\Pr(R_0\mathbin\triangle m_0)\).
For \(D<T\), the chain of events
\[
             m_0,\quad R_D,\quad m_{-D},\quad R_0
\]
bounds the latter distance by \(2d_D+d_{2D}\).
This is the point of using consecutive powers. By (3),
\[
 \begin{aligned}
 p&\le e+\Pr(R_0)\\
  &\le 2e+d_D+\Pr(m_{-D}\mathbin\triangle L_{-D})\\
  &\le 2e+3d_D+d_{2D}.
 \end{aligned}
\]
Average over the \(k\) powers below \(T\) to get
\(p\le 2e+8/k+4(k+1)(2u+3e)/k\), proving (2).

Thus in a sequence where marking costs are tight, mark
density tends to zero if the girth and the excluded
length range diverge, unmarked degree-two mass vanishes
apart from the large-cost tail, and a fixed radius about
a marked time sees \(B\) with probability tending to zero.
One first fixes \(k\), then the cost cutoff, then the
required finite radius. This conclusion concerns marks on
ordinary walks. Producing such a walk from a general
incidence graph requires a separate reduction.
