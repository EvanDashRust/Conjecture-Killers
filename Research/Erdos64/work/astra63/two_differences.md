# Exact two-difference criterion for an interior edge

**Status.** Written argument using the maximizing-cycle decomposition in
[interior weights](interior_weights.md), independently checked on the atlas
through seven vertices. This sharpens [modular bands](modular_bands.md).
It is a statement about undirected path incidences. It supplies no new
source of terminal tests and no unconditional exclusion of a first failure.

Let \(J\) be finite, simple and 3-vertex-connected, with a marked edge
\(f=xy\). Write \(\mathcal P\) for the simple \(x,y\) paths in \(J-f\),
and \([P]\) for the unoriented edge incidence vector. For \(e\ne f\)
the following are equivalent.

1. The edge \(e\) is disjoint from \(f\) and no proper three-edge
   cut contains both edges. A proper cut has at least two vertices
   on each side.
2. There exist four paths \(U,V,W,Z\in\mathcal P\) such that
   \[
               [U]+[V]-[W]-[Z]=2{\bf1}_e .
   \]
3. \(2{\bf1}_e\) is in the integer span of path differences.

Indeed every path crosses a specified terminal star exactly once, and
every path uses exactly one of the other two edges in a three-edge cut
through \(f\), by parity and simplicity. Summing coordinates in that star
or pair separates the target from the span. Thus 3 implies 1, and 2
directly implies 3. The coefficient two cannot be supplied by one
difference.

## Proof of 1 implies 2

Fix \(e=ab\). Follow [interior weights](interior_weights.md) from the
maximizing cycle through the block-chain decomposition, for which no
cut restriction is needed. Explicitly choose a cycle through \(e\) in
\(J-y\) maximizing the component \(Y\) of \(y\) off the cycle in \(J-f\).
In \(D=J-V(Y)\) call a vertex visible if it is adjacent into \(Y\) in
\(J-f\). Every visible vertex belongs to every \(a,b\) path in \(D-e\),
since otherwise closing such a path with \(e\) enlarges \(Y\).
The graph \(D-e\) is connected. Any side piece off the block chain from
\(a\) to \(b\) is invisible and is separated by its attachment and \(y\).
The interior of any nonbridge block on that chain is invisible, so deleting
the two chain ports separates it from \(Y\) unless it contains \(x\).
There is therefore at most one such block.

If \(D\) is just a cycle, the proof in
[interior weights](interior_weights.md) supplies a common origin \(c\)
on it distinct from \(a,b\). For each of \(a,b\), the two arcs from \(c\)
to that endpoint complete to terminal paths with the same tails for the
two arcs. The two pairs need not use the same tails. Taking the direction
\(c,a,b\), the arc differences are
\(2[C[c,a]]-[C]\) and \(2[C[c,b]]-[C]\). Subtract to obtain 2.

Otherwise \(D\) consists of a 2-connected block \(H\) containing \(x\)
in its interior and a path \(P\) between its ports \(p,q\) through \(e\),
internally disjoint from \(H\). Every internal vertex on \(P\) is visible.
If both ends of \(e\) are visible, use the two opposite departures of
[modular bands](modular_bands.md). From each side, approach the nearer
endpoint by a prefix from \(x\) avoiding the far port. Compare crossing
\(e\) then exiting with exiting directly. Use a fixed tail per endpoint
through \(Y\). Adding the two differences cancels both tails and gives
\(2{\bf1}_e\). If \(P=e\), both ports are visible since deleting \(x\)
and at most one visible port cannot separate the remainder from \(Y\).

It remains to consider \(P=p,b,\ldots,q\) with \(p\) invisible,
\(e=pb\) and \(b\) internal. Then \(q\) is visible. Otherwise the cut
around \(H\) consists of \(f,e\) and the last edge of \(P\). Its opposite
shore contains \(b,y\), contrary to 1. This is the only use of the proper
cut hypothesis and only a cut containing the target edge matters.

**Four prefixes.** Inside \(H\) there are \(x,p\) paths \(F,F'\) and
\(x,q\) paths \(G,G'\) with \(F\) avoiding \(q\), \(G\) avoiding \(p\),
and
\[
                       [F]+[F']=[G]+[G'].
\]
If a cycle contains \(x,p,q\), take the direct arcs \(F,G\) and append
the remaining \(p,q\) arc to \(G,F\) respectively for \(F',G'\).
Otherwise take a cycle through \(p,q\) and a two-fan from \(x\) to its
distinct first hits \(i,j\). The two open \(i,j\) arcs contain one
port each, since otherwise a closed arc with both ports and the fan
gives the previous case. Starting via the same fan arm \(x\) to \(i\),
use the four routes on the cycle
\[
 i p,\qquad i q j p,\qquad i q,\qquad i p j q
\]
in the order \(F,F',G,G'\), where consecutive displayed sites are
joined by the corresponding cycle arcs. Their incidences give the
identity directly.

**Cancellation.** Put \(R=P[b,q]\) and fix tails \(T_b,T_q\) from
\(b,q\) through \(Y\) to \(y\). Choose the four terminal paths
\[
          U=F\,e\,R\,T_q,\qquad V=F'\,e\,T_b,\qquad
          W=G\,T_q,\qquad Z=G'\,\overleftarrow R\,T_b .
\]
These are simple. The first avoids \(q\) before reaching it via \(R\).
The fourth uses no vertex of \(H\) after leaving \(q\), and its prefix
can pass through \(p\). The second prefix can similarly pass through
\(q\). No tail needs to avoid the other tail. Both tails and the
segment \(R\) cancel exactly, proving 2.

## Consequences and controls

For unoriented weights, if every two terminal paths differ in weight by
at most \(E\) in distance to a multiple of \(D\), every edge satisfying
1 has \(\|2w_e\|_D\le 2E\). This is sharp already on \(K_4\) with the
opposite edge of weight one, all other weights zero and modulus five.
There is no need to remove unrelated seams first. In the lumped closure
of [modular bands](modular_bands.md) the same swap proof therefore yields
\(2C+(4L+2)E\) on every link.

Run `python -B check_two_differences.py` with standard Python. It generates
unlabeled graphs by all one-vertex extensions and an exhaustive
isomorphism test, examines every oriented marker of every 3-connected
graph of orders four through seven, and checks every target against
true simple path incidences. It also checks the terminal-star and seam
separating functionals. The finite check is independent of the proof.
