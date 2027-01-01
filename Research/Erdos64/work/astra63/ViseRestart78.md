# Operation Vise · restart 78

1 January 2027 UTC. **No complete proof of the unrestricted conjecture and no verified counterexample.** Read [77](ViseRestart77.md) for the four residual radial keys and the growing-radius bound, [76](ViseRestart76.md) for the logical ceiling **with** an integer window premise, and [the dashboard](ViseFrontier.md) for comparison classes and outstanding independent problems. This is a checkpoint of written proofs, with separate arithmetic and finite verification programs. No new formal certification.

## 1. Serial regions in slowly growing balls

At d3dcc00a [thin balls](thin_balls.md) uses the all-scale packing estimates and the genuine signed connecting forest. In a graph of minimum order in either the full or the one-defect comparison, let n count sites and R denote **radius** in this paragraph only. For some fixed positive \(\epsilon\), and \(1\le r\le R\),
\[
 \begin{aligned}
 \#\{\text{disjoint r-balls of order at most } r^{1+\epsilon}\}
                 &\ll n\log(2+r)/r^2,\\
 \#\{x: |B_r(x)|\le m\}
                 &\ll nm\log(2+r)/r^2
                       \qquad(m\le r^{1+\epsilon}).
 \end{aligned}
\]
The first count refers to any one disjoint collection. Thus even one small ball forces near-quadratic **ambient order** in its scale. The constants are not evaluated. No unconditional pointwise lower bound of order \(r^2\) on the ball is implied.

Choose one thin shell and root the retained block tree at the ball center. Every route to a first shell mark must accumulate a linear amount of positive interval excess on full serial regions, after the individual block losses. Each region has a real bypass because its successive blocks have an internal joint. Split one unit of probability at every fork. Chains of comparable probability are an antichain, so the square-root forest bound is summable over all probability ranges. The true unrestricted cutvertex case reduces to its two one-defect blocks.

[Pass 694](https://github.com/EvanDashRust/Conjecture-Killers/blob/40955d63/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-694.md) gives the independent radial rank ledger and the first many-root growth estimate. [Pass 695](https://github.com/EvanDashRust/Conjecture-Killers/blob/a506b369/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-695.md) separately bounds the **number of blocks** in a clean run required locally, and delays its outside bypass in a small larger ball. Do not replace the block count by the sum of through maxima in that direction. The complementary problem is to exclude a long full string whose exterior takes a very long detour. The two results leave that possibility.

## 2. The five-site row at radius six

Use [the radius-five proof](outer_short_proof.md), [the exclusion through six sites](sixth_ranks.md) and [the forced configuration](sixth_bank.md). The first 811 eliminations in Vivian's [692](https://github.com/EvanDashRust/Conjecture-Killers/blob/fd67f5d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-692.md) were independent of a minimum realized key. The further exclusions on 50, 272 and 399 require that minimum. The only possible minimum 402 forces the eight-site configuration. Other realizations of any of those four keys are **not** excluded merely by the minimum test.

* At 936aa2be [joint extensions](sixth_fan.md). Of 27 initial cases, five were refined to 47. Just four of those survived this stage, all from case zero. This forces three pairs of disjoint three-edge ascents to z. At four different height-three sources use one common parent assignment for the outside region. Shared segments going to the same destination are permitted. The joint list has 73 entries. The [selected replay](sixth_fan.txt) verifies 62 of them and leaves **indices 1, 4, 7, 8, 15, 18, 21, 22, 35, 38 and 39**. All eleven additional attempts in the later 1.9-billion-tick survey were also inconclusive.
* At 20778477 [a single possible destination](sole_destination.md). Giving the root first priority and then the four present parents shows that one fixed source x has only z as possible destination, **over all choices**. Its descending part U has no alternative ascents. Every exterior edge other than to x crosses horizontally at level zero and has an outside end reaching only z. Distinct sources of this kind cannot share any rising tail of those exit arms before z.
* At 593eec02 [the short boundary](short_boundary.md). For one actual exit ab fix the x and z ascents. At an opposite branch the same parent choices give an extension through a disjoint arm of cost eleven from the other port to z. The complete A,C turn list gives x,z prices 15 through 20. Adding ab and the five-edge ascent gives an exterior interval 21 through 26 at the internal x,a test. Thus every price from six through eleven is impossible. A gap argument at the fifth vertex forces **every** internal x,a path to have length three, four or five. Every edge of this x-region lies on one such route.

The whole five-site row remains open, hence cannot yet be used at four. Try to classify these bounded-depth regions by the contact sets at heights zero and one. Combining internal paths needs their actual meeting heights on the x and z sides. In particular two exit edges with coherent first-meeting heights i,j have \(i+j\notin\{1,3,7\}\). More precise restrictions should come from changing the internal arm while retaining the two real destinations.

## 3. Limits and next review

The [general pricing bounds and exact scopes](ViseRestart76.md) remain in force. No absolute unconditional ceiling on logical circumference M or order is obtained. Neither an asymptotic exclusion nor an interval test for the larger comparison class would settle a first finite failure automatically. The certified floors remain 41 for circumference through two bivalents, \(N_2\ge41,\ N\ge42\), 29 for the specified vertex deletion, and \(P\ge20\) for rounded demand. Eastern \(15e\le28n\) is solely at the order-then-size unrestricted minimum. Partial marked-leaf and rounded counts do not raise any of these floors.
