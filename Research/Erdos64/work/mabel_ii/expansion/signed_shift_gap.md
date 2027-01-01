# Short signed prices on every trial

1 January 2027 UTC. This applies [the heavy-cycle test](gap_support.md) and [the station coordinate calculation](theta_prices.md) to the **same trial**, with the remaining unavailable contacts charged as repeated vertex deletions in [the signed power bound](signed_power.md).

## 1. Hypotheses and conclusions

Take the trial setting of [the station proof](theta_prices.md#1-setup) and [the geometric argument](gap_support.md#1-data). Let X be the original physical graph of order \(u\le2N\) with \(d_0\le C_0 u/t\) sites of degree below three, \(k=u/t,\ k/t\to\infty\). We require the comparison with \(d_0\) only for X. Let P be the working graph and E the earlier stable working graph. The cumulative explicit omissions Q and the surviving neighbors in P of implicit losses together cost \(o(k)\), with the rank and stabilization budgets specified in the cited proofs. Let Y be the actual labels outside E which are already reserved. Assume
\[
                    u^{1-\beta}(1+|Y|)^\beta=o(k),              \tag{1}
\]
where \(\beta>1/2\) is the [signed exponent](signed_power.md#1-result). We use the ordinary three-exit offers with cutoff \(R=Ct\lceil\log_2(2u)\rceil\) and the exterior offers of [the activation test](theta_prices.md#3-licensing-every-offer) at fresh labels. These tests are **individual alternatives**. Write J for the logarithmic sumset depth in [price stabilization](stable_palette.md).

Every such trial, at sufficiently large t, supplies the following **signed sums of at most \(40J\) actual available switches**, repetitions allowed just in the arithmetic.

1. There is a positive sum at most a fixed \(D_0\), depending only on the fixed constants including \(C_0\).
2. Writing \(Q_*=1/(1-\beta)\), for every fixed \(1/(Q_*+1)<y<1-\beta,\ 0<x<((Q_*+1)y-1)/2\), there is a positive sum in \([t^x,t^y]\). The order threshold can depend on x,y.

These are virtual numerical witnesses. The [one-batch transfer](expander_signed_scale.md#1-an-adaptive-batch) produces genuine on/off alternatives at this scale even when the witnesses themselves vary with the trial.

## 2. Literal doubled prices

For any T edge ab choose its minimum passage. Suppress the entire open link, including a direct link if present. T minus this edge remains 2-connected and has two internally disjoint a,b paths. In the suppressed working graph choose two such paths of combined length \(O(t\log(2u))\) by [the short-rank bound](../short_rank.md#1-the-rank-bound), taking a,b as two ordinary deletions and their neighbors as possible internal starts and ends. The suppressed graph has expansion at least \(1/(32t)\). The paths project to distinct T paths of at least two links each. Their interiors are disjoint, and they cannot use the same old link as there is no remaining link ab. The three branch sums with the chosen passage are all lengths of simple cycles with at least three current anchors. Thus \(2d_e\) is a signed sum of at most nine offers. In the same way any true T cycle at minimum prices of length at most R has length given by three signed offers.

## 3. What denial of an interval means on a long link

For assertion 2 put \(A=t^x,\ B=t^y\). Suppose the indicated signed sums miss \([A,B]\). Then every link has \(2d_e<A\) or \(2d_e>B\), and no minimum-price T cycle has cost in this interval by §2. Exclude \(o(k)\) anchors exactly as in [the sparse losses calculation](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses). In particular these include both ends of links containing a surviving neighbor of an implicit deletion in the open part, and both ends of every link having an otherwise unavailable private label in \(Q-Y\). The former cost at most twice the surviving boundary size and the latter at most \(2|Q|\).

On a heavy link avoiding these exclusions take the chosen minimum passage of length d. Let I be the reached positions of [that calculation](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses), allowing a different partner link per station. Every \(2i\) for \(i\in I\) is a signed sum of at most \(18J\) current offers. For two such positions \(2|i-i'|\) therefore cannot lie in \([A,B]\). Divide the ordered positions into intervals of at most \(\lfloor B/2\rfloor\) consecutive integers. The reached positions in any such interval have diameter below \(A/2\). Hence
\[
                 |I|=O\big((1+d/B)(A+1)\big)=o(d)              \tag{2}
\]
uniformly since \(d>B/2\). No joint use of the two stations is assumed. Signed differences only exclude distinct numerical values in the hypothesized gap.

In assertion 1 instead suppose no positive signed sum through \(D_0\) exists. Every d exceeds \(D_0/2\). Use every edge as heavy. The same separation applied to any two reached positions gives
\[
                            |I|\le 1+2d/D_0 .                    \tag{3}
\]

## 4. A single physical cycle and one distance measurement

In the gap case take the [cycle found after reoptimization](gap_support.md#5-rerouting-with-a-linear-bill-inside-each-short-class). Its heavy through minima sum to D with \(D/k\to\infty\), and its light minima sum to \(o(D)\). In the bounded case just prune off the \(o(k)\) exceptional anchors, take a long cycle of the new skeleton and project to T as in [the coarse path argument](gap_support.md#4-a-coarse-path-with-many-heavy-steps). Here no contraction is needed. The cycle has at least \(c_* k\) edges for an absolute \(c_*>0\), all heavy, so \(D\ge c_* k D_0/2\). The constant \(c_*\) does not depend on \(D_0\).

Omit one complete heavy link from this cycle and reserve its minimum passage as a closing path. Its price w is at most \(8t+1=o(k)\). In all other heavy links keep the shortened **regions** of [the station proof](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses), containing their selected minimum passages. In the light links keep only minimum paths. The remaining chain is literally a series of subgraphs meeting only at consecutive endpoints. Call it F. Restore just the actual incidences to Y at open sites of the retained heavy parts, using the real Y, obtaining \(F^+\subseteq X\). No new vertex or synthetic label is used.

After Y is deleted, the distance between the two chain ends is
\[
                        D'=D-w+\sum_{\rm light}d_e .
\]
Indeed every chosen minimum is still present and no through option of any part was made cheaper. Every simple chain-end path in F closes with the reserved path to give a genuine physical simple cycle. The number z of sites of F below degree three **in \(F^+\)** satisfies
\[
 z\ \le\ d_0+\#\{\text{T vertices on the cycle}\}
                   +\sum_{\rm light}d_e+\sum_{\rm retained\ heavy}|I| .
\]
Every original missing neighbor of a retained heavy open site has either been restored, was charged at a reached station, or occurred at an excluded link. The latter links are never used on the heavy portions. All contacts at anchors themselves are paid. There is no degree factor for Y.

In the gap case we get \(z=o(D')\). In the bounded case we have \(z\le C'(1+C_0)D'/D_0\) for a fixed \(C'\), by (3) and the length lower bound per edge. Apply [the powered signed-distance test](signed_power.md#1-result) on \(F^+\), with the one terminal pair in F. By (1), its true terminal menu has signed excess at least
\[
                           cD'-C z-o(k).
\]
This exceeds w in the gap case, and also in the bounded case upon first fixing \(D_0>4CC'(1+C_0)/c\) and taking t large. The chosen interval translated by w therefore reaches twice its lower endpoint. It consists of genuine cycle lengths and hence contains a forbidden power. This contradiction establishes both assertions.

The proof needs no assumption that Y is small in incidences, that every unused branch is short, or that a sequence of cycles used to produce signed prices can be physically joined. The only actual large cycle in the contradiction comes from one selected projected cycle, one compatible rerouting and a single chain traversal.
