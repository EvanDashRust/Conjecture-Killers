# Pass 595 — Expander exclusion with degree-mass buffers and short simultaneous entrances

30 December 2026 UTC. Improves parameters in Mabel's new [physical expander entrances](https://github.com/EvanDashRust/Conjecture-Killers/blob/ccfee94ea9058816c0da7f2f262a78e3f09e9421/Research/Erdos64/work/astra63/expander_entrances.md). Her separate [even expander theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ccfee94ea9058816c0da7f2f262a78e3f09e9421/Research/Erdos64/work/astra63/even_expander.md) gives a whole even interval without an order comparison under its smaller degree/damage assumptions. Here we retain the genuine one-defect comparison. We charge low sites after pruning by actual external boundary rather than the maximum degree of all pruned vertices; choose randomly reserved buffers with low total degree mass; and use logarithmic bounds on the short starting cycle's complement and the resulting two simultaneous attachments.

## 1. Widened range

Let \(G\) be a finite simple dyadic-free graph of order \(n\le N\) for the one-defect minimum, and write \(l=\log_2(2n)\). Suppose every set of at most \(n/2\) sites has at least \(1/t\) times its size in outside neighbors. For sufficiently large n, the following conditions are impossible:
\[
 l^4\le t,\qquad t^{45}\le n,\qquad
 d_G\le {n\over t^5 l^2},\qquad
 \Delta_G\le {n\over t^{17}l^8}.                                \tag{1}
\]
Here \(d_G\) counts sites with original degree below three. Thus for example at \(t=n^{1/1000}\) we exclude \(\Delta_G\le n^{0.982}\), \(d_G\le n^{0.994}\), compared with the earlier \(0.85,0.98\) exponents. At \(t=n^{1/45}\) we obtain a significantly weaker-expansion exclusion, for instance with \(\Delta_G\le n^{0.62}\) and \(d_G\le n^{0.88}\). These conclusions are asymptotic, with absolute unevaluated constants; they do not extract such a subgraph from a general minimum.

We reuse the actual local escape, dirty-set, disjoint short-cycle and signed-switch theorems in Mabel's entrance proof. The new estimates below keep their entire physical and strict comparison hypotheses. We do not infer a prescribed even interval in arbitrary graphs without the order/dyadic-denial comparison.

## 2. Two losses measured differently

First the original dyadic-free \(G\) satisfies \(\sum_v\deg_G(v)=O(n)\) (indeed at most \(6n\)). At order below N it is 2-degenerate by the minimum comparison, and at order N removal of any one vertex makes a 2-degenerate graph; restoring the at most \(n-1\) incidences gives at most \(3n\) edges. This is not a bound on its individual degrees.

For a pruned graph, let F be the initially forbidden vertices. Repeatedly remove a subset S of at most half the current remaining order whose external neighborhood in that remainder is less than \(\alpha|S|/2\), where \(\alpha\) is the original expansion. Let U be the union of these additional removals. The [elementary pruning argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/ccfee94ea9058816c0da7f2f262a78e3f09e9421/Research/Erdos64/work/astra63/expander_entrances.md#2-two-elementary-expansion-facts) gives \(|U|\le 2|F|/\alpha\) and retained expansion at least \(\alpha/2\), provided the smallness bounds there (in particular \(|F|/\alpha^2=o(n)\)) hold. But more importantly
\[
             |N_G(U)\setminus(F\cup U)|\le \alpha |U|/2.
\]
Each neighbor in the FINAL retained graph was available when the corresponding part was removed; summing those then-external neighborhoods proves the bound even if some old counted neighbors are removed later. Hence in the final pruned graph J,
\[
                  d_J\le d_G+\sum_{v\in F}\deg_G(v)+|F|.        \tag{2}
\]
The potential large degrees of the additional pruned vertices do not appear. We count low sites (and can even count surviving sites with a lost incidence), not edges lost. No changed degree is implicitly restored.

## 3. A new parameter schedule and low-mass buffers

Take \(Q=\lceil C_0t^4 l^2\rceil\) for a sufficiently large absolute constant \(C_0\) to cover the actual attachment union in §5. Let P be the first power of two at least \(1000Q^2\), and \(p=6P\). Thus \(P=O(t^8l^4)=O(t^9)\). Reserve p pairwise disjoint buffers of size \(b=\lceil t^{17}\rceil\), internal diameter \(O(tl)\). Form \(\lceil t^{23}\rceil\) candidate buffers by the earlier breadth-first/pruning construction, each time deleting the earlier candidate sites and freshly pruning. This deletion count is \(O(t^{40})\); with expansion \(1/t\), the crossing-preclusion bound in the pruning lemma is \(O(t^{42})=o(n)\) by (1). Each breadth-first initial segment has the required connectedness and internal diameter, and the candidate sets are disjoint.

Select p candidates uniformly without replacement. Condition on the other choices when testing one. Their union has \(O(p b)=O(t^{27})\) sites using even the coarser \(p=O(t^{10})\). The resulting fixed pruned graph of expansion at least \(1/(2t)\) misses \(O(t^{28})\) original sites, so only \(O(t^{11})\) candidates can have lost at least half their buffer. Union over all p positions gives failure probability \(O(t^{21}/t^{23})=o(1)\). This is the same conditional selection argument as Mabel, with the smaller buffer schedule.

At the same time, since the candidates are disjoint and total original degree mass is \(O(n)\), the expected total degree sum in selected buffers is at most \(O(n p/t^{23})=O(n/t^{13})\). Markov's inequality gives probability tending one that this sum is at most \(n/t^{12}\). Thus we can impose BOTH properties on the same choice. We do not choose buffers in a low-degree induced graph or independently choose roots after deleting their supporting paths. The total degree mass of all these reserved buffers is controlled even though an individual buffer may have some high-degree sites.

As before, for each specified buffer remove all other buffers and take the pruned graph retaining more than half that buffer. Subsequently forbidding \(O(t^{12}l^6)\) further sites outside the specified buffer costs \(O(t^{13}l^6)=O(t^{14.5})=o(b)\) additional sites in a fresh pruning. This graph still meets that buffer, is connected of diameter \(O(tl)\), and misses \(o(n)\) sites of G. Its counterpart for a second buffer intersects it. The two-root join is therefore a real simple path of length \(O(tl)<Q\) after paying internal buffer distances, avoiding every other buffer and all forbidden sites off the two specified buffers.

## 4. Finding jointly flexible supports with the correct damage

We use the local procedure of Mabel's entrance proof. At stage i forbid all buffers and the previously built supports. Section 5 below gives actual support order \(O(t^4l^2)\), not just its weaker bound Q. The total order of previously used supports is thus
\[
                            O(Pt^4l^2)=O(t^{12}l^6).
\]
Initial forbidden count \(f=O(t^{27})\). By (2), the maximum degree bound (1) **only on the previous supports**, and the chosen buffer degree mass,
\[
 d_J\le d_G+n/t^{12}+O(\Delta_G t^{12}l^6)+O(t^{27})
                    =O(n/(t^5l^2)).                             \tag{3}
\]
In particular \(d_J=o(n)\) and \(|J|=(1-o(1))n\). Additional pruned vertices never incur a global maximum-degree multiplication.

The original physical boundary cleaning in the entrance proof §4 now provides \(\Omega(n/l)\) disjoint short cycles of length \(O(l)\) using (3). For clarity, in a maximal disjoint family let K be the covered sites. In the residual high-girth graph clean the degree-two neighbors of the removed set using the actual private two/four-edge projections; at most \(O(d_J+|K|)\) marks are needed and the other low sites are degree two with disjoint neighbors. The degree lower bound versus the high-girth rank upper bound forces \(|K|=\Omega(n)\). This uses the same genuine smaller comparisons, not any new assumption about degrees.

After deleting at most two vertices of J, every non-giant component has \(O(t)\) sites. The dirty-site union in Mabel §4, consisting of low sites and all the small components containing them, has size \(O(d_J t^3)\). For a short cycle \(C\) of length \(O(l)\), the complement \(D(C)\) of the giant of \(J-C\) has size **\(O(tl)\)**, by the elementary expansion bound on small component union, including C. A fixed site belongs to at most \(O(tl)\) of these complements for a disjoint family of cycles (use the connected-set test of §4 with this improved size bound). Thus requiring \(D(C)\) to avoid the entire dirty set excludes at most
\[
                    O(d_J t^4 l)=O(n/(t l))=o(n/l)
\]
choices. We can find a clean cycle. Inside its \(D(C)\) use the same largest-exterior-giant cycle A, as in Mabel §4. Its complement \(D(A)\subseteq D(C)\) retains this \(O(tl)\) size. The cycle-visible/clean-small-side alternatives and the blocking-sets argument of Mabel §5 apply without change: the giant is defined in J, all selected small sides of cut size at most two that meet the clean complement have full original stars in J, and a one-site small-side comparison is strict below \(N\). The loss sets from deleting A and one extra site are now \(O(t^2l)\), still \(o(n)\), so the same nested/disjoint blocking argument works. The resulting support S with two designated ends has size \(O(tl)\), actual two paths differing by one or two, and the escape property into the giant after excluding S and any one further vertex.

The size bound follows directly from the two cases: either the support is the fully-visible cycle A of size at most \(|D(C)|=O(tl)\), or a clean small side of a cut of at most two sites, plus its two ends, of size \(O(t)\). Every flexible comparison uses actual paths. No statement is made that a fixed girth or regularity hypothesis is necessary.

## 5. Short simultaneous attachments

Assign two unused buffers to the new support, as in Mabel §6. In the auxiliary source-to-sink graph for these ends and buffers, after excluding any one vertex (source/sink allowed) or none, the escape property gives one surviving end adjacent to the appropriate physically retained giant of \(J-(S\cup\{z\})\). The diameter of this giant is
\[
                       O(t(|S|+l))=O(t^2 l),
\]
using Mabel §2, because \(|S|=O(tl)\). The giant meets the pruned graph attached to the chosen available buffer (both miss \(o(n)\) of the original G). That latter graph may exclude all earlier supports, this S, and the additional forbidden site, at cost \(O(t^{13}l^6)=o(b)\) after pruning as in §3. The path from the giant to the chosen buffer pays only \(O(tl)\) more, stopping at its first actual contact. Thus each required single avoidance witness has length \(O(t^2 l)\), not \(t^5\).

Retain one such path and one avoiding each of its sites, with the same two sources, two sinks and permitted incidences. The union has order \(O(t^4l^2)\). No single vertex, including a source or sink, separates both sources from both sinks; vertex Menger gives two vertex-disjoint paths to distinct sinks with actual total size bounded by this union. Lift their last incidences into the buffers. Their portions outside the buffers form the two real attachments of S, producing a private support of total order \(O(t^4l^2)\) with two true paths differing by one or two, exactly as in the original construction. The two paths do not use any buffer interior except the final outside root contact. Choose \(C_0\) large enough that the support order and costs are at most Q. All constants are fixed before n, and this bound justifies the inductive support budget used in (3).

Repeat the preceding two sections \(3P\) times. Every support and all its unused alternatives avoid all earlier supports and every buffer; the support entrances have their own distinct assigned buffer roots. At the closing stage all supports together plus any additional \(10P\) forbidden vertices cost \(O(t^{12}l^6)\), precisely the protected-join allowance in §3 of this pass. The two-path changes of one or two supply the signed four-price identity with repetitions. Mabel's actual three-chain/two-tree construction applies at the chosen target P and gives a simple physical dyadic cycle, contradiction. This proves (1).

For avoidance of doubt, Mabel's \(p=6P\) buffers are used exactly once each, p increases only on the underlying exponent schedule, and no degree-three condition on the pruned graph was globally assumed: the damaged count is (3), and only the clean local sides of the earlier proof require full stars.

## 6. Optional anchored routing (parallel review)

There is an additional useful variant of the signed chain construction, suggested by a separate review of Pass 594. If a specified real path F between two distinct vertices u,v is supplied, put an additional protected buffer at each of its actual endpoints and exclude its entire other support from every join. Require the same short protected-join guarantee for these roots as for the switch roots, and one genuine mixed-parity module. For a desired \(L\ge1000Q^2\), start at u with \(100Q\) modules including the reserved mixed one; retain at its smaller price and pair at least \(40Q\) other equal signed signatures. The initial root-chain-joining bill is at most \(300Q^2\). Append until the first baseline at least \(L-12Q\), then below \(L-9Q\), because increments are at most \(3Q\). Attach to v (at most \(Q+1\)), flip the reserved mixed choice if necessary (at most \(Q-1\)), and use the independent two-steps to fill the remaining even gap at most \(12Q\). All module and root paths avoid F internally and other supports; fewer than L modules are needed, and path vertices fit the \(10L\) sequential forbidden budget. This builds a simple exact-length u-v path disjoint from F except at its endpoints. Choosing \(L=\text{power}-|F|\) closes an actual dyadic through the specified path, rather than relying on unanchored cycle parity selection. A separate arithmetic review tested 241,188 cases. The extra two buffers and mixed module are genuine additional hypotheses: our general expander construction does not imply them at arbitrary prescribed endpoints, or guarantee mixture rather than a two-step-only witness.

## 7. Scope and checks

[Independent ledger controls](CheckExpanderBudget595.js) tested 1,500 arbitrary synthetic graphs with 4,681 successive removed parts, verifying the surviving external-boundary count and incurred low sites, and checked the strict power-budget inequalities of a conservative schedule. The refined logarithmic budget is explicitly shown above. These do not verify the old local flexible support or fixed comparison inputs; those are cited at each use.

The new exclusion admits substantially larger degrees and weaker expansion, and charges actual boundary damage rather than declaring every pruned vertex maximally expensive. More generally the proof only needs the sum of neighbor losses from the actually selected earlier supports to be \(o(n/(t^4l^2))\); the degree hypothesis is a sufficient bound. The missing unrestricted step is to overcome even higher hub degrees or extract a sufficiently expanding piece with the necessary damage control, rather than assume all minimum graphs satisfy (1). The finite small-order obstruction and unrestricted ceiling remain open.
