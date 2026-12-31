# Pass 635 — arbitrary-price repeated receivers and the remaining dispersed-contact branch

31 December 2026 UTC. **Unrestricted problem OPEN.** Mabel's new [residual receiver exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/residual_receiver_exclusion.md) is a major advance: on a suitably favorable extremal reference sequence there are no linear private crossings of bounded-price, power-price or dense-menu type. We extend the concentration step to **arbitrary prices with two injective coordinate signs**, by a new repeated-tip generalization of [unpriced rail counts](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/unpriced_rail_count.md). This permits a dense union of menus whose individual choices end at *different* actual cut labels to be tested. We also combine the new exclusion with the macro and cut-only reductions. Nothing here treats the cut-only merged apex as a real destination.

## 1. Ordinary crossing counts with repeated Y tips

Take disjoint actual rails X,Y, a prescribed end of each, and m private rungs priced at arbitrary positive integers p_i. X tips are distinct, Y tips may repeat. Interiors miss both rails and one another; the only permissible overlap is a repeated Y end. For each fixed Y tip require both sets of signs
\[
                       x_i+p_i,\qquad x_i-p_i                     \tag{1}
\]
to be individually injective within its receiving group. The real physical coordinate x is measured from an end of X; the condition is invariant under reversal or translation. No inequality between different groups' prices is assumed.

Let K count ordinary lengths between the prescribed ends. Let Z_0 be the greatest **rung bill** on an X-end to X-end simple path in the union, and put
\[
                          B=1+|E(X)|+Z_0,\qquad \beta=B/m .
\]
Thus B also pays for the X rail length, which was not needed in Mabel's distinct-tip theorem. For m>0 we prove
\[
                   \boxed{\ K/m\ge 10^{-100}/(1+\beta)^2\ }.       \tag{2}
\]
The constant is deliberately loose. In particular if the total available rung bill and X rail length are O(m), the count is linear. This theorem makes no degree, order-minimum, or dyadic-exclusion hypothesis.

## 2. New monotone charge at repeated tips

Orient X from its prescribed end and Y from its prescribed end. In any weakly monotone sublist in Y, the receiving groups occur in order on X. Let n count the sublist and g its number of groups.

First suppose Y coordinates are nondecreasing. For each rung the one-crossing price is \(\lambda_i=x_i+y_i+p_i\), in K. For each \(\lambda\) record the *last* X position attaining it in this sublist, and call the resulting set F. It has cardinality at most K. For each receiving group A let a,b be its first and last X positions and P_A its largest rung price. Within that group the one-crossing prices are distinct by the plus sign in (1). If rung i of A has its last occurrence j later in the sublist, then
\[
            p_i-p_j=(x_j-x_i)+(y_j-y_i)\ge x_j-x_i.
\]
Therefore all the distinct last positions associated to records of A lie in the integer interval \(I_A=[a,b+P_A]\); they are distinct even when the earlier record was not a last occurrence itself. In particular \(|I_A\cap F|\ge |A|\).

If there is only one group, n<=K directly. Otherwise take the largest-price rung from each different receiving group. The reps have strictly monotone distinct Y ends; consecutive pairs can be used as X returns in one simple X-end path, because their Y portions and X intervals are disjoint. Thus all but at most one of these prices sum to at most Z_0, and the remaining largest is itself at most Z_0 by a two-rung return with any other group. Hence \(\sum P_A\le2Z_0\). The original X group ranges are disjoint; \(\sum |I_A|\le 2B\).

For clarity, the following elementary covering argument has no assumption of a bound on the price of each arm. Put \(D=\sum |I_A|\), and call a group dense in last positions if \(|A|\ge n|I_A|/(2D)\). At least half the records belong to dense groups. Select their intervals greedily by decreasing length to be disjoint. Triple enlargements cover every original dense-group interval. For selected intervals \(\sum |I_A|\le(2D/n)|F|\) because their last-position sets are disjoint. The records have distinct X positions inside the triple cover. Counting integer sites gives
\[
                        n/2\le 6D K/n,\qquad
                        n^2\le24 BK.                             \tag{3}
\]
This is the key replacement for the different-tip monotone bill test when multiplicities can be large.

If instead Y is nonincreasing from its prescribed end, fix one rung at the first X tip of each group except the last. Use a detour through that group's one Y site and a later rung of its group. This gives at least \(|A|-1\) different lengths by the minus sign in (1), and the unchanged X section is also an option. All these group returns are independent because the X spans are disjoint and their Y sites different. In the last group just cross to Y on any one rung, giving its group size in different prices by the plus sign. Finishing at the prescribed Y end avoids every used earlier Y site, because their positions are strictly larger. Integer sumset addition gives
\[
                              n\le K+2g .                        \tag{4}
\]
No two rungs of the same group are used as two different linkage paths. Only a single direct turn through that group is used.

If all rung prices are at least D_0, a monotone list of largest-price reps from the different groups still gives \(g\le1+Z_0/D_0\), in either orientation. Equations (3)–(4) hold in any subproblem, using its own rails and prescribed ends. In particular they apply to weak lists of ties, not only to a strict matching.

## 3. Descent proof of (2)

Adapt unpriced_rail_count §§2–5, explicitly using (3)–(4) instead of its monotone bound. Write \(\epsilon=K/m\), suppose
\[
                    \epsilon\le10^{-100},\qquad
                    \beta\sqrt{\epsilon}\le10^{-10}.             \tag{5}
\]
Then \(1/m\le\epsilon\). Discard rungs of price below \(D_0=\epsilon^{-1/2}\). At each fixed price the ordinary [pair-condition count](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/power_rail_count.md#1-statement-and-the-only-pair-test) applies, including repeated Y tips, because equal prices satisfy the pair condition trivially. At most \(10^{14}\sqrt{\epsilon}m\) records are discarded. We retain over half the original list. Every group has at most K records by the within-group one-crossing distinctness. From (3)–(4), any remaining weakly monotone list in either direction has size at most
\[
         T=\max\big(\sqrt{24BK},\ K+2+2Z_0/D_0\big)
                                        <10^{-8}m                \tag{6}
\]
under (5). This works in the original ambient crossing problem; removing rungs does not create new crossing prices or increase the rung bill. All references to a list in the following selection allow ties in Y but never in X.

Use the ordered endpoint selection of power_rail_count §2, which allows repeated Y ends when the largest multiplicity is smaller than the fixed selection fraction. Here multiplicity <=K and total retained size >m/2. After a possible order reversal choose four ordered collections \(F_1,F_2,F_3,F_4\), each of size at least \(5\cdot10^{-4} m\), with closed ranges separated on both actual rails. In each relevant collection use the **strict** pivot inversion decomposition of [ordinary_repeated_vines §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/ordinary_repeated_vines.md#2-deleting-inversions). Break Y ties by increasing X rank. Each nonterminal pivot block contains a pivot and d strict partners on the opposite orientation, and charges at most \(4d+1\) records. The remaining list and the list of pivots are weakly monotone. Thus their counts are <=T, and in a collection the partner mass is at least \(10^{-4}m\). Blocks with strict inversions have positive Y span; choosing alternate such blocks gives disjoint closed ranges on the actual rails even at shared boundary Y sites, and leaves a spare whole rung to switch in the skipped blocks. All price calculations below use only strictly inverted partners of the pivot, so no same-hub turning formula with overlapping paths is needed.

### Specified end on the final Y side

Use the notation \(A,B'\) of unpriced_rail_count §3: A is a first-X to last-Y crossing menu of \(F_1\); B' is the menu between the two Y ends of the entire region containing \(F_2,F_3,F_4\). Their concatenated prices give a translate of \(A+B'\) in K. In \(F_3\) take the strict inversion blocks, omitting those with fewer than two partners and then alternating. For a locally reversed pair of axes if necessary, pivot f is first X and last Y. For a partner e the two real local families have prices
\[
 U_e=p_f+v-y+p_e+u-x,\qquad V_e=x+p_e+v-y,
\]
with the notation of that proof. Their signed difference is \(u+p_f-2x\), distinguishing every partner by its unique X coordinate. Individual U and V paths use at most one rung at any tied Y site. The pivot has strictly different Y contact from each used partner. Fixed connecting strands and guards allow both sums of local families separately as ordinary prices in B'. The two sums need not be simultaneous with each other. Dropping small blocks costs <=T partner records, and alternating retains at least half. Thus \(|B'-B'|\ge10^{-5}m\) by integer addition of the local signed difference sets (each selected block has at least two partners). The same Ruzsa inequality as in unpriced_rail_count gives \(|A|\le10^5\epsilon^2 m\). Use \(F_1\) alone as a smaller crossing instance.

### Specified end on the initial Y side

Use A for the two-path totals across \(F_1\) and B' for the first-X to first-Y menu on the region \(F_2,F_3,F_4\). Their concatenations again give actual K prices. In \(F_3\) its running weak maxima in Y form a list of size at most T by (6). At every other record e use the preceding strict maximum f, and the fixed closer in \(F_4\). The signed three-term identity in unpriced_rail_count §4 produces \(2(x_e+y_f)\) plus a fixed constant. These values are strictly increasing, even with equal Y coordinates among the nonmaximal records. The strict inversion against f makes the two-path swap legal. Hence \(|2B'-B'|\ge10^{-5}m\), and the second Ruzsa inequality gives \(|A|\le10^5\epsilon^{3/2}m\).

Use the strict inversion blocks of \(F_1\); retain alternate positive-span blocks carrying at least half their partner mass. In a selected block the pivot and any crossing on the partners in the opposite corner constitute a genuine local linkage. Its partner menu has cardinality \(K_i\). The boxes are disjoint on both rails. Thus \(\sum(K_i-1)\le |A|-1\). In particular consider singleton partner menus. The single-rung values in such a menu must be equal. By (1) at any repeated Y site they would be distinct, so a singleton system has **distinct Y tips**. The decreasing-triple calculation of unpriced_rail_count §4 now applies literally: the three-rung crossing differs by twice the middle rung price from the constant one-rung value. There is no decreasing triple. Partition into two increasing lists; the high-price monotone X-return bill gives at most \(2Z_i/D_0+2\) partners, where \(Z_i\) is the maximum X-end rung bill in this partner problem. Such local bills sum to at most the whole Z_0 by installing the X-end routes across the disjoint boxes. Consequently singleton blocks together cost at most \(2Z_0/D_0+2T\) partner records. There is still at least \(10^{-6}m\) retained partner mass, with sum of K_i at most \(2\cdot10^5\epsilon^{3/2}m\).

### Accounting for the added rail-length budget

In either case we have smaller instances of total size >=\(10^{-6}m\), total ordinary counts <=\(10^7\epsilon^{3/2}m\), and total augmented bills <=\(2B\). In the first case use one rectangle; in the second the closed X hulls are disjoint and the local X-end options concatenate without meeting another Y hull, so both the lengths of the X rails (with one per endpoint pair) and the rung bills are paid. The generous factor two accommodates endpoints and alternate-block selection. Each smaller instance is strictly smaller, with the same within-group sign condition after translation or reflection.

Pick a nonempty smaller instance with \(\epsilon'\le10^{15}\epsilon^{3/2}\) and \(\beta'\le10^8\beta\). The first inequality fails on total mass at most \(10^{-8}m\) by the preceding ordinary budget; the second on at most \(2\cdot10^{-8}m\). Both can be met since the retained mass is larger. Under (5),
\[
                 \epsilon'\le\epsilon^{5/4},\qquad
                 \beta'\sqrt{\epsilon'}\le
                        10^8\epsilon^{1/8}\beta\sqrt{\epsilon}.
\]
So (5) persists. This is an infinite descent of positive record counts, impossible. If (2) failed, (5) would hold initially. This proves (2). In particular the new covering estimate (3) lets the descent work even if all but a sparse number of **Y receiving sites** repeat.

## 4. From the full count to concentration at the cutoff

Take actual extremal sparse reference rails with total cost <=H/8, path maximum O(H), and sparse ordinary linkage totals to H/2 (or the stronger extremal cutoff where available). Use private rungs with prices <=H/128 and condition (1). Assume the sufficient six-foot/transversal interference bound used in [dense_receiver_concentration](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/dense_receiver_concentration.md#3-shared-resources-without-a-bound-on-the-lengths-of-the-rungs). For one per private W after the bounded-contact cuts it holds directly: cutting any o(H) disjoint off-rail paths at the sparse set leaves o(H) pieces, each in just one W. This includes the case of many private rungs in a resource after six-foot cut.

If a linear list is given, it has a macroscopic receiving group. We explain the only new steps needed in the proof of the existing concentration theorem. Otherwise assume every group is o(H) uniformly. The number of distinct groups itself is o(H) by choosing one per target and [all matching bands](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/all_matching_bands.md), independent of their prices. The strict inversion decomposition on the original list makes positive-Y-span blocks; their pivots, taking alternate blocks to avoid shared boundary tips, form a matching. Hence the number of nonempty inversion blocks is o(H).

A linear displacement cannot occur. Its partner system has linear size and negligible maximal Y multiplicity. Use the affordable rectangle proof of unpriced_rail_count §6, splitting into rank cells and selecting strictly separated rectangles with guards. Repeated Y ties cause no issue: choose a boundary between groups, moving each fixed rank cut by at most the largest multiplicity o(H); the mass constants survive. The chosen rectangles and guard rungs have distinct Y ranges. The highest crossing rung bills on alternate tested rectangles fit at half their total cost onto an X-end path, by the actual left-to-right extension at the furthest X site (the same proof as §6). Consequently some linear rectangle has full crossing rung bill <=H/8. Its augmented bill is O(H); (2) gives \(\Omega(H)\) crossing lengths on it. Together with the fixed pivot and straight extensions this contradicts the affordable linkage count. No individual sign condition was needed across different groups.

For the remaining blocks all local pivot-plus-crossing maxima in rungs sum to O(H), taking alternate blocks separately if they share a boundary Y site. There are boundedly many with bill above H/8; their displacements are o(H). For the rest form boundedly many batches with bill <=H/4, with straight rails elsewhere. Their ordinary local excess counts sum to o(H) by integer addition under the cutoff. The number of blocks is o(H) so \(\sum K_i=o(H)\) for the partner crossing menus. But the summed augmented bills of these partner systems are O(H), by the local X-end path concatenation and disjoint X ranges (alternate blocks if needed). If the sum of partners were linear, a linear mass would have augmented bill O(size). Their (2) counts would sum to \(\Omega(H)\), contradiction. All inversion records and costs from the decomposition are therefore o(H).

A linear ordered list remains. Now use the proof of dense_receiver_concentration §§3–4 **from its ordered list onward**, precisely with the two sign injectivities (1). The six-foot interference estimate there does not depend on menu density once the representative price has been chosen. On a sublinear list of disjoint comparison paths it costs o(H) rung interiors. Its rank test uses the ordinary differences \(x+p_x\) or \(-x+p_x\) within a repeated group, and every selected arm <=H/128. Rank-bypassing tests have O(H) summed maximum bills by an actual zigzag or simultaneous disjoint rail substitutions, so the batching is unchanged. It proves all whole resources span o(H) ranks in the putative nonconcentrated list. Its affordable section and independent online suffix corrections use only the same two injectivities, not the origin of the prices. This contradicts that list. Thus the common macroscopic receiving group conclusion holds for arbitrary prices with (1).

By [residual_receiver_exclusion §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1340fe5174fe2a420fcdcd16f1ae84d81b85a72/Research/Erdos64/work/astra63/residual_receiver_exclusion.md#2-exact-group-hypotheses-after-a-possible-diagonal), such a group is impossible on the short-reference diagonal satisfying the stated interference and \(k/n\to0\) hypotheses. Extend the favorable-sequence selection of its §4 to the wider sign-injective type: were there arbitrarily small fixed reference choices with a countersequence carrying a linear bank, the concentration just proved gives a linear group on each. Choose sufficiently late members to keep \(n\to\infty\), ordinary scarcity / n, sparse cut size / n and the lost fractions tending to zero. The normalized rail length vanishes, all true short-minimum and suppression hypotheses are uniform on the original H scale, and the selected prices are <=H/128. Thus the same residual diagonal contradiction applies. We conclude that on a favorable extremal sequence there is no linear bank of arbitrary-price private opposite-flank rungs satisfying (1). This statement concerns the favorable reference, not every arbitrary reference path with a sparse menu. The original bounded/power/dense exclusions are included by the existing representative-price selection.

## 5. Dense unions of menus, without a common prescribed receiving label

Here is a use with no individually dense destination assumption. For each W in a linear bank with distinct assigned starts x on P, let \(b_W=o(H)\) be the greatest proper maximum. Suppose the **union** \(D_W\) of proper x-to-opposite-flank prices has \(|D_W|\ge c b_W\). Each price is offered at some actual Q contact, which may depend on the price; choose one such label and real path for each distinct integer price. Choose a price independently and uniformly in D_W. For any two records with \(b_i\le b_j\), a collision of either sign \(x_i\pm p_i=x_j\pm p_j\) requires \(|x_i-x_j|\le b_j\). Conditional on the earlier chosen price in this size order, its probability is at most \(2/(c b_j)\). There are at most \(2b_j\) distinct physical X coordinates to charge at j. Hence the expected total number of conflicts (indeed even over all pairs, without requiring a common receiver) is \(O_c(n)\), for n records. Some choice attains this bound. Take a linear independent set in the conflict graph by the usual random-order argument, since its expected independent size is at least the sum of reciprocal degrees-plus-one, at least \(n^2/(n+2e)\). Both coordinate signs are now injective globally on this sublist; in particular they are injective within each actual receiver. All chosen proper supports remain private and the prices are <=H/128 eventually.

The generalized concentration/residual exclusion of §4 therefore contradicts any such linear family on the favorable extremal reference. We have proved the following uniform consequence by subselection:
\[
          \left|\bigcup_{y\text{ opposite flank}} A^W_{xy}\right|
                                =o(b_W)
\]
off o(H) records on any such linear bank. It is not required that any single destination of W have a linearly dense menu. This is the additional constraint beyond the earlier per-destination density test.

For completeness the same random selection on a sparse union of **same-flank** targets gives at most o(H) selected arms crossing any **single** cut of that flank: split it into two rails, use (2) with the cutoff rectangles as before and extend with the frozen other flank. If a single destination group straddling the cut is large, the one-crossing values are already distinct by (1). Therefore a linear list of same-flank selected arms can be required to have uniformly sublinear rail spans after negligible losses (otherwise integrate the macroscopic spans to find a cut spanning linearly many). This does not bound all such arms together; the varying ends on an ordinary path and the off-L targets require separate work. No sum of independent choices to different actual labels has been called a terminal menu.

## 6. Consequences for the outer campaign

On the favorable extremal sequence retain the linear W bank of the private-stem and sparse contact reduction, with b_W the whole proper maximum. Mabel's large_destination theorem supplies, on any linear subbank with macroscopic b_W, a dense affordable menu through H/128 to a single opposite-flank site (even with unbounded contact count). This is forbidden by the residual result. Hence **every** linear surviving private bank can be thinned, paying only o(H) records by diagonalization, to \(b_W=o(H)\). The earlier large quadratic-times-exponential degree case is thereby excluded on the favorable reference, not just expensive. 

For a bounded-contact subbank the proper_terminal_count at x supplies one dense menu, because all interiors are full and \(b_W\to\infty\). Same-flank and off-L choices are excluded by the ordinary dense counts (off-L singleton labels cost o(H)); opposite-flank choices are excluded by §4. This rules out a linear bounded-contact bank. Therefore the remaining b_W are uniformly sublinear and divergent, and the number of distinct cut labels per W must tend uniformly to infinity after removing o(H) records. The almost-bare conclusions of whole_component_bill continue to hold.

Apply the Pass 633 reduction. The private cut-to-cut power projection alternative is still open, with its \(s=\Omega(H/\log H)\) and exponential volume bill. In the other alternative the cut-only fold succeeds, with at most ten surviving rail contacts, full genuine interior, one identified external apex, strict smaller order and no dyadic. Let \(b_F\) be the greatest proper maximum over its rail contacts and folded terminal. Then \(b_F\le b_W\), since each proper rail-to-folded-label path ends at a first actual cut contact. Moreover \(b_F\ge b_W/2\) by the first-hit argument in the original W from x: one of the maxima out of x at least halves any proper maximum, and all those proper routes persist in this folded graph. Apply proper_terminal_count at x to this smaller comparison with at most eleven labels. Its ordinary proper rail menus are unchanged, and a dense rail menu at x on a linear bank is impossible by the same-flank or opposite-flank results. Thus on all but o(H) of this bank the folded apex menu
\[
                         \bigcup_{z\in Z\cap C_W} A^W_{xz}
\]
itself has at least \(c b_W\) distinct lengths. Those sets are numerical unions only: each path in the folded comparison for this menu ends on its first apex visit, and lifts to one genuine original destination, as used in §5. They are not concatenated through the folded point in the original graph.

By §5 their opposite-flank part is \(o(b_W)\) uniformly after negligible losses. Consequently the union to **same-flank and off-L actual labels** is still dense \(\Omega(b_W)\). No bounded subcollection of these labels can carry a fixed fraction of b_W on a linear subbank (it would give an individually dense menu). This isolates the unresolved successful-apex branch to a genuinely dispersed collection of unboundedly many same-flank/off-L labels. In particular, even with arbitrarily many opposite-flank labels a successful cut-only bank whose other cut labels per record are bounded cannot survive.

These consequences close the macroscopic and bounded-label branches **if** the comparable-scale sparse extremal assumption holds and the favorable-reference residual result is used. They do not exclude the dispersed-union branch, the private projection with weighted powers at unboundedly many scales, or the original unbounded price-to-prefix ratio. No arbitrary same-flank traversal with several copies of a hub, and no artificial folded path between different original labels, is charged as a real linkage.

[Rail635.js](Rail635.js), [receipt](Rail635-results.txt) check 4,985 synthetic weighted rails of both weak monotone orientations with repeated Y tips, 8,539 latest-origin window memberships, 2,372 high-representative bill tests and the descent inequalities. Their paths are enumerated in the actual two-rail graphs with true weights; they are arithmetic/geometry validation, not a formal proof of the new induction or the cited residual theorem.

Heads checked: Mabel b1340fe5174fe2a420fcdcd16f1ae84d81b85a72; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
