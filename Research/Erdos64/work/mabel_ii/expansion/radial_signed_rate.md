# Signed distances after arbitrary deletion at the disjoint-path exponent

2 January 2027 UTC. The [ordered rung argument](radial_rung_chain.md) supplies the one-apex correction under a local bound on **counts of disjoint paths**. This replaces the principal numerical restriction in the [signed-distance proof](signed_power.md). The exponent below also agrees with the independently obtained [terminal-majority rate](radial_path_rate.md). The proofs share the long-chain lemma but neither conclusion is used to obtain the other.

## 1. Result

Let G be simple and dyadic-free of order \(n\le2N\) under strict one-defect comparison below N, without restrictions on degree or connectivity. Delete a set Y of h vertices and take m distinct components of \(G-Y\), fixing a pair of different vertices in each. Write \(d_i\) for the distance of the pair after deletion, \(E_i\) for the maximum \(u-2l\) of an integer interval \([l,u]\) of simple path lengths at that same pair after deletion. Count z sites in the selected components of degree below three **in G**.

Use the physical inputs of [signed power](signed_power.md) for the damaged margin, geodesic bins, arm service, positive addition and serial-chain transfer. For the local apex comparison use [the new rung argument](radial_rung_chain.md) in place of a superlinear moment on the total cost of local paths. Assume the [uniform disjoint-path bound](radial_uniform_all.md#1-statement-and-order-convention) at some fixed \(0<\delta<1\), and put \(p=1/(1-\delta)\). For every fixed \(0<\beta<p/(1+p)=1/(2-\delta)\) there are \(c>0,\ C_\beta<\infty\) such that
\[
               \boxed{\sum_i (c d_i-E_i)_+
                    \le C_\beta(z+n^{1-\beta}r^\beta),\qquad
                                     r=1+h+m.}                   \tag{1}
\]
Constants may depend on \(\delta\) and the stated inputs. The exterior sites are counted once each. In particular no factor for the total number of their incidences occurs.

## 2. The case of a 2-connected original graph

Use first \(z_0\) counting **all** original lows in the 2-connected G. It suffices by weakening to work arbitrarily close to the endpoint at
\[
    a=\frac1{1+p},\quad
    0<\epsilon<\min(10^{-4},a/1000,(1/2-a)/200),\qquad
                         \beta=1-a-100\epsilon .
\]
For \(r\ge n\), use \(E_i\ge-d_i,\ \sum d_i\le n\). Otherwise set
\[
  X=\min\{n/r,(n/(1+z_0))^{1/\beta}\}.
\]
As in [the positive-loss reduction](signed_power.md#2-an-arbitrary-number-of-deficiencies-in-a-2-connected-host), prove \(\sum E_i\ge c_1 D\) at some fixed \(c_1>0\) whenever \(D=\sum d_i\) and
\[
                           n X^{-\beta}=o(D).                    \tag{2}
\]
If (1) failed at \(c<c_1\), restrict to the terms of positive loss. Their total distance satisfies (2), allowing the original r as an upper bound. Along (2), \(X\to\infty\) since \(D\le n\). Take
\[
 H=\lceil X^{a+20\epsilon}\rceil,\quad
 T=\lceil H^{1-\epsilon}\rceil,\quad R=T,\quad
 M=\lfloor H^\epsilon\rfloor,\quad
 L=\log_2(4+H),\qquad \eta=\epsilon/200.
\]
The key comparisons are
\[
 \begin{aligned}
   r M L^{1000}&=o(D/H),\\
   P_{\lfloor T/3\rfloor}(G)&=o(D H^{-2\epsilon}),\\
   n/H^{C_0}&=o(D/H), \qquad C_0=\lceil p+3\rceil .              \tag{3}
 \end{aligned}
\]
For the first use \(r\le n/X\) and \((a+20\epsilon)(1+\epsilon)<a+100\epsilon=1-\beta\). For the second use the uniform bound on a largest family of disjoint paths of at least \(\lfloor T/3\rfloor\) vertices. As in the earlier proof, separating counts larger and smaller than \(1+z_0\) gives
\[
              P_{\lfloor T/3\rfloor}(G)
                     \ll n\big(T^{-p}+T^{-1} X^{-\beta\delta}\big).
\]
Indeed \(1+z_0\le n X^{-\beta}\). Both
\[
  p(a+20\epsilon)(1-\epsilon),\qquad
  (a+20\epsilon)(1-\epsilon)+\beta\delta
\]
exceed \(\beta+2\epsilon(a+20\epsilon)\), since \(pa=1-a\) and \((1-a)(1-\delta)=a\). This proves the second inequality of (3). The third follows from \((C_0-1)(a+20\epsilon)>\beta\).

## 3. The true bins and the actual last labels

Use [the sparse-cut construction](moment_deletion.md#2-bins-with-sparse-cuts) on all chosen components simultaneously. On a geodesic for each pair take consecutive full H-edge bins, leaving a final short remainder. Retain the section \([2R,H-2R]\) in a full bin and take the off-geodesic neighborhood of \([3R,H-3R]\) through \(\lfloor R/2\rfloor\) steps. Its paths avoid the original geodesic after departure, and all distances here are in the deletion. Different neighborhoods are disjoint by geodesicity, and their neighbors back on the geodesic lie in the retained section. Use a minimum vertex cut, allowing starts and ends, between the starting set and outer layer. Keep the retained section, the region reached from surviving starts off the cut, and all its and the surviving starts' cut neighbors. This is a connected actual ordinary test F preserving every noncut star in the deletion except possibly the two margins. The cut count over all bins is \(O(P_{\lfloor T/3\rfloor}(G))\) by Menger using the disjoint neighborhoods. Hence cuts, margins and original lows together cost
\[
                           O(DR/H+z_0+P_{\lfloor T/3\rfloor}(G))
                                                       =o(D).
\]
The retained bins themselves have pairwise disjoint vertices.

Discard bins with order at least \(H^{C_0}\) or \(P_T(F)>H^{1-\epsilon}\). Each class costs \(o(D/H)\) bins by (3), since disjoint path counts can be added across these tests. In particular on every remaining bin its longest terminal price b is at most \(H^2\). A longer path contains at least \(\lfloor H^2/T\rfloor>H^{1-\epsilon}\) disjoint T-vertex paths. We have \(b\ge H-4R>H/2\). At the same discard cost keep losses \(o(H)\) uniformly per bin by using a sufficiently slowly vanishing tolerance. Restoring a single temporary vertex needs \(|F|+1<N\), excluding at most \(O(1)\) bins since \(n\le2N\).

Restore the Y incidences at one temporary vertex per bin, allowing an isolated vertex if there were none. This preserves the original degrees up to the measured losses, unless simplicity or dyadic avoidance fails. A failed fold yields a path between two distinct actual Y sites at one power, allowing two for a duplicate. Interiors of these witnesses are private. At fixed price their projection is simple by doubling and dyadic-free by lifting along real passages in distinct bins. Thus it has at most \(2h\) edges since \(h\le r=o(D/H)<N\) at large X. There are \(O_{C_0}(L)\) powers by the local order. This charges \(o(D/H)\) further failures. No site in two different bins was split to establish simplicity of the final cycles.

## 4. Available access prices and interpolation

Every retained bin has the hypotheses of [the ordered rung argument](radial_rung_chain.md#1-the-local-result) at \(\epsilon,\eta,C_0\), including \(P_T(F)\) measured **before** adding its temporary apex. Its actual minimum is \(H-4R\). Write A for its ordinary transit menu. We have proportional spread and difference gcd \(1\le g<2000\). All subsequent additions apply to the actual menu avoiding the apex. The only use of the apex is in finding end approaches, each of which restores a **particular last edge** to a genuine Y site.

We specify how the remaining steps of [the signed-price proof](moment_deletion.md#3-why-the-ordered-pricing-argument-still-applies) apply.

* A sparse bin satisfies \(|3A-A|-1\le b^{1-\eta}\). It has all three assertions of [the changing-entry lemma](../../astra63/apex_end_banks.md#1-data-and-conclusions) by the new comparison, including a genuine power arm of price at most b. The orientation, diameter class \(B\le b<2B\), span class S, difference gcd and recurring station residue cost \(O(L^2)\) types. If the sparse bins have positive density among the original \(D/H\) complete positions, some type has at least \(D/(HL^3)\) positions. Blocks of M consecutive full bins inside single geodesics, dropping incomplete blocks at either end as needed, therefore give \(\gtrsim D/(HM L^3)\) blocks with at least \(M/L^4\) such positions each, by (3).
* Use longest transits at the selected positions and original portions elsewhere. Their beginnings are spaced by at least B and lie within \(4BM\). After choosing a common starting-position-plus-access residue, the [positive grid join](../../astra63/apex_grid_join.md#1-ordered-setup) gives one actual power opening per block. All logarithms in those inputs are comparable to L, with the same slack as in [the aggregate placement proof](../../astra63/near_square_signed.md#3-sparse-bins-yield-real-openings). Here \(H^{\epsilon/2}\le M\le H^3\) eventually and \(B\le H^2\). Each opening uses the earlier arm and suffix, actual intervening transits, and the later prefix with its changes and its arm. A return to the same real label gives a forbidden cycle. The remaining openings are private off Y, so again at most \(O(hL)\) are possible by projection at their \(O(L)\) power prices through \(O(MH^2)\). This contradicts (3).
* At a nonsparse position use [ordinary positive interpolation](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality) at \(J_0=H^{3\eta}\), taking \(q_0=\lceil H^{4\eta}\rceil\) as the number of terms needed in a common maximum class and modulus. The comparisons there use only \(b\le H^2\), bounded gcd, proportional spread and the lower bound on \(|3A-A|\). In particular the endpoint losses are \(O(B J_0)\).
* For the armed test at a nonsparse position keep the private restorations of its internal bivalents to the temporary vertex. Omit any such decoration of maximum price above H, marking its base. There are at most \(P_T(F)\le H^{1-\epsilon}=o(H)\) of these, taking a path of price above H in each and dropping both ends. No bound on the total number of vertices in the smaller decorations is needed. Thus the [bounded-modulus service and shortened prefix](moment_deletion.md#4-nonsparse-bins) apply as written, giving an appropriate power residue and an actual arm of cost \(O(b)\) if a decorated bivalent remains.
* In this armed case the [common-price projection](../../astra63/near_square_signed.md#the-number-of-armed-bins) first treats each dyadic B class above a fixed large multiple of H in groups of \(q_0\). Groups with large original span cost \(O(D/B)\) positions in that class. For the remaining groups, after fixing the recurring residue classes, interpolation yields a common power per class between the indicated first and last real arm accesses. This costs \(O(r q_0 L)\) positions summed over classes, including remainders on different geodesics. Hence positive density of armed positions would retain a positive density with \(b=O(H)\). For these use the M-bin blocks and the same spacing argument at extent \(MH\) as in that proof. Each dense block yields a dyadic through its two real accesses. Again there are only \(O(hL)\) possible blocks. The comparisons needed are \(J_0=o(q_0)\), \(q_0=o(M)\) by \(4\eta<\epsilon\), and (3).

Thus all but \(o(D/H)\) bins are unarmed and nonsparse. On each of those the true through core has \(o(H)\) internal bivalents. Its difference gcd is one and \(b-2(H-4R)\ge\lambda b\) at fixed \(\lambda>0\) by the same actual unit and damaged-margin inputs of [the unarmed case](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality). On each geodesic separately group the surviving menus by dyadic maximum. For classes with at least \(q_0\) terms, interpolation loses \(O(BJ_0)=o(q_0B)\) at either end, leaving signed excess at least \((\lambda/2)\sum b\). Smaller classes lose \(O(m q_0 L H)=o(D)\) geodesic length by (3). All costs on other bins and all frozen portions together are \(o(D)\). Different retained transits are independent and concatenate literally on their own geodesic. Summing the resulting signed inequalities gives (2)'s required conclusion, with no use of a simultaneous cycle in different components.

## 5. Arbitrary connectivity and the rates

Use [the block and chain reduction](signed_power.md#3-separating-branching-blocks-from-the-serial-passages), initially keeping only the selected components and Y. Its ledger has summed orders at most \(2n\), original low count summed over units \(O(z+r)\), and summed visits, deletions at special blocks and number of serial chains all \(O(r)\). This uses the original block forest, paying each lost incidence at an omitted branch by a distinct original loss there or a component of order at least \(N-1\). In a special block two different prescribed visits lie in distinct components of that block after its own deletions. Thus the 2-connected assertion with **all** lows in that block applies. Summing by Hölder gives (1)'s charge for these units.

For the serial chains the [original escape estimate](signed_power.md#4-why-the-same-estimate-holds-in-the-remaining-chains) already bounds the unpaid amount by
\[
             O\left(z+r+
                 n\big((r/n)\ln(2+n/r)\big)^{1/(2-\delta)}\right).
\]
Indeed that proof uses the same disjoint-path exponent \(\delta\) on the 2-connected block portions of the escapes. The logarithm is absorbed at the strict \(\beta<1/(2-\delta)\) here. At \(r>n\) the assertion was trivial. Combining the actual intervals successively along each original block-tree route proves (1) with the required z, measured at original stars of the selected components before deleting Y.

Consequently in the [robust rank calculation](robust_rank.md#1-supporting-any-quotient) one may take every such \(\beta\), since its two extra window costs require only \(\beta<p/(1+p)\). Its estimates on cyclic supports, isometric cycles and same-label detours become
\[
   O_\beta\left(z+n^{1-\beta}(1+h+k)^\beta\right)
\]
with k the dimension or the number of different components as appropriate. In its tail argument every \(Q<1+p\) becomes available. For the local logarithms choose the partition cutoff exponent there larger than \(3Q+6\) in addition to its original lower bounds if necessary. At a minimum the moving-set moment conclusion then works for every fixed
\[
                          \zeta<\delta/2 .
\]
Indeed \((2\beta-1)/(2\beta)\) tends to \(\delta/2\). In particular the costs here concern actual vertex deletion, separately from the estimates without deletion at [arbitrary rank powers](restart_power.md).

Run `python -B radial_signed_rate_check.py` with NetworkX for [the finite controls](radial_signed_rate_check.py) and [receipt](radial_signed_rate_check.txt). These cover 1,404 rational margin tests, 887 residue growth steps, 300 actual sum intervals, 250 sublist zigzags with separate contacts identified on each rung and 3,806 simple cycles using just the true common label. The fixtures isolate arithmetic and physical assembly without imposing dyadic avoidance. The [chain controls](radial_path_rate_check.txt) test the other order of crossing directly.
