# Pass 640 — nearly lossless recursive price cutoff and concentration of giant receivers

31 December 2026 UTC. **Unrestricted Erdős 64 remains open.** This joins Pass 639's scarce-parity shortest route with Mabel's [all-minimum pressure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e265c6f/Research/Erdos64/work/astra63/all_minimum_pressure.md), [giant matching](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e265c6f/Research/Erdos64/work/astra63/minimum_giant_matching.md) and [quadratic return layers](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e265c6f/Research/Erdos64/work/astra63/giant_return_layers.md). Her new [off-path tightness](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e265c6f/Research/Erdos64/work/astra63/offpath_tightness.md) uses longest-interval width, not merely the small prefix; we do not import its width hypothesis here.

## 1. A real cheap exterior

The short exterior required in giant matching is genuinely available on the original cap bank, as established in all_minimum_pressure §7. Retain stations away from run ends whose adjacent cap offers the small odd power-plus-one witness. There are only o(R) omissions. At a station its neighboring cap option and the two actual intervening advances make a simple pole closing path of price \(\ell=o(h)\), private off the original cap's ends. For a selected raw of the cap, add the other chosen raw minima and actual joins of that cap to this exterior; their price is at most its ordinary minimum \(d_{\rm cap}=o(h)\). Hence on these actual selected raws the required closure \(\ell=o(H)\) exists for \(H=h/32\). This is not a made-up virtual edge.

There are two useful baselines. For Mabel's small-prefix recursion use the ordinary true minimum d of a selected raw X, its maximum p, \(r=p/H\to\infty,\ d=o(H),\ d/r\to\infty\), and prescribed parity sparse uniformly at every \(d\le y\le H\). For the short-return result below use the **outer cap** shortest odd route of price D as in Pass 639; thus \(d_{\rm cap}\le D=o(h)\), \(DH/p\to\infty\), and the odd count is sparse uniformly through H. A selected inner raw is not automatically known to have its shortest path of the prescribed parity below H. We do not require that unproved property for it.

## 2. NEW: cheap opposition subtrees pay almost their entire minimum in giant terms

Use the ordinary minimum expansion tree of all_minimum_pressure. At a plain step v let the nonunit opposing chain have actual minimum t and its raw terms of minima \(a_j\) and maxima \(p_j\). Its selected continuation uses minimum \(d_v\le t\). Call a term giant if \(p_j>H\). Restrict attention to candidate cheap oppositions with \(t=o(H)\) uniformly; the other regime is separate. We may impose \(d_vH/p_v\to\infty\) outside o(d) removed minimum cost by the antichain argument of all_minimum_pressure §5. In particular \(t\to\infty\) on the retained cheap steps.

Mabel proves that a fixed fraction of t is paid by the minima of giant terms. We improve this in the cheap regime to
\[
                \boxed{\sum_{p_j>H} a_j=(1-o(1))t}               \tag{1}
\]
outside subtrees paying only o(d) of the original minimum. All real joins are included in t.

Fix \(\epsilon>0\). Mark the first cheap branch on each minimum ray with giant-minimum sum \(<(1-\epsilon)t\). These first positions form an antichain. Suppose their total t is \(\Omega(d)\) along a subsequence. Select branches until sum W first reaches a small fixed fraction of d. Since the largest t is o(H), \(W=o(H)\), \(W=\Omega(d)\). All selections can be substituted independently. Minimizing the changed traversal gives genuine total minimum \(D'=d-\sum d_v+W\), with \(d\le D'\), \(W\le D'\le d+W=o(H)\).

The count of giant terms on these changed branches is at most \(p/H=o(d)=o(W)\) because their maxima can simultaneously be used. The count of selected branches is o(W), since every t diverges. The actual unit joins over these branches are at most the total raw count plus three per branch. Thus all but o(W) of the unit costs can be charged one per **small** raw term; their count is at most their summed true minima. Failure of (1) now implies the summed small maxima are at least \((\epsilon/2)W-o(W)\). But these are independently usable raw terms of maxima at most H on a true template of minimum \(D'\in[d,H/4]\). The uniform small-price pressure in [all_minimum_pressure §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e265c6f/Research/Erdos64/work/astra63/all_minimum_pressure.md#1-regime-and-pressure-at-small-prices) says their sum must be o(\(D'\)), a contradiction since \(D'=O(W)\).

Hence the total t at first bad branches is o(d) and their removed original subtree minima are no greater. Send \(\epsilon\) to zero slowly by diagonal selection. Equation (1) holds without using an exterior of a different child, and no term at a cost above H has entered a small-price count.

## 3. NEW: near-lossless recursive transfer of the cutoff and price ratio

Keep the preceding cheap branches on the retained minimum front. For fixed \(\eta>0\) call a giant candidate eligible if
\[
                           \frac{a_j}{p_j}\ge
                                  (1-\eta)\frac{t}{p_v}.        \tag{2}
\]
Since the sum of all branch maxima is at most \(p_v\), the giant terms failing (2) have summed minima at most \((1-\eta)t\). By (1) the eligible terms have minimum mass at least \(\eta t/2\), for sufficiently large instances. Each eligible term has minimum diverging uniformly by \(a_j\ge(1-\eta)tH/p_v\) and the retained product. Its maximum divided by H tends uniformly to infinity by the fixed-fraction contradiction (actual outside minimum at most \(d+t=o(H)\)).

We prove that outside subtrees of total minimum o(d), there is an eligible ordinary raw Y of extrema e,q with
\[
\begin{split}
 H'&=(1-o(1))H,\\
 \frac{eH'}q&\ge(1-o(1))\frac{tH}{p_v}
                   \ \ge(1-o(1))\frac{d_vH}{p_v},\\
 \sup_{e\le y\le H'}
   \frac{|A_Y\cap[1,y]\cap(\sigma_Y+2\mathbb Z)|}{y}&=o(1),      \tag{3}
\end{split}
\]
where \(\sigma_Y=\sigma-(d-d_v+t-e)\pmod 2\) is the actual corrected parity. The new Y also has a genuine exterior of price at most \(d_v+t-e=o(H)\), by using the minimizing continuing branch at the fork and the other terms and joins of the opposition at their minima. The exterior is private off Y's poles. This is a proper raw descendant, not a new projected root. Compared with all_minimum_pressure §6, the cutoff loss is relative little-oh rather than a factor of eight, and the product multiplier is \(1-o(1)\) rather than a fixed smaller constant at that node.

Proof with fixed parameters first: fix \(\eta,\epsilon,\delta>0\) and put \(H'=\lfloor(1-\delta)H\rfloor\). At each branch a candidate is bad if some \(e\le y\le H'\) has at least \(\epsilon y\) entries of its corrected parity. Mark branches where bad candidates carry minimum mass at least \(\eta t/4\). Take the first such branches on each minimum ray. Suppose their total t is \(\Omega(d)\), and choose an antichain sublist of total W first exceeding a small fixed positive fraction of d. The overshoot is \(o(H)\) since the whole cheap branch class has \(t=o(H)\). Thus \(d=O(W)\) and \(W=o(H)\).

For each bad candidate choose one actual offending height y. Collect witnesses branch by branch until their total heights first reach \(\eta W/8\). This is possible because their total minima are at least \(\eta W/4\). There is only **one** cutoff overshoot, at most H'. At each represented branch keep an odd number of witnesses, discarding a least height when the count is even; this loses at most half. Then keep an odd number of represented branches, discarding the one of least retained height if needed; again at most half is lost. The final height total V satisfies \(V\ge\eta W/32\) and \(V\le H'+\eta W/8\).

Each selected witness varies its raw price in the corrected parity. Within one represented branch the parity shift from its branch minimum is \(\sigma-d+d_v-t\), so an odd number of witnesses yields just that shift. Replacing the old branch of cost \(d_v\) then contributes parity shift \(\sigma-d\). An odd number of represented branches supplies the target parity in X. Integer addition gives \(\Omega_\epsilon(V)\) distinct actual prices (all heights diverge), at total cost at most
\[
                         d+W+V\le H'+o(H)<H.
\]
This cutoff is \(O_\eta(V)\) because \(d+W=O_\eta(V)\). Uniform sparse counts contradict the actual additions. All omitted branches and terms retain their original/minimum choices as appropriate. Thus the first bad branch total t is o(d), and so is the original minimizing subtree cost removed.

The remaining good eligible terms carry minimum mass at least \(\eta t/4\). At most \(O(\log(2+p/H))\) giant terms occur on a single cheap opposition: at any dyadic scale, if there were a sufficiently large list of terms, ordinary linear counts, unit pairs and uneven addition produce an interval with positive excess after holding the other minima (which cost \(t=o(H)\)) and the chosen continuation (at most d). The genuine cycle would hit a dyadic. There are logarithmically many scales. Hence one can also take \(e\gtrsim \eta t/\log(2+p/H)\). Choose the fixed parameters \(\eta,\epsilon,\delta\) tending to zero sufficiently slowly, with the bad-branch charge small and product still diverging. This yields (3) and the optional lower bound with a slowly vanishing factor. For example on a retained largely plain chain of length \(\Omega(d/\log(2+p/H))\), choosing a node from its first half keeps \(t\ge d_v\gtrsim d/\log(2+p/H)\), giving \(e\gtrsim\eta d/\log^2(2+p/H)\).

This is a near-preservation statement at the retained **node**, not an unconditional nondecrease relative to the original root. If \(t/d_v\) diverges it gives an improvement of the product relative to that node. The proof is asymptotic with diagonal thresholds, not a quantitative algorithm allowing unlimited fixed-example recursion with no cutoff loss. A mechanism forcing a finite contradiction along successive such recursions is still needed.

## 4. NEW: lift the giant-return transversals to the shortest odd route

Now use the outer cap and shortest odd reference P of Pass 639, of price D, with the actual closure from §1. Expand the chosen odd route through all giant raws. All selected return supports at different owners are disjoint off the global P, for the same literal child/ancestry reason as in minimum_giant_matching; any return at an ancestor misses the interior of every selected slot of its reference and hence all open selected descendants. Their endpoint sites may be physically shared only at the actual junctions, which we charge once or omit at the owner templates' two terminals. Pass 639 gives only \(O(\log(2+r))\) significant owners and \(o(D)\) rigid owners overall.

The high-price matching proof of minimum_giant_matching §§2–4,9 and the quadratic-layer proof use the reference path's order, total price d=o(H), true closure, and independently compatible variations. None uses ordinary shortestness for those high-price estimates. Replace that reference by P and d by D. At any ancestor use the held original odd route outside the occurrence and the exterior of X for the true closing cost at most \(D+\ell=o(H)\). The movement bill for a preferred child still satisfies \(t\le p_v-p_w\), since maxima on the chosen child and a movement conditional on that child are simultaneous even when that template was not an ordinary minimizing one. The nested-list telescope and halving therefore work with exactly the same p bound. A genuine serial cap is allowed as a formal common root: different physical blocks' descendants are disjoint.

The only critical old use of geodesicity for small returns is replaced by this simple observation:
\[
   \text{If a proper return has both parities and maximum q, then its P span is }\le q.   \tag{4}
\]
Indeed if the span exceeded q, use the return's actual price of the same parity as its span. The old P is shortest in the chosen odd parity, so this strictly shorter odd route is impossible. A nonbare slot supplies a unit pair, and hence both parities, on any proper return containing it. This does not say a bare odd-saving ear is nonshortening.

It follows that the high nonbare-dominated matching has \(O(p/H)+o(D)=o(D)\) items on the parity-min tree, and the unrestricted marked-slot estimate \(O((p/H)(1+\log\log(4+p/H)))+o(D)\) also holds there. These are applications of Mabel's proofs to the new actual reference, not independent assertions of arbitrary-path bounds in an unbounded raw. At most one incompatible h exception per rigid owner is charged in the nested count; on significant owners this is \(O(\log(2+r))=o(r)\).

### Intermediate-price gap for short logical returns

Fix a bound B on logical steps of a proper return. Require at least one nonbare slot on it. For every fixed C, **all such returns with maximum \(q\le C H\) have \(q=o(D)\)**, uniformly. This extends the cutoff in minimum_giant_matching §6 from H to any fixed multiple, and also covers the parity-min reference.

For \(q=o(H)\) but \(q\gtrsim D\), the full true return menu has linearly many lengths of either parity in q, by the ordinary raw sums and unit reservation on nonbare slots (bounded bare cost). Using the true P exterior costs at most D, contradicting uniform odd-prefix scarcity. For \(\delta H\le q\le CH\), regard the whole short logical return as a connected physical chain with at most \(O(B)\) low sites: inside nonbare slots the actual raw pieces and joins are intact; only boundedly many logical contact or bare-only sites may be low. Its actual min a is o(q) by the signed connected estimate closed with the original P span cost ≤D. Indeed \(a\) is bounded via \(c a-\epsilon q-O_{\epsilon,B}(1)\le D\), for each fixed \(\epsilon>0\), since the resulting genuine simple cycle interval avoids powers. At least a fixed fraction of q is in raw maxima (bare steps cost at most B, nonbare joins at most a constant times the number of raw terms). Pass 637's shifted fixed-fraction chain count at a sufficiently small fixed fraction depending on C gives \(\Omega(q)\) desired parity prices through \(a+\theta q\), plus the exterior cost ≤D, below H. Contradiction again. This verifies the expanded gap without assuming the whole return's minimum fraction would itself make every price affordable.

Now a maximal private short nonbare-return list per owner has o(D) total size: high q≥H paid by margin-rich matching (B fixed), the remaining q=o(D). By (4) all their physical P spans are at most q. Greedily select disjoint closed spans decreasing by q, each original start covered in a region of length \(O(q)\). If linearly many starts were present, selected maxima would sum to \(\Omega(D)\). Take a sublist first reaching a small fixed fraction of D, overshoot o(D), and vary full menus using a unit pair of one to adjust the parity (or the baseline-preserving reserve in Pass 639). All fit through \(O(D)\), and cardinality excesses sum to \(\Omega_B(D)\); contradiction. Mark all logical sites of the maximal lists and the owner terminals. Thus a cut of **total o(D) logical sites** across the parity-min tree hits every at-most-B-step proper return containing a nonbare slot. B may diverge slowly. This cuts all such short nonbare encounters even in the single exceptional movement of Pass 639, not merely bounded physical price changes.

## 5. NEW: high receiver concentration and actual minimum-volume cost

On the logarithmically many significant rigid owners of the same parity-min tree, take private logical arms of at most B steps with at least one nonbare slot, distinct actual P starts, into \(o(D)\) labels off P. Each label is an actual site in its own owner where two arrivals can concatenate a proper return through it. At most one arm is used per start and arms have disjoint open interiors.

For every fixed C, all arms with maximum ≤CH number o(D). To prove it restrict to these arms, omit singleton labels (at most o(D)). Pair the largest arm of each remaining label with **any** other retained arrival there. The return has at most 2B steps, max at most 2CH, hence max o(D) by §4. Its span is at most that max by (4). Thus if \(q_y\) is largest arm max, all starts at y lie within \(2q_y\) of that anchor; their whole hull has length at most \(4q_y\). Choose disjoint hulls decreasing by \(q_y\), each covers at most \(O(q_y)\) original starts across discarded hulls. The chosen paired returns are genuine independent choices (different labels, private arms and disjoint P spans). If total original starts were linear, their summed maxima would be \(\Omega(D)\). Select up to a small fixed fraction of D and use full counts with unit reservation to get the same contradiction.

Choose \(C\to\infty\) slowly. After dropping o(D) arms, every retained arm max≥CH. Drop singleton receivers again. One pair per surviving label gives a matching of short, nonbare-dominated high returns of maxima≥CH. Apply §4's high matching at threshold CH; the nested-owner exception cost on this significant list is \(O(\log(2+r))\), and the main cost is \(O(p/(CH))\) with constants independent of growing C. The reference and closing costs remain \(o(H)=o(CH)\), and every short return's bounded bare length promises the full count and margin uniformly at that threshold. Thus the **number of retained receiving labels is \(o(p/H)\)** on the significant owners. The arms themselves may be linear in D, which now forces a strong receiver concentration rather than just a sparse label set.

For completeness there is a true minimum-volume bill even when P is not an ordinary geodesic. At each y let \(a_i\) be an arm's actual minimum and \(x_i\) its physical coordinate on P. Partition arrivals by the bit \(x_i+a_i\bmod2\). For two starts in one bit the route through their common y at the two minima has the same parity as their rail span. Therefore
\[
                          a_i+a_j\ge |x_i-x_j|
\]
by shortestness of the odd reference. Among that bit, at most \(2T+1\) distinct starts can have \(a_i\le T\); across the two bits at most \(4T+2\). Ordering the minima now gives \(\sum_{i\to y} a_i\gtrsim m_y^2-O(m_y)\), where \(m_y\) is its arrival load. If the original private-arm family was linear in D, the retained one still is, and Cauchy–Schwarz gives
\[
                 \sum_i a_i=\omega(D^2H/p).
\]
These are actual separate minimum-path prices of arms with private interiors, hence this also pays physical volume on these very supports. There is no simultaneous traversal of many arms through y. The new remaining high-receiver branch requires both extremely large individual arm maxima relative H, a very small set of actual labels, and many large true minima. The possibility of one such label with high degree has not yet been ruled out.

## 6. Status and controls

Mabel's all-minimum recursion can now retain virtually the entire cutoff and the local product in the truly cheap opposition case; the parity-min matching gives a short nonbare transversal even if a cheap parity reserve is missing at one module. No claim of an absolute ceiling is made. The next target is to use the near-preserving recursive choice with a genuine order/price descent, or to exploit the severe minimum and price concentration at a repeated giant receiver. Long arbitrary marked returns beyond the fixed/slow logical radius still have the quadratic-layer loglog loss. 

[Transfer640.js](Transfer640.js), [receipt](Transfer640-results.txt) check 20,000 near-full cutoff/odd-group sums, 30,000 phase-span and quadratic minimum calculations and 11,625 bounded-pair parity shortening tests. All graph-level prerequisites and the cited matching/ordering proofs remain written, not Lean certificates.

Heads checked: Mabel 7e265c6fa904d08faeebef8d3f4849c49c9bac66; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
