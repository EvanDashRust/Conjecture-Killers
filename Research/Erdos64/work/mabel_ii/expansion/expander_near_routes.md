# A small fractional vertex cut for every near-shortest route

2 January 2027 UTC. Use the [aggregate protected interval estimate](aggregate_intervals.md) at any of its established exponents. This is a restriction on **actual routes in the original graph**, with no bound on degrees, no preselected pair of mutually avoiding rails and no condition on the maximum terminal price.

## 1. The conclusion

Let X be a physical graph admitted by [the aggregate test](aggregate_intervals.md#1-statement-with-a-reusable-input), in particular simple, 2-connected, dyadic-free of order \(n\le2N\) with z low sites. Use its strict input \(\mu\in(0,1/2]\), tolerance \(\mu/10\) or smaller, exponent \(Q>2\), log power B and either of its log conventions. All we require is that for disjoint guarded tests of **one** common distance r, the number f of failures satisfies
\[
                 fr\le C\big(1+z+n r^{1-Q}\mathcal L_r^B\big)
                         =:\mathcal B(r) .                     \tag{1}
\]
We take as a test for an r-step geodesic section the component on it in the two open r-balls with the ends restored. This meets the guard by distance to any omitted neighbor. A successful test gives every integer in
\([(1+\mu/10)r,(2+\mu)r]\)
by one physical path with all open sites strictly inside both balls.

Fix sites u,v of distance d and **any** one u,v geodesic P. At fixed constants \(c_0,\epsilon_0>0\) and sufficiently large integer r, suppose
\[
                           r+\mathcal B(r)\le c_0 d .           \tag{2}
\]
There are nonnegative vertex weights w on the **ordinary** vertices off \(\{u,v\}\), supported at distance at most r from P, with
\[
       \boxed{\displaystyle
         \sum_z w(z)\ll r,\qquad
         \sum_{z\text{ internal on }Q'}w(z)\ge1
                \quad\text{for every simple u,v path }
                         |Q'|\le(1+\epsilon_0)d .}              \tag{3}
\]
Here the index z in sums means an actual vertex. Constants can depend on \(\mu\) and the fixed inputs only. In particular any packing of such near paths with fractional congestion at most one on nonterminals has total weight \(O(r)\). There is an ordinary vertex set of size \(O(r)\) meeting **all shortest paths**, by vertex Menger in the directed graph of edges advancing exactly one level from u. The fractional assertion for longer paths does not assert an integral cut of this size for all of them.

For instance one can take
\[
                   r=\left\lceil C_1(n/d)^{1/(Q-1)}
                                           \ln^{B/(Q-1)}(2n)\right\rceil
\]
at \(d\ge C_2(z+n^{1/Q}\ln^{B/Q}(2n))\), increasing \(C_1\) and then \(C_2\). At fixed powers \(d\gtrsim n^b,\ b>1/Q\) and \(z=o(d)\), the cost is sublinear in d by a power. We will give the version with short endpoint sets in §7.

## 2. A payment for large triangle deviations

Here is the localized part of the proof, to keep the needed clearance at r even when \(r\ll n^{1/Q}\). Fix \(0<\epsilon_1<10^{-4}\). For triangles with geodesic side lengths at most \(2l_i\), all lying in disjoint metric regions along with their r-neighborhoods, suppose each has a point on a side farther than \(\epsilon_1 l_i\) from the other two sides, with \(l_i\ge C_*r\). Take \(C_*\) sufficiently large depending on \(\epsilon_1,\mu\). Then
\[
                                 \sum_i l_i\ll\mathcal B(r).    \tag{4}
\]
For each triangle use the [separated arc trimming](expander_thin_triangles.md#2-shortening-the-connecting-portions) at \(w=4r\). It keeps a single simple cycle with length at least \(2(\epsilon_1l_i-4r-1)\), consisting of at most three original geodesic portions and at most \(12r+3\) other steps. On each kept portion omit up to \(4r\) steps at both ends, take all consecutive full r-step windows, and omit the possible final remainder. Thus only \(O(r)\) edges in all have been left aside before testing. Use the original r-ball tests on the windows, not a distance measured after cutting away the connectors.

By the [separation check](expander_thin_triangles.md#3-actual-length-gain-on-one-simple-cycle), all successful intervals can vary simultaneously with all remaining edges fixed, including the failures. Each successful interval contributes at least \(\mu r/2\) in upper endpoint minus twice lower, while every fixed edge costs one. Thus the total failed length is \(\Omega_{\epsilon_1,\mu}(l_i)\) on this cycle, since otherwise one would obtain a forbidden power on a simple cycle. The required tests are disjoint between different geodesic portions by separation and within each portion on alternating windows by geodesicity. More explicitly, two ends at distance at least \(2r\) cannot share a point strictly inside both r-balls and no restored endpoint can lie in the other's domain. Two applications of (1) prove (4). The small connectors themselves stay inside the indicated r-neighborhood only when short enough; no tests are made on them or charged to the disjointness hypothesis.

## 3. One set of weights fixed in advance

Take consecutive full r-step windows along P, leaving fewer than r final steps. At most \(2\mathcal B(r)/r\) windows fail, by (1) on alternating windows. At every success, fix in advance **one** simple path for each of the increments
\[
                              \lceil r/20\rceil,\ldots,r .
\]
They are available by the specified tolerance. Different prices in a single window may have arbitrary common vertices and will never be used together. The open replacement portions at different windows are disjoint and avoid the whole P outside their own open intervals. For two consecutive windows a common internal site would shorten the \(2r\) steps between the extreme ends, and the same test works with an intervening gap. A geodesic vertex outside a window is at distance at least r from one end.

On all sites other than u,v, put one unit on every internal P site, and add \(1/r\) per occurrence as an **internal** site of a fixed replacement. Denote these preliminary weights by \(w_0\). They have total \(O(d)\), since there are at most \(d/r\) windows, at most r alternatives per window and at most \(2r\) sites charged on each. The actual weights in (3) will be \(r w_0/(c d)\) for a sufficiently small fixed c.

Consider any simple u,v path W of cost at most \((1+\epsilon_0)d\). Suppose \(w_0(W)< c d/r\), charging its internal sites only. Mark a window unusable if it failed or if over \(r/20\) of its fixed alternatives have an open site on W. No such site can be u or v. Then
\[
           r\,\#\{\text{unusable windows}\}
                   \le2\mathcal B(r)+20r w_0(W).                 \tag{5}
\]
Here and throughout, a replacement that stays within its own original window may reuse original sites in that window.

## 4. A collection of forward excursions

Split W at each visit to P. They are not assumed to occur in order. For a portion with signed forward progress l along P and true length a we have \(a-l\ge0\). The sum of these nonnegative quantities is at most \(\epsilon_0d\). There are fewer than \(1+cd/r\) portions by the original P weights. Take only forward portions with
\[
                           l\ge C_*r,\qquad
                             l\le a\le (1+\epsilon_1)l.          \tag{6}
\]
Their progress sums to at least \(0.9d\) at sufficiently small constants. Indeed all positive progress sums to at least d. The short forward portions cost at most \(C_*r+C_*cd\); the inefficient ones have total progress at most \(\epsilon_0d/\epsilon_1\). First fix \(\epsilon_1=10^{-5}\), then \(C_*\) in §2 sufficiently large, then \(\epsilon_0,c,c_0\) sufficiently small.

The forward spans in (6) cover coordinate length at least \(0.9d\) as well if the same losses total at most \(0.1d\). This follows by interpolating successive P coordinates: every cut between consecutive P sites must be traversed in the forward direction at some step. Greedily in descending l retain spans \([i,i+l]\) whose enlargements \([i-10l,i+11l]\) are disjoint from earlier retained enlargements. The retained lengths sum to at least \(d/100\). Indeed every discarded interval lies in the concentric triple enlargement of a chosen enlarged interval. Each retained W portion has open part off all of P.

Call a retained span clean when it contains at most \(l/(1000r)\) unusable windows, counting only full windows inside the span. By (5) the total length in spans not clean is at most \(1000(2\mathcal B(r)+20cd)\). After choosing c and \(c_0\) small enough, at least \(d/200\) length remains clean.

## 5. Closing at a prescribed power on one excursion

For one clean span, reset its first P coordinate to zero. Let its ends be a,b, its forward length l and its W portion Q. Let B be the greatest power of two at most l and \(t=\lfloor2B/5\rfloor\). Thus
\[
                       0.19l\le t\le0.4l,\qquad
                        2.5t\le B<2.5t+3
\]
at large l. Compare the P segment to the two geodesics from a and b to \(Q_t\), the site at coordinate t in Q. This triangle lies, with its r-neighborhood, within the f-coordinate range \([i-10l,i+11l]\) where f is distance from u. Indeed the geodesic lengths are at most \(2l\), and their starting sites have f-coordinates i and \(i+l\). Thus (4) applies across the clean list. At least one such span has its P site at t within distance \(\epsilon_1 l\) of the other two geodesics: otherwise \(d/200\ll\mathcal B(r)\) by (4), contrary to (2) for sufficiently small \(c_0\).

In that span,
\[
                               d_X(P_t,Q_t)\le3\epsilon_1 l .
\]
For a contact on the a geodesic its distance along that geodesic from a is at least \(t-\epsilon_1 l\), leaving at most \(\epsilon_1 l\) to \(Q_t\). On the b geodesic use the upper bound \(l-t+\epsilon_1l\) and the analogous displacement. Here P coordinates are still reset only for this span.

Take a shortest connector between these two sites. Trim it, taking its first Q hit and the last P-segment site before that hit. Its new price h is at most \(3\epsilon_1l\), and the contacts are at P and Q coordinates \(i',j'\) satisfying
\[
                    |i'-t|\le 3\epsilon_1 l,\qquad
                    |j'-t|\le 4\epsilon_1 l .
\]
For the Q coordinate, each of its subpaths has length at most the X distance between its ends plus \(\epsilon_1 l\), since otherwise shortcutting would shorten the a,b distance. The connector interior misses both arms after trimming. The two initial portions up to those hits and the connector give a simple cycle of price \(i'+j'+h\). In particular Q has no internal P visit and neither trimmed end is at a or b.

The remaining amount to B is between \(0.43t\) and \(0.57t\) at large l. In the P interval \([l/100,t-l/100]\) use all its complete usable windows. They have summed length at least
\[
                    t-2l/100-2r-l/1000\ \ge\ 0.8t
\]
for \(C_*\) sufficiently large. Their open choices

* miss Q by using only the preselected alternatives with no internal W site, together with the original interval,
* miss the connector since its sites have distance at most \(3\epsilon_1l\) from \(P_t\), and
* avoid all other fixed P portions and all open choices at different windows by §3.

Each increment menu contains zero and at least \(0.89r\) distinct positive integers at most r. Thus each gcd is one. Their width sum is at least \(0.89\cdot0.8t\). By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) the losses at the two ends are at most \(14r\) each, so the required amount is covered. These choices give exactly B on **one** actual simple cycle. This contradiction proves (3).

## 6. A near-minimum price for every avoided weight profile

The preliminary weight \(w_0\) of §3 depends only on P and its preselected paths. At unit base prices charge each internal site x of an arbitrary route the extra toll \(r w_0(x)\). The total extra toll assigned across X is \(O(rd)\), yet every u,v path now costs at least
\[
                           (1+\min(\epsilon_0,c))d.
\]
In particular no large supply of distinct paths through a small terminal set may be interpreted as a large supply of independent geodesics. The estimate was proved for near-shortest prices in an ordinary metric. It would be incorrect to require the same disjointness analysis for paths of arbitrary high cost.

## 7. Terminal sets, with the cut away from both ends

In (3) the weights can be supported where **both** distances to u,v exceed \(c_1d\), for some absolute \(c_1>0\) at the fixed inputs. Take \(c_1\) sufficiently small and \(c_0<c_1/10\). In §3 omit weights on P within \(c_1d\) of either end, and omit all window weights for windows touching the two end portions of length \(2c_1d\). The open supports of the remaining windows satisfy the required distance by their r-ball condition. Count omitted windows as unusable in (5) at an additional cost of at most \(4c_1d+4r\) in that formula.

For the excursion count of §4, only retain forward portions whose spans meet the open central interval of coordinates \((c_1d,(1-c_1)d)\). Apart from an excursion going directly from the left end strip to the right end strip, each has at least one end at a charged P site. There is at most one such direct excursion, since returning from the right strip to the left would cost more than \(\epsilon_0d\) in total excess. Thus the count before removing short excursions is at most \(1+2cd/r\). The total coordinate measure to cover decreases by just \(2c_1d\). With \(c_1,c,c_0,\epsilon_0\) sufficiently small the two target lower bounds \(d/100,d/200\) follow just as before. This proves the claim.

For any two sets A,B with \(d_X(A,B)=d\) and diameters at most \(\epsilon_2d\), apply this form at any attaining u,v with \(\epsilon_2\) less than both \(c_1/2\) and \(\epsilon_0/4\). Every A,B path of cost at most \((1+\epsilon_0/2)d\) can be prefixed and suffixed by shortest connections of length at most \(\epsilon_2d\) and simplified. Both new portions miss the weight support by their endpoint distances. Thus the same weights cut all these paths fractionally, on sites outside both terminal sets.

For exact shortest paths this gives an ordinary hit of order \(O(r)\), by applying vertex Menger to the directed shortest-path graph between the two terminal sets. In fact integrality at this last step follows directly from the total fractional bound and the equality of minimum hits and maximum disjoint path packings in the directed graph. No bound on length-constrained cut integrality is needed for the exact distance.

## 8. The inverse volume test

Suppose these near-shortest routes support fractional mass k at congestion one on ordinary sites, where the endpoints may be reused. One has
\[
                     \boxed{\displaystyle
      d\ll 1+z+
             n k^{1-Q}\ln^B(2n) }                              \tag{7}
\]
for \(2\le k\le d\), with increased fixed constants. Indeed take \(r=\lfloor c_2 k\rfloor\) at sufficiently small constant \(c_2\) in (3), and otherwise absorb bounded k directly by \(d\le n\). If (7) failed at a sufficiently large coefficient then (2) would hold with this r and (3) would bound k by less than k. In particular \(z=o(d)\) and \(k\gtrsim d\) require \(n\gtrsim d^Q/\ln^B(2n)\). If using the local logarithm in (1), use \(\ln(2k)\) in (7).

This applies at the **actual** order v of any [nested block](nested_lower.md#1-physical-statement-and-the-returned-alternative), charging its own losses \(z\le v^{1-a}\). For instance at \(d\ge v^\lambda\) with \(\lambda>\max(1-a,1/Q)\), every family there has normalized near-shortest capacity
\[
                        k/d \ll v^{\, (1-Q\lambda)/(Q-1)}
                                           \ln^{B/(Q-1)}(2v)
\]
when k denotes the largest possible mass with unit congestion. The endpoints may be entire small-diameter portions as in §7. The inequality upper-bounds physical traffic and lower-bounds the actual required order. It neither asserts that every shortest path needs many adjustable sections nor proves the existence of a family attaining large k. In particular the same two vertices may have many much longer connections.
