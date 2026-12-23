# Simple projections with adjustable passages at vertices

This variant of [point projection](ui_scales.md#point-projection)
charges choices inside a vertex region, with the cost depending
on the **pair of incidences** used. The parity correction by a
tree passage was suggested in the separate block argument.

Let X be a finite simple graph. Each edge has a fixed positive
integer length at most B, where \(B\ge 3\). At every vertex v
and for each pair of distinct incident edges there are two
available nonnegative integer turn lengths \(p,p+2\le B\).
There is also a nonnegative length \(t\le B\) with parity equal
to the sum of two bits, one fixed at each of the two incidences
at v. In particular t can be length in a tree between contact
vertices with the bits given by depths modulo two. All these
turn values can depend on the incidence pair. Assume that on
any **simple** cycle of X, choosing one turn independently at
each vertex and adding all the edge lengths always gives a
physical simple cycle length in a dyadic-free graph. Then
\[
                         \overline d(X)=O(B^4).
\]
The assumption can just require that no such sum is dyadic.
No simultaneous claim for two different cycles is needed.

For each edge assign the bit equal to its length plus its two
incidence bits, taken modulo two. By independent fair bits on
the vertices retain at least half the edges so each retained
edge bit is the sum of the bits on its ends. Every simple
cycle using coherent t turns now has even total.

On a k-edge simple cycle in this subgraph let the center w be
the edge total plus all the \(p+1\) values at its turns. If the
baseline using all p turns is even, every even number in
\([w-k,w+k]\) occurs. Otherwise one t turn differs in parity
from p, so use t on it. This shifts the center by at most B
and drops the adjustable count by one. In either case every
even number at distance at most \(k-B-1\) from w occurs.
The t correction can be chosen after the entire cycle is known.

Here are the changes in the cited projection proof. Use
[its expansion extraction](ui_scales.md#vertex-expansion-without-degree-splitting),
with d now the retained average degree, minimum degree at least
\(d/8\), order n, \(L=\log_2(2n)\), and absolute expansion
parameter a. Suppose \(d\ge C B^4\). On a path
\(Q=v_0\ldots v_q\) assign coordinates starting at zero. The
step arriving at \(v_i\) has weight the edge cost plus the turn
center there for \(1\le i<q\), and the last step just the edge
cost. All steps are in \([1,2B]\).
If an interval of Q of at least two edges closes by a path of
\(\ell\) edges internally off Q, the resulting cycle center
differs from the coordinate difference by at most
\(2B(\ell+2)\). Only the endpoint turns can change on Q.

* In the [short logarithmic range](ui_scales.md#short-logarithmic-range)
  use its path of \(q=\lfloor ad/(100L^2)\rfloor\) edges.
  Cross the largest dyadic at most half the coordinate span.
  This takes at least \(q/(8B)\) edges with overshoot at most
  \(2B\). The cited closing path costs \(O(L^3)\) logical
  edges. Thus the error together with \(B+1\) is \(O(BL^3)\),
  less than the number of edges in the prefix since
  \(L\le K\log_2^2(2B)\) and C can be chosen sufficiently
  large after K.
* In the [large logarithmic range](ui_scales.md#large-logarithmic-range)
  use its path of \(q=\lfloor\sqrt n\rfloor\) edges and
  \(cq/L^2\) or more positions with pairwise returns of at
  most \(C_1L^3\) logical edges internally off Q. Set
  \(H=C_2 B L^3\) large enough to pay for the center error
  and \(B+1\) together. Two such coordinates differing by
  \(U\pm U/(128B)\) for dyadic \(U\ge128BH\) are separated by
  at least \(U/(4B)\) steps, hence close to give U exactly.
  Their exclusion is identical to the exclusion used by the
  paired-interval subdivision there. In detail subdivide a
  dyadic interval of length between \(4Bq\) and \(8Bq\) into
  the least dyadic number of equal parts at least \(256B\),
  recursively while half the parent length is at least \(128BH\).
  At most half the children of each parent can carry such
  positions. The final cells have length at least one, so
  \(cq/L^2\le16Bq\,2^{-l}\) after l subdivisions. Here
  \(l\ge c' L/\log_2(2B)\), impossible for sufficiently large
  K throughout \(L>K\log_2^2(2B)\).

Both cases contradict exclusion. The logical part of the
argument uses the cited simple-graph degree and return lemmas
without modification.
