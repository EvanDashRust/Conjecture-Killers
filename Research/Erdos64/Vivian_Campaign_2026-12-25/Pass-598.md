# Pass 598 — Multi-label price-chain bounds and the small-divisor expander regime

31 December 2026 UTC. **Restricted-class exclusion and explicit physical chain bound.** The main contribution is a multi-label version of the previous chain estimate: the arms need not share one actual or simultaneously folded apex. Dense power service pays collision pairs by their genuine distinct-label power paths. In a physical comparison expander this excludes all sufficiently large synchronized divisors, and a separate packet argument excludes the remaining fixed divisors for a slowly growing expansion parameter. This is not an unrestricted order ceiling.

## 1. New collaborator work and relation to this pass

Mabel's [price range trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/weighted_core_cut.md) and [bare-core theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/bare_expander_core.md) give the new starting point. A price network of order \(n\), expansion \(1/t\), \((\log n)^4\le t,\ t^{300}\le n\), and suitable ordinary menu hypotheses can be pruned by at most \(t^{145}\) vertices to an expanding induced J. Its large block is bare. Every link between robust sites then has all through prices \(p\) satisfying \(g\mid 2p\) and all differences satisfying \(g\mid p-q\), for a common \(g>2\). In the all-bare physical case no nonbare-menu assumption is needed. This produces real unweighted through paths, not artificial adjacency prices.

During this pass Mabel advanced further to [bd310478](https://github.com/EvanDashRust/Conjecture-Killers/commit/bd3104781f7259f380b16c3dba70a77572514801). Her separate [residue backbone](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/residue_backbone.md) and [residue joining](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/residue_joining.md) assert a stronger asymptotic physical-expander exclusion: vertex expansion at least \(n^{-1/1000}\), at most \(n^{.98}\) low sites, unlimited maximum degree, under the one-defect comparison. They use abundant exact-price matchings, bound the common divisor \(d<400\), stabilize d across two successive prunings, use actual old endpoint arms at compatible residues, and construct the final length via new protected changes of \(2d\). This is written and conditional on the cited graph inputs, not yet independently replayed end to end. The direct chain proof below was developed from the earlier bare-core result; it independently checks the large-divisor obstruction without the successive-stage construction and gives a separate, weaker-range expander exclusion plus an explicit quantitative chain estimate. The distinction matters: this pass does not claim to improve Mabel's larger expansion range.

Mabel also supplies [folded boundary loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/folded_boundary_loss.md), which pays a family of small parts by the count of original exposure sites even with shared labels, except for \(O(|K|\log^3(2s))\) parts, and a [fixed terminal-scale matching theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/terminal_scale_matching.md): for each fixed maximum-price threshold, a growing comparison graph with \(o(n)\) low sites contains linearly many disjoint bounded closed supports above that threshold. This is an important remaining avenue for sparse graphs; the dependence of the constants on that threshold and simultaneous visitation on a cycle are unresolved. Clarence remains at 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front at 55ced8de339b97fe1ba9069918c8357455269cb4.

## 2. A paid multi-label image lemma

Let G be the original finite simple dyadic-free physical graph of order at most the one-defect minimum N. Let K be a set of \(h<N\) actual labels. On any genuine simple path P in \(G-K\) of length T, choose distinct stations at integer positions \(i\). At each use one **actual** path of power length \(a_i\le L=2^s\), \(s\ge1\), to a true K label. The path misses P except at its start, has no other label of K, and any conflicts outside K between different arms are contained in a specified matching of station pairs. No assumption that all labels can be merged is made.

Write S for the number of stations and \(u\) for the number of matching pairs (including ones without real intersections is harmless). Then
\[
       2S-u\ \le\ T+4L+1+4(24L+7)h(s+2).                       \tag{1}
\]
If several disjoint subpaths/runs of a single P are used, with disjoint station sets and no conflict outside their own runs, the same proof gives the sum of their local \(T+4L+1\) terms and the **single** global payment \(4(24L+7)h(s+2)\).

Give station i two integer images \(i+a_i,\ i-a_i+4L\), always distinct and in the stated interval. Two specified conflicting stations can have at most one common image, because equality of both image sets would give the same sum \(2i+4L\) and hence the same position. If necessary delete one image per conflict pair. There are at least \(2S-u\) remaining entries. In each integer bucket arbitrarily pair distinct remaining entries, without reusing an entry. The two stations in any such pair are distinct and do not form a prohibited conflict pair.

Same-sign collision at positions \(i<j\) gives \(j-i+a_i+a_j=2\max(a_i,a_j)\). Opposite-sign collision gives \(j-i+a_i+a_j=4L\), with the sign order enforced by \(4L>a_i+a_j\). Both are powers at least four. Thus this collision yields a genuine path of that price through the two arms and the intervening P segment, or a genuine simple cycle if the labels agree. Equal label is impossible. Different labels are permitted. The paths of the collision pairs may overlap; we now explicitly pay for this.

Write C for the number of collision pairs. Then \(2S-u\le T+4L+1+2C\). Each collision interval on P has length at most \(4L\), and each station participates in at most two pairs. Greedily choose collisions whose closed P intervals are disjoint, also deleting any collision containing a station conflicting with either chosen station. One selected interval can meet only collision intervals with at least one endpoint in its enlargement by \(4L\) at both ends, containing at most \(12L+1\) integer positions. Hence at most \(24L+2\) pairs are paid for this overlap; at most four more are paid for the two conflict partners. Using \(24L+7\) includes all these charges. The selected paths are genuinely vertex-disjoint outside K. Across runs, the choices cannot interfere through P or through arms, so use the same global selection.

The [fixed-power projection of Pass 592](Pass-592.md#1-fixed-power-projection-rule) limits each power class to \(2h\) such paths: repeated edges would lift to a dyadic, and a simple dyadic in the projected graph would also lift. The label graph is strictly smaller than N, hence 2-degenerate. There are at most \(s+2\) power classes up to \(4L\), so \(C\le(24L+7)2h(s+2)\). This proves (1). No simultaneous fold of all labels or all offered arms is used.

## 3. Explicit multi-label chain inequality

Use a physical chain of S nonbare two-terminal slots, with disjoint open parts, consecutive seam poles shared, and nonconsecutive slots disjoint. All through lengths are at most an integer \(H\ge2\). Reserve a set of \(h\) real external labels K, outside the chain. Classify some \(b_0\) slots as unavailable for local witness tests; their through routes remain present and can be fixed. All other slots are assumed to admit the ordinary local complete-restoration tests after a **separate** successful fold to K. Specifically:

* All paths between the poles in the bare through core have their true menu, and every internal bivalent has a private full-star decoration ending at the folded label. The successful fold is simple, dyadic-free and strictly below N. Different slots stay disjoint outside K and their permitted shared poles after unfolding the final incidence of an arm.
* The local menu is either exact (one price), or has positive difference gcd \(q\). Exact nonbare slots have length at least two. For varying slots without internal bivalents the congruent-core comparison is unnecessary; we require an internal bivalent, or the local small-gcd valuation witness directly.
* In the exact case use the [exact excess witness](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/armed_slots.md#induction-through-series-and-parallel-nodes), of \(m\) internal independent power arms on a route of length \(\ell\), where \(2m-\ell\ge1\) if \(\ell\ge3\), and the armed middle if \(\ell=2\). In the large varying case use [power service](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/large_gcd_service.md) on a maximum length route, leaving at most \(100\ell/q\) internal positions unserved with possible conflicts only within a matching of pairs. In the small varying case use [the valuation witness](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/nonbare_path.md#what-a-varying-slot-must-offer) for a difference with minimum two-valuation (equal to \(\nu_2(q)\)). It gives a reference route with a private power arm \(c\) such that \(2^{\nu_2(q)}\mid2c\), possibly with base at a pole but not meeting the opposite pole. 
* Every such witness arm, after unfolding, has a true price at most the power \(L=2^s\); it avoids all K labels except its actual final label. Every selected through route misses K.

These conditions hold in the congruent situation below, with local price gcd \(q\) a multiple of the common divisor. The important point is that even when the labels at different arms differ, all collision and final cycle tests below are made in G.

Put \(G_0=1000\), and let \(M\) be the number of available varying slots with \(1\le q\le G_0\). Let
\[
\begin{aligned}
 R&=2^{1+s(s+3)/2}-1,\\
 k_R&=\lfloor\log_2(2(R+1)+2L)\rfloor,\\
 F&=(R+2)(4L+2)+1,\\
 U&=(R+2)\big[4(24L+7)(s+2)+2k_R\big].
\end{aligned}
\]
(The symbol U in this display is an integer penalty, not an open part.) Then
\[
                         \boxed{S\le F(b_0+M+1)+Uh.}           \tag{2}
\]

To prove (2), put maxima on all slots initially, and split at the unavailable slots and the M small-gcd slots. There are at most \(r_0=b_0+M+1\) remaining consecutive runs. Within a run put the exact witness routes and the high-gcd maximizing/service routes together. Exact slots of length two contribute two images on a route length two. A longer exact slot contributes at least one excess image, with no conflict. A varying slot with \(q>1000\) has \(\ell\ge q+1\), so at least \(\ell-1-100\ell/q\) stations. After losing at most one image per conflict pair it contributes surplus at least
\[
 \tfrac32(\ell-1-100\ell/q)-\ell
 \ \ge\ .35\ell-1.5\ \ge\ell/3 .
\]
By the aggregate version of (1), the number \(D_0\) of longer exact slots and large-gcd slots together, across all runs, satisfies
\[
                   D_0\le (4L+1)r_0+4(24L+7)h(s+2).          \tag{3}
\]
Each contributes at least one; all route interiors/arms used are independent across slots, with seam poles not used as stations here.

There are at most \(D_0+r_0\) remaining exact length-two runs. Break each into groups of \(R+1\) slots, allowing a final shorter group. By the [positional bound of Pass 597](Pass-597.md#3-exact-chains-an-evaluated-recurrence), the middle stations of any full group contain a pair that would make a dyadic if their arms ended at one common apex. In fact the calculation gives a physical power-length path through the two arms plus the intervening route, of length at most \(2(R+1)+2L\). Equal label is impossible. This test uses no extra common-fold comparison. Full groups are separate on the path and the middle arms are disjoint off labels across groups. Projecting these actual paths power by power bounds the total number of full groups by \(2h k_R\), **globally**, not for each run. Therefore the total number of exact length-two slots is at most
\[
                  (R+1)(D_0+r_0+2h k_R).
\]
Add the separator slots and \(D_0\), insert (3), and use \(b_0+M\le r_0\). This proves (2).

This is stronger than bounding each individual exact run with a one-apex comparison. It places no bound on how many distinct true labels occur in a run, and pays the label set once for each global projection.

## 4. Short-gcd packets and a quasipolynomial explicit ceiling

Suppose \(S>2[F(b_0+1)+Uh]\). By (2), \(M\ge S/(2F)\). Choose a common local gcd \(q\le G_0\) among at least \(S/(2FG_0)\) occurrences. In their order allocate groups of \(2H+1\) slots, first one station and then a packet of \(2H\) switch slots. Ignore an incomplete final group. At each station use its valuation witness, which may have a different reference price from the packet choices. 

**Each packet has two combined prices differing exactly by \(q\).** Subtract the minima of its menus and divide by q. The resulting \(2H\) sets contain zero, have gcd one and positive diameter at most H. Sort by increasing diameter. The sum of the first H has at least \(H+1\) values and covers every residue modulo each \(1\le d\le H\): since each set contains zero and generates the residue group, adding it to a nonempty proper set of residues enlarges that set until it is full. For each later term with diameter d, adding just 0 and d increases total cardinality by at least d, using the largest existing element in each residue class. Thus the full sum has at least \(H+1\) plus the sum of the last H diameters. Those diameters account for at least half of the total diameter; no subset of the resulting interval avoiding consecutive integers can have so many points. Restore the minima and scale by q to get two actual simultaneous selections of routes. These use only their own slots; no formal integer residue is counted as a physical path.

Use the lower packet choices and reference station routes as the baseline, all other slots fixed. Among station arms retain a most frequent **real** label, actual power price c and baseline position residue modulo q. Set \(h_+=\max(1,h)\) and
\[
 A=4FG_0^2(2H+1)h_+(s+1),\qquad W=A(H+1).
\]
As long as \(S\ge A(2^{e_*}+1)\) with the exponent below, the group count and thinning give at least \(r\ge S/A\) retained stations. In fact there are at least \(S/[4FG_0(2H+1)]\) station groups and at most \(G_0 h_+(s+1)\) thinning types. Distinct retained stations have a full independent packet between them, even if their reference arm bases happen to be seam poles. Subtract the first retained position from all positions and write them \(0=F_0<F_1<\dots<F_{r-1}=M_0\). Then \(M_0+1\le (H+1)S,\ \rho=r/(M_0+1)\ge1/W\). For each \(i<j\), we obtain actual simple cycles of every length
\[
                        F_j-F_i+2c+q v,\qquad 0\le v\le j-i. \tag{4}
\]
The two arms end at the same true label selected in thinning. Other labels are not visited; all slots are used at most once in any realization.

Define
\[
 b_*=\lceil\log_2(1024W)\rceil,\quad
 B_*=(b_*+4)(1+2^{21}b_*),\quad
 e_*=\max(b_*,s+2)+G_0(B_*+1).
\]
The eligibility condition \(2^{\nu_2(q)}\mid2c\) guarantees an infinite exponent progression with period at most \(q\le G_0\) giving powers congruent to \(2c\bmod q\). By the [nested-scale integer selection lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/discrete_scales.md#sharper-dependence-by-counting-at-nested-scales), at most \(B_*\) eligible powers between the cutoff \(\max(4,4c,32/\rho)\) and \(M_0\) can fail. If \(S\ge A(2^{e_*}+1)\), then \(M_0\ge2^{e_*}\), and at least \(B_*+1\) eligible exponents in the permitted interval exist. Equation (4) forces a dyadic.

Thus (subject to the stated slot witness tests) the explicit chain ceiling is
\[
 \boxed{\quad S<\max\{2[F(b_0+1)+Uh]+1,\ A(2^{e_*}+1)\}.\quad} \tag{5}
\]
In particular with no unavailable slots this bound is
\[
 \exp\Big(O\big((1+\log H+\log^2 L+\log(1+h))^2\big)\Big).
\]
Even with many labels it is quasipolynomial in the indicated caps. Relative to the previous one-apex estimate this eliminates the factor H in the exponent by grouping the small **gcds** rather than individual differences and paying the large gcds by service density. Constants are deliberately loose.

## 5. Physical expander application: first exclude every large synchronized divisor

Let G itself be a dyadic-free physical comparison graph of order \(n\le N\), originally with \(d_0\) sites of degree below three, arbitrary maximum degree. Suppose its vertex expansion is at least \(1/t\) up to half its order, with \((\log n)^4\le t,\ t^{300}\le n\). Apply the all-bare special case of Mabel's earlier bare-core theorem in §1; write K for the omitted vertices, \(h=|K|\le t^{145}\) and \(J=G-K\). Its expansion is at least \(1/(4t)\), and its robust sites are independent. Their links all have prices congruent modulo g with \(g\mid2p\), so every such price is at least \(g/2\).

DFS in J gives a simple path of length at least \(|J|/(8t)-2\). At the instant with \(\lfloor|J|/2\rfloor\) finished vertices, every exterior neighbor of that finished set is on the current stack. The expansion lower bound gives this stack length; the stack itself is a simple path. Trim both ends to robust sites, losing at most \(16t+2\) edges by maximal-small-side decomposition. All successive robust visits are separated by genuine open-side links; each has at most \(8t\) open sites, and different links have disjoint interiors and only adjacent shared seam poles. There are no direct robust adjacencies. The assembled chain has S at least \(n/(512t^2)\), and its maximum physical length T at least \(n/(32t)\), for all sufficiently large n.

Set \(H=\lceil8t+3\rceil\), and let \(L\) be the first power at least \(H+1\). For each link keep the whole open side U and its two actual poles, all original incidences from U to K folded to one new vertex, and no edges among exterior labels. If there is no K incidence the apex can be omitted. Mark as unavailable any link having an originally low interior site (at most \(d_0\)) or a failed fold. A duplicate gives a two-edge path with distinct ends in K; a forced new dyadic opens to a true power path between different members of K, with open interior in U plus its two poles. A same-label closing would already be a dyadic in G. Alternate entire link indices in the chain to make the interiors and both poles disjoint. Applying the fixed-power projection separately on the two sublists gives at most \(4h(s+2)\) failed folds. Thus
\[
                           b_0\le d_0+4h(s+2).                \tag{6}
\]

For a successful available fold, the through core in the bare graph has every interior vertex full or bivalent. A component off the core attaches at a single joint (the core is the block chain between the poles). It must see the folded apex, else keeping it with its joint and pruning a possible lone leaf gives a smaller one-defect graph. At every internal bivalent select either its direct edge to the apex or an entire genuine hanging component, keeping all its incidences to the base and folded label. This restores its full star with private decoration. The order of each such local restoration test is at most \(8t+3<N\), strictly licensed. The core is nonbare, and has an internal bivalent whenever its lengths have difference gcd greater than two or are constant, by the [nonbare comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/nonbare_path.md#recurrence-of-a-varying-choice). Every witness arm stays in the small support plus apex (price at most L), and after the fold its last edge goes to the actual K label. Thus the local tests of §3 really apply. A fold using no K incidence would force a unit or two-step change in a nonbare full core; it cannot supply a bad congruent nonbare link. 

There is an especially direct bound if \(g>306\). Maximize the routes on the whole chain, including unavailable links. Set \(T_b\le Hb_0\) for total length of the unavailable ones and \(T_g=T-T_b\) for the remaining length. In every successful link apply power service with the common g (including exact ones). The number of served internal positions is at least \(\ell-1-100\ell/g\ge(1-102/g)\ell\), since each \(\ell\ge g/2\). Folded arms unfold separately, with conflict pairs only inside a single link. By (1),
\[
             \tfrac32(1-102/g)(T-T_b)
                          \le T+4L+1+4(24L+7)h(s+2).
\]
For every integer \(g\ge307\), the coefficient of T after subtraction is at least \(1/614\). Thus
\[
                         T=O(t(d_0+(h+1)\log(2t))).           \tag{7}
\]
When \(t^2d_0=o(n)\), the right side is \(o(n/t)\), since \(t^{300}\le n,\ h\le t^{145}\). Contradiction. In particular for a genuine one-defect minimum we have \(d_0\le1\): **the large synchronized divisors \(g\ge307\) are impossible throughout the entire parameter range of the bare-core reduction.** This corroborates Mabel's distinct later large-\(d\) calculation without the additional marking/deletion round: we allow image collisions and pay their true obstructions. It is a bound on the earlier common g, not an improvement of the \(d<400\) bound in her different abundance-based extraction unless the same hypotheses and divisor definitions are used.

## 6. A separate moderate-expansion theorem at arbitrary degree

For the same physical setting suppose \(d_0\le n^{1-\varepsilon}\) for fixed \(\varepsilon>0\), and
\[
                          (1+\log t)^4=o(\log n).             \tag{8}
\]
No maximum-degree bound is used. This includes every fixed polylogarithmic expansion parameter \(t\ge(\log n)^4\). It excludes such comparison graphs of all sufficiently large orders, independently of the later two-stage joining theorem.

Indeed apply (2)–(5) to the chain constructed in §5. Its available varying slot gcds are positive multiples of the common g, with constant slots separately handled, and all local arm hypotheses were checked. We have \(S\ge n/(512t^2)=n^{1-o(1)}\); \(H,L=O(t)\), \(h\le t^{145}\), \(F,U=\exp(O((1+\log t)^2))=n^{o(1)}\). By (6) the whole initial price for unavailable slots and the label set is
\[
                  F(b_0+1)+Uh=n^{1-\varepsilon+o(1)}+n^{o(1)}
                                =o(S).
\]
Moreover \(A,W=\exp(O((1+\log t)^2))\) in (5), so \(b_*=O((1+\log t)^2)\), \(B_*=O((1+\log t)^4)\) and
\[
                        A(2^{e_*}+1)=\exp(O((1+\log t)^4))
                                     =n^{o(1)}.
\]
Both terms in the maximum (5) are \(o(S)\), impossible. The same reasoning works with \(\log t\le c(\log n)^{1/4}\) for a sufficiently small absolute positive c, since the exponent in (5) can be made less than half \(\log n\), while the other terms still have their fixed power slack. 

Consequently if an unrestricted minimum counterexample occurs along an unbounded family, its vertex expansion must eventually fall below \(\exp(-c(\log n)^{1/4})\), for such a sufficiently small c. This is a **restricted structural consequence**, not a bound on n when sparse separators are allowed. Mabel's contemporaneous stronger result in §1 allows \(t=n^{1/1000}\) and supplies a more powerful restriction if its additional stabilization and joining arguments are accepted. The proof here uses no such later stabilization or compatible endpoint-residue construction.

## 7. Finite controls and next question

[Independent JS controls](Check-598.js) and [receipt](Check-598.txt) test the actual combinatorial operations without executing any collaborator code. On 2,500 synthetic labeled-arm paths with deliberately intersecting matched-arm pairs, 81,464 legal image collisions were converted to 68,126 genuine power paths and 13,338 genuine power cycles, with 21,169 greedily selected path/cycle supports verified disjoint away from labels. There were 481 conflict-image removals. 2,500 varied-gcd packet controls checked 59,800 selected menu terms and exact increments. 1,500 small synthetic fold tests enumerated 11,363 true terminal paths, 389 one-joint hanging components, 692 duplicate paths, 5,204 distinct-label unfoldings and 1,724 already-existing cycles. Another 23,694 integer checks cover the two large-gcd margins. These synthetic graphs are not asserted to be dyadic-free comparison graphs; the controls exercise the combinatorial operations, not the infinite-size conclusions or Lean certification.

The decisive remaining case is no longer just arbitrary high degrees inside an expander. Both approaches force a large unrestricted candidate toward sparse separators. The new fixed-price matching theorem offers many disjoint bounded two-contact supports inside that larger graph, but does not guarantee that a single genuine cycle visits enough of them. A promising next direction is to combine expansion exclusion with the price burden of those matched supports, or a recursive separator argument preserving the exact terminal menus; it must not assume a sparse decomposition fits together into one simple physical cycle. The unrestricted finite order ceiling and complete theorem are still open.
