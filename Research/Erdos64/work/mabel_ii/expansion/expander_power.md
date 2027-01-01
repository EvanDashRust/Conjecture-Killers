# A strict power improvement on the physical expansion obstruction

1 January 2027 UTC. We combine the [all-scale path estimate](../../astra63/all_scale_paths.md#1-the-result) with [small protected trees](expander_sparse_buffers.md) and [the short cycle test inside a metric ball](expander_series.md). This is an asymptotic alternative to [the explicit one-third estimate](expander_finite.md). It is a written deduction with the earlier comparison and path estimates as inputs. There is no new finite cutoff for the path estimate or unconditional upper bound on the first counterexample.

## 1. Statement and parameters

Let \(\delta>0\) be the exponent of that all-scale estimate, decreased to at most \(1/10\), and put
\[
        \gamma=\delta/8,\qquad \sigma=\delta/32,\qquad
                        a=1/(3-\sigma)>1/3 .
\]
Let X be a finite simple dyadic-free graph of order \(u\le2N,\ u\ge2\), with N the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), allowing infinity. Write d for the number of vertices of degree below three. Then for an absolute C
\[
                \boxed{\operatorname{exp}(X)\le C(d/u+u^{-a}).}   \tag{1}
\]
Expansion is the minimum outside **vertex** count divided by the set size for nonempty sets up to half. In particular both a one-defect minimum and an unrestricted counterexample of minimum order n have expansion \(O(n^{-a})\) at their own orders. No assumption on maximum degree, triangles, radius or its tree is needed. The same exponent works for a [balanced separator and a full-star partition](expander_power_partition.md).

The main construction works in **a 2-connected X**. Use \(L=\lceil\log_2(2u)\rceil\), integers t with \(u^{1/4}\le t\le C_0 u^a\), for any fixed \(C_0\), and let \(r=\lceil t^{1-\gamma}\rceil\). Suppose expansion at least \(1/t\). Allow \(d=O(u/t^{1/2})\) throughout the structural proof, and likewise arbitrary extra marks in the last charge. The assumptions give [the path bill](expander_sparse_buffers.md#1-hypotheses), since every simple path tested in any smaller region lies in the original block X. In particular \(L=O(\log t)\) and \(u\gtrsim t^{3-\gamma/4}\). We show that, for large u, necessarily
\[
                              d\ge u/(128t).                       \tag{2}
\]

## 2. Trials and costs

Use the integer and geometry of [the all-bare proof §2](expander_finite.md#2-geometry-and-the-integer). These are valid with the present rates because \(u/t^2\to\infty\). The three-connectivity, diameter after suppressing up to two links, and survival of the giant after two losses are the same. Stabilize the integer by explicit deletion and cumulative pruning at the fixed floor \(1/(4t)\) as in [§3 there](expander_finite.md#3-a-budget-depending-on-the-modulus), now allowing up to
\[
                             f=\lceil u/t^{1+\gamma/2}\rceil        \tag{3}
\]
explicitly deleted vertices in each operation. Allow any batches and prune between them. There are \(O(L)\) operations including a trial since each strict increase at least doubles H and \(H\le16t+2\). Let E be the stopping graph. As in (4)–(5) there, the cumulative explicit set Q, implicit set U and remaining neighbors Z of U in any one trial satisfy
\[
        q=|Q|=O(fL),\qquad |U|\le4tq/3=o(u),\qquad
                    |Z|\le q/3,\qquad qL=o(u/t).                  \tag{4}
\]
These estimates also justify the cumulative pruning range \(q\le u/(100t)\). Every trial considered below starts afresh from E with the earlier deletion history. The integer H at E and at **every** such trial result is identical, and the same potential \(\phi\) with \(2\phi=0\bmod H\) restricts to all its central anchors.

At each trial stage allow four fresh buffers of size at most \(t^{2-\gamma}\), internal diameter \(O(tL)\), with access laws as in [the protected-tree proof §3](expander_sparse_buffers.md#3-compressing-the-supports-without-losing-the-endpoint-law). They cost \(o(f)\) sites. Suppose that the already committed switches, supports and partial paths use \(O(rtL)\) sites. Then
\[
        rtL=O(t^{2-\gamma}L)=o(f),\qquad u/t\gg rtL .
\]
Here and below \(\gg\) in a scale comparison denotes a diverging ratio. For ordinary switching use the trial that deletes these reservations and the two old buffers, prunes, and selects and deletes three new buffers before pruning to K. The extra tests of [the metric ball proof §3](expander_series.md#3-application-inside-a-large-working-graph) still fit into this **single** operation. Indeed its additional sphere and long-link deletions cost \(o(u/t^{1+\gamma})=o(f)\). It follows that the gcd test in the ball gives H on simple lifted cycles, each of length at most \(512r\). There is always one of length at least \(8r\) and at most \(80r\). In particular \(H\le80r\). For this last inequality, before making any reservations at all one can apply the same ball comparison with \(K=E\). There is no assumption about how H compares with r in verifying the test.

## 3. Physical paths and prescribed lengths

Here are all the changes to [the moving-contact argument](expander_finite.md#5-one-path-and-the-scaled-switch-bound). The actual geometric cost per step is still at most \(D=2^{60}tL\). The smaller cutoff \(D_0=2^{12}r\) will only be used for the arithmetic.

**Exits and joins.** Select four buffers in E and delete them and prune to obtain J. For the initial pair use distinct J anchors x,y with up to two links suppressed and the joint giant test of the [return construction](../third_power.md#1-statement). At a subsequent trial K for ordinary switches use one of the short **K** cycles selected by the ball comparison, before the extra test deletions. At the initial J or a trial K, the [sixteen sampled tails](expander_finite.md#4-protected-paths-at-the-smaller-buffer-size) work unchanged. Indeed, by the new law the path length is at most r, conflicts with any \(O(tL)\) sites and each other buffer have probability \(o(1)\), and the endpoint probability is at most \(3/u\) per site. All endpoints may be required to be in the pruned graph by (4). The union over at most \(O(u^2)\) one- and two-site loss tests costs \(O(u^2(t/u)^8)=o(1)\). A surviving cycle anchor reaches the giant after two losses since the cycle uses at least three anchors and the full T of K is 3-connected. Thus the two paths for the query and the three exits for each short test have total size \(O(tL)\), by [short rank](../short_rank.md#1-the-rank-bound) with \(O(r)\) further tail sites. This use of a short *cycle* is independent of the costs of the exit paths. The exits end at distinct actual contacts and are disjoint, after trimming at the last cycle visits.

Use the [same update](../third_power.md#5-updating-both-contacts-after-one-real-choice) with one new buffer for the entrance, one for the renewed first contact and one for the renewed second contact. At a no-switch extension use two new buffers. At all steps and the final join, the auxiliary quarter-rate pruning from E removes at most \(O(tF)\) sites for F explicit exclusions. Before padding \(F=O(rtL)=o(u/t)\); below the upper bound \(2^{-32}u/t\) for the ultimate payment, these auxiliary graphs still miss at most \(2^{-24}u\) sites by the [same numerical constants](expander_finite.md#5-one-path-and-the-scaled-switch-bound). The endpoint law and small interference therefore give both joins. In particular, old laws miss **fresh** buffers with high probability by the weighted choice against those laws, and the remaining new off-buffer material to avoid costs only \(O(tL)\) per renewal. Actual old paths meet the two held trees only at their contacts. No independence of two choices on the same physical graph edge is requested.

**First arithmetic phase.** At every ordinary stage use all the short ball tests just proved. The three physical arc differences on any one of these cycles of length p, with arc lengths \(a_i\) between its three contacts, are \(|p-2a_i|\). Their signed sum before the absolute values is p. Thus the gcd of the positive offers over all short tests divides H. It equals H: temporarily join up after this one stage and change only the chosen arc. These two simple x,y paths in E have the same residue by the E anchor rule. If optional exterior visits of §4 have already been provided, use their alternatives in E for this provisional test. Each candidate is checked separately. This is the [scaled-switch observation](expander_finite.md#5-one-path-and-the-scaled-switch-bound). Apply [adaptive switching](../linear_switches.md#2-obtaining-the-exact-required-step-online) to the changes divided by H, bounded by \(\lfloor D_0/H\rfloor\). Within \(71\lfloor D_0/H\rfloor\) switches the supported increases include all multiples of H through \(4D_0\) above a chosen baseline, since \(H\le80r<D_0/5\).

**Extending the arithmetic to pay for long joins.** At each new stage use the cycle of cost between \(8r\) and \(80r\). At least one of the three changes is at least \(8r/3\) by the signed sum, and all are at most \(80r\). Choose a largest one. It is a multiple of H by the same provisional completion. The current progression and its translate by the new change overlap on the H grid. Hence the width increases by at least \(8r/3\). Within \(O(D/r+1)\) additional steps there are all H-multiples through \(4D\). This is the needed distinction between finding a short arithmetic basis and covering the geometric price of the last join. Merely having a basis at the smaller scale would not suffice.

Including up to H optional visits, the total number of steps through both phases is \(O(r+D/r+H)=O(r)\), since \(D/r=o(r)\). Every prefix and every provisional completion therefore satisfies the \(O(rtL)\) budget in §2. In particular this is not a use of \(O(tL)\) changes each also costing \(O(tL)\). This finishes the induction on the actual number of stages.

**Actual length interval.** For any
\[
                 2^{100}rtL\le M\le 2^{-32}u/t,\qquad
                      M=\phi(x)+\phi(y)\pmod H                    \tag{5}
\]
the above updates at baseline leave room below \(M-4D\). To see the constant, use at most \(71D_0+2D/r+H+3<2^{21}r\) steps including initial reservations for all sufficiently large t, each below D. Extend at no-switch steps of positive cost below D until first reaching that threshold, add the final join of cost below D and correct by the private switches. The extensions require no stabilized graph beyond E. This realizes M on one simple path in E with the prescribed suppressions. Closing against one actual J link gives all multiples of H in
\[
                            [\,2^{101}rtL,\ 2^{-32}u/t\,].       \tag{6}
\]
The ratio of its extremes tends to infinity. Hence H has an odd factor.

## 4. Stopping at labels and completing the count

Run the [optional exterior visits](expander_finite.md#6-optional-visits-at-distinct-omitted-labels) before the two ordinary arithmetic phases, reserving one J closing link. At each visit two links of the trial K give the same power offer and position residue at a fresh common label if such a repeat is available. The power cutoff \(8t+2\) covers every offer later needed. The label lies outside E, since the two approaches with opposite signs have corrected price twice a power, impossible in E. A short path in K with both links suppressed and two disjoint exits to two of the new buffers cost \(O(tL)\) by the same joint rank test. The optional path through the label or its complement on that cycle uses the same two attachments. The pair selection requires only \(u/t\gg t\), by the [four-choice lemma](../two_links.md#1-a-finite-four-choice-theorem) and the suppressed expansion estimate. All optional paths used as actual exterior visits have disjoint supports off their own contacts. No label is used again.

If these steps realize a chosen dyadic residue modulo H, the two ordinary phases, extensions and final join close one genuine cycle of that dyadic length; take the dyadic in \([2^{-35}u/t,2^{-34}u/t]\). This is impossible. Otherwise within H attempts some trial K has no repeat on distinct links outside fewer than H old labels. This is exactly the [fresh-label residue proof](../fresh_labels.md#3-growing-the-set-of-residues), since H-step cost \(O(HtL)\) fits before ordinary switching.

Now use [the actual low-site count](expander_finite.md#7-paying-for-all-original-low-sites) with the following checks.

* The implicit losses have at most \(q/3\) actual neighbors in K by (4). Discard the endpoints of links meeting these sites internally, then the endpoint cover of a matching of failed folds. Every one-power projection onto Q has order \(q<N\), and all individual folds have order at most \(8t+3<N\).
* For \(H\le2000\) use J and [bounded spokes](../../astra63/bounded_spoke.md). The dyadic range (6) has more than 2000 consecutive exponents eventually, so the fixed-modulus argument applies. At larger H use the last K and [large-gcd service](../../astra63/large_gcd_service.md) on the uncharged links. The signature count and the price-by-price collision test work with the same cutoff \(8t+2\). This part uses no relation \(t^3=o(u)\). Its only cumulative-label requirement is \(qL=o(u/t)\), proved in (4).
* Thus there are \(O(qL)=o(u/t)\) exceptional anchors, with every simple path of T off those anchors and the links bearing an original mark internally of length \(O(t)=o(u/t)\). Restore the open parts in a depth-first forest, and remove the exceptional anchors and both ends of each charged link. The resulting balanced separator of size \(2d+o(u/t)\) in a graph of order \(u-o(u)\) and expansion \(\ge1/(4t)\) proves (2).

The structural conclusion in the last bullet applies just as well with **any** b inherited marks containing the low sites. Only the hypothesis for (1) of [the path bill](expander_sparse_buffers.md#1-hypotheses) uses the original low count. In particular a bound on a different set of newly low sites in *each* trial is unnecessary.

## 5. Removing the block assumption

For \(t\) between \(u^{1/4}\) and \(C_0 u^a\) suppose expansion is at least \(1/t\) in arbitrary X. If \(d\ge u/(1000t)\) we already have the desired low-site payment. Otherwise take the first round of the central construction directly on X. Every hanging group at a joint has order at most t, and contains an original low site. Indeed otherwise restoring the joint and pruning it if a leaf gives a forbidden witness of order at most \(t+1<N\). Thus total hanging order is at most \(td<u/1000\). The remaining 2-connected block B has order at least \(0.999u\) and at most d low sites, charging any new low joint to an original low vertex in its hanging group. Also B has expansion at least \(1/(2t)\). Adjoin to a set of at most half B all its own hanging groups. If the result exceeds half of X, apply X-expansion to the opposite nonneighbors, whose size is at least the original size minus its boundary. Otherwise apply X-expansion directly. These two tests give the stated bound. Apply (2) on B with parameter \(2t\) and enlarged \(C_0\). This contradicts the assumed d.

For smaller \(t\), [the explicit estimate](expander_finite.md#1-the-finite-result) applies eventually since \(t^3L^3=o(u)\). Therefore whenever \(1\le t\le2u^a\) and X has expansion at least \(1/t\), \(d\ge u/(1000t)\) for all sufficiently large u. Apply this with \(t=\lceil1/\min(1,\operatorname{exp}(X))\rceil\) when the expansion exceeds \(u^{-a}\). Otherwise the second term in (1) already suffices. Use the trivial bound two for the finitely many small orders. This proves (1).

The physical comparisons hold at the actual unrestricted order n via \(N\le n\le2N-1\). The exponent improvement uses the earlier written all-scale theorem, with its own dependencies. It is distinct from the effective but weaker exponent \(1/3\) with a logarithm. In particular if N is finite, growing-order arguments under \(u\le2N\) alone cannot exclude that first failure.
