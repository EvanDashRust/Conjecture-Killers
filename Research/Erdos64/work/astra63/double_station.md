# Bounded costs on a doubly infinite chain without a relative gap hypothesis

The [one-apex argument](weak_apex_law.md) rules out infinite terminal clusters at every bounded **lower-price** distance. Here is a transfer to logical distance with no upper bounds or ratio assumptions on slot prices. Its first conclusion is the absence of induced double rays in the logical terminal clusters. It also gives finite-component cuts of arbitrarily small probability, sufficient for the Følner-set step of [sparse apex loss](sparse_apex_loss.md#excluding-the-last-law). It does not prove all those logical clusters themselves finite.

## A numerical theorem

Fix an integer \(t\ge1\). Index stations by all integers i, with positive integer arm costs \(a_i\) and positive integer step costs \(b_i\) from i to \(i+1\). For \(i<j\) write
\[
   B_{ij}=\sum_{i\le k<j} b_k,\qquad
   x_{ij}=\sum_{i\le k<j}\min(t,b_k).
\]
Suppose that for every pair there is a power of two \(P_{ij}\ge2\) satisfying
\[
  1\le a_i+B_{ij}+a_j-P_{ij}<t+x_{ij}/2 .                      \tag{1}
\]
Then every \(a_i,b_i\) is bounded by a constant depending only on t. In particular no fixed-omission hypothesis is needed on a double ray.

Throughout one may take the preceding power, the largest power strictly below the low, since this only reduces the error in (1). Each station and each step can for example have an independent available interval with the indicated low and with signed cost at most t. Positive width is not required. If every single pair sum, using its two endpoint arms and intervening steps, avoids \(4,8,\ldots\), take the preceding power at its low. Its upper endpoint is less than twice that power. The signed cost of a step is at most its own low as well as t. This gives (1). One does not need a shared realization of different pairs.

### A bounded arm on any long interval of bounded average cost

Consider intervals of consecutive stations with numbers of steps tending to infinity and total step cost at most C times the step count, \(C\ge1\) fixed. Each such interval has some \(a_i=O_{C,t}(1)\). Take a fixed integer \(w>100(C+t+1)\). Partition into w-step pieces, discarding the last incomplete piece. Some complete piece has total cost at most \(2Cw\) for all sufficiently long inputs. In its first and last quarters take one step each of cost at most \(12C\), by averaging.

Write 1,2 and 3,4 for the two pairs of ends, and \(a,g,b\) for the successive step totals between these four stations. Then \(a,b\le12C\) and \(g\ge w/2-2\). If all four arm costs exceed \(10(C+t)w\), each preceding power on \(12,34,13,24\) exceeds \(10(C+t)w\). With e denoting the error in (1),
\[
           P_{13}+P_{24}-P_{12}-P_{34}
                        =2g-e_{13}-e_{24}+e_{12}+e_{34}.
\]
This is positive because \(e_{13}+e_{24}<2t+g+(a+b)/2<2g\), and at most \(2g+2t+(a+b)/2<10(C+t)w\). This contradicts divisibility by the smallest power and proves the claim.

### Linear growth from any origin

For every choice of origin, writing \(c=a_0\), there is a uniform \(C_t\) such that
\[
                       P_{0i}\le C_t(c+t+x_{0i}) \quad(i>0).   \tag{2}
\]
Reflection covers the other direction. Suppose instead there are double rays, origins and right stations i with \(P=P_{0i}\to\infty\) and \(c+t+x=o(P)\), \(x=x_{0i}\).

Use the first left station j reached with \(y=x_{j0}>x+2c+2t\). It exists since steps are positive on the entire left ray, and \(y\le x+2c+3t=o(P)\). Write \(Q=P_{j0}\), with \(e,e'\) the errors of \(0i,j0\). The low for the crossing pair ji is
\[
                      V=P+Q+e+e'-2c.
\]
Its excess over P is at least \(1+y-c>t+(x+y)/2\). Thus its preceding power exceeds P, forcing \(V\ge2P+1\). If \(Q\le P/2\) this is impossible. If \(Q\ge2P\), then \(Q<V<2Q\) with \(V-Q>t+(x+y)/2\), also impossible. Therefore \(Q=P\).

Now keep j fixed and use any station k on the right with \(z=x_{0k}\) between \(P/100\) and \(P/8\). Eventually \(z>y+2c+2t\). The same comparison with j supplying power P gives \(P_{0k}=P\). Explicitly the crossing excess over P again exceeds \(t+(y+z)/2\). The two anchored errors total less than \(2t+(y+z)/2<P/4\), and \(P-2c>t+(y+z)/2\). These are enough to exclude either a smaller or a larger right power.

Take all stations with \(P/100\le x_{0k}\le P/50\). These form an interval of order \(\Omega_t(P)\) because the increments of x are at most t. Its total actual step cost is \(O(P)\) by the common anchored power. By the first claim some station k here has bounded arm cost. Hence
\[
                    B_{0k}\ge P-c-O_t(1).
\]
Choose a later station l with \(P/10\le x_{0l}\le P/8\), again possible by bounded increments. Its anchored power is also P. But
\[
         c+B_{0l}+a_l-P\ \ge\ x_{0l}-x_{0k}-O_t(1)
                              >t+x_{0l}/2,
\]
a contradiction. This proves (2).

### Bounding the costs themselves

Suppose some origin costs \(c\to\infty\). On the right with \(x_{0i}\le c\), all anchored powers are in \((c/2,3C_t c]\) for large c, by (2) and the preceding-power convention. In fact the lower bound also follows from (1) since the low exceeds \(c+x_{0i}\), so \(P_{0i}>c+x_{0i}/2-t\).

Choose a fixed integer k greater than the number of dyadic powers in any such multiplicative range. For \(s=1,\ldots,k\) use the disjoint windows
\[
                    4^{-s}c\le x_{0i}\le\tfrac32 4^{-s}c .
\]
Each contains \(\Omega_{t,k}(c)\) consecutive stations with total actual cost \(O_t(c)\), using (2) at its last site. Choose a bounded arm in each. For two chosen stations in increasing order i,j,
\[
  (c+B_{0j}+a_j)-(c+B_{0i}+a_i)
       \ge x_{0j}-x_{0i}-O_{t,k}(1)>t+x_{0j}/2
\]
eventually because \(x_{0i}\le3x_{0j}/8\). Thus their anchored powers cannot coincide, contradicting the choice of k. This bounds every arm, and (2) at a neighboring station then bounds every step. The proof uses both infinite tails. It need not apply to a ray with a first station.

## The logical terminal graph

Take a locally finite connected graph with bare or weak interval prices and a set T of terminal sites with bare or weak interval arms to one common apex. Require the pair exclusions of [the weak apex law](weak_apex_law.md#data-and-conclusions). Assume that for every fixed B the graph joining terminals at chosen lower-price distance at most B has only finite components. The vertex-rooted version of that law supplies this assumption in its stated setting.

For each fixed integer \(r\ge1\), let \(J_r\) be the graph on T with adjacency at **logical** distance at most r. It has no induced double ray. Otherwise take consecutive terminals \(t_i\) on such a double ray and connect them by consistently chosen logical shortest paths \(Q_i\) of length at most r. One may order the countably many original edges and break ties by sums of distinct powers of two. This makes every common subpath between two common sites the same up to reversal. Nonconsecutive paths cannot meet. If \(Q_i,Q_j\) meet, the sum of distances \(d(t_i,t_j)+d(t_{i+1},t_{j+1})\) in logical steps is at most \(2r\). For \(j-i\ge2\) this gives a chord.

Trim the common portions of adjacent paths exactly as in [logical distance between marks](arm_chain_bound.md#logical-distance-between-marks). Their middle pieces give a simple double ray with successive stations joined by nonempty pieces of at most r steps. A zero-length middle piece would give an intersection of nonconsecutive paths. The trimmed overlaps lead privately to their respective terminals and then to the apex. At chosen lower prices every arm and step has signed cost at most \(t=r+1\). Thus (1) holds on this double ray, and the theorem bounds all its arm and step costs. The original consecutive terminals have bounded chosen lower-price distance, impossible.

## Cuts without a degree bound

Every component of \(J_r\) can be cut into finite components by the following random deletion, at probability tending to zero at every fixed vertex. Independently select every vertex with probability \(\epsilon>0\), and delete its entire radius-161 ball in \(J_r\).

Here is why. A connected locally finite graph with no induced double ray cannot contain two rays at mutual distance at least two. In their two induced supports choose induced subrays, for instance geodesic rays in the supports. Join them by a shortest path between their vertex sets. Its first and last interior sites can choose the last available contacts along the two rays. No other interior site meets a ray by shortestness, and the resulting two tails and joining path form an induced double ray.

For a fixed graph-distance ball of radius R around a root in an infinite component, take a sufficiently large outer ball of radius q. In the induced outer ball there cannot be two paths from the inner ball to the outer sphere at mutual distance at least three for arbitrarily large q. Otherwise finite branching and a diagonal subsequence give rays with no common or adjacent vertices. Apply [Nguyen, Scott and Seymour, Theorem 3.4](https://people.maths.ox.ac.uk/scott/Papers/menger.pdf#page=7) on this finite induced ball. One radius-161 ball therefore meets every such path, hence also every escape from the inner ball. Its full-graph radius-161 enlargement still does so.

The center of the resulting ball has distance at least \(R-161\) from the root, by testing the outward tail of a fixed geodesic ray starting at the root. Increasing R therefore gives infinitely many different suitable centers. Almost surely one is selected. Thus the root's surviving component is finite, simultaneously at every vertex by countability. The ball deletion probability at each fixed vertex tends to zero as \(\epsilon\downarrow0\) by local finiteness. This uses the two-path coarse Menger theorem only.

For an invariant use in the original graph, retain the sites within logical distance r of T and remove also all sites within logical distance r of any deleted terminal of \(J_{2r+1}\). Every surviving connected component is finite. Indeed choose for each retained site one terminal within r. Adjacent sites choose equal or adjacent surviving terminals in \(J_{2r+1}\), so the whole component lies within distance r of a finite set.

In a unimodular vertex law with T nonempty almost surely and finite expected degree, the probability of missing the retained set tends to zero by first taking r large and then \(\epsilon\) small. The expected number of edges from the root crossing between the retained set and its complement tends to zero in the same successive limits, by dominated convergence at its finite star. Splitting this edge count uniformly over each retained component gives finite connected sets of arbitrarily small edge-boundary ratio by mass transport. In particular no bounded degree or relative gap is needed for this **one transfer**. Other steps requiring a true-price bound or physical realization have not been removed here.

## Limitation and controls

On one ray take \(a_i=2^{i+5}+2\), \(b_i=2^{i+5}\) for \(i\ge0\), with arm intervals \([a_i,2a_i+1]\) and step intervals \([b_i,2b_i-11]\). The low of the pair i,j with \(i<j\) is \(2^{j+6}+4\). The high is twice this low plus \(2-11(j-i)\), strictly below the next dyadic. All the price tests therefore hold at \(t=11\) with unbounded entries. This is a numerical example only.

Run `python -B check_double_station.py`. The [control](check_double_station.py) and [receipt](check_double_station.txt) test the crossing comparison, the four-arm obstruction and this one-sided example. They do not verify the infinite or graph deductions in a proof assistant.
