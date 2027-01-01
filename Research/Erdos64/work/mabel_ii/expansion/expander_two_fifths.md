# Expansion strictly below the two-fifths power rate

1 January 2027 UTC. The [rank-priced buffers](expander_shield.md) remove the simultaneous tree-order cost in [the smaller switch list](expander_multiscale_switches.md). We combine this with the [rank bound after arbitrary deletion](robust_rank.md), [binary localization](expander_short_modulus.md) and the existing physical price tests. We obtain a stronger **upper** bound on expansion. This is not an absolute ceiling on the first counterexample.

## 1. Statements and scales

Let \(\delta>0\) be the [disjoint path exponent](../../astra63/all_scale_paths.md#1-the-result), decreased to at most \(1/4\), and take the exponent \(\beta\) of [the signed-distance theorem](signed_power.md#1-result). Put
\[
 \tau=\delta/4,\qquad \beta=\tfrac12+\tau^2/10^5,\qquad
 a=\frac1{3-\beta}>\frac25,\qquad
 L(u)=\lceil\log_2(2u)\rceil,\quad F(u)=u^{-a}L(u)^{60a}.
\]
Use the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N, possibly infinite. Take X a simple dyadic-free graph of order \(2\le u\le2N\) and with d sites of degree below three. Count outside **vertices** in expansion, for sets no larger than half.

1. We have \(\operatorname{exp}(X)=O(d/u+F(u))\).
2. On growing sequences with \(d=o(u)\) and a 2-connected block of order \(\Omega(u)\), if \(\operatorname{exp}(X)\ge\alpha\ge cF(u)\) for fixed \(c>0\), then \(d/(\alpha u)\longrightarrow\infty\).
3. At either actual minimum of order n, expansion is \(o(F(n))\). A balanced separator of order \(o(nF(n))\) and the full-star bound of §7 follow. In particular every fixed power exponent below a is available without a logarithm, including \(2/5\).

The new ingredients for this estimate are a buffer carried by its actual separator, one permanent end at larger rank and a restoration of the other end to its initial rank at every renewal. The comparison order is always the **physical** order. The exponent and asymptotic constants involve unevaluated earlier estimates. No graph restriction outside the statements, such as a degree cap or a forbidden triangle, is imposed.

For the main proof take X 2-connected and \(t\) integral, with fixed positive \(C_0,C_1\), and assume
\[
          u^{1/4}\le t\le C_0/F(u),\qquad
       \operatorname{exp}(X)\ge 1/t,\qquad d\le C_1 u/t .
\]
Writing \(L=L(u)\), these imply \(u\gtrsim t^{3-\beta}L^{60}\) and \(L=O(\log t)\). We will use the following scales, rounding positive costs up to integers:
\[
 \begin{aligned}
      D&=t^{1-\beta}L^4,& R&=t L^{22},\\
      M_0&=t^{2-\beta}L^{29},& M_1&=t^{2-\beta}L^{31},\\
      K&=t^{2-\beta}L^{35},& f&=t^{2-\beta}L^{40}.
 \end{aligned}                                                    \tag{1}
\]
Here D is a short arithmetic price, R pays the last geometric join, K is the rank of the permanent buffer and f is the explicit deletion budget per trial. In particular
\[
  \begin{gathered}
      R D L=o(M_0),\quad M_0=o(M_1),\quad M_1=o(K),\\
        K=o(f),\quad f L^2=o(u/t),\quad tL^{100}=o(K).
  \end{gathered}                                                  \tag{2}
\]

## 2. Choosing the integer and the first contacts

Use [the central geometry](expander_finite.md#2-geometry-and-the-integer), including genuine through options and private open link parts, in every working graph of order \(u-o(u)\) and expansion at least \(1/(4t)\). In particular the skeleton T is simple and 3-connected, has at least \(u/(32t)\) anchors and open parts of order at most \(8t\). The modulus H is at most \(16t+2\). For any actual simple path between different anchors x,y the residue is \(\phi(x)+\phi(y)\bmod H\), with \(2\phi=0\). Later working anchors were earlier ones. Under further working restrictions H increases by divisibility.

Stabilize H by [the cumulative pruning rule](expander_finite.md#3-a-budget-depending-on-the-modulus), using f from (1) for each operation regardless of H. There are \(O(L)\) strict increases. At the stopping graph E every permitted trial has the same H and the inherited potential. Including one such trial, the explicit losses Q and the implicit losses U, with \(q=|Q|\), satisfy
\[
   q=O(fL),\quad qL=o(u/t),\quad |U|\le4tq/3=o(u),\quad
                          |N_X(U)\cap V(P)|\le q/3              \tag{3}
\]
for P the surviving working graph. Every trial begins anew from E with its fixed history. These estimates hold with the same constants under interleaved batches. All uses of the extra prunings to select trees are auxiliary, with just the [separator lists](expander_shield.md#4-simultaneous-protected-suffixes) included in the actual trial.

In E choose a permanent B of rank K and its \(I_B,Z_B\), then a moving A with empty prior lists as in [the buffer hierarchy](expander_shield.md#3-a-hierarchy-with-one-permanent-buffer). Use (3) of that proof with \(j=0\) and empty \(F_0,\Delta\), obtaining the initial pruned graph \(P_0\). It misses both trees. For a query take two distinct \(P_0\) anchors x,y with a specified closing passage of length \(O(t)\) through one or two whole links or joint groups of \(P_0\), possibly visiting one more vertex **outside E**. Require the joint giant test after suppressing those groups in \(P_0\): after each further loss of at most one ordinary site at least one of x,y remains in the giant. This holds at a single link, and usable pairs are supplied by [the four-choice result](../two_links.md#1-a-finite-four-choice-theorem) at two links since \(u/t\gg t\).

Join x,y by disjoint paths into A,B respectively in some order, ending at first contacts, avoiding the suppressions and the optional extra site. Use [the exit test](expander_finite.md#4-protected-paths-at-the-smaller-buffer-size), with the changed law and size estimates of §3 below. Assign the name x to the start going into A if necessary. Hold both contacts. Take the closing passage, its ends and the used paths off the two buffers into the initial \(\Delta\) of the moving construction, recording the extra site separately. The suppressed portions not used in the passage never have to be part of the price or the return. One may keep all those suppressed portions off limits in later steps since their total size is \(O(t)\). For later uses of a closing passage through a label, the condition that it lies outside E is verified in §6.

## 3. Actual exits and updating a path

Use [the protected-buffer construction](expander_shield.md#5-renewing-one-moving-contact-at-full-rank). Only the A side advances. After each renewal the permanent B side still has its initial contact and all its tree sites unused except for that contact. The total number of off-buffer reservations at any stage will be \(O(M_1)=o(K)\), by the count below. Thus the whole explicit list for each working trial P has size \(O(K)=o(f)\).

Here are the details of the exit bound, for the initial pair and subsequent uses. At a current trial use all of P as the ordinary graph, possibly suppressing up to two links or joint groups in the initial pair and the optional visits. Suppression leaves expansion at least \(1/(32t)\) by [the group estimate](expander_finite.md#2-geometry-and-the-integer). For each of the chosen two or three trees take sixteen samples of its law, keeping tails after last contacts. Require them pairwise disjoint off the trees, missing other trees, all earlier actual reservations and any suppressed groups or poles on the tails. By [the simultaneous suffix test](expander_shield.md#4-simultaneous-protected-suffixes) and \(O(t)\) further sites for those suppressions these tests and the endpoint in the remaining ordinary graph hold with probability \(1-o(1)\). For each fixed loss of up to two ordinary sites, the off-giant set there uses \(O(t)\) sites. The chance some tree has eight samples off the giant for some such loss is \(O(u^2(t/u)^8)=o(1)\) by independence and the endpoint bound \(3/u\). We impose these tests on the original samples before any deterministic trimming or choices.

Use the selected tails as directed arcs toward distinct unit tree gates, retaining all ordinary edges bidirectionally. The disjointness and giant tests give rank two for the initial pair, or from a shortest path between the pair in the suppressed graph in an optional visit. They give rank three from a lifted simple T cycle in the unsuppressed graph. Indeed after two losses some one of its at least three anchors survives in the giant, by three-connectivity and private links. Apply [short rank](../short_rank.md#1-the-rank-bound) on that ordinary graph with \(O(tL^{16})\) further tail sites, giving total cost \(O(tL^{16})\). Use actual final edges to contacts. Trim at the last visits to the cycle or test path in the subsequent exit tests. Thus the open exits avoid the entire cycle or path and the retained starts are distinct. Only the selected two exits are ever put on a route.

At any ordinary switch take the three fresh trees. Of the two exits used, enter their first tree from A by one join and its own internal passage. Take its exit to the switch, either of the two arcs, then the other exit to the newly held tree. This leaves the selected supports and both alternatives private off the arrival contact. With an optional visit use the corresponding two-exit construction, and with a no-switch extension use one fresh tree and one join. All joins, including an immediate final join to the permanent B, have length \(O(tL^{16})\) by the two suffixes, the distance diameter of the auxiliary joining graph and the used tree portions. The next moving contact is restored to the full rank of A by [the reset](expander_shield.md#5-renewing-one-moving-contact-at-full-rank). Its added length is also \(O(tL^{16})\). All these costs are \(o(R)\). Cycles tested below have cost at most \(10R\) after increasing the constant if needed. Every one-step off-buffer reservation is therefore \(O(R)=O(tL^{22})\), below the \(O(tL^{23})\) allowance of that proof. This includes both choices and any tentative completion. No step counts the order of a reserved tree as an explicit deletion.

## 4. The arithmetic list and a prescribed return

We use the [medium-scale proof](expander_multiscale_switches.md#2-an-actual-range-of-medium-test-cycles) on each fresh P. The rank hypothesis has precisely the required margin even at D in (1). Indeed before deleting Q take the ambient graph induced by \(V(P)\cup Q\). It has \(O(u/t)\) low sites in total by (3). The [rank estimate after deletion](robust_rank.md) with global logarithm gives
\[
       \tau_D(P)\ll u(L/D)^{1/(1-\beta)}+u t^{-\beta}L/D
                                =o(u/t).
\]
The projection onto the skeleton short span is [surjective](expander_short_modulus.md#1-rank-on-a-trial-and-on-its-genuine-skeleton). The auxiliary comparison in the medium-scale proof yields a simple cycle in one D-short class of T with length \(\Omega(u/t)\), counted even in anchors. Here \(u/t\gg R\), so that argument applies through **all** scales \(B'=2^jD\le R\), including the larger logarithm in R. Its extra pruning is an independent comparison for volume and connectivity, and is not used for a change of H. We have available one positive offer at most D and an offer between \(B'/3\) and \(10B'\) at each indicated scale.

Also include all [full lattice tests](expander_finite.md#2-geometry-and-the-integer) of price at most \(2^{20}tL<R\) for large t. The three arc changes on a cycle have signed sum equal to its price, so the gcd of all positive offers divides H by stability. Conversely every offer is divisible by H. Provisionally carry out that step and finish by a join to B. Disable all previous optional exterior visits by their alternatives inside E. The two arc variants give two actual simple x,y paths in E between the same E anchors. Their lengths agree modulo H. This is essential when a tested contact is internal to a link. Different offers are tested separately, using the same bounds on a provisional last step. Thus the gcd over the whole list equals H at each adaptive step.

Apply [the arithmetic lemma](expander_multiscale_switches.md#1-adaptive-arithmetic) with short prices D and the geometric range through R. There are \(O(DL)\) ordinary renewals providing every multiple of H through \(4R\) above a common baseline. Allow also at most D optional visits of §5 before these ordinary renewals. Then all prefixes, including a tentative completion at any step, cost
\[
                         O(R D L)=o(M_0).                         \tag{4}
\]
Actual reservations off the held trees obey the same bound. This proves inductively the working budgets invoked in the renewal and stability assertions for the entire short phase.

In the absence of optional visits, every integer M satisfying
\[
       M_0\le M\le M_1,\qquad M\equiv\phi(x)+\phi(y)\pmod H         \tag{5}
\]
is an actual x,y return price in E, avoiding the specified opening. Indeed start at the arithmetic baseline, counting both held partial paths. Use positive no-switch renewals until first reaching \(M-4R\). The renewal including reset and the final join each cost less than R. The remaining correction lies on the H grid within \(4R\), so apply the independent changes. The short reservations plus all actual extensions use at most \(M_1+o(M_0)=o(K)\) sites at every step, as required for the permanent law. There is no bound needed on the number of these later no-switch steps, since all are positive, with a fresh reset at every step. The price comparison uses the actual final length, including every internal turn and every reset.

Close against any one true \(P_0\) link of price at most \(8t+1\). Its two poles pass the initial pair test. This gives actual cycles at every multiple of H in
\[
                              [2M_0,M_1].                         \tag{6}
\]
The ratio of the endpoints tends to infinity. Hence H has a nontrivial odd part. The chosen opening is disjoint from both held trees and from the return except for its two poles.

## 5. Why at most D optional visits suffice

Use the [individual folds and private mark charges](../third_escape.md#2-the-individual-folds) on a working P. Write Q for the cumulative explicit omissions in that trial. Exclude first the poles of all links meeting the surviving neighbors of implicit losses in their open parts, then the poles of a maximal matching of failed individual folds to Q. This costs \(O(qL)=o(u/t)\) exceptional anchors. The projections on Q have order \(q<N\) by (3), and each folded link has order at most \(8t+3<N\). The full power cutoff \(8t+2\) of [the physical offers](expander_finite.md#6-optional-visits-at-distinct-omitted-labels) is allowed. No price cutoff is imposed on true link options beyond their actual order.

Fix a sufficiently large absolute \(h_0\) and a sufficiently small fixed \(\lambda>0\) with \(\lambda h_0\ge1\), as in [the damaged service argument](../third_escape.md#3-large-modulus). At \(H>h_0\) charge links with at least \(\lambda H\) original low sites internally. Each surviving uncharged link then has a true passage of length \(l\ge H/2\) with at least \(0.9l\) power arms to the folded site. Their off-passage interiors are disjoint apart from a matching of possible conflicts. By [the two images inside the individual fold](expander_multiscale.md#6-paying-for-the-large-modulus) at least \(l/10\) arms have length at least \(l/100\). Retain one per conflict pair. After dropping the folded endpoint this gives at least \(cH\) disjoint paths, each of order at least \(cH\), in the private open part of that link, for an absolute c. This argument only used the fold itself.

If \(H>D\), there are fewer than \(u/(tL)\) such links for large u. Otherwise choose that many up to rounding, with a fixed positive fraction of H paths per link. Their count k is \(\Theta(Hu/(tL))\gg1+d\). Apply [all-scale paths](../../astra63/all_scale_paths.md#1-the-result) to the original 2-connected X. Even at a common pole all selected paths are disjoint. Thus
\[
            kH\ll u(k/u)^\delta,\qquad
                   H\ll (tL)^{(1-\delta)/(2-\delta)}=o(D),
\]
since \(\beta<1/(2-\delta)\). This is impossible. When \(H>D\) merely add the ends of these few uncharged links to the exceptional list. This needs no label visit.

For \(h_0<H\le D\), reserve a single closing link and target a dyadic in \([M_1/4,M_1/2]\). At each trial if there are two available power offers of the same signature on different links at a fresh label, apply [the opposite-orientation and residue argument](expander_finite.md#6-optional-visits-at-distinct-omitted-labels). The approach via that actual label has price corrected by the two starting anchor potentials equal to twice a power modulo H. The label is **outside E**, since this is not zero. Use the shortest path between the two starts with both links suppressed, and two exits from this path to the two fresh buffers. Replace the arc between the exits by either its own segment or the complementary arc via the label. These are genuine alternatives of total size \(O(tL^{16})\) using the same contacts, covered by §3. Renew the moving tip while the right B remains untouched. Never reuse a label.

The residues attainable on the closed cycle are sums modulo H of the selected twice-powers, by cutting at the distinct anchor endpoints of the chosen exterior passages. If the desired residue is attained, apply §4 with the actual closing and visit costs in the baseline. The arithmetic width and total support bounds remain (4), giving that forbidden dyadic length. Otherwise every step enlarges the set of residues. Invariance would supply all multiples modulo H of the gcd of H with twice a power, including the target. Hence within fewer than H visits a trial P has no repeated signature on different links outside the fewer than H used actual labels. This justifies the D allowance.

Apply the [large-modulus station count](../third_escape.md#3-large-modulus) to that P. It uses the same \(O(qL)\) fold and endpoint charges, and the same powers up to \(8t+2\). The position residues allow only \(O(qL)\) more links with a tenth of their passage stations pointing outside the used labels. On every remaining uncharged simple T path the passages lift simultaneously to one simple physical path with at least \(0.8\) of its length served to those fewer than H labels. The [price-by-price two-image calculation](expander_finite.md#7-paying-for-all-original-low-sites) gives \(O(t)\) logical edges. These are the same bounds in both large-H cases, with the path bound vacuous if all uncharged links were discarded.

## 6. Bounded H and paying the marked deficit

At \(H\le h\) for any fixed h, apply the fold charge to \(P_0\) and charge all links with an original low site internally. Use [bounded spokes](../../astra63/bounded_spoke.md) and the [bounded modulus count](../third_escape.md#4-bounded-modulus). A repeated label and matching position and power residues give a passage corrected to twice a power modulo H. The label lies outside E by the same path test. By (6) there are eventually more than h consecutive powers in range above the two-part of H. The correct residue recurs there and subtracting the chosen passage gives a return in (5). Thus no repeat is possible and \(O_h(q)\) more exceptional anchors suffice.

In all cases a maximal matching of charged links off the exceptional set has size \(\Omega(u/t)\). Delete its endpoints and the exceptional anchors. The [depth-first forest argument](../third_escape.md#3-large-modulus) with depth \(O(t)\), including all actual private parts and hanging groups, gives a balanced separator in P of size at most twice this matching size plus \(o(u/t)\), whereas expansion requires at least \(|P|/(16t)\). We obtain
\[
             d\ge \frac{u}{128t}
                   \begin{cases}
                      1,&H\le h_0,\\
                      \lambda H,&H>h_0 .
                    \end{cases}                                 \tag{7}
\]
Since \(d=O(u/t)\), this bounds H. Use the bounded-H conclusion just proved with a sufficiently large fixed h. The [small-modulus exclusion](expander_escape.md#2-paying-for-the-anchors-and-for-long-groups) now applies, **without discarding long groups**. Indeed every group has order \(O(t)\) and the initial query admits that whole length. The anchor count costs \(o(u)\) by (3), the groups touching implicit boundary cost \(O(tq)=o(u)\), and each remaining rich group gets an actual label in Q by 2-connectivity of X.

There is a point to verify because only two initial buffers are used. If two different rich groups get one label \(v\in E\), the two usable distinct starts are anchors of E. The genuine simple paths between them through v supply **all** residues modulo H by the rich-group substitutions. This contradicts the fixed E path residue, since \(H>1\). Thus a shared rich label is outside E before (5) is used. No passage through a site of either initial tree is requested. The proof of [the final marked test](expander_escape.md#4-removing-the-last-groups) then gives the contradiction, with every augmented batch of order at most \(u/3+o(u)<N\). This proves nonexistence of a growing sequence with the structural hypotheses.

## 7. Returning to all physical orders and partitions

If \(t<u^{1/4}\), [the earlier physical argument](../third_escape.md#1-a-structural-conclusion-with-marks) already gives the divergent ratio at sublinear damage, as \(t^3L^4=o(u)\). Its order guard extends to \(u=2N\) by the strict tests [recorded here](expander_escape.md#1-result). At that range the finite low-site test also suffices for the general upper bound. Taking \(t=\lceil1/\alpha\rceil\) proves assertion 2 of §1 in 2-connected graphs. A linearly large block inherits expansion \(\ge1/(2t)\) and no more than d low sites by the [sole-joint proof](expander_escape.md#4-removing-the-last-groups). For \(t\to\infty\) this applies with the same F up to a constant. Rates bounded away from zero at sublinear damage are already excluded by [the explicit estimate](expander_finite.md#1-the-finite-result). This completes assertion 2.

If X is arbitrary and expansion exceeds F, take \(t=\lceil1/\min(1,\operatorname{exp}(X))\rceil\). A low count below \(u/(1000t)\) leaves a 2-connected block of order at least \(0.999u\) with at most d low sites and expansion \(\ge1/(2t)\) by [the block reduction](expander_power.md#5-removing-the-block-assumption). This contradicts assertion 2 along a growing sequence, or the explicit fixed-rate estimate when t is bounded. Absorb the finitely many small cases into a constant. This proves assertion 1. At the two minima the d count is at most one, and the same argument at every fixed multiple of F gives the little-o conclusion.

For arbitrary prescribed d marks containing all low sites, any \(0<\epsilon<a\), and each fixed \(\lambda_0>0\), one can take a full-star partition of X at all sufficiently large scales \(2\le s<u\) with the cost
\[
                     |Y|+\sum_i |A_i|
          \le \lambda_0 u F(s)+C_\epsilon d(u/s)^\epsilon .       \tag{8}
\]
Apply [the mark-dependent induction](expander_steeper_partition.md) with the [logarithmic endpoint modification](expander_endpoint.md#3-endpoint-full-star-bound) and the [vanishing first coefficient](expander_endpoint.md#4-vanishing-coefficient) at this new F. Its derivative and threshold tests need only \(a<1/2\), \(\epsilon/2<1/3\), and block escape at any fixed multiple of F. In particular (8) gives a balanced separator \(o(n F(n))\) at either minimum. At a genuine ordinary minimum a side of exposure at most \(1/b\) can be obtained at order \(O(b^{3-\beta}\ln^{60}(2b))\) by averaging, or taking the full graph if the indicated order would exceed it. No lower order estimate that forces this side into the expansion exclusion has been proved here.
