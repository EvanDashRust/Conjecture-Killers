# One reset beyond the half exponent for bounded-stretch prices

2 January 2027 UTC. At the original scale r an obstructing internal site now needs a first ear of at least t. When the shortest such ear is much longer than t it can pay by another poor geodesic at a lower price scale, charged **once for the whole node** at every noninitial depth. All other choices give a smaller price budget on the original path. This yields a further iteration in the actual protected distance test.

## 1. Statement

Use [the price parameters](ear_price_budget.md#1-parameters-and-cap) and the hypotheses of [the aggregate rank test](aggregate_intervals.md#1-statement-with-a-reusable-input) at \(2\le q\le4\), taking its rank premise (1) through the stated q. Assume the [difference-count inputs](price_difference_seed.md) and [the physical rail count](shared_cheap_full.md) under their numerical guards. On any collection of geodesic root sections P of length \((200A+1)r\) with pairwise disjoint closed \(30Ar\)-neighborhoods of their central r edges, let \(b_0\) count poor roots as in the price parameters. We claim
\[
                  \boxed{\displaystyle
                      b_0 r\ll 1+z+n r^{-q} L_r^C}
\]
for a fixed C. Use \(L_r=\ln(2r)\) in the local-log case. In the global case use \(L_r=\ln(2n)\) and require \(r\ge L_r\). It suffices to prove the result at sufficiently large r; the buffers make it trivial on bounded scales.

The claim applies to successive sections on **one original geodesic** with the rest of that geodesic held fixed. Indeed their central neighborhoods are disjoint by geodesicity. In the disjoint-domain application, the central geodesic of each domain has these neighborhoods available inside its own graph at sufficiently large distance, using only complete buffered sections in its central quarter. The proof of the neighborhood clearance is the same as in [the earlier seed](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window).

## 2. The short rounds

Put \(\omega=\gamma+\theta-1+2\epsilon<\beta\), and choose a fixed \(0<b<1\) so close to one that \(\nu=\beta-\omega/b>0\). Take h sufficiently large for \(\beta+(h-1)\nu>q\), then the constants of [the multi-scale budget](ear_price_budget.md). Write
\[
           E_0=1+z+\tau_r,\quad
           b_j=\#\text{nodes reached after j short ears}.
\]

On each poor root, ignore the irregular positions, \(o(r)\) sites. Also first select the disjoint positive changes and discard the nearby positions as in [the geodesic start](cheap_geodesics.md#2-starting-the-branching-without-losing-a-power-of-k). Here \(L=40(h+1)t,\ kt=o(r)\), so fewer than k selected ears cost \(o(r)\) sites in the discard. These moves fit the new buffers and cap. Use the same four cases at \(D=r\), always using a shortest qualifying ear in case 1. The separated sublist of that case costs at most two starts per choice by the original three-leaf test. Among the choices, count long stops (length at least S) by \(e_0\). Count the others by \(b_1\). The powers, low sites and tested rows on the initial paths have exactly the same accounting as before, yielding
\[
                         b_0 r\ll b_1+ e_0+E_0 .               \tag{1}
\]
Here we included the old \(O(b_0)\) term on the left at large r. Use only the central portion with a step at either end in the rank test, as before.

At a node after \(1\le j<h\) short ears, test the first \(t-1\) open sites of its latest ear. If **any** tested site admits a long stop under the shortest qualifying choice, keep one such record and stop the entire node. Let \(e_j\) count these stopped nodes. Every record uses a shortest B ear through its own start among all lengths at least t.

At the other nodes, every case 1 choice has price below S. Run [the difference forest test](price_difference_seed.md#1-count-differences-on-each-window) with K in place of k by §2 of the multi-scale budget. Its case 1 separation uses only the first neighbors of the chosen short ears, its incomplete case 4 uses the full original threshold r in the rank test, and all repeated actual powers use the short cutoff t. In detail, a separated choice costs at most \(O_b(K^{1/b})\) starting positions in its tree, and the entire full-type contribution at a node is \(O_{b,h}((K\ln^2(2r))^{1/b})=o(t)\). The sites and missing rows used in the rank test are separated at this depth by the [common base argument](cheap_branches.md#3-separation-across-a-whole-tree), since each application begins within t steps of its predecessor. No later initial portion of a large stop is used in this rank graph.

Absorbing the full-type term and the component counts, we get
\[
             b_j\le e_j+O_{b,h}\big(r^{-\nu}(b_{j+1}+E_0)\big).
\]
The final first \(t-1\) sites give \(b_h\le n/(t-1)\). Therefore
\[
                  b_0r\ll E_0+n r^{-q}+\sum_{0\le j<h}e_j.      \tag{2}
\]
The loss of one whole branch at a long stop has been charged without relying on any other success at that node.

## 3. Paying for the stops

For each j separately take the long stops with lengths in one dyadic bin \([M,2M)\), \(M\ge S\), through \(4r\). The number of bins is \(O(\ln(2r))\). By [the new middle estimate](ear_restart.md#2-keeping-the-middle-portions-apart), distinct middle sections in the same original root have distance greater than \(M/50\).

For \(j=0\) this uses the first-neighbor separation on P. At later j the two chains diverge at a prior short selection, and the access paths back to that common base give the second configuration of the middle estimate. The one-record rule at noninitial nodes ensures the divergent chains exist. Different initial roots are already separated at the required scale, since all middles are within \(4r+ht\) of the central steps.

From each selected stop there is one poor buffered section at
\(s=\lfloor S/(10^5 C')\rfloor\)
and exponent \(\sigma<1/2\) by [the smaller test](ear_price_budget.md#3-large-first-ears-give-poor-geodesics-at-a-new-common-radius). The \(10(h'+1)s\)-neighborhoods of their new central steps are disjoint. The [earlier difference count](price_difference_seed.md#1-count-differences-on-each-window), with depth chosen at \(\sigma,q\) as above, therefore bounds the count at this bin by
\[
                             O((1+z+\tau_s+n s^{-q})/s).
\]
The count is in the same host X, using the same z. No free assumption on the internal degrees of a stopped ear is made. In the global-log case \(s\) may be below \(L_r\), but the rank test then contributes \(O(zL_r/s^2)\) to this count. Since \(L_r\le r\) and \(2\gamma>1\), even after summing over bins this is \(O(z)\). In both log conventions
\[
                     \ln(2r)\,s^{-q-1}\ll r^{-q}
\]
by \(\gamma(q+1)>q\). Summing over all the bins and fixed depths and using (2) proves §1.

## 4. Next exponents

Apply [the difference packets](price_difference_seed.md#2-from-differences-to-simultaneous-prices) at any fixed \(\alpha<\theta\), then use [aggregate intervals](aggregate_intervals.md). The changed section length \((200A+1)r\) is a fixed multiple of r, so the fixed positive seed gain can simply be decreased before choosing the first crossing fraction. At each application set \(r=\lfloor c d^{1/(2-\alpha)}\rfloor\). In the global-log case, where the required comparison \(r\ge L_r\) or the larger multiple required for the middle test fails, the global-log aggregate bound already holds by disjointness on increasing its log exponent. The local version needs no dependence on n for that check. Thus the new aggregate exponent is \(1+q/(2-\alpha)\), and the [quotient argument](quotient_iteration.md#3-back-to-short-span-codimension) gives the corresponding rank estimate. For the local logs we stay below 4, the exponent used in the girth localization.

The supremum at a given q in this one-reset argument is
\[
                        F(q)=1+\frac{2q(q+1)}{3q+2}.
\]
It exceeds q exactly for \(2\le q<(3+\sqrt{17})/2\). Starting with two, or with the earlier rates above two, a finite number of applications suffices to reach every fixed
\[
                 2<Q<\frac{3+\sqrt{17}}{2}.
\]
For example at each step use an intermediate value strictly between \(q\) and \(F(q)\), their midpoint, weakening a better available rate when necessary. Hence with the strict slope and comparison hypotheses of [the prior iteration](price_difference_seed.md#3-iteration-consequence), a single protected test works at \(d\ge C_a(z+n^a)\) for every fixed \(a>(\sqrt{17}-3)/4\). This last threshold is about 0.2808 in the order exponent. The conclusion concerns true lengths on a prescribed pair, without a connectivity conclusion for arbitrary subsets.
