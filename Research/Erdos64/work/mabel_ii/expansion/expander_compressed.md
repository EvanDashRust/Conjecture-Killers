# A second shortening of the expansion bound

1 January 2027 UTC. This combines [rank-protected buffers](expander_shield.md), [short fans](expander_short_fans.md), [several arithmetic scales](expander_multiscale_switches.md) and [logarithmic exterior visits](optional_batches.md). The preliminary [two-fifths theorem](expander_two_fifths.md) does not require this last improvement. Here both the number of ordinary stages and the geometric cost per stage improve.

## 1. Result

Use the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N, possibly infinite. Take \(0<\delta\le1/4\) no larger than the [all-scale path exponent](../../astra63/all_scale_paths.md#1-the-result) and the [signed-distance exponent](signed_power.md#1-result) \(\beta=1/2+(\delta/4)^2/10^5\). Set
\[
  p=3-\beta-\delta,\qquad a=1/p>2/5,\qquad
  L(u)=\lceil\log_2(2u)\rceil,\qquad F(u)=u^{-a}L(u)^{72a}.
\]
For every simple dyadic-free X of order \(2\le u\le2N\) with d sites of degree below three,
\[
                      \operatorname{exp}(X)=O(d/u+F(u)).          \tag{1}
\]
Here expansion uses distinct outside vertices at all nonempty sets up to half. On growing sequences with a 2-connected block of order \(\Omega(u)\), \(d=o(u)\) and expansion \(\ge\alpha\ge c F(u)\) for fixed positive c,
\[
                        d/(\alpha u)\longrightarrow\infty.         \tag{2}
\]
At either order minimum of order n expansion is \(o(F(n))\) and a balanced separator has size \(o(n F(n))\). For any fixed power exponent below a the logarithm can be omitted. The physical thresholds and \(\delta\) in these statements are unevaluated. No absolute ceiling follows here.

## 2. Scales and admissible paths

Make the changes below to [the proof with one permanent contact](expander_two_fifths.md). In the structural argument X is 2-connected, with \(u^{1/4}\le t\le C_0/F(u)\) integral, expansion at least \(1/t\), and \(d\le C_1 u/t\). As there \(C_0,C_1\) are arbitrary fixed constants, \(L=L(u)=O(\log t)\), and now \(u\gtrsim t^p L^{72}\). Use the following scales, rounding up:
\[
 \begin{aligned}
  r&= t^{1-\delta}L^{40},& D&=t^{1-\beta}L^4,& R&=r L^2,\\
  M_0&=t^{2-\beta-\delta}L^{50},&
  M_1&=t^{2-\beta-\delta}L^{53},\\
  f&=u/(tL^9),& K&=u/(tL^{12}),&
                     k_i&=u/(tL^{16+4i})\quad(0\le i\le3).
 \end{aligned}                                                    \tag{3}
\]
Here K is the permanent rank and \(k_0,\ldots,k_3\) are the moving and three fresh ranks. We have
\[
 \begin{gathered}
     D=o(r),\qquad R=o(t),\qquad
     RDL=o(M_0),\qquad tL^{24}=o(M_0),\\
     M_0=o(M_1),\qquad M_1=o(K),\qquad K=o(f),\qquad
     tL^{24}=o(k_3).
 \end{gathered}
\]
The last inequality uses \(2-\beta-\delta>1\). The stabilization history through one trial has \(q_0'=O(fL)=O(u/(tL^8))\) explicit losses, \(o(u)\) further implicit losses and surviving implicit boundary at most \(q_0'/3\).

Every \(O(u/t)\) disjoint paths in **any** subgraph of X have summed order \(O(u t^{-\delta})\) by applying the original path bill in X. Therefore there are at most \(O(u/(tL^{40}))=o(k_3)\) disjoint paths each having order at least \(r/2\). Test first just \(\lceil u/t\rceil\) of them if necessary, then divide the bill by \(r/2\). There is also a ball of radius r missing \(o(u)\) sites of any graph on \(u-o(u)\) sites under consideration with expansion at least \(c/(tL)\). Indeed in [the averaging proof](expander_sparse_buffers.md#2-a-near-uniform-endpoint-from-most-individual-starts) this calls for \(O_c(tL^4)\) rounds, each having \(O(u/t)\) disjoint paths. The mean expected length is \(O(t^{1-\delta}L^4)=o(r)\), enough for the ball. At the working graph rate \(1/(4t)\) use the unchanged \(O(tL^3)\) total visit bound and [individual endpoint estimates](expander_multiscale.md#2-individual-starts-and-long-disjoint-paths).

## 3. Short buffers despite large ranks

Use the proof in [the separator construction](expander_shield.md#1-a-connected-set-of-specified-rank). The holes before a choice have size \(O(k_0+tL^{23})\) at the transient stages. Thus at their base rate \(1/(16tL)\) the total losses after further fresh pruning are \(o(u)\). At the permanent choice the base rate is \(1/(4t)\). The following changes give every actual tree diameter and law path length \(O(r)\).

1. For choosing the connected prefix of rank \(k_i\) or K, take a breadth-first tree just in the radius-r bulk ball of the auxiliary fresh pruned graph. Its full prefix is unavoidable since its order is \(u-o(u)\). If the moving root is prescribed in the reset, require it to be in a fixed such ball of the new J. This requirement costs probability \(o(1)\) at the preceding arriving law since its per-site endpoint bound is \(3/u\). A breadth-first tree from this root through distance \(2r\) still reaches the whole specified bulk ball.
2. In the k-flow from this prefix to the giant beyond its rank separator, at most \(O(u/(tL^{40}))=o(k)\) paths have length greater than r, for any one of the ranks \(k\ge k_3\). This holds by §2 for the actual disjoint linkage. Keep the others to the first separating gate. The tree includes all but \(o(k)\) sites of its own separator. Its internal diameter is \(O(r)\).
3. For the k-flow to any target of at least half the pre-deletion graph, the same count permits retaining at least \(k/2\) paths of length at most r. The mixed law therefore has length at most r, visit probability at most \(2/k\) and endpoint probability at most \(3/u\). In particular \(2/k=o(1/(rL^2))\).

All nested suffix tests of [the simultaneous proof](expander_shield.md#4-simultaneous-protected-suffixes) hold with (3). Each later separator costs a vanishing fraction of each earlier capacity, and the part of its own separator a tree misses is negligible relative to its own capacity. The permanent law pays all earlier off-tree material \(O(M_1)\). At the moving law the last attachment and initial or optional queries are allowed size \(O(tL^{23})\) by \(k_3\gg tL^{24}\). The resets have length \(O(r)\) with the indicated extra bulk endpoint requirement. The actual moving path still stops on its first visit to the newly held tree. No order bound on the tree smaller than its natural \(O(tL(k_0+tL^{23}))\) at a transient stage is used.

## 4. Short ordinary geometry and the full gcd

In an ordinary trial use the three fresh buffers and obtain P as in [the one-permanent-end proof](expander_two_fifths.md#3-actual-exits-and-updating-a-path). The union of explicit lists before additional testing costs \(O(K)=o(f)\). The three laws have the hypotheses of [the short fan theorem](expander_short_fans.md#3-bad-starts-and-the-cost-of-avoiding-short-connections), using for W there the actual E sites off the committed material and all current trees. In that theorem take sample size \(m=\lceil u/(tL^5)\rceil\), simultaneous deletion allowance \(q_0=\lceil u/(tL^7)\rceil\). Each sample hits a given bad start's personal list with probability \(O(L^{-2})\). Also \(q_0L=o(m),\ tq_0=o(u),\ fL=o(q_0),\ m\gg t\). The L grouped cuts together cost \(O(u/(tL^{39}))=o(f)\), by the disjoint path bill divided by r. The fan proof therefore gives an additional working graph I, with all its anchors having three disjoint exits of total cost \(O(r)\) to the three new buffers, in the **larger** W. In particular each simple cycle on at least three of those anchors has its own three short exits trimmed to last visits.

Use [the ball gcd comparison](expander_multiscale.md#a-ball-with-the-correct-gcd) in I with radius r. The vertex cut and long-link removals are \(O(u/(tL^{40}))=o(f)\) by the same long disjoint path count. They belong to the **same** trial for stability. Thus the simple lifts of price at most \(512r\) in its ball test have gcd H. The selected cycles themselves lie in I before the ball removals, so the short exits just proved apply. This also shows \(H\le512r\), with no preliminary comparison between those scales required.

For the short arithmetic input apply [the arbitrary deletion estimate](expander_short_modulus.md#1-rank-on-a-trial-and-on-its-genuine-skeleton) in I at price D. The cumulative explicit bound still includes the fan cuts. The binary codimension of the D-short span in its skeleton is
\[
                  O(u(L/D)^{1/(1-\beta)}
                           +u t^{-\beta}L/D)=o(u/t).
\]
As in [the medium-scale argument](expander_multiscale_switches.md#2-an-actual-range-of-medium-test-cycles), this gives a short test with a positive offer at most D and a cycle of price in \([B',10B']\) at every scale \(B'=2^jD\le R\). The comparison pruning of that argument uses no H stability. The actual tests lie in I, with the same short exit guarantee. The eligible positive changes from these cycles and the full ball gcd list have common gcd H by the provisional closure of [the arithmetic proof](expander_two_fifths.md#4-the-arithmetic-list-and-a-prescribed-return). No conclusion on the long alternatives of the D-short signature groups is needed here.

Use [the progression argument](expander_multiscale_switches.md#1-adaptive-arithmetic) at \(D,R\) to obtain \(O(DL)\) ordinary renewals. Each has support \(O(R)\), since the cycles cost at most \(10R\), exit paths \(O(r)\), joins and resets \(O(r)\). For each join take a radius-r bulk ball inside the auxiliary pruned P off the new material and land both law suffixes there, using their endpoint bounds. Thus also the no-switch renewal and final join cost \(o(R)\). They use [the physical contact reset](expander_shield.md#5-renewing-one-moving-contact-at-full-rank).

## 5. The longer tests and the total budget

For the **initial pair only** and for each optional visit retain [the full-rank linkage bound](expander_two_fifths.md#3-actual-exits-and-updating-a-path), including suppression of the chosen whole links. Its cost \(O(tL^{16})\) suffices by (3). The weaker contact laws used there are available. A bounded-H shared rich label is outside E by [the two-path substitution test](expander_two_fifths.md#6-bounded-h-and-paying-the-marked-deficit). There is therefore never a query omission inside either initial held tree.

Use [the logarithmic visit argument](optional_batches.md) before the ordinary stage whenever the large-H label test is required. At the stopping certificate there are few exceptional anchors and the same charged path bound as in [the matching proof](expander_two_fifths.md#6-bounded-h-and-paying-the-marked-deficit). At a continuing stage the usable choices include both a same-sign and an opposite-sign pair on each repeated signature. The opposite-sign choice first certifies that the label is exterior to E. Either can be installed individually at the same geometric price by the two-exit procedure. The actual optional supports, including unused alternatives and the one consumed label per step, are paid. In a completed cycle their on/off residues add by the anchor decomposition even if a same-sign offer is not itself a twice-power.

There are \(O(\log(2H))=O(L)\) optional visits and \(O(DL)\) ordinary steps. Their total cost including the initial pair and all reservations through any prefix with a provisional closure is
\[
                     O(tL^{17}+RDL)=o(M_0).                       \tag{4}
\]
This justifies the history bounds and the rank tests inductively. Empty optional lists first give the returns from \(M_0\) through \(M_1\) in the prescribed residue and the cycles from \(2M_0\) through \(M_1\) at every multiple of H. Thus H has a nontrivial odd part. With the optional stage use a dyadic in \([M_1/4,M_1/2]\). As in [the original count](expander_two_fifths.md#4-the-arithmetic-list-and-a-prescribed-return), extend positively to the threshold \(4R\) below the target, finish with the join and use the independent switches on that one simple cycle. Every extension and final join is shorter than R. The whole off-buffer reservation stays at most \(M_1+o(M_0)=o(K)\). No activation of a long optional visit is needed at the last correction.

## 6. Consequences

Apply [the final counts](expander_two_fifths.md#6-bounded-h-and-paying-the-marked-deficit), with the stopping certificate of [logarithmic visits §2](optional_batches.md#2-the-stopping-certificate). The old explicit price cutoff \(8t+2\), all individual fold tests, the marked matching and the short-H exclusion keep their hypotheses, since the number of used labels never exceeds H, \(q_0' L=o(u/t)\) and \(u/t\gg t\). In particular the bounded-modulus comparison uses the actual unrestricted-price initial pair with its longer geometric allowance. Estimate (4) does not require a large-modulus upper bound from uncharged arms. The contradiction on a 2-connected host follows.

The [block transfer and mark induction](expander_two_fifths.md#7-returning-to-all-physical-orders-and-partitions) apply verbatim at the present p and logarithmic power, since \(a<1/2\). This proves (1)–(2) and, for arbitrary d prescribed marks including the actual low sites, the same full-star estimate
\[
              |Y|+\sum_i |A_i|
                \le \lambda_0 u F(s)+ C_\epsilon d(u/s)^\epsilon
\]
for \(0<\epsilon<a\), any fixed \(\lambda_0>0\) and all sufficiently large s. At a global minimum the resulting upper scale for a set of exterior rate at most \(1/B\) is \(O(B^p\ln^{72}(2B))\), counting actual repeated names as in the original partition. A lower scale forcing overlap with the expansion exclusion is still missing.
