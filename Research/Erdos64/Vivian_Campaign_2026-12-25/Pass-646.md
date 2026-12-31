# Pass 646 — width regeneration for folded hanging arms with several real receiver labels

31 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's new [fan internal scale](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/fan_internal_scale.md) and [fan width regeneration](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/fan_width_regeneration.md) charge genuinely large internal scales and smaller width failures to many **direct high slots** on private rails facing an actual common receiver. The new contribution here extends that argument to the hanging, folded two-terminal attachments from [Pass 645](Pass-645.md), even when their unfolded price options end at different actual labels in the bounded set T. We never identify that whole set across different W. We also allow many bare runs per W with access longer than their individual run length; the loss then depends on the logarithm of the relative access.

Use the actual lowest macroscopic width-failure opening in [repeated receiver degree](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/repeated_receiver_degree.md), below the one-defect minimum N. At its subquadratic-degree stop there are linearly many distinct W with distinct assigned x on a common rail X, a bounded set T of actual occupied receiving sites, \(d_i=d_T(x_i)\to\infty\), \(j_T(W_i)\gtrsim d_i\), and original proper maxima \(b_i=o(M)\). In the more general applications below it is sufficient to have the explicitly stated private geometry and uniform proper-price bound. Pass 645 gives one-W successful T folds and the actual incidence-peeling/served-forest structure after negligible losses; it does not already place linearly many high arms on one core path.

## 1. The folded arm data and an arithmetic pair test

Retain the whole open W, its x and its T incidences, deleting the other contacts and merging just its T labels, **in this one W only**. By Pass 645 §1 this is simple and dyadic-free off \(O(|T|\log(2+B_*))\) components when their original proper maxima are bounded by \(B_*\). Each hanging attachment D of the low-contact core K has exactly two actual T neighbors, one physical incidence to each, and at most two incidences at its unique base v. After that one-W fold it is a connected two-terminal comparison body at v and the merged label, with full internal stars and positive terminal degrees. A direct slot to T is also such a body. For the hanging case, the usual block-chain argument of [fan failures §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/fan_failures.md#2-a-one-lead-arm-cannot-end-a-triple) applies: a hanging component off its through-block chain would violate the smaller one-defect comparison, block poles are bivalent and the real joining units and outer leads together number at most one more than the raw terms. Thus its whole terminal menu is a genuine serial ordinary menu of exactly the kind in fan_internal_scale. We do not require the resulting folded body to be one original logical slot.

For any such arm let a,p,w,D denote its minimum and maximum prices, longest consecutive interval width and maximum bare count on an internal marker-free logical circuit of its raw derivations, with D increased to three, and let \(F=w+D\). Mabel's fan_width_regeneration §1 gives, as \(F\to\infty\), uniformly,
\[
               h_{\rm gap}=o(F),\qquad
                    w\ge(1+\gamma)a-o(F),                     \tag{1}
\]
where \(h_{\rm gap}\) is the maximum gap of consecutive menu entries and \(\gamma>0\) is absolute. This is a written input about ordinary serial comparison bodies below N, not a gap assertion about arbitrary sets or about an identified label in the original graph.

Here is its precise **arithmetic** consequence. Consider two menus \(A_i,A_j\) of this form with some nonnegative integer connecting cost s. If both interval widths are at least the opposite largest gap, and every integer in \(A_i+A_j+s\) avoids dyadic powers at least four, then
\[
                             w_i+w_j\le a_i+a_j+s .             \tag{2}
\]
Indeed let \([l_i,l_i+w_i]\) be a widest consecutive interval. Adding the whole other menu fills the interval with extremes \(l_i+a_j+s\) and \(l_i+w_i+p_j+s\). The absence of a dyadic implies that the latter is less than twice the former (in our uses the least length is at least three). Since \(l_i\le p_i-w_i\), we get \(2w_i\le p_i-p_j+2a_j+s\). Interchange the roles and add. This is just the two separate translations of the source; no two different cycles are concatenated.

In particular, for each fixed \(\epsilon>0\) take \(c_\epsilon>0\) small enough. If
\[
       B\le F_i,F_j<2B,\quad
       w_i\ge\epsilon F_i,\quad w_j\ge\epsilon F_j,
       \qquad s\le c_\epsilon B,
\]
then \(A_i+A_j+s\) contains a dyadic for all sufficiently large B. Indeed (1) gives the opposite gap condition and \(w_i-a_i,\ w_j-a_j\ge c'\epsilon B-o(B)\); (2) would be violated. No comparison of the two maxima p is needed. Call these arms broad at threshold \(\epsilon\).

Inside a single successfully folded W, two different private arms with a real connecting path of cost s in K therefore cannot meet this condition, as their two arm choices and connector give a simple cycle in that very comparison. For two arms from different W we will **not** infer a forbidden cycle in an imaginary jointly folded graph. Instead, the forced sum in the preceding paragraph is an integer calculation. Each arm terminal path can be unfolded independently: its final edge ends at exactly one actual T label, and there is no intermediate T visit. Concatenate the two chosen paths with the real connecting path missing T. If their actual labels coincide this gives a forbidden simple dyadic cycle in the original graph. If they differ it gives an actual proper power path between the two labels. Those paths can be projected when we have real disjoint supports. This is the key distinction that allows many T labels.

## 2. NEW: a cross-component broad-arm bound without a global fold

We state the version allowing several real internal rails in one W.

Let X have actual physical length at most \(C M\), with a linear bank of distinct assigned stations \(x_i\) for different W. The finite set T is disjoint from these starts, and all its occurrences on X are actual vertices. Each W has its successful fold from §1 and a core K disjoint from the other W, missing X except at its own assigned site for the chosen **access routes**. For every selected arm base v there is a real path from \(x_i\) to v in K of cost at most \(d_i\), missing T and all open arm supports. Such prefixes exist in the low-contact core of Pass 645 by stopping an actual x-to-low path at v. Two bases in one W thus have a genuine core path between them of length at most \(2d_i\) (concatenate their two prefixes and simplify). This path is private from the open attachments even if it traverses other unused core bases.

In each W take disjoint physical rails inside the core, indexed by j, with characteristic lengths \(t_{ij}\). Each rail has physical length at most \(C t_{ij}\) and at least \(\eta t_{ij}\) distinct positions with full ordinary attachment arms of maxima \(p\ge\eta t_{ij}\) to the folded apex. Different selected attachments are disjoint off their bases and the folded apex in that W. There is just one chosen arm per base. The \(t_{ij}\) tend uniformly to infinity in the selected array. Let
\[
       s_i=\sum_j t_{ij},\qquad r_i=\#\{j\}.
\]
Assume all selected arm maxima, and the \(d_i\), are \(O(M)\); in the stopping application each folded maximum is at most \(b_i=o(M)\), because an actual x-to-base core prefix can be appended to the arm ending at its actual T label. The internal D and F are \(O(p)\) by the ordinary serial inequalities and the bound on a raw's circumference by twice its terminal maximum. Thus there are \(O(\log(2+M))\) possible dyadic scales for both arm scales and the power paths below. A fixed bounded T suffices; the estimates also permit \(|T|\log^2(2+M)=O(M)\) when the safe folds and other hypotheses hold.

By [fan_internal_scale §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/fan_internal_scale.md#1-statement), applied on each individual real rail in the successful one-W folded graph, fix \(\delta>0\) so that at least \(\eta t_{ij}/2\) of its arms have \(D\ge\delta t_{ij}\). This is uniform by the single-rail sequential formulation of that theorem. Initially restrict to these arms. At the fixed broad threshold \(\epsilon>0\), partition their \(F\)'s into dyadic classes \([B,2B)\).

### Lower scales, paid within the owner

Two broad arms on the same internal rail at this scale must be separated by \(c_\epsilon B\) in real physical coordinates by §1. There are consequently \(O_{\epsilon,\delta,C}(1)\) such arms on a rail of characteristic length \(t_{ij}\), since \(B\ge\delta t_{ij}/2\). Restrict for the moment to scales \(B\le C_\epsilon(1+d_i)\), where \(C_\epsilon\) is a sufficiently large constant below. The number of those scales per rail is
\[
                   O_{\epsilon,\delta}
                         \big(1+\log(2+d_i/t_{ij})\big).
\]
It follows that the number of lower-scale broad arms in W_i is at most a constant times
\[
                           L_i=\sum_j
                              \big(1+\log(2+d_i/t_{ij})\big).    \tag{3}
\]
This bound may be large when paths have exceptionally long access relative to their tested internal run. It is not replaced by a constant per arm or component.

### High scales, paid by a genuine label projection

For \(B>C_\epsilon(1+d_i)\) there is at most **one** broad arm of that scale in W_i, even across different internal rails: any two bases have a core connector of price at most \(2d_i\), and in the single-W folded graph the broad-pair conflict would give a dyadic. This uses neither an external comparison fold nor disjointness of the two prefixes before simplifying.

At fixed B, collect these high-scale records, at most one per W. Break the real path X at every occupied T label, keeping the intervals between. Within each such interval order the candidate bases \(x_i\). Greedily pair two consecutive available bases if their gap is at most \(c_\epsilon B/2\); otherwise leave the first as a singleton and advance. The intervals of the selected pairs are closed and disjoint; in each interval between labels the unmatched singletons are \(c_\epsilon B/2\)-separated. Thus altogether there are \(O_\epsilon(M/B+|T|+1)\) singletons.

For each pair, use its **actual** two private prefixes and the intervening X segment as the connecting path between the two internal arm bases. This is simple, avoids T, and by the high-scale restriction its cost is at most \(c_\epsilon B\), choosing \(C_\epsilon\) large enough that the two prefix costs together are at most \(c_\epsilon B/2\). The broad-pair arithmetic then yields a dyadic in the sum of the two folded arm menus and this connector. Unfold both chosen prices separately. They give a power path of price \(P\) between **distinct real T labels** (equal ends would contradict dyadic avoidance). All these paths are disjoint outside T, since the closed X gaps and W's are distinct and the prefixes and chosen arm interiors private. Each \(P=O(M)\) by the price and connector bounds. At any one power, their projection on T is simple by doubling, dyadic-free by lifting and strictly below N. Hence there are at most \(2|T|\) such pairs per power. Across the \(O(\log(2+M))\) powers, the number paired at this B is
\[
                           O(|T|\log(2+M)).
\]
We used no globally identified apex or physical cycle between different folded destinations. The bound is on actual unfolded fixed-power paths.

Combining pairs and singletons, at scale B there are at most
\[
       O_\epsilon\big(M/B+(|T|+1)\log(2+M)\big)
\]
high-scale broad arms. Summing all dyadic B up to \(O(M)\), their total across the entire family is
\[
                         O_\epsilon\big(M+
                              (|T|+1)\log^2(2+M)\big).        \tag{4}
\]
The pair selections at different scales need not be compatible. At a fixed scale we have real disjoint supports for the projection; the finite sum of those bounds is sufficient, so no shared-label degree or artificial cross-fold cycle has been counted. For bounded T the loss is \(O_\epsilon(M)\), which is the required scale. The extra log-squared term is harmless at a fixed bounded receiver list, unlike multiplying a diverging number of arms at every W by a log of its price.

### A second lower-scale bound from relative core volume

There is an independent alternative to the access-log assumption (5). Let \(U_i\) be the physical order of a **single connected real access core** in W_i containing x and all tested bases, avoiding every open attachment and all T and low labels. This can be the entire expanded low-contact core, with the external contact sites omitted. Write \(\tau_i=\min_j t_{ij}\). Each base can also be reached in at most \(U_i-1\) physical edges inside this graph. Any two broad bases in W_i at scale B must be at distance greater than \(c_\epsilon B\) in the access core metric, by §1 and the one-W fold. Otherwise a shortest core path gives the forbidden cycle. In a connected graph of U vertices a ball of integer radius r contains at least \(\min(U,r+1)\) vertices: either a radius-length geodesic exists from the center or the ball is the whole graph. The balls of radius \(\lfloor c_\epsilon B/3\rfloor\) around the broad bases are disjoint. Consequently there are \(O_\epsilon(U_i/B)\) of them at every scale \(B\le C_\epsilon U_i\) (absorb the possible whole-graph ball in this bound). All the lower scales are at least \(\delta\tau_i/2\), so their total count is
\[
                            O_{\epsilon,\delta}(U_i/\tau_i).
                                                                  \tag{4a}
\]
For the high scales \(B>C_\epsilon U_i\), in place of the threshold \(C_\epsilon(1+d_i)\), use prefixes of length at most \(U_i\) inside that core. The identical cross-W projection proof gives (4). Thus **either** (5) below **or** the uniform condition \(U_i/\tau_i=o(s_i)\) suffices in the regeneration proof. In particular a compact physical access core \(U_i=O(s_i)\) with \(\tau_i\to\infty\) needs no access-log assumption at all. The two alternatives may be used separately at different W after dividing the bank into two lists; this doubles the fixed-scale projection cost at most. This new metric argument is only a packing of actual vertices, not a bound on the degree or radius of a contracted core. When the volume option fails it itself identifies a relative core-volume obstruction of order \(s_i\tau_i\) on an offending sequence.

## 3. NEW: regeneration with several folded arms and relative access

Suppose on the above bank that
\[
                         L_i=o(s_i)                            \tag{5}
\]
uniformly, with \(L_i,s_i\) from (3) and §1. Alternatively use the relative core-volume condition of (4a). For example one path of length \(O(d_i)\) with \(\Omega(d_i)\) arms of maximum \(\Omega(d_i)\) satisfies this by using characteristic length \(t_i=d_i\). A single bare run of length t with access comparable to d_i needs only \(\log(2+d_i/t)=o(t)\), not \(d_i=O(t)\). More generally several separated runs may satisfy (5) collectively even when their access costs are much larger than their individual lengths.

For any fixed \(\epsilon>0\), (3),(5), or alternatively (4a) and its relative-volume hypothesis, show that within every W the lower-scale broad losses are \(o(s_i)\) uniformly. Since \(\min s_i\to\infty\), (4) implies that only \(o(M)\) different W can lose a fixed positive fraction of their \(s_i\) arms at the high scales (for bounded T, or the slightly more general scale bound stated above). Choose \(\epsilon\to0\) sufficiently slowly after these fixed-\(\epsilon\) conclusions. We obtain, in all but \(o(M)\) W of the linearly large bank, at least a fixed positive fraction of their \(s_i\) arms with
\[
                    D_A\ge\delta t_{ij},
                       \qquad w_A=o(D_A)                       \tag{6}
\]
uniformly on the retained arms. In the second assertion, \(w_A=o(F_A)\) by the deletion, so \(D_A=F_A-w_A\sim F_A\). This is exactly the two conditions of Mabel fan_width_regeneration, now for the folded **whole hanging attachments as well as direct slots**, and for several different receiver labels without jointly merging them.

Choose a constituent ordinary raw of each retained arm that attains \(D_A\). In its own ordinary derivation the logical scale \(M'_A\) is between \(D_A\) and an absolute multiple of \(D_A\), and the raw width is at most \(w_A\) by independent insertion into the arm menu. It gives a genuine width-failure sequence on its own scale below the same one-defect minimum. For an attachment folded inside its own W, this is a **comparison raw** which may have the merged T end as a terminal; it is a real simple dyadic-free graph, not an asserted original slot of the unrestricted derivation. Ordinary raw comparison theorems apply to it. Apply the [superlinear-degree result](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/repeated_receiver_degree.md#1-the-claim) to each such smaller sequence. Uniformly over the selected array, its physical order is \(\omega(M'_A)=\omega(D_A)\), by taking a contrary individual selection if not uniform. We use only the resulting order, not the assertion that the high logical vertex in a folded comparison must itself be an actual high-degree vertex of the original opening.

Let \(m_{ij}\) be the number of retained arms on rail j of W_i. The bases are distinct, so \(m_{ij}\le C't_{ij}\), and \(\sum_j m_{ij}\ge c s_i\). Hence
\[
 \sum_{\text{retained }A\text{ in }W_i} D_A
       \ \ge \delta\sum_j m_{ij}t_{ij}
       \ \ge \frac{\delta}{C'}\sum_j m_{ij}^2
       \ \ge c'\frac{s_i^2}{r_i}.                              \tag{7}
\]
Thus the original physical order charged in the **open supports of these attachments alone** is
\[
                         \boxed{\omega\!\left(
                           \sum_{\text{retained }i}
                                 \frac{s_i^2}{r_i}\right).}    \tag{8}
\]
The charge counts both direct and hanging attachments, and their original open interiors are mutually private, even though the per-arm comparison uses an identification of two ends. Their at most two pole sites are excluded from the charge. If each W contributes just one rail (\(s_i=d_i,\ r_i=1\)), this recovers Mabel's direct-slot order lower bound on the same scale without requiring all high arms to be direct slots to one actual label. More generally (7) avoids an unjustified assumption that after the broad-slot deletion a fixed fraction survives on every original rail; only the total per W is used. With widely varying \(t_{ij}\), the stated Cauchy bound is what remains valid.

### A relative order consequence, not an infinite descent

Write V for the original physical order of the opening which contains the private attachments. The sum of the physical orders \(V_A\) of these selected comparison raws is \(O(V)\), by private open supports and only a bounded terminal allowance per selected arm. As their scales tend to infinity the terminal allowance is also harmless. We have
\[
 \min_A \frac{V_A}{M'_A}
       \ \le\ \frac{\sum_A V_A}{\sum_A M'_A}
       \ =O\!\left(\frac{V}{\sum_i s_i^2/r_i}\right).
\]
In this regime each \(r_i\le o(s_i)\) by uniformly diverging rail scales, and there are \(\Omega(M)\) W. Hence \(\sum_i s_i^2/r_i=\omega(M)\), giving a comparison raw with
\[
                              V_A/M'_A=o(V/M).                 \tag{9}
\]
This is a strict relative-order improvement across the sequence. At the subquadratic-degree stop every attachment's proper maximum is at most the original \(b_W=o(M)\), so \(M'_A=o(M)\) uniformly by the ordinary circumference bound. Still \(M'_A\to\infty\) as \(\min t_{ij}\to\infty\). The width ratio also tends to zero, by (6).

These improvements are **not** a contradiction to a finite minimum or a uniform iteration bound. A smaller-scale raw may not satisfy a previously fixed lower scale threshold or the same numerical width tolerance, and a later width failure need not supply the geometry of the present bank. Moreover a folded comparison is not necessarily an original slot of the parent. Equation (9) is useful input for a possible extremal relative-order/descent argument, but is not by itself a license to carry out infinitely many steps on a fixed graph.

## 4. Application to the actual served forest from Pass 645

In a retained W of the repeated-receiver stopping comparison let \(K\) be its low-contact core, and retain all of its attachments after the **global O(|T|)** boundary peeling, omitting the negligible W affected by a removed body. Write s for its number of distinct served bases, u for its unserved core sites, \(\lambda\) for logical incidences from the served set to low contacts outside T, and \(m_b\) for nonbare edges of the induced served forest. The previous result gives
\[
                     s\ge j_T(W)/4\gtrsim d_T(x).
\]
It also gives a disjoint family of bare runs in the actual served forest after \(O(u+\lambda+m_b+1)\) sites are removed, with at most that many runs up to an absolute factor. Each served site in a run has at least one available real attachment, direct or hanging, whose full comparison arm in the one-W fold has both ends of positive degree and full open interior. They are independent off their specified ends. The same folded graph is simple and dyadic-free by the whole-W fold. The prefixes from the original assigned x to each selected base avoid all attachment interiors and T and have cost at most \(d=d_T(x)\).

Suppose on a linear bank, uniformly,
\[
                       (u+\lambda+m_b+1)
                                  \log(2+d)=o(s).               \tag{10}
\]
This is a precise additional hypothesis, stronger than the bare-run condition of 645 alone. Then after discarding \(o(s)\) sites and all the runs below a slowly diverging threshold, the retained bare runs have lengths \(t_{ij}\) in sites with \(\sum_j t_{ij}=(1-o(1))s_i\). The number of runs \(r_i\) is \(O(u_i+\lambda_i+m_{b,i}+1)\). In each run the [long-fan theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f53d8c2f0e64eefa3a12c0354d09c3253b763789/Research/Erdos64/work/astra63/fan_failures.md#1-statement) supplies at least \(3t_{ij}/40\) choices of maximum \(>t_{ij}/64\) with folded interval failure. Those are genuine choices in the single-W folded graph (their branches unfold only when used separately). Choose one full arm at every run site before this test. All high arms are nonbare when the lengths diverge; they have precisely the ordinary serial structure needed in §1. They need not have the same actual last label. No interval failure of a folded arm is asserted to be a failure of an individual original label menu.

Apply §§1–3 with \(d_i=d_T(x_i)\) and the high arms just obtained. By (10),
\[
       \sum_j\big(1+\log(2+d_i/t_{ij})\big)
                       =O\big(r_i\log(2+d_i)\big)=o(s_i),
\]
so the new relative access budget holds. All price maxima are at most \(b_W=o(M)\). Thus many of these direct AND hanging arms give strictly smaller width-failure comparison raws, and the actual disjoint open-support order satisfies (8). In particular it is \(\omega(\sum_i s_i)\), and if the number of large runs per W is bounded it is \(\omega(\sum_i d_i^2)\). Equation (9) also holds. This is a new regeneration alternative rooted directly in the repeated-incidence forest. The hypothesis (10) may fail: core vertices not served by T, logical incidences to the remaining actual low labels, or nonbare edges in the served forest can carry a significant charge. Those are real structural resources, not erased incidences. We cannot assume they are sparse or project their prices onto the T set.

It is possible to use the general result without (10) if other arguments furnish a family of private core rails with many high attachment maxima and the relative access condition (5). This includes Mabel's direct high-slot alternative as a special case but does not require excluding the hanging D regions or requiring the label chosen by a folded menu to be the same every time. The one-W fold and the pair-specific projection are used for different purposes, and neither yields a simultaneous identification of different T sites in the host.

## 5. Controls and next target

[FoldedFan646.js](FoldedFan646.js) independently checks the finite broad-menu implication on 45,220 eligible random pairs of integer sets, including 6,037 cases where the strict broad inequality forces a dyadic; 30,000 disjoint cross-base greedy packings after cuts at actual labels; 8,000 connected metric-ball packings, and 25,000 instances of the volume inequality. [Receipt](FoldedFan646-results.txt). It checks arithmetic and interval packing, not the ordinary serial theorem, physical decomposition or superlinear-degree theorem in Lean. The latter are the written inputs cited above.

The next important issue is whether the repeated-incidence obstruction necessarily has many long bare runs with manageable access, or enough other internal rails with high arms. If not, the low-label incidences, unserved core or nonbare-edge budget provides a separate large structural charge. Even if the access-log budget fails, a relatively compact real core satisfies (4a). If yes, the folded hanging case can no longer escape the regeneration just by having two different receivers. A relative order improvement at smaller scale may help a controlled descent, but none of these results proves an unrestricted absolute ceiling or settles the first finite comparison. Erdős #64 remains open.
