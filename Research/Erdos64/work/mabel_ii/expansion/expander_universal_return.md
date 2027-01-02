# Prescribed returns when the endpoints are chosen before the protected trees

2 January 2027 UTC. This gives the return interval at **every** eligible pair in a single fixed compact core, without any list of previously reserved exterior sites. We use it for [a simultaneous area bound](expander_common_front.md) even when many expanding graphs share vertices. Compact in this argument means order h and a fixed positive expansion lower bound.

## 1. The return statement

Let X be a simple dyadic-free graph of order h with expansion at least \(\epsilon_0>0\) fixed. There is no degree or order-comparison hypothesis. Put
\[
    L=\lceil\log_2(2h)\rceil,\quad
    M_0=h/L^{130},\quad M_1=h/L^{120},\quad R=\lceil L^{25}\rceil .
\]
For large h there is a fixed working graph E in X of order \(h-o(h)\), expansion at least \(\epsilon_0/4\), with ordinary link integer H and anchor potential \(\phi\) modulo H. The integer is bounded in terms of \(\epsilon_0\) and has an odd factor greater than one. Use the [two-round skeleton](expander_physical_bags.md#1-use-the-whole-physical-order-in-the-second-round). Let B be its physical central block, that is, the graph after removing the **first-round** hanging groups including those at internal link sites. It is 2-connected. Both \(|B|\) and the number of anchors are \(\Omega_{\epsilon_0}(h)\), and individual link openings have bounded order. Every simple E path between distinct B sites stays in B.

Take distinct anchors a,b and suppress at most two specified whole links. Assume both starts reach the giant and after any further one-site loss at least one surviving start still reaches the giant. Then every integer
\[
               M_0\le m\le M_1,\qquad
               m\equiv\phi(a)+\phi(b)\pmod H                    \tag{1}
\]
is attained by a simple a,b path in B missing the specified openings. This assertion is for each pair and suppression individually. One may prescribe them **after** fixing E.

Consequently in any simple dyadic-free ambient G containing X one cannot have simple a,b passages representing every residue modulo H, of length at most \(M_0/2\) and with open parts meeting B only inside the indicated openings. Choose a dyadic between \(2M_0\) and \(M_1/2\), one passage at the needed residue, and the return (1) after subtracting its length. They give a true simple dyadic cycle. The passage can have arbitrary intersections with X outside B, even when those sites appear in an auxiliary routing test. It is only the two final simple paths that are used.

## 2. A preliminary list with fixed starts

Use only the **first** stabilization of [compact offers §2](expander_compact_offers.md#2-two-nested-stabilizations) at \(f_0=\lfloor h/L^7\rfloor\) new explicit losses per operation. The constant floor \(\epsilon_0/4\) is cumulative relative to X. Each strict increase of H is by divisibility and H is bounded by twice a maximum link price, a fixed constant. This gives E with the stable rule of [the ordinary integer](expander_finite.md#2-geometry-and-the-integer). We use no odd-factor conclusion yet. The count of anchors follows by expansion since every component off them has bounded order. The first-round groups are private at their joints, giving the assertion on B. This block has fixed positive expansion too, by adjoining the groups at one side and using the complement if necessary.

Specify a,b and the suppressions now. Let J be E after those suppressions. It has constant positive expansion by [the suppression proof](expander_finite.md#2-geometry-and-the-integer) at fixed rate. After one ordinary loss a giant remains missing at most a constant \(C_1\) of its sites including the loss. Take
\[
                         k_i=\lceil h/L^{20+4i}\rceil
                                  \quad(1\le i\le5).
\]
Form \(\lceil k_1 L^2\rceil\) disjoint target groups of \(C_1+1\) arbitrary J sites outside a,b. For **each** such group there are two vertex-disjoint paths from a,b into it, by the assumed giant test after a loss, hence by Menger. Take them at cost \(O(L)\) by [short rank](../short_rank.md#1-the-rank-bound). The union S of all these paths has order \(O(k_1 L^3)=o(h)\). Pairs for different groups can overlap. The two final sites of each pair, however, are distinct from the selected final sites of all other pairs.

In E choose a permanent tree of size \(k_1\) by a breadth-first prefix in a fresh quarter-pruning off S and the bounded suppressed openings and poles. Choose a second, moving tree of size \(k_2\) by the same procedure also avoiding the first tree. Use the [direct prefix laws](expander_compact_offers.md#3-contacts-and-costs-at-the-compact-scale): their diameters and the law lengths are \(O(L)\), with visit probability \(O(1/k_i)\) at an ordinary site and endpoint probability at most \(3/h\). Indeed from such a prefix a fixed positive fraction of its order in disjoint paths can reach any half target in that auxiliary graph by expansion. Keep the short ones by short rank and mix against the half targets. Use suffixes after their last tree visits. Every preliminary pair in S misses both trees.

## 3. A small union with rank two

Take **a fresh quarter-pruning of E**, now off just the two trees, a,b and the suppressed openings and poles. This graph \(J_0\) has expansion at least \(\epsilon_0/16\) and order \(|E|-O(k_1)\). The fresh pruning here, as opposed to the actual stabilized floor, gives the bound on the loss relative to E itself. This is an auxiliary graph used only for the entrance linkage, and none of its integer tests is used.

After at most one further loss the giant of \(J_0\) misses at most a constant \(C_2\) of its sites including the loss. Choose \(C_2+2\) preliminary pairs whose final sites are **both** in \(J_0\), possible since only \(O(k_1)\) distinct endpoints can have been lost among \(\lceil k_1 L^2\rceil\) pairs. Their union costs \(O(L)\). After one loss in that union or elsewhere, every one of the chosen pairs still has one intact path. Their intact endpoints include a site of the surviving giant of \(J_0\) by distinctness. Thus in this small union together with \(J_0\) a surviving start reaches that giant.

Take a fixed number greater than \(C_2+2\) of sampled suffixes from each protected tree, all disjoint off the trees, with endpoints in \(J_0\). These requirements cost probability \(o(1)\) by the laws; the first tree's suffixes avoid the second tree by the rank ratio and the other direction is automatic. They miss the specified openings and poles, and a,b, by the omissions in their own sampling graphs. Use the two gates representing the two trees. In the union of \(J_0\), the chosen preliminary pairs and the sampled suffixes toward their gates, every surviving gate is reachable from the surviving giant after fewer than two losses. One intact suffix has its ordinary endpoint there. This proves rank two including unit capacity at the starts and gates. The [short-rank estimate](../short_rank.md#1-the-rank-bound) in \(J_0\) with all other \(O(L)\) sites as extra sites gives two disjoint real entrances, of combined length \(O(L)\), avoiding the suppressions. They end at different trees and use only the final tree contacts. Keep those entrances and hold both contacts; release all unused preliminary material.

## 4. Ending the prescribed route

Use [the later compact steps](expander_compact_offers.md#4-the-later-steps) on E with **no optional exterior stage**. Use \(k_3,k_4,k_5\) for the three fresh trees and \(k_2\) as the reset size of the moving tree. Reserve all actual entrances including a,b, and all the bounded suppressed openings. No use of a later tree, law or join requires the reserved vertices. The earlier law need only avoid the smaller later trees and \(O(M_1)=o(k_5)\) actual costs. If a direct suppressed edge is of concern, its poles are absent from the two initial trees. Reserve its poles as well for all later operations, with a pole inside an already used entrance already forbidden. This suffices since both initial entrances already avoided the edge.

Every actual switch trial is a fresh restriction of the same E in the stabilized history with explicit list \(O(k_1+M_1)=o(f_0)\). The ordinary offers through price R have gcd H by the ordinary step there: three arc differences give the price of each short cycle as a signed sum; the short-cycle test recovers H, and the provisional completion between a,b verifies divisibility of each change. These completions use no ambient passage. The [online arithmetic lemma](../linear_switches.md#2-obtaining-the-exact-required-step-online) takes \(O(R)\) choices, for total cost \(O(R^2)=o(M_0)\). Positive extensions and a final join, each of cost \(o(R)\), leave a nonnegative deficit below \(4R\) on the H grid, supplied by the independent changes. The total off-tree material is \(O(M_1)\), including unused choices. This gives (1). The return lies in B by the first-round joint rule.

Finally take a single link, its genuine passage and the return with that link suppressed. If H were a power of two, every sufficiently large power would have the correct residue after subtracting the chosen price, since \(2\phi=0\). One lies well within the required range, a contradiction. This proves the odd-factor assertion.
