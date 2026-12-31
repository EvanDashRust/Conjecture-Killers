# Near-quadratic logical length at width comparable with terminal distance

31 December 2026 UTC. Written proof under the cited inputs. The conclusion is a power bound on **distance**, not an absolute ceiling on circumference. The argument treats arbitrary degrees and does not require prior restrictions on contact heights.

## 1. Theorem

Use the genuine private slots of the [logical distance theorem](width_distance_power.md#1-result) in a connected subgraph of a simple 3-connected logical completion R. Let d be the unweighted distance between the prescribed terminals, w the width of the longest consecutive interval of actual physical through prices, L the longest simple logical path length anywhere in this subgraph, and B an upper bound on the slot maxima. Require the expansion simple, dyadic-free, strictly below the one-defect minimum N, with all interior stars full, and **boundedly many logical sites missing an R incidence**.

Then
\[
 d\to\infty,\quad w=O(d),\quad\log(2+B)=d^{o(1)}
                       \quad\Longrightarrow\quad
                         L\ge d^{2-o(1)} .                       \tag{1}
\]
In particular for every \(\eta>0\) and any rigid opening of an ordinary derivation below N with starting width w and maximum opened logical circumference M,
\[
                         d=O_\eta(w+M^{1/2+\eta})               \tag{2}
\]
at that opening's two ports. The same conclusion holds in a bounded-damage subgraph whose entire terminal menu lifts into the starting menu up to translation, allowing dependence on the damage bound. In fact if \(w=O(d)\), \(d\to\infty\) then \(M\ge d^{2-o(1)}\) in these applications. To see this it suffices to consider \(M\le d^2\). Slot maxima are polynomial in M by [circuit pricing](nearly_linear_prices.md), and every logical path in the opening has length \(O(M+w+1)\) by [width rank](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). Now apply (1).

## 2. Isolated two-entrance regions

Suppose (1) fails on a sequence with \(L\le d^{2-\epsilon}\) for fixed \(0<\epsilon<1/4\). Use [the saturated test, spatial deletion and isolated ears](escape_shells.md#2-selecting-a-test-that-cannot-pay-for-another-independent-menu) through §4 of that proof. Relabel the distance of this test d. It is at least a fixed fraction of the original one. Thus we still have \(L=O(d^{2-\epsilon})\) and \(w=O(d)\), with the initial width still an upper bound. The exponent may be reduced slightly for estimates in the inputs. The eligible-center exclusion remains in force.

On its shortest path P with coordinate \(f=\operatorname{dist}(s,\cdot)\) we have \(d^{1-o(1)}\) disjoint ears through different components off P and the sparse cut S. Their contacts have separation at most \(h_0=d^{1-\epsilon/50}\), and each ear contains a site v with f-displacement at least \(\rho d\) from its first tip x, for a fixed positive \(\rho\). Both tips are outside S and are ineligible centers in the sense of [the initial deletion](escape_shells.md#3-localizing-components-and-excluding-cheap-independent-jumps).

Apply [far-ear isolation §§2–3](far_ear_isolation.md#2-a-fixed-height-witness-and-two-entrances), starting after its first isolation. There the initial list is linear. Here the counts removed are \(O(d^{1-\epsilon/2})\) at the fan and cut steps, bounded for damaged components, and \(O(|S|\log(2+LB))\) at the fold. Indeed greedy fans from high sites to three different unused P contacts yield [three-tip resources](three_tip_path.md) with all pair prices at least \(\rho d\), using exponent \(1-\epsilon/4\) there. Add those contacts to S and omit touched ears. This preserves \(|S|\le d^{1-\epsilon/3}\). The remaining core extraction is individual.

Consequently we have \(d^{1-o(1)}\) private open sides D with two ordinary contacts a,b in traversal order on each ear. All other contacts are in S. The ear portions from x to a and from b to the other tip are disjoint, avoid the open D and miss S. The middle a,b transit through D contains v. Both a,b have heights within \(3\rho d/4\) of \(f(x)\). All stars of D are full on restoration. The individual S merger in D succeeds with a,b retained. Every actual arm we use will open at its real label.

The maximum overlap of the closed ear intervals on P is \(O(d^{1-\epsilon/2})\) by [the two-order traversal](almost_linear_rungs.md) on the ears through any cut. Apart from a possible endpoint, they give disjoint rungs of length at least \(\rho d\) between the two sides. Greedy interval coloring therefore gives that many classes of disjoint closed intervals.

Drop records of merged degree at most two. Indeed the proper a,b menu after the S deletion there has bounded damage and maximum \(\gtrsim d\), hence linear cardinality and a unit pair. Each disjoint class can have only boundedly many by [the list bound](width_rank_budget.md#1-bounded-rank-along-a-descent). At higher merged degree the two ordinary contacts individually have at most two incidences by one-defect minimality. Also the x,a access can be held at physical cost at most \(L+d\). Only boundedly many ears per class have summed nonbare maxima above d, since their individual cap sums are at least \(\min(w,d)\) and their slots are independent. All discarded totals are negligible.

Keep \(d^{1-o(1)}\) records with their starts on a single X portion of P of physical cost \(O(d)\). Omit the bounded number of P slots above d by the same list bound and sum the remaining nonbare maxima. By a bounded partition confine the starts to a logical range of diameter at most \(\rho d/100\), fixing also the direction of displacement to v. There is a common height interval J of length \(\gtrsim_\rho d\), separated by \(\gtrsim_\rho d\) from X and from all a,b,v heights, between the a,b heights and the v height on every retained record. For instance in the increasing direction use displacements \(0.82\rho d\) to \(0.90\rho d\) from the least retained start. Reflect otherwise and trim X to the retained starts.

## 3. Unrestricted prices and a prescribed deep visit

Put \(H=\lfloor d^{1-\epsilon/200}\rfloor\). Write K for the **whole** physical a,b menu through D, using neither S nor its incident slots. We may require
\[
                      \sup_t|4(K-K)\cap[t,t+H]|=o(H)           \tag{3}
\]
uniformly on \(d^{1-o(1)}\) records.

Each D with all its contact incidences supplies a growing reserve. Some slot has maximum tending to infinity by [marked slot loss](marked_slot_loss.md) with the contacts marked. Otherwise its order is \(O(1+|S|)=o(d)\), impossible from the middle passage, and uniformity follows by selecting a contrary sequence. The chosen slot lies on a proper passage from a. Adjoin a formal site adjacent to all contacts. The completion is 2-connected since the selected open side D is connected and after any one deletion every surviving open component has access to a contact by 3-connectivity of R. A cycle through the slot and the new site supplies a passage between consecutive contacts through the slot. Enter from a at a first interior hit if needed, continuing toward the required edge. The selected slot supplies a diverging run by [fixed consecutive choices](cheap_consecutive_prices.md). Prepending the access from x, the resulting reserve ends either at the other P tip, on extending from b, or at an S label. Its open support misses the entire P and all S sites.

If instead a fixed positive density in (3) were attained on \(d^{1-o(1)}\) records, keep one reserve at a middle-third start. A reserve to P leaves at least one side of the starts available. For a reserve to an off-P site take an earlier anchor to that site and keep later starts, choosing the reserve to avoid at most \(|S|\) first occurrences. Only \(O(h_0)\) starts close to a used jump endpoint need to be dropped on the retained side, since the ear tips are that close. A disjoint class still has at least \(d^{\epsilon/2-o(1)}\) records there. Insert their ears with all the K choices at the held accesses. By [high-frequency interpolation §§1–3](high_frequency_reserve.md) the sum gives a bounded-step progression of width
\[
                    \gtrsim H d^{\epsilon/4-o(1)}\gg d,
\]
since the logarithm of \(2+dLB\) is subpower. Here the quotient by d tends to infinity. Fill the step with the independent run, a contradiction. This proves (3) by diagonal selection. All reserve options remain available for future use. No particular jump has been installed in the graphs satisfying (3).

Take Q in each record to be a longest physical a,b path **subject to visiting v**. This path traverses the common height interval J. The total nonbare length on Q is \(o(H)\) by (3) and independent substitution as in [interior activation](interior_activation_windows.md#3-reduction-through-the-low-contact-core). Thus its physical length is at most \(L+o(H)\), polynomial in d. We pay attention below to which replacements must retain v.

## 4. Regular heights with respect to the time spent on Q

Subdivide J dyadically. Use all levels with cell length T satisfying
\[
                d^{1-\epsilon/500}\le T\le d^{1-\epsilon/1000}.
\]
There are \(\Theta_\epsilon(\log d)\) levels. In each record, partition Q into successive physical bins of H positions, omitting a possible final short bin. Give mass one at the height of the first logical site of each full bin. Call this measure \(\mu\). It has polynomial total mass. Every dyadic cell in the specified range and two further subdivisions has positive mass, because Q traverses J in unit-bounded logical steps and \(T/H\to\infty\) uniformly. Heights within a bin differ by at most H.

A fixed positive fraction of these levels have at least a fixed fraction of cells I with
\[
                            \mu(I)\le C\mu(I^\circ),             \tag{4}
\]
where \(I^\circ\) is the middle half and C is a sufficiently large fixed constant. Indeed choose a height uniformly by length in J and write \(I_j\) for its cell at depth j. For every such choice the sum of
\[
                           \log(\mu(I_j)/\mu(I_{j+2}))
\]
over the selected levels is nonnegative and \(O(\log d)\) by telescoping and the positive lower bound at the final levels. For a cell failing (4) each height in its middle half incurs at least \(\log C\) in this sum. Averaging and taking C large proves the assertion with constants uniform over the records. This step uses **uniform height** for the averaging even when Q spends most of its time on a tiny set of levels.

Apply [interior activation §6](interior_activation_windows.md#6-a-weighted-consequence-on-a-height-strip) in every such cell I. Use its middle-half bins as sources, \(W=T/100\), and all labels with height in I as the allowed set. Every source is separated from excluded labels by at least \(T/4-H\), and (4) counts all bins within height \(3W\) at bounded loss. The exponents for H hold there with \(\epsilon/2\). Its hypotheses use the longestness through v only at substitutions that keep v. In particular the local bins and the altered portions of the mixed two-track comparison miss v, and if v is in the intervening middle that middle is retained. All counted prices are in the unconditional menu K. We get one of these conclusions:

* A joint u of a true single-joint piece has height in the middle half up to \(O(H)\), and both its exit labels in S have heights outside I. Both are therefore at distance at least \(T/5\) from u in height.
* A proper passage from a to S with the given entrance has \(\gtrsim T\) different actual prices in a translated interval of length \(O(T)\), over the allowed labels. Assign one attaining label per price. Either all the prices used are polynomially bounded in d, or they can be taken at one label. Indeed the supplying temporal bins there use physical positions at most \(L+o(H)\). A larger individual menu in item 2 of [its local conclusion](interior_activation_windows.md#2-local-conclusion) already gives the density in some translated T-window by subdivision and has one label. Otherwise the extra costs at those bins are \(O(T)\).

These alternatives have fixed coefficients by taking a contrary sequence of single cells if uniformity fails. Add the fixed x,a prefix to all the second prices. It has polynomial cost, and the resulting transits avoid P and S off their designated ends.

## 5. Using the two alternatives

At every level just obtained there are \(\gtrsim d/T\) qualifying cells. If \(d^{1-o(1)}\) records each have a level with the first conclusion on at least half these cells, take a common level, losing at most a logarithm. The centers of the cells are T-separated and at distance \(\gtrsim d\) from the starts. Each joint can be reached from x through its actual component, using the a access and avoiding all S labels. The approach to the joint does not enter its piece, since its only other exits are in S. These meet [the cross-window test](cross_window_exits.md) and are impossible by its decreasing-radius matching. This use requires the prior spatial exclusion in [escape shells §3](escape_shells.md#3-localizing-components-and-excluding-cheap-independent-jumps), even though we did not need the incidence estimates of the last sections of that note.

Otherwise, on \(d^{1-o(1)}\) records there are \(\Omega(\log d)\) scales with \(\Omega(d/T)\) cells giving the second conclusion. Use [simultaneous interpolation at many scales](many_height_scales.md) with \(\xi=\epsilon/3\) and \(\eta=\epsilon/1000\). Its label set is S and its records are these x starts. Its independent reserve is the one proved in §3. All supports lie on actual private portions of the original ears or in their respective open sides until the specified final label. The substitutions take place on one actual path between the terminals in G. That theorem contradicts \(w=O(d)\), proving (1).

## Scope

Logical distance can be much smaller than physical minimum. Neither is a lower bound for interval width without the additional hypotheses of these results. The new exponent still permits large circumference at short logical distance. No step iterates infinitely on a fixed finite graph or resolves the independent finite first obstruction. This is a written proof with the cited dependencies. The [multiscale controls](check_many_height_scales.py) and [receipt](check_many_height_scales.txt) test the height averaging, guard layouts, relay identity and scale counts. They are separate from the graph implications and are not formal verification.
