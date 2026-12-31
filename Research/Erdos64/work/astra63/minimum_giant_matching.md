# Simultaneous large returns across an entire minimizing tree

31 December 2026 UTC. In the setting of [all minimum pressure](all_minimum_pressure.md), suppose X also has a true closing path at its poles of price \(o(H)\), private off them. We use the physical geodesic through X and all of its actual minimizing templates simultaneously. The count below is at the scale \(p/H=o(d)\), without a power of that ratio or its logarithm.

## 1. Statement

Let P be the original minimum physical path in X, of length d. For a rigid node v of the minimizing tree, its immediate template \(P_v\) is the logical path through its opening chosen by P. A return at v is a proper logical \(P_v\)-ear internally off \(P_v\), not using any of its steps or the incoming marker. Its different true costs use whole slots. Different returns at a node are disjoint, including both tips. Require also that the tips of all returns, across all nodes, are distinct original physical sites of P.

Fix \(\kappa>0\). For a selected return let q be its true maximum. Require \(q\ge H\), at least \(\kappa q\) true prices, a unit change in the menu, and
\[
                         q-2\min A\ge \kappa q                 \tag{1}
\]
for the true price set A. Then the number of returns is
\[
                       O_\kappa(p/H)+o(d)=o(d).
\]
In fact on the \(O(p/H)\) significant rigid occurrences of [minimum pressure §3](all_minimum_pressure.md#3-a-linear-number-of-nonplain-small-moves-is-impossible) the count is \(O_\kappa(p/H)\). The additional \(o(d)\) exception when using all rigid occurrences is at most one return per remaining rigid node. The hypotheses of the price test do not require one dominant slot. For example (1) and the other two menu conditions hold for all sufficiently large returns with minimum at most \(q/3\): the bare count is at most that minimum, and nonbare slot cardinality excesses add, with a unit step from any one nonbare slot.

The conclusion remains valid for selected **sublists of options** on these very same returns if q is the largest listed option and all three hypotheses refer to the listed prices. Only single-passage availability and independent choice on disjoint returns are used.

## 2. Paying a monotone list

At a fixed dyadic scale \(D\le q<2D\), we have \(D>H/2\). Two observations apply even to returns from different nodes.

* All open supports miss P. At one node this follows by projection to an ear and by slot privacy. At an ancestor an ear open support avoids every selected slot and meets a selected child's expansion only possibly at contacts on P. Disjoint branches of the tree likewise have disjoint interiors. Thus the open supports stay private across the whole tree. In particular the returns can all be installed on disjoint P spans, even across levels.
* Only \(O_\kappa(1)\) returns can have disjoint spans. Otherwise install as many such returns as desired on P and close X with its specified exterior. The sum of the selected menus supplies an interval losing \(O_\kappa(D)\) on either end by [uneven addition](uneven_sumsets.md#an-uneven-sumset-test). The summed widths and excess cardinalities are comparable to the selected count times D, and the gcd of differences is one for each. By (1), for sufficiently many such returns the interval has positive excess after adding the remaining P cost and the closure, both \(o(H)\). This forces a genuine dyadic.

Thus all these spans can be stabbed by \(O_\kappa(1)\) points. We can use interior points of physical P edges: for intervals sharing a point, their intersection has positive length by the distinctness of all endpoints. Place a point just before the earliest right endpoint and remove all covered intervals, then repeat.

At one point no arbitrarily long list in order
\[
                 x_1<\cdots<x_m<z_1<\cdots<z_m
\]
is possible, where the return at \(x_i\) ends at \(z_i\). For even m, follow P from \(z_1\) to \(z_2\), take return 2 backwards, then P from \(x_2\) to \(x_3\), return 3 forwards, and so on through return m ending back at \(x_m\). Complete with \(P[x_m,z_1]\). This is one actual simple cycle with \(m-1\) disjoint uses. Its extra cost is at most d. The same interval contradiction applies. One may drop a last member for odd m. Consequently at the stabbing point all assigned returns can be partitioned into a bounded number of strictly **nested** lists by their increasing-subsequence rank.

At a single owner, any nested sublist there fits on one **arbitrary** simple logical path of its own opening. Alternate the returns, going forward on the ordered earlier tips and backward on the ordered later tips between consecutive uses. No claim is made here that a P-end passage could use the same list. The price of this simple path at true maxima is at least the sum of the selected q's since all its nonrail passages are private in that opening.

## 3. An arbitrary-path bill outside a specified live child

At one rigid owner v let e be its incoming marker and g a slot carrying a chosen large child w. Let t be the largest linkage total outside e,g, or equivalently the largest price outside the whole slot on terminal paths through g. Then
\[
                         t\le p_v-p_w .
\]
There is a true closing path for e of price at most \(d+\ell\), where \(\ell=o(H)\) is the price of the exterior of X. Use the parts of the original minimizing template outside v and that exterior. This closure is private off the poles of v, even at a join by identification. There is a true through choice inside g costing at most d.

Suppose first there is no third edge h making a three-edge cut in R with e,g. This includes no common-end case, since the ends of e are trivalent. All remaining edges are compatible individually on a circuit with e,g by [the three-edge criterion](two_track_circumference.md#the-three-edge-use). Remove both marks, retaining all other whole slots at their actual supports. The resulting connected physical graph F has at most four possible low sites, and its physical circumference is at most \(7t\) by [the two-track circuit bound](two_track_circumference.md#physical-consequence). This includes cycles internal to a slot.

For either removed edge f write \(b_f\) for the maximum in F between its endpoints. Apply [linear omission](linear_omission.md#1-statement) to F at this pair. It supplies a price interval of excess at least \(c b_f-C(t+1)\). For g close that interval by the actual g minimum. For e close it by the true ancestor exterior just specified. In each case the extra price is at most \(d+\ell\). Any sufficiently positive excess would force a dyadic. These closures are genuine even when an exterior has unit length: the physical graph is simple and the retained routes do not use that edge. Hence
\[
                       b_e+b_g=O(t+d+\ell+1).                  \tag{2}
\]

Give e and g zero weight for counting, and every other logical edge its true slot maximum. Every simple cycle avoiding both has weight at most \(7t\), one through both has weight at most t, and one through just one of them is covered by (2). The [ten-cycle path cover](unrestricted_paths.md#2-arbitrary-paths) in the actual simple 3-connected R gives the same \(O(t+d+\ell+1)\) bound on **any** simple path with these weights. A return avoids g since g is used by the selected immediate template. Thus in any owner contributing a listed return of price at least \(H\), the term \(d+\ell+1=o(H)\) is absorbed, and the bound for the nested list in §2 is \(O(p_v-p_w)\).

If h exists instead, no comparable arbitrary-path claim is needed for returns straddling g. The two shores are separated after deletion of e,g,h, by [the cut-shore argument](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). The selected path with e restored is a cycle using e and g, hence not h. Its two portions upon removing e and g lie on opposite shores. Any proper return with tips on these opposite portions must therefore use h. In a disjoint list there can be at most one such return at this owner, even if a shore is just a singleton.

Without using a chosen g there is always the weaker bound \(O(p_v)\) for arbitrary paths in the opening. This follows by the same path cover with only e of weight zero, since marker-free lifted cycles have cost at most \(2p_v\) by terminal approaches in the raw and e cycles cost at most \(p_v\) off e.

## 4. Along the owners of a single stabbing point

For each v with a large child choose \(w=w(v)\) of greatest maximum among the large children of the selected template. Count as exceptional at v, when the incompatible h exists, the at most one selected return with tips straddling g. Over all scales and points this costs at most one per rigid owner. There are \(o(d)\) such owners by [minimum pressure §3](all_minimum_pressure.md#3-a-linear-number-of-nonplain-small-moves-is-impossible), and \(O(p/H)\) in the smaller list asserted in §1.

Fix a stabbing point, at one scale D. Every contributing owner contains the stabbed **edge** on its chosen P portion, so all lie on one chain. For the owners at which the point is in the actual P portion of \(w(v)\), every remaining ear straddling the point must straddle the slot g of that child. Indeed its ends are logical sites of v and cannot be in g's open part. There is no surviving such ear in the incompatible case. In the other case charge the bounded number of nested lists by (2) and the path cover of §3, for
\[
            O_\kappa\big((p_v-p_{w(v)})/D\big)
\]
returns there. These differences telescope along the owner chain, contributing \(O_\kappa(p/D)\) in all.

At an owner where the point is **not** in that child's chosen P portion, use the unconditional \(O(p_v)\) path bound in §3. There is either no subsequent owner containing the point or that next owner lies in a different large child. In the latter case the next owner maximum is at most \(p_v/2\), since the two children can both be used at their maxima on the chosen template and the preferred one is no smaller. Include the terminal case, in particular a node with no large child, in this second calculation. The corresponding \(p_v\)'s therefore sum to at most \(2p\), again costing \(O_\kappa(p/D)\).

Sum over the bounded number of points and over all dyadic \(D>H/2\). This gives \(O_\kappa(p/H)\) nonexceptional returns, as claimed. The use of a point on an edge avoids any double accounting at shared raw vertices of a serial chain.

## 5. What this cuts

At any one of these rigid owners call a slot very large if its maximum is at least H. A proper ear through it with true minimum at most one third of its maximum automatically satisfies (1) and the cardinality and unit conditions. In particular the result applies to disjoint marked proper returns of such low relative minimum. Without this condition the maximum being large alone does not permit the interval argument. Nor is this a transversal bound on arbitrary arms to the same label. The limit \(p/H=o(d)\) applies only at the outer root, and no bound on its ratio inside every child has been used.

## 6. All short logical encounters and their cut

Here are two useful extensions. First (1) is automatic, with an absolute positive coefficient, for a whole logical return of \(o(H)\) steps and maximum \(q\ge H\), **without any bound on its minimum**. Indeed on each nonbare slot its raw maxima \(p_j\) and minima \(a_j\) obey
\[
        \sum_j(p_j-2a_j)\ge2k+\gamma\sum_j p_j
\]
for k raw terms by [the two-unit margin](bare_count_prices.md#1-statement-and-charging-convention). Inside that slot at most \(k+1\le2k\) actual units occur. Its charged difference is therefore at least a fixed positive fraction of its entire maximum, using \(p_j\ge1\). The bare steps on the return cost \(o(H)\). Cardinality and a unit change follow by independent use of nonbare slots. More generally the same hypotheses follow when the count of bare units is at most a sufficiently small fixed fraction of q.

Second, fix any B. A matching as in §1 consisting entirely of returns of at most B logical steps and at least one nonbare slot each has size \(o(d)\), **at arbitrary maximum prices**. This also holds if returns at different owners are allowed to share P tips, by the terminal omission below. The high returns are already paid by the preceding paragraph. We verify the remaining prices.

Every selected return of maximum \(q\le H\) has a unit change and an excess cardinality bounded below by a fixed positive fraction of q depending on B. If q tends to infinity it also has that many prices in either parity, by [linear raw parity](linear_raw_parity.md) and the unit-reservation argument. If \(q\ge cH\) for a fixed \(c>0\), in fact \(\Omega(H)\) prices of either parity are present below \(3H/4\). Indeed if a constituent raw has maximum \(\Omega(H)\), first fix everything else at minimum and use [fixed-fraction parity](fixed_fraction_parity.md) at fraction \(1/8\) on that raw. The remaining minima cost at most \(H/2+O(B)\) by the preceding margin. If all constituent maxima are \(o(H)\), keep terms of total maximum first reaching \(cH/16\), decreasing c to at most one, and minimize the rest. The resulting costs are below \(3H/4\) and the selected terms pay either parity. Each option closes to an actual X traversal by the unused P portions of cost at most d. Therefore (1) of [minimum pressure](all_minimum_pressure.md#1-regime-and-pressure-at-small-prices) gives a contradiction. Likewise any \(q=o(H)\) but \(q\gtrsim d\) contradicts that bound at \(q+d\) by the full parity count. Thus the remaining q are \(o(d)\) uniformly.

The two P tips of a return have distance at most q along P, since P is a physical geodesic. If a linear number of starts remained, select disjoint closed P spans by decreasing q. Each choice covers all starts charged to it within a P interval of \(O(q)\) integer positions. Thus the selected maxima sum to \(\Omega(d)\). Take a sublist stopping at a small fixed positive fraction of d, with overshoot \(o(d)\). All open interiors are private off P. Use one term for its unit change to adjust to the prescribed final parity and vary the rest, whose excess cardinalities sum to \(\Omega_B(d)\). This contradicts the sparse test at a constant multiple of d.

Consequently on the \(O(p/H)\) significant rigid owners there are vertex cuts of **total** size \(o(d)\) hitting every such return at its own owner. Indeed take one maximal disjoint list per owner. First omit those using an exterior terminal of their owner's template, at most two per owner, charging the terminals directly instead. The remaining tips cannot conflict across owners. An ancestor's template has no site in a descendant's open physical part, and different branches can share at most physical endpoints at their joins. Hence the count just proved applies to the union. Mark all sites of the selected logical returns in their respective owners, including both tips. This costs at most \(B+1\) times their count, and maximality gives the claimed transversal, with charged terminals restored to the cut. The same holds for all rigid owners together since their count is \(o(d)\). One may let B tend to infinity sufficiently slowly by diagonalization. This is a cut in the individual *logical* graphs, not a claim on the total number of physical vertices of the slot interiors.

## 7. A repeated destination of affordable arms

For clarity the smaller-price argument also handles private arms to actual sites off P. Take distinct P starts and a set of \(o(d)\) receiving sites outside P, using at most B logical steps and a nonbare slot on each arm, with all its actual costs. The open supports miss P and all receivers and are private. Require each arm to have maximum at most \(H/2\). Then there are just \(o(d)\) starts.

Discard singleton receivers. At each other receiver y let \(q_y\) be the greatest maximum at any one of its arms. Pair it with any different arrival there. The result is a proper return of at most \(2B\) steps, with maximum between \(q_y\) and \(2q_y\le H\) and a unit change. It need not be in the original matching: it is the same one-return price test on P. It follows that every \(q_y=o(d)\). All starts at y are within \(2q_y\) of the chosen one along P by the geodesic bound. Enclose these starts in their P hull and select disjoint hulls by decreasing \(q_y\). Each chosen y pays for \(O(q_y)\) starts by the same interval charge. A linear list would therefore give actual independent returns of summed maximum \(\Omega(d)\), contradicting §6. This argument does not charge repeated arms of maximum much larger than H by the same comparison.

[Finite checks](check_minimum_pressure.py) and [receipt](check_minimum_pressure.txt) cover the odd-branch arithmetic, ordered matching partition, nested route geometry and the preferred-child charge. The comparison and limiting arguments are written proofs.

## 8. The remaining low-margin large returns cost quadratically

On a matching as in §1, except now with arbitrary true return menus and **no** unit or margin condition, the number with maximum at least H is at most
\[
                      O((p/H)^2)+o(d).
\]
Again the extra \(o(d)\) is just one exceptional h return per omitted rigid owner and is unnecessary on the significant list of (4) in minimum pressure.

Remove the h exceptions as in §4. Order by left tip. Every subsequence with right tips strictly increasing has size at most \(4p/H\). In fact [Vivian 400 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md) installs at least a quarter of such a subsequence on a single P-end path. To recall the argument, group consecutive intervals until the next left tip is past the first right tip of the current group. In each group retain an odd number of consecutive members, all or all but one. The alternating zigzag from its first left to its last retained right endpoint is a true local replacement using all those passages at maxima. Alternate groups have disjoint hulls, so the heavier parity concatenates. The path lies in X even across different owners by the actual support convention of §2.

Every decreasing subsequence is a single nested list stabbed at one point. Apply §§3–4 to this list at the common lower threshold H with no upper scale bound. These sections only use the maximum weight of a path, not the unit variation or the upper scale estimate. The list has size \(O(p/H)\) by the same telescoping and halving. The increasing/decreasing subsequence bound proves the claim.

In particular, under the additional growth condition
\[
                            d\gg (p/H)^2,
\]
where \(\gg\) denotes a diverging ratio, every matching of arbitrary proper returns of maximum at least H is sublinear in d. Apply the marked A-path theorem on the respective logical owners, using subdivision for any edge whose maximum exceeds H, to obtain cuts of total size \(o(d)\) intersecting **all** returns containing such a slot. A direct chord is included by the subdivision, and a midpoint in a cut can be replaced by one actual end. As in §6 one may drop terminal contacts before adding the separate disjoint matching counts, paying two sites per owner. Under (1) of minimum pressure alone the quadratic term need not be negligible.

## 9. Removing the signed-margin hypothesis

The bound of §1 holds **without (1)**, keeping just the size and unit requirements on A. The only uses of (1) were to bound disjoint intervals and strictly increasing lists at one stabbing point. Here are the replacements.

For disjoint closed spans include the original P segment as an option at each position in addition to A. The resulting menus have true minimum at most \(d=o(H)\), maximum q, linear excess cardinalities and the original unit changes. All choices are simultaneous by §2. Uneven addition thus gives exactly the disjoint-span contradiction at a bounded number of uses.

For the increasing list at a fixed stabbing point, write the tips as in §2. For **every odd k** from 1 up to its size m, take the first k rungs and make the forward zigzag on P, going from \(x_1\) to \(z_1\), forward to \(z_2\), back across the second rung to \(x_2\), forward to \(x_3\), and continuing to finish at \(z_k\). Use P up to \(x_1\), P from \(z_k\) onward, and the true exterior of X. These make one simple cycle. All P parts cost at most d in total. With \(\ell\) the exterior price, all prices of
\[
                          c_k+A_1+\cdots+A_k
\]
are therefore actual cycle lengths, with \(\ell\le c_k\le\ell+d\). Different k are **different** comparisons. Put \(a_j=\min A_j\). For some \(E=O_\kappa(D)\), the same for every such k, [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) supplies every integer in
\[
              [c_k+\textstyle\sum_{j\le k} a_j+E,\
                        c_k+\textstyle\sum_{j\le k} q_j-E] .
\]
Rounding E upward is harmless. For k above a fixed constant depending only on \(\kappa\), these intervals have width at least \(10D\) by \(q_j-a_j\ge\kappa D-1\). On increasing k by two, each endpoint moves by at most \(4D+d<5D\). Thus consecutive intervals overlap. The first nonempty interval used can begin at cost \(O_\kappa(D)\) while the final upper endpoint is at least \((m-O_\kappa(1))D\). For m larger than a suitable fixed constant their union contains a dyadic. This proves the second required bound without comparing any single arm's minimum to half its maximum. All accounting of nested sublists remains unchanged.

### Consequence for arbitrary logical lengths

For each return let q be its true maximum, and let N' be the summed true maxima of its nonbare slots alone. In **every matching** used in §1, outside \(o(d)\) records we have, uniformly,
\[
                                  N'=o(q).                       \tag{6}
\]
Indeed suppose \(N'\ge\beta q\) for a fixed \(\beta>0\). Both parity counts are at least \(c_\beta q\) in the full return menu, and a unit change is present. For this assertion the sum of the raw maxima is at least \(N'/3\), since the number of joins in a nonbare slot is at most twice the number of terms. Use §6's large-term or reserve argument on this sum, with all bare steps fixed. Bounded q causes no issue by the unit pair. Thus the high case \(q\ge H\) is covered by the improvement just proved.

For \(q\le H\) no such individual return can have \(q\gtrsim d\) on a sequence. If q is comparable to H, keep the needed parity after fixing P outside the span. At most \(d+1=o(q)\) distinct prices can be lost at the cutoff H, since the whole return maximum is q. If \(q=o(H)\), use the uniform sparse test at \(d+q\), as before. The remaining q are \(o(d)\) uniformly. The same decreasing-q greedy choice of disjoint closed spans as in §6, followed by ordinary addition and a single reserved unit change, pays those remaining records. Letting \(\beta\) tend to zero sufficiently slowly proves (6).

In particular if there were a linear matching with a slot of maximum at least H on each return, then outside negligible losses each return must have \(\omega(H)\) **bare logical edges**, since \(H\le N'=o(q)\). The matching supplies \(\omega(dH)\) physical order in X already on these disjoint open supports. This requires the actual slot and the matching hypothesis. A family of paths of high maximum alone, all bare, does not meet the last premise.

## 10. A logarithmic bill for **every** occurrence of a large slot

Even if the logical return is arbitrarily longer than the marked slot itself, a matching of proper P-returns with a slot of true maximum at least H on each has size
\[
                    O\big((p/H)\log(2+p/H)\big)+o(d) .           \tag{7}
\]
As in §1 there is no final \(o(d)\) charge when using just the significant rigid owners. Use the short exterior of X. First remove the one h exception per applicable owner, only for the nested-list estimate. At each remaining return mark one such large slot. Group by two dyadic scales
\[
       D\le\text{maximum of the marked slot}<2D,\qquad
              W\le\text{maximum of the entire return}<2W .
\]
Then \(H/2<D\le W\le p\). Indeed each individual return can be used in a genuine X traversal. Fix every slot other than the selected one on a return at its maximum. The selected slot menu has a unit change, excess cardinality at least an absolute positive fraction of D and diameter at least that much. This follows as in §6 by the unit variations in the individual terms, integer addition and linear cardinality.

At fixed \(D,W\), the size of a decreasing sublist in the rank order of the tips is \(O(p/W)\), by §4 with W as the only lower bound. We claim the size of an increasing sublist is \(O(W/D)\). In such a sublist take the consecutive overlap clusters of §8, with their pairwise disjoint hulls in each of two parities. Choose the better parity and keep the largest odd prefix at every retained cluster. This keeps at least one quarter of the list.

Build a succession of actual X terminal paths. Begin with the original P. At the first retained cluster use the first rung, then its first three, then its first five, up to its retained length, as in §9. Leave those choices in place when starting the next retained cluster in the same way. Thus the number k of used returns increases from zero to the retained count in steps of one or two. At each stage all used returns remain present at the next stage, though the **P portions** can change. Use the original X closure at every stage.

For each k in this sequence take the actual cycle family with the k selected slots variable and all the other terms fixed as above. Its price hull has lower and upper endpoints \(a_k,b_k\). Consecutive lower endpoints differ by at most \(4W+d\), and the same holds at the upper end, since at most two whole returns have been added and both P contributions are between zero and d. We have
\[
             b_k-a_k\gtrsim kD,\qquad
                  kW\le b_k\le 2kW+d+\ell .
\]
For \(E=O(D)\) uniform the whole integer interval \([a_k+E,b_k-E]\) is realized whenever nonempty, by uneven addition to the k selected slots alone. Choose a sufficiently large absolute C. Starting at the first stage \(k\ge C W/D\) each such interval has width at least \(10W\), and consecutive ones overlap. The first begins at price \(O(W^2/D)\). A retained count above a sufficiently large constant times \(W/D\) would make the last upper endpoint exceed twice this initial lower endpoint, forcing a genuine dyadic. This proves the claim. Only the successive numerical intervals overlap; a physical cycle never mixes two different k layouts.

The increasing/decreasing rank bound now gives \(O(p/D)\) returns in these two classes together. At a fixed D there are \(O(\log(2+p/D))\) possible W scales. This proves (7) by geometric summation. In particular if
\[
                       d\gg (p/H)\log(2+p/H),
\]
the all-large-slot transversal in §8 holds without the stronger quadratic condition.

There is also an unconditional weighted version. Let \(B_i\) be the largest individual slot maximum on such a return and \(W_i\) its total maximum. Summing the same classes with weight \((1+\log(W_i/B_i))^{-2}\), choosing a largest slot on each return, gives
\[
       \sum_i \frac{1}{(1+\log(W_i/B_i))^2}
                  = O(p/H)+o(d).
\]
The same holds with exponent two replaced by any fixed exponent bigger than one. For example on a linear list, after the \(o(d)\) exceptions a positive fraction would require \(\log(W_i/B_i)\gtrsim (dH/p)^{1/2}\) for the displayed exponent. The argument of §9 additionally forces the total of all nonbare maxima to be a vanishing fraction of \(W_i\). Thus a residual list would require much longer bare regions than just the marked price threshold.

In fact **all estimates of §10 hold with \(B_i\) the sum of nonbare maxima**, on returns with that sum at least H. Use this sum for the D classification and vary the entire sum of the nonbare menus at once. It has a unit step and linear cardinality and diameter in its own maximum by ordinary addition, exactly as in §9. The fixed bare length now supplies the only remaining shift on that return. This is a count on disjoint returns. The direct marked-path transversal deduction uses the original single-slot condition, since a charge on the sum need not be certified by one marked edge.

The [finite checks](check_minimum_pressure.py) also test inclusion of successive odd partial clusters and the arithmetic of overlapping windows with varying added costs. They do not establish the uneven-addition or geometric bounds.
