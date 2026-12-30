# A projection with many choices of the active contact

30 December 2026 UTC. Every bin in the final circuit is visited **once**. No bound on repeated passive contacts is needed. The new device pairs two local changes of possibly very large size to obtain a controlled positive change. The choice of the outgoing contact on an active turn is delayed until a partner is found.

## 1. Statement

Fix a constant \(C\ge 1\) and take \(D\ge2\). Take \(t\) pairwise disjoint physical paths of length at most \(CD\), called bins. Take a simple bipartite graph on these bins with parts called active and passive. For each edge give one or more occurrences, each with a specified contact in each of the two bins.

* The passive contact is fixed across the occurrences of an edge. Contacts at a passive bin can be repeated without limit by different edges.
* All contacts at an active bin are distinct. Within one edge they have pairwise **physical coordinate distance** at least s.
* Each occurrence has actual link options, at its own contacts, of prices
  \[
                     p,\ p+e,\ u,\qquad e=1\text{ or }2,\quad
                     1\le p\le CD,\quad D/C\le u\le CD.
  \]
  The price u is called the high price even if either other price is higher. The paths avoid the bins internally, use no bin edge and are private across different edges except for passive coincidences. Options of the same occurrence or of different occurrences of one edge may intersect arbitrarily. Only one occurrence of an edge will ever be used at a time.

All logarithms are to base two. For
\[
                     (\log D)^{400}\le s\le\sqrt D,\qquad Z=s^{1/400},
\]
the total number of occurrences in a dyadic-free union is at most
\[
                    O_C\!\left(tD\left(Z^{-5}+D^{-10^{-10}}\right)\right).
                                                                    \tag{1}
\]
In particular \(s=D^\beta\) with any fixed \(0<\beta\le1/2\) suffices for a fixed power saving in D. The graph may have arbitrary order. It is essential to distinguish the number of edges and the number of occurrences.

We use [repeated passive projection](repeated_passive_changes.md) for small multiplicities and its §2 to work inside a graph of small logarithmic order. The rest of the proof concerns only ordinary simple paths and cycles in the bin graph, with actual physical turns.

## 2. An expanding graph with short routes after deletions

Work throughout with D sufficiently large depending on C. Put \(L=\log D\). The edges of multiplicity below \(2L^2\) contribute \(O_C(tD^{1-10^{-9}}L^2)\) occurrences, by applying the cited projection to one occurrence per edge at size \(\lceil CD\rceil+2\). For a dyadic F with \(L^2\le F\le 1+CD/s\), restrict to multiplicities in \([F,2F)\). It is enough to rule out more than
\[
                              \frac{tD}{F Z^6}                    \tag{2}
\]
edges at this multiplicity, since there are \(O_C(L)=O_C(Z)\) classes.

Suppose (2) is exceeded. At each edge retain at least \(F/2\) occurrences having the same parity of \(u+x\), where x is the active contact coordinate along its bin. Select any one retained occurrence as representative. Keep a common e among the representatives at loss at most two in edge count. At each bin independently assign a random bit. Keep an edge if
\[
                u+x+y\equiv\text{sum of its two bin bits}\pmod2,
\]
where y is the passive coordinate. This condition is common to every retained occurrence of that edge. Thus some choice keeps at least half the edges and **every simple bin cycle with high prices is even**, since the parity of a turn is the sum of the two contact parities. This holds for a zero turn too.

Independently impose the parity thinning of [repeated passive projection §2](repeated_passive_changes.md#2-small-order-after-expansion) on the representative \(p,p+e\) options. This costs at most another factor two. Its temporary scaling for \(e=1\) is used only for that order estimate. Write d for the ratio of remaining edge count to original bin count, so \(d\ge c D/(F Z^6)\) with c an absolute positive constant.

Take a minimum-order subgraph with n vertices and at least
\[
                (d/2)(2n-n/\log(2n))
\]
edges. Its minimum degree is at least \(d/2\) by deleting one vertex, since \(n/\log(2n)\) increases by at most one at a step. The cited §2 gives vertex expansion at least \(a/\log^2(2n)\) for an absolute \(a>0\), and \(\log(2n)=O_C(L^2)\). The latter uses only one fixed pair of low options per edge, with actual turns at single visits. The preceding high-price thinning did not change this hypothesis.

In particular after excluding any \(o(d/L^4)\) vertices the residual graph is connected with diameter \(O_C(L^6)\). Indeed a nonempty set of at most \(d/4\) remaining vertices has at least \(d/8\) exterior neighbors by minimum degree. For sets larger than \(d/4\) and up to half the remaining order, the original expansion loses at most half by the exclusion. Grow balls until they exceed half the order.

## 3. The size parameters

Write
\[
      h=\left\lfloor\frac{D}{F Z^{32}}\right\rfloor,\qquad
      Q_j=Z^{100j},\qquad W_j=Q_j/Z^{50}.
\]
Run stages \(1\le j\le J\), where J is the first index with \(Q_J\ge F Z^{100}\). Thus \(J=O_C(L)\) and
\[
       h\gtrsim_C Z^{368},\qquad d\gtrsim h Z^{26},\qquad
       Q_J\le F Z^{200},\qquad
       h W_J\gtrsim D Z^{18}.                                   \tag{3}
\]
In particular \(h/4>Q_1\), and \((h/3)W_j>Q_{j+1}\) whenever required. We will first select h mutually disjoint triples of bins at each stage, also disjoint between stages. Each triple is a two-edge path with an active bin in the middle. In stage j at least \(h/3\) **pairs** of these triples will each give an independent even positive change between \(W_j\) and \(Q_j\). They can be used on any simple cycle containing all the paths as subpaths.

## 4. Many candidate gains at a fresh turn

When selecting the next triple, exclude all bins of previously selected triples. Their number is \(O_C(hL)=o(d)\), so there is an unused active bin X with at least \(d/4\) unused passive neighbors. At each such edge consider the retained active contacts, with high prices u.

For that edge there is an interval of coordinate length \(\ell\gtrsim F s\) containing at least
\[
                            f=\lfloor F/(1000 L)\rfloor
\]
contacts in each of its two end quarters. Indeed begin with the whole bin and, whenever one end quarter has fewer than f, remove that quarter, using the remaining closed interval. After \(O_C(L)\), in fact at most \(10L\), such shrinkages the length would be below one, impossible since at least \(F/2-10Lf>F/4\) contacts still remain. This last lower bound and the spacing give the stated length.

Choose a dyadic r and a cell of length \(r/16\) so that at least
\[
                             c_C\,r/(F Z^7)                       \tag{4}
\]
of these edges have \(r\le\ell<2r\) and their interval left endpoints in this cell. Indeed there are \(O_C(L)\) possible scales and then \(O_C(D/r)\) cells at the chosen scale. We have \(r\gtrsim F s\). All first-quarter contacts of this collection lie strictly to the left of all last-quarter contacts, since \(r/16+2r/4<3r/4\). The cell and scale are local to this one choice of X. No splitting of bins in the expanding graph is made.

At each edge in (4) select f of its first-quarter contacts. Choose as incoming edge one having the leftmost median among these lists. Take a to be that median, and b any of this edge's last-quarter contacts. Every other edge has at least \(f/2\) of its selected contacts x **strictly between** a and b, by distinctness at X. These are candidates for the outgoing edge. In particular there are at least \(c_C r/Z^8\) different candidate positions.

Fix such an outgoing edge and such a contact x on it for a moment. Use the high prices throughout the turn. Changing the incoming contact from a to b, keeping x fixed, gives the signed price change
\[
                              H(x)=u_b-u_a+a+b-2x.                \tag{5}
\]
The two passive tips are unchanged. The integer \(H(x)\) is even by the parity choice. It can be positive, negative or zero. Across the current candidates the values are all distinct, lie within an interval of length \(O(r)\), and lie in \([-C'D,C'D]\) for a fixed \(C'=O(C)\). Within one choice of outgoing edge they are separated by at least \(2s\).

## 5. Pairing the changes

At stage j put \(Q=Q_j,\ W=W_j\). Partition the entire possible range of the signed gains into half-open buckets of length Q. Initially all are empty. A triple kept without a partner stores exactly
\[
                          K=\left\lfloor\frac{f}{8(1+Q/s)}\right\rfloor
\]
different candidate gains in different buckets, with no bucket shared by two such triples. These use **one and the same outgoing edge** of that triple. Its passive endpoints have both been permanently fixed. This storage is possible as shown below. Here \(K\gtrsim F/((1+Q/s)L)\) for large D, since \(F\ge L^2\), \(s=Z^{400}\) and \(Q\le F Z^{200}\). Also
\[
                 \frac{hK}{D/Q}\gtrsim
                 \frac{Q}{Z^{32}L(1+Q/s)}
                     \ \longrightarrow\ \infty                  \tag{6}
\]
uniformly in the stages, as \(Q\ge Z^{100}\).

At the next fresh turn in §4, if a candidate \(H(x)\) belongs to an occupied bucket and differs from its stored value by at least W, choose that outgoing edge and position. Pair the new triple with the triple supplying the stored value, fixing its corresponding outgoing position as well. Remove all K of that earlier triple's entries. On the two turns take opposite choices of a and b. Interchanging both choices gives an even difference of absolute size
\[
                        |H(x)-H(x')|\in[W,Q].
\]
Here each H uses its own incoming edge. The unchosen alternatives at a triple need not be disjoint from each other.

If no such pairing is possible, the current candidates in occupied buckets number at most \(O((1+r/Q)(1+W))\). Indeed all candidates in such a bucket must be within W of its stored value. The gains are distinct integers in an interval of length \(O(r)\). Now \(r\gtrsim F s\gg Q\), so this loss is \(O(r/Z^{50})\), less than half the available candidates. Consequently some outgoing edge has at least \(f/4\) candidates in empty buckets. Each of these buckets contains at most \(1+Q/s\) of its candidates, by their separation. Choose that edge and store one value per bucket for K of the different empty buckets.

After h steps at most \(O_C(D/(QK))=o(h)\) triples have no partner, by (6). Freeze their choices arbitrarily among the offered high options. All pairs at this stage and at previous stages use mutually disjoint bins. This proves the assertion of §3.

## 6. Assembly into one simple cycle

In the unused graph greedily take h more mutually disjoint edges. This is possible by the minimum degree and the number of bins already used. On each of these free edges use the representative occurrence chosen in §2. Take an even number \(h_0\ge h/4\) of them with a common parity of \(u-p\). Use p there, retaining the option to add e, and use u on the rest. The parity of the total cost is unchanged compared with using high prices everywhere. The independent changes on these free edges give every even increment from zero to \(h_0\), whether e is one or two.

At each paired set of triples start with the cheaper of its two combined alternatives. The allowed increments over all free edges and triples now cover every even number from zero through an even number R satisfying
\[
                  c D Z^{18}\le R\le O_C(h L D).                \tag{7}
\]
Indeed after the free edges add the independent even increments stage by stage. Each is at most the length of the current interval, by (3), and the total added at a stage is at least \((h/3) W_j\). This fills the claimed range with \(R\ge (h/3)W_J\). The trivial upper bound uses \(Q_J\le F Z^{200}=O_C(D)\).

Join all the selected triples and free edges, in any order and orientation, into a simple bin path. Between the current end and the next prescribed start take a route of length \(O_C(L^6)\) in the graph excluding every vertex of every prescribed piece and previously used route except those two ends. At each step only \(O_C(h L^7)=o(d/L^4)\) sites have been excluded, so §2 applies. Use any fixed retained high-price contact on every new edge and the actual interval turn at each intervening bin. The path has baseline cost \(B_0=O_C(h L^7 D)\), counting all its links and internal turns. Neither open end has a turn yet. The contact changes in (5) affect only their prescribed turn and the incoming link, since the passive contacts are fixed.

Let P be the least power of two at least \(2(B_0+R)\). Extend the path at one end by unused bin vertices, taking high prices and counting the new links and turns, until the baseline cost first reaches \(P-R/2\). Each step adds at least \(D/C\) and at most \(O_C(D)\). Thus \(O_C(h L^7)\) steps suffice and remain possible by minimum degree. Join the two ends by a path of length \(O_C(L^6)\) avoiding its internal vertices, again by §2. This is a simple bin cycle. All closing links have high prices and the added cost including both end turns is \(O_C(D L^6)=o(R)\). Counting the overshoot too, its baseline is in \([P-R,P]\).

By the parity choice and the free edge adjustment the baseline is even. The increment \(P\) minus that baseline is available. This gives a genuine simple physical cycle of length P. Every bin has just one turn, a passive turn may be a point, all used links between bins are distinct and private, and each required adjustment retains both passive contacts of the triple. No independent choices are requested at multiple visits to the same occupied label. This contradiction proves (1).

The [companion estimate and individual deficits](close_origin_projection.md) apply this to the maximizing rim. The [finite controls](check_active_turn_gains.py) and [receipt](check_active_turn_gains.txt) test end-quarter selection, changes of both signs, delayed pairing and even increments on synthetic cycles. They do not verify the expanding graph reduction or its asymptotic estimates.
