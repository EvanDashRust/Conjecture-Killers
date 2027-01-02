# The signed test on a whole interval of the clock

2 January 2027 UTC. An ordinary traversal may use arbitrarily many of the other rails **inside the same time interval**. The reverse traversal need not carry the same correction as the forward one. We use a small equal mass in the two directions, paying for the actual lost and added edges. This tests all affordable prices between one initial and one final rail position, including routes much longer than the original interval.

## 1. Data and conclusion

Use [the concentration on one physical path](timed_focus.md#1-statement), adding [the protected residue test](shared_edit_reserve.md#4-private-windows-mixed-with-repeated-labels) on the ambient X. Use the original whole graph, the missing-star version of that linkage or its [actual-low version](expander_actual_lows.md#6-all-time-intervals-can-share-one-rank-payment) on the indicated hypotheses. Write G for the linkage graph. The final path and all the traversals below are in G. The residue and edit tests are made in X, where the rank and bisection scales and low count are subpower. The degree, short-rank or bisection properties of X are not assumed after deleting large vertex sets.

Fix any \(C\ge1\), any \(c\ge1\), and a positive integer g. For the concentration loss take \(0<\eta<1/10\). The construction still yields at least \(M H^{-\eta}\) packed short activated arms and at least \(H^{1-\eta}\) at each retained receiver on one simple path of length through \(4H\) missing it, where j is the rank, M the total order and H the marginal cost. In particular \(H\ge n^\epsilon\) and \(jH\le M n^{o(1)}\). We also obtain these interval properties.

For each short interval I of time length L take the graph \(G_I\) induced in G by all sites with gate intervals **wholly contained in I**. On each rail i with such a site let \(a_i,b_i\) be the first and last in order, allowing equality. They may vary with I. There is a common level \(u\in[p^{-100},2p^{-100}]\) in the parameters of §2 below. Let \(X_I\) be the rail names with incoming unserved weight at least u at this interval. There are sets of covered names \(C_I\) with
\[
              \boxed{\quad \sum_I L |C_I|
                  \ll jH/L^c .\quad}                           \tag{1}
\]
This pays for actual occurrences, since a covered rail has at most L fully contained sites. With the choices below the right side has an additional fixed power saving. Then:

* A rail of \(X_I-C_I\) has no \(G_I\) path of length at most \(L^C\) from any of its sites to any site of a rail outside \(X_I\cup C_I\).
* For **each ordered pair** \(i,j'\in X_I-C_I\), let S be the prices of all simple paths in \(G_I\) from \(a_i\) to \(b_{j'}\) through \(L^C\). This includes \(i=j'\). Then S is empty or exact, or
\[
                                \gcd(S-S)>g .                    \tag{2}
\]
Consequently any signed sum of differences from this one list has absolute value zero or greater than g. The divisor need not be the same at different ordered pairs.

The tested endpoints must exist in the interval. A coincident pair uses the trivial path only. There is **no restriction on intermediate visits to rails**, and no deletion of the covered names in the graph defining S. The old low-incoming-mass and covered-rail discards of [the hanging argument](timed_hanging.md#2-excluding-all-inexpensive-adjusted-connections-between-ordinary-tips) still apply, as detailed in §5. Thus the retained large supply of recorded arms can be taken with their starts on rails in \(X_I-C_I\).

## 2. Choice of scales

Keep \(B=10^6\) and set, rounding C,c up if necessary,
\[
\begin{aligned}
    D_0&=3C+4+2c,\qquad B_* =10(D_0+C+2)B,\qquad b_*=1000B_* ,\\
    0&<\xi<\eta/(10^5 B_*),\qquad p=H^\xi,\qquad L=\lceil p^B\rceil,\\
    q&=\lceil L^{1/3}\rceil,\quad
    K_0=L^{D_0},\quad W=K_0L\left\lfloor
                        H/(p^{200B_*}K_0L)\right\rfloor .
\end{aligned}
\]
Full windows have time W and are split into blocks of \(K_0\) short intervals of length L. Keep the old tail convention. Ordinary short arms still have price and support through \(r_0=p^{o(1)}\). The old transition allowance r can be through \(O(L^{1/3})\) as in the hanging proof, with its original lower bound \(10r_0^2\). Only the additional records will cost through \(3L^C\).

For [the mixed price proof](mixed_savings.md) use \(B_*\) instead of B throughout that proof, and \(b_*\) in place of \(10^9\) in the arm multiplicity bound. Here p is its P. This change increases both positive margins: the last edit costs \(O(p^{30B_*+1})\) insertions against private window lengths at most \(H/p^{180B_*-o(1)}\), while the middle and final panel losses involving the label cap use only powers below \(p^{500000}\) against \(p^{b_*}\). All the original panel exponents and the bound on the number of different labels are unchanged. One has \(H>p^{10^5 B_*}\), so even the smallest windows used in that test have the same lower power margins as before. The cost of replacing one dyadic correction by [a residue-corrected one](shared_edit_reserve.md#4-private-windows-mixed-with-repeated-labels) uses fixed g.

## 3. The additional matching records

Keep every old ordinary and active record, the prepacking to window straddlers, the two global tests selecting enabled labels, and the individual idle fractions of [the focus construction](timed_focus.md#2-initial-packing-and-two-tests-on-a-small-set-of-labels). Its probabilistic selection uses only p,L,H and \(\ln(j+1)=O(\ln p)\). Let \(x_i\) be the unserved mass on rail i before this step.

Add two kinds of records, leaving the greedy matching by decreasing weight unchanged. Both are realized on the nonidle half of each original prefix, as are the old updates.

1. If any two fully contained rail portions i and \(j'\), with different names, are connected by a path through \(L^C\) in \(G_I\), add an ordinary record of weight \(d=|x_i-x_{j'}|\). There is a simple \(a_i,b_{j'}\) path of length at most \(3L^C\) there. Follow the first rail to the path, the path itself, and then the second rail to its last site and erase loops. The reversed *request*, from \(a_{j'}\) to \(b_i\), works as well. If \(x_i>x_{j'}\) exchange \(d/4\) of the unserved mass at i for the same amount of served mass at \(j'\). Both amounts are available even after splitting all prefixes in half, since \(d\le x_i,\ 1-x_{j'}\). Reverse the two names for the other ordering.
2. If the list S for an ordered request in §1 has at least two prices and positive difference gcd at most g, add an active record of weight \(d=\min(x_i,x_{j'})\). Exchange \(d/2\) of unserved mass in each direction. Use an actual price on the forward request, serving that mass and retaining its choices. On the other request use any simple connection through \(3L^C\) as above, leaving that mass unserved. In the loop case \(i=j'\) use just the forward update on \(d/2\) of unserved mass. We can restrict to \(O(\ln(2L^C))\) forward options: start with two prices, and adjoin one whose difference from the first reduces the current gcd as long as it exceeds g. Each proper drop at least halves this positive integer.

Ignore zero weights. The matching can retain several different candidate records between the same names, using at most one incident record per selected name. The equal exchange preserves incoming mass one at the next step. Treat these as independent paths of weighted prefixes, with no need to send a simultaneous disjoint flow back.

On a new ordinary exchange the two coordinates move toward one another by \(d/4\) each before any idle service. The sum of squares falls by \(3d^2/8\). On the new directed active exchange \(x_i\) stays unchanged and \(x_{j'}\) decreases by \(d/2\), or one coordinate decreases by that amount on a loop. The squared drop is at least \(3d^2/4\). Together with [the old updates](timed_focus.md#4-updates-and-the-price-of-available-enabled-arms) these estimates retain
\[
                        \sum_{I\ {\rm in\ a\ block}} E_I\le4j,    \tag{3}
\]
where \(E_I\) is the sum of squares of the selected weights. Any additional service on idle prefixes only decreases the norm.

Each path takes its incoming rail up to and including \(a_i\), uses just the indicated new traversal, then leaves at \(b_{j'}\) on its outgoing rail. All vertices of every such traversal are wholly in I. None can be on a prior portion of this trajectory or a later one. Indeed no old rail vertex before the first or after the last fully included site of that rail is wholly included. Other ordinary and active moves with interval containment use disjoint time intervals. An auxiliary site used at a different interval could only interfere if its duration straddled a boundary of that other interval while meeting its interior. A positive duration wholly inside I cannot do this. In particular all options for a new active update have the required chronological privacy, even when they use different internal portions of other rails.

A previous or future straddler traversal by its owner is handled by the old rule: entrance and exit of a rail at a new update occur at fully contained sites in that update interval. The old proof allowing any such tips still applies. No new actual visit to a window straddler is made except along the old rail retained before or after the movement. No additional entry has to be remembered as an auxiliary visit. These assertions concern one trajectory throughout, including all its retained options.

## 4. Cost and the integrated cover

Charge to a trajectory all sites of the new traversal and of its retained alternatives whenever one of the two new updates is made, with multiplicity. Also charge \(2L+2\) to cover the omitted old edges. Let Z be the total charge summed with trajectory weights, through all windows. Here Z is a number, unrelated to the label set of a geometric test. In an interval a new record f moves total mass at most its weight \(d_f\), at charge \(O(L^C\ln(2L))\) per unit, allowing a constant depending on C. By (3),
\[
 \begin{split}
 Z &\ll L^C\ln(2L)\sum_I \sqrt{j E_I}
      \ll jH\, L^{C-1}\ln(2L)/\sqrt{K_0}\\
   &\le M L^{-C/2-3-c+o(1)} .                                  \tag{4}
 \end{split}
\]
In particular the physical sum of edge counts is still \((1+o(1))M\), by the old total-length calculation and this estimate. For the old records the old proof of the integrated weight estimate is unchanged. A new record of larger weight can be responsible in the greedy matching for covering an old record. Only the weight inequality and common endpoint were needed. The enabled-label estimate, using (3), gives the same \(M/p^{650000}\) allowance since \(q/L\) is unchanged and \(K_0\) increased. The old idle half records the same bound \(O(jH/p)\) in total for disabled labels, independently of its subsequent history.

For clarity, in the weighted count of length still unserved at the ends of the blocks, charge the new changes in full using (4). The old unchanged, idle and remaining movements still use the incoming coordinates for the prefixes and the outgoing ones for the suffixes. A new ordinary swap changes the expected outgoing rail charge by at most \(L|x_i-x_{j'}|\), and a new directed activation does not increase either coordinate. Thus the bound from [the unserved-length calculation](timed_focus.md#5-almost-all-length-is-served) acquires at most \(O(Z)\), still giving \(o(M)\). For the actual-low version the same joint rank payment there applies before summing. An individual interval has no uncharged physical movement at the new price scale.

To obtain (1), for each level \(v\in(0,1]\) use the sets \(\{i:x_i\ge v\}\) in each I. Require a cover of all ordinary crossings and all internal active records, both old types without a window-straddling auxiliary and the new data of §3. The actual ordinary crossings here include the new connections between any two rail portions. Use both ends of each greedy record responsible for one of the required records. By [the integral calculation](timed_prices.md#3-the-update-with-a-remembered-auxiliary-site) the integral of the cover size over all levels is at most \(10\sqrt{jE_I}\). For a required internal record the level is at most its weight, and for an ordinary crossing it is within its weight of a common endpoint's coordinate. Use the **same v** in every I. Some \(u\in[p^{-100},2p^{-100}]\) therefore gives
\[
                     \sum_I L |C_I(u)|
                           \ll p^{100} jH/\sqrt{K_0}.
\]
Also include both ends of every greedy record of weight at least \(p^{-100}\), at additional cost \(O(p^{200}jH/K_0)\) by (3). This proves (1). The crossing and signed assertions follow immediately from the cover, since any violation supplies a required edge or loop.

## 5. Keeping typical trajectories and closing them

Before the long new changes, an individual trajectory uses at most \(2H+o(H)\) edges in total by the estimate \(l_i+l_{j'}+r+2\) per short interval and the unaltered tail. More precisely this bounds all ordinary short movements and portions that have not been replaced by a new traversal. The same estimate on individual blocks and full windows gives \(3K_0L\) and \(3W\), respectively, for this part. Drop trajectories with individual additional charge of §4 above \(H/p^{20}\). By (4) the dropped mass is at most \(Zp^{20}/H\), and even the **length** dropped is at most \(O(Zp^{20})+Z=o(M)\). Every remaining path has length through \(4H\).

The [exceptional-trajectory test](timed_focus.md#5-almost-all-length-is-served) still applies: at most one incoming entry per short interval can be used, the old bound on unavailable auxiliary visits is \(H/L\), and no new interior can contain an enabled label. Drop those exceptional paths too. Discard paths shorter than \(H/p\) and those with too large an unserved length fraction as there.

For one remaining trajectory treat a block with additional charge exceeding \(K_0L\) as entirely unserved. Its length is at most \(3K_0L\) plus its charge. Drop also a full window with additional charge exceeding W, or of actual length below \(W/p^{10}\). The total extra length dropped in these tests is \(O(H/p^{20}+H/p^{10})\), negligible even against \(H/p\). This does not change the trajectory. Every remaining window has length through \(4W\) and every still counted served block has length through \(4K_0L\). The first-type ears may still use the old actual visit in a block no longer counted for service in that window.

In recording arms from \(X_I-C_I\) we can discard those with incoming \(x_i<2p^{-100}\), at total weighted count at most \(2Mp^{-100}\). Discard any recorded start on a covered rail occurrence of (1), costing at most the left side of (1) since each fixed packed arm costs at most one in total incoming weight. Allow additionally the old start and support exclusions at the \(O(jH/L+j n^{o(1)})\) straddler and initial-connection sites of [the hanging test](timed_hanging.md#2-excluding-all-inexpensive-adjusted-connections-between-ordinary-tips), when used. These costs are \(O(Mp^{-90})\), including the arms whose supports meet the covered sites before their last labels. Thus after losing trajectories of total length \(o(M)\), each has lost at most \(H/p^5\) recordings. If using the hanging test's disjoint-component comparison, movements of the new kind and all the choices retained for them have at most \(H/p^{20}\) sites on this trajectory, by its individual charge bound. This is in addition to \(O(Hr/L)\) off-rail sites of the old records. Hence the extra discard of components met by these new movements is \(o(H/p^5)\). The candidate lists for (2) are tested **before** shrinking any selected list for an actual trajectory.

Suppose no disabled receiver gets more than \(H/p^{b_*}\) of the remaining recordings on this path. A raw straddler of a full-window boundary can appear only on the owner there. Thus there are \(O(H/W)\) such sites, whose elimination costs at most
\[
                      O\big((H/W)H/p^{b_*}\big)=o(H/p^5)
\]
arms. The labels are also absent from every new option in §3, by its interval containment. Use [the closing calculation](timed_focus.md#6-one-vertex-on-each-retained-trajectory-test) with the additional losses just specified.

In particular if at least a quarter of a window's length l is in counted first-type served blocks, there are at least \(l/(16K_0L)\) available services. As in [the bounded-gcd test](shared_edit_reserve.md#5-which-transitions-can-therefore-be-counted-in-the-clocks) use the larger of the two lists of actual changes or private ears.

* There are enough independent updates in the former case to keep \(\lceil l/p^{4B_*}\rceil\), since \(K_0L=p^{(D_0+1)B+o(1)}\). Each has positive difference gcd through g. Their sum has that property and excess cardinality at least their count. Extra price is at most \(O(L^C)\) per update, so the family fits price \((1+o(1))l\), using \(l\ge W/p^{10}\gg p^{4B_*}\).
* In the latter case the ear calculation still has elementary prices through \(r_0\), giving the required excess and a unit pair. The occurrence of an ear tip in a previously served block does not make this an instruction to use its earlier change.

All open supports of distinct windows avoid one another, and the remaining recorded arms miss the private windows and every other option in them. Their recording at idle entries uses unchanged portions of the path. A new traversal may visit any wholly contained rail vertex only in its own short interval. In particular no such traversal or option can introduce a visit to another window's arm start or a disabled straddler.

The other windows with at most one quarter unserved length have at least half their length in counted second-type blocks. Their recorded count before discards is at least \(l/(8p)\) by the block threshold. Losing windows with fewer than \(l/p^2\) remaining costs at most \(16p\) times the recording losses, hence \(o(H/p)\). The hypotheses of the mixed test at §2's larger parameters now hold on this physical path, including the remaining common label count through \(H/p^{500000}\). This is impossible.

For each remaining trajectory choose a receiver with more than \(H/p^{b_*}\) records, taking the side with more starts if necessary. Its gate duration is at least \(H/(3p^{b_*})\) by the same clock ordering. The trajectories have total weight at least \(M/(5H)\), and an individual packed arm is counted by at most one unit of weight. Thus the selected union has at least \(M/(10p^{b_*})\) different arms. The choice \(\xi b_*<\eta/100\) gives the required powers with room.

[Checks](shared_full_clock_check.py) and [receipt](shared_full_clock_check.txt) test the directed mass exchanges, paths using other rail portions inside one interval, the cover integral and the scale margins.
