# A finite-test obstruction from armed geodesic bins only

1 January 2027 UTC. This is the alternative needed after the [Pass 804 dependency audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md). In the special graph used to disprove a missing interval of signed prices there is no need to turn the surviving unarmed bins into positive **signed excess**. A single long unarmed segment with few bivalents contradicts the gap by **ordinary cardinality** instead. This uses neither the multiplicative ordinary margin nor a power saving for paths or circumferences. The remaining finite graph and arithmetic inputs are stated below.

## 1. A qualitative part of the deletion argument

The following statement uses [the one-apex matching](../../astra63/strong_apex_matching.md), [end access](../../astra63/apex_end_banks.md), [grid join](../../astra63/apex_grid_join.md) and only the **armed-bin** part of [the near-square argument](../../astra63/near_square_signed.md). All orders below are checked with a numerical witness cutoff N, possibly infinite. That is, no one-defect witness of order strictly below N exists. At no point is a bounded range through an unknown N absorbed by choosing a constant depending on N.

Consider a physical simple dyadic-free graph of order at most \(u\le2N\). Delete h sites Y. Measure distance D between two given connected sites after deletion. In that component at most z sites were below degree three **before** deletion. Suppose
\[
 \begin{split}
          & t\to\infty,\qquad \ln u=O(\ln t),\qquad
          u\gtrsim t^{2+\gamma},\qquad D\gtrsim u/t,\\
          & z=o(D),\qquad h\le t^{\theta+o(1)},\qquad
                         0\le\theta<\gamma .
 \end{split}                                                       \tag{1}
\]
Write \(M=\lfloor H^\epsilon\rfloor,\ L=\log_2(4+H)\), and choose
\[
      H=\lceil t^{1+\alpha}\rceil,\qquad \eta=\epsilon/20,
      \quad 0<\alpha<(\gamma-\theta)/4,\quad
       0<\epsilon<\min(1/10,\alpha/4,(\gamma-\theta)/(4(1+\alpha))).
\]
Then
\[
                  u H^\eta=o(DH),\qquad
               (1+h) M L^{1000}=o(D/H),\qquad H/t\to\infty .     \tag{2}
\]

**Claim.** On a shortest path for D, partitioned into H-level bins as below, all but \(o(D/H)\) bins have a through core with \(o(H)\) internal bivalents **after** deletion. A through core includes exactly the vertices and edges on some simple path between the first and last designated sites of its bin. Only whole bins are counted. The \(o(H)\) is uniform by choosing tolerances tending to zero sufficiently slowly.

Use distance levels in the punctured component from the initial prescribed site. Partition into H consecutive levels per bin, leaving at most two partial end bins. Choose the common shift minimizing the total number of vertices on first and last levels of bins, at most \(2u/H\) by averaging. In each full bin take the induced component of its H consecutive reference sites. Their end distance is exactly \(a=H-1\). All other sites between the extreme levels keep their entire star off Y. Mark the sites on the two extreme levels, the designated ends and all original low sites. The total is \(O(z+u/H+D/H)=o(D)\).

Restore the actual incidences to Y in a separate fold to one temporary site y for each bin. A bin can use an isolated y if necessary. Discard tests of order \(V>(H-1)^{2-\eta}\), and tests with more than \(o(H)\) marks at the chosen tolerance. By (2) this costs \(o(D/H)\) bins. We have \(V<N\) for large t since \(H^{2-\eta}=o(u)\) and \(u\le2N\). A duplicate or new dyadic opens to one power path between distinct Y sites, even at price two. These witnesses from different bins have disjoint open parts and at most \(O(L)\) power classes. At each price their projection is simple by doubling and dyadic-free by lifting. Its order \(h\le t^{\theta+o(1)}<N\) permits at most \(2h\) edges. This costs \(O(hL)=o(D/H)\) failed folds.

## 2. Which price results are actually used

In a surviving bin let P be a maximum through path after deletion of y, b its length, A its whole price set and g its difference gcd. The marks pay all low sites before deletion, apart from y. In the through core mark the joints of discarded components containing marks. At every other internal bivalent the incident edge to y or an unmarked attached part reaching y supplies the private decoration. Failure of an unmarked attached part to reach y is impossible by testing the piece with its sole joint and pruning a leaf joint if necessary. Thus the comparisons of [one-apex tiles §3](../../astra63/apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin) apply at their actual individual orders.

* The spread \(b-a\ge c_0 b\) uses the **maximum-price** consequence of [narrow decorations](../../astra63/narrow_decorations.md#1-the-statement). Its linear supply of distinct large decorations cannot fit in \(V=o(a^2)\). In that proof use only the maximum-price branch of §3. The separate branch invoking terminal omission for a statement about long internal cycles is unnecessary.
* We have \(1\le g<2000\). Indeed [the large-modulus service](../../astra63/damaged_gcd_service.md#setting) gives power offers at all but at most \(110l/g+O(1+z_{\rm bin})\) sites of one traversal of length \(l\ge a\). The total price of the arms is \(O(V+l)\) by disjointness with at most pair conflicts. Thus only \(o(l)\) offers cost above \(l/100\). The two-image test at the common folded y gives the contradiction in the cited tile proof.
* **If an unmarked decorated bivalent is present**, [bounded-modulus service](../../astra63/damaged_gcd_service.md#bounded-modulus) gives a traversal with a power arm whose doubled residue recurs among large powers modulo g. At gcd one one can take the decorating base itself. For the nonsparse pricing below first set aside the decorations of order above H. They cost only \(O(V/H)=o(H)\) further marked bases. If a remaining decorated base exists, the same service, followed by the [residue shortening](../../astra63/residue_prefix.md), gives an arm of price \(O(b)\) in the required residue, exactly as in [the arm qualification](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality).
* For \(|3A-A|-1\le b^{1-\eta}\), the hypotheses \(V\le b^{2-\eta}\), \(V<N\), \(z_{\rm bin}=o(b)\) and fixed \(\eta\) are precisely those of [the changing entry theorem](../../astra63/apex_end_banks.md#1-data-and-conclusions). There is one local simplification to its §3. When the fixed two-part \(q_0\ge4\) and the restricted core there has no unmarked decorated bivalent, all its bivalents are covered by \(O(1+L^{40})\) marks. The [finite clean-strand theorem](../../astra63/clean_strands.md) with **every** internal bivalent exceptional applies since all terminal prices agree modulo \(q_0>2\). Its explicit order bound contradicts the price lower bound \(b^{\eta/3}\). This avoids use of the unbounded-size embedded-loss theorem at that step. All comparisons for the matching, orders of its private rungs, local station turns and spread and cardinality tests remain strictly below N. The logarithmic correction on an approach uses just the selected rows of one bin. No conclusion about varying a through route and an end access simultaneously in one bin is needed.

These are the finite single-bin inputs. In particular no assertion \(b>(2+\lambda)a\) for a bin without a decoration is being made. The use of the cited proofs, including their finite combinatorial and additive dependencies, is a written implication, not a new formal verification.

## 3. Eliminating the bins that still have many internal bivalents

Here are the remaining numerical checks for [the ordered aggregate argument §§3–4](../../astra63/near_square_signed.md#3-sparse-bins-yield-real-openings). That argument through the end of the armed count uses the two inequalities (2), the bounds \(H-1\le b\le V\le H^2\), the spread and bounded gcd, and the actual accesses of §2. It does not require an estimate on the excess in a bin that is never used as an armed bin.

For sparse bins \(|3A-A|-1\le b^{1-\eta}\), a positive fraction gives at least \(D/(HL^3)\) with one orientation, one dyadic maximum scale \(B\le b<2B\), one dyadic span scale, one g and one recurring doubled station residue. The number of classes is \(O(L^2)\). The grouping into M successive original bins leaves order \(D/(HM L^3)\) blocks with at least \(M/L^4\) of those starts. A final incomplete block costs at most M by (2). In each selected block take the maximum through route at the selected sites as a baseline and keep all other geodesic portions. The selected starts have true spacings at least B and range at most \(4BM\). The two end prices are at most \(4B\), since the arm at the chosen station is at most b. Keep the starts with one common residue modulo g of position plus left access. The [grid join](../../astra63/apex_grid_join.md#1-ordered-setup) then gives a genuine dyadic opening between two restored actual labels. Only one end of one traversal per endpoint is used, and every intervening change is strictly internal to another bin. If no label exists there could not have been a sparse bin. With equal labels this is a forbidden cycle. With distinct labels the openings are private off Y, and their \(O(MH^2)\) prices allow only \(O(hL)\) openings by the same strict projection test. This contradicts (2). Hence the number of sparse bins is \(o(D/H)\).

Among nonsparse bins call a bin armed only when a decorated bivalent still remains after the \(O(V/H)=o(H)\) cost of removing large decorations in §2. At a positive density of such bins fix g and the two access residues. The [positive interpolation](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality) applies to each common dyadic maximum class B and g. It gives all g-multiples of changes from the minima up to endpoint losses \(O(B H^{3\eta})\), using \(|3A-A|-1>b^{1-\eta}\) and the spread. Groups of \(\lceil H^{4\eta}\rceil\) such starts of small total span give the same eligible dyadic in their common class, joining their two end accesses with the interior choices. For large fixed \(K_1\) the starts at \(B\ge K_1H\) thus number at most \(O((1+h)H^{4\eta}L+D/(K_1H))\), by counting long-span groups directly and applying the strict projection at each common power to the others. Since \(4\eta<\epsilon\), a fixed positive fraction of starts would still occur at \(b\le 2K_1H\). On dense M-bin blocks the [spacing calculation](../../astra63/near_square_signed.md#the-number-of-armed-bins) applies, since \(H^{1+3\eta}=o(MH)\), endpoint discrepancy \(O_{K_1}(H)=o(MH)\), and the attainable changes include a fixed positive proportion of the travel scale by spread and interpolation. As for sparse bins this gives too many disjoint openings.

This proves the claim in §1. Stop the use of the older proof at the end of its armed count. At each remaining bin all internal bivalents of its through core cost \(o(H)\), paid by the original marks, the attached marked pieces and the \(O(V/H)\) discarded large decorations. We do **not** use its unarmed multiplicative assertion (7), nor its final sum of signed excesses.

## 4. Testing a link chain instead of seeking an excess

Consider the literal chain of [the signed-shift gap test §4](signed_shift_gap.md#4-a-single-physical-cycle-and-one-distance-measurement), after removal of its closing link. All heavy parts include a chosen shortest passage of their original price \(d_e\le8t+1\). Light parts are single chosen paths. All parts meet only successively at their two end anchors. Restore the actual retained heavy-part incidences to the previously unavailable labels Y into a subgraph \(F^+\) of X, omitting other edges of Y. On removing Y the chain remains, its end distance D the exact sum of the through minima. Suppose (1) holds, the light length is \(o(D)\), and every heavy \(d_e>B/2\) with \(B\to\infty\). Suppose also no two alternative prices \(a,b\) on any one true heavy link give
\[
                           A\le 2|a-b|\le B                       \tag{3}
\]
where \(1\le A=o(B)\). Then these data are impossible. The same holds with \(A=1\) and an arbitrary growing lower cutoff B for the absence of signed prices.

Apply §1. In every bin the first and last potentially incomplete link portions together cost at most \(2(8t+1)=o(H)\). Indeed the chain is in series, and on the geodesic each visited part uses one true minimum. The distance coordinate of an anchor is its prefix sum. Every complete intervening heavy part thus contributes its whole chosen through path. Even when the induced bin keeps only some of that part, its own through core between the unchanged poles still contains that minimum traversal. It is a true subgraph of the original link. A replacement there extends along the rest of the bin. Its internal vertices have precisely the incidences supplied by this local through core when viewed in the entire bin through core, since distinct links meet only at their poles. This argument uses no charge on degrees at a cut site shared between consecutive links.

The total geodesic length in complete heavy visits within the surviving bins of §1 is \(D-o(D)\). The summed internal bivalent count in their own through cores is \(o(D)\). Thus some such visit has a through core G with \(r_e=o(d_e)\) internal bivalents. Mark also its two poles, at negligible additional cost since \(d_e\to\infty\). It has order at most \(8t+2<N\) and is simple and dyadic-free. With p the actual maximum between those terminals, \(p\ge d_e>B/2\). By [linear terminal cardinality](../../astra63/linear_terminal_unbounded.md#1-statement), its price set has at least \(c p\) members for sufficiently large tests, since \(p\ll |\text{price set}|+r_e+2\). This input uses the cardinality conclusion at the actual smaller order, not the ordinary margin.

But in each interval of at most \(\lfloor B/2\rfloor\) consecutive integers, (3) forces all prices present to have span less than \(A/2\). Thus at most
\[
                         O((1+p/B)(A+1))=o(p)
\]
prices occur in total. This contradiction proves the assertion. There is no need for the chosen through core by itself to have positive signed excess, for the price maximum to be small, or for the light and heavy arms to be switched simultaneously in the original graph.
