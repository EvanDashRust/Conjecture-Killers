# Holes and positive reversals on a dense powered matching

2 January 2027 UTC. Together with the [four-ear calculation](inversion_four.md) and [finite flux estimate](inversion_flux.md), this removes the completeness restriction on the **inversion components**, allows actual unmatched sites on both rails, and allows the permitted savings near the maximum to grow. The matching must still be geometrically private. Several possible ears sharing an open component cannot simply be counted as if disjoint.

## 1. Result

Take a longest terminal path Q of price P in a finite simple dyadic-free graph. Suppose no simple terminal price has saving in \((W,H)\) from P, for integers \(W\ge0,\ H>2W\). On disjoint rails in Q, oriented as in [the physical setup](inversion_four.md#1-physical-statement), take m records of a matching by genuine private ears of powered prices \(p_i\) (including 1,2). Let h be the total number of unmatched positions on the two rails, whose lengths in sites therefore sum to \(2m+h\). Assume each inversion has saving at most W. A sufficient condition is that the sum of the two rail spans is below H. With W zero the same result needs just zero reversal savings and longestness. Opening a longest cycle at a fixed omitted edge works for a gap on the cycle list as well.

For any fixed real \(A\ge1\), let \(n_*,S_*\) be the integers of [the finite flux result](inversion_flux.md#1-result) at **\(2A\)**. Set
\[
                   M=\lceil1000 A(n_*+1)\rceil,\qquad
                   C_A=1000(n_*+1)(M+1).
\]
Then
\[
       \boxed{\displaystyle
           m\ge C_A(1+h+W),\quad S\ge\max(M,S_*)
              \ \Longrightarrow\ \sum_i\min(p_i,S)>Am .}       \tag{1}
\]
In particular \(h+W=o(m)\) suffices for divergence of the mean at **any** cutoff tending to infinity. For an improved quantitative conclusion with logarithmic growth use [the two-shift refinement](inversion_log.md#3-all-scales-and-omissions). This estimate uses no bound on order or on the degrees, and no numerical cutoff for the one-defect comparison.

## 2. Pay all positive inversions by one headroom allowance

Suppose the stated sum is at most Am. Discard the at most \(A m/M\) records with \(p_i>M\). For an inversion of remaining records take its two closed rail intervals. Its total span l is the sum of their lengths in edges. Its saving satisfies \(s=l-p_i-p_j\). Process **positive** inversions only. Choose one of maximum total span, keep it, and discard from this selection all inversions meeting it in either closed rail interval. Continue until none remains.

The kept boxes occur in the **same** order on both rails. To see this inductively, consider just the boxes surviving the previous choices. Suppose when choosing one, a further box disjoint on both rails has the reverse order from it. The four records are in strictly decreasing target order along increasing source sites. The two outermost records in source order therefore form an inversion with strictly greater total span and positive saving. Indeed the saving on a decreasing chain is the sum of the successive savings plus twice the prices at all interior records. This larger inversion has survived. Every previously chosen box has both current boxes on the same side in source order, or else by the inductive order property they could not be reversed. On that same side in both orders the entire intervening intervals avoid the previous box. Thus at each step the larger inversion was available, contradicting maximality. This proves the induction, including its claim about all surviving boxes being on the same respective side of each chosen one.

Any sublist of kept boxes acts simultaneously. For one box, enter at its two lower coordinates, and use the two ears to emerge at the two upper coordinates, interchanging the rails. Between boxes follow both straight rail portions. Since both coordinate orders agree and the intervals are disjoint, this yields two vertex-disjoint paths from the outer ends to the two ends at the middle, in some pairing. Use the unchanged middle segment to join them and keep the flanks. This is one simple terminal path with saving equal to the sum of the chosen savings. If the kept total exceeded W, first crossing W by successive positive summands of size at most W would give saving in \((W,2W]\), impossible. At \(W=0\) there is nothing to process.

There are at most W kept boxes and their summed span is at most \((1+2M)W\). For each discarded inversion, charge both its records to the first kept box that met it. The discarded span was no greater than that box's span l. Thus on one of the two rails both endpoints lie in the kept interval enlarged by l both ways. These enlarged intervals have combined site count at most \(5l+2\le 8l\), including the kept tips. Each site names at most one record. So all endpoints of positive inversions can be removed at the **linear** cost \(8(1+2M)W\le24MW\) records. This does not multiply the headroom by itself.

## 3. Reassembling full strips without moving a tip

Let e count all records removed so far. We have
\[
                      e\le Am/M+24MW,\qquad h'=h+2e
\]
where \(h'\) is now the total number of holes. The [four-ear theorem](inversion_four.md) applies directly to the remaining records with their original prices and positions. The components in their inversion graph have sizes at most three and occur in identical consecutive **rank** blocks on both rails. A component split by a hole in either of its two actual site intervals is discarded. Different such components cannot charge the same hole, so at most \(3h'\) further records are lost.

Keep maximal runs of consecutive intact components with no gaps between them on either rail. There are at most \(1+4h'\) runs, since the initial holes and the discarded blocks each cause at most one additional separation. Each run is now a fully matched physical strip at its original lengths, translating the two starting positions independently. No short edge or new cycle has been inserted at a hole.

Even after dropping runs shorter than \(n_*\), the total discarded count is at most
\[
    e+3h'+(1+4h')n_* \le 10(n_*+1)(1+h+2e)\le m/2 .
\]
For the last inequality the terms from \(1+h+48MW\) cost at most \(0.48m\) and those from \(2Am/M\) at most \(0.02m\).
Each retained run has truncated price sum above \(2A\) times its own number of records by [the finite estimate](inversion_flux.md), contradicting the supposed total. This proves (1).

## 4. Large reversals between distant bins

Even the bound on **every** inversion can be omitted on a suitable density scale. Use \(H\ge10\) and cut the first and second rail into consecutive bins of at most \(\lfloor H/5\rfloor\) positions each. Write u,v for the two bin counts. No assumption on the size of inversion savings is needed in the following version:
\[
 \boxed{\quad m\ge 2000(n_*+1)(M+1)
                          (1+h+uv(1+W))
       \quad\Longrightarrow\quad \sum_i\min(p_i,S)>A m.\quad}   \tag{2}
\]
The same S threshold is used. Assume again a contrary sum and remove high prices as in §2. In each occupied bin pair trim the first and last
\[
                              t=W+4M+2
\]
records in **each** of the two coordinate orders. For a surviving record, on either side in either order it has a comparison record from before the trimming of price at most M in that bin pair at coordinate distance at least t. Here we use the set **before** trimming and after removing high prices. Such two records in one bin pair are necessarily in the same increasing order on both rails. Otherwise the reversal saves at least \(t-2M>W\) and less than H.

Suppose surviving records e,f from different bin pairs form an inversion, e first on the first rail. If their first bins differ, take a comparison record higher than e on the second rail, and one lower than f there. The different first bins separate the two pairs in the first coordinate as well. If the first bin agrees, the second bins differ, so take one earlier than e on the first rail and one later than f there. Again both pairs are separated in each coordinate. Within each pair the orders agree. In first-rail order these four records have relative target order 3412.

Use the actual [3412 path](inversion_four.md#2-one-four-ear-path). The saving is the sum of the four within-pair coordinate separations less the four prices. It is at least \(2t-4M>W\) and less than H by the bin widths. Thus no such surviving inversion exists. Inversions in a single bin pair all have saving at most W.

The proof of §§2–3 now applies with
\[
                         e\le Am/M+4tuv+24MW
                               \le Am/M+48Muv(1+W).
\]
The final estimate remains at most \(m/2\) using (2), since \(1+h+96Muv(1+W)\le96(M+1)(1+h+uv(1+W))\). This proves (2). For instance at \(H\ge\epsilon m\) and \(h+W=o(m)\) we have \(u,v=O_\epsilon(1)\). Thus for a fixed relative gap and sublinear tail the initial **global reversal restriction is unnecessary**, even if h is unbounded.

## 5. Physical scope

At a completed ball of volume at most \(A_0 R\), if the starts have depth margin at least S, the truncated sums are at most \(A_0R+m\). Indeed the first \(\min(p_i,S)-1\) open vertices on the different ears are different physical vertices in the ball. Thus a list of at least \(\xi R\) such powered ears fails the hypotheses of (2) at fixed \(A\ge1+A_0/\xi\) and sufficiently large fixed S. This is the [radial transfer of Vivian 839](https://github.com/EvanDashRust/Conjecture-Killers/blob/8e85bca6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-839.md) without requiring a nested order, equal prices, or a perfect matching.

The missing extraction is still substantive. A linear number of distributed positions need not cover two rails up to a small fraction of holes. A high-degree hub can receive many arms at the same site, and multiple passages through one component need not have disjoint open parts. Neither is covered here.
