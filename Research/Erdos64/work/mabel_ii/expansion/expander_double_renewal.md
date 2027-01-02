# Renew both endpoints between consecutive switches

2 January 2027 UTC. With the [common-rank law](expander_wired_support.md#4-choosing-a-later-tree-off-the-earlier-suffixes), a reserve tree need not remain at a fixed end throughout the calculation. An earlier law then has to miss only the **new** physical commitments since it was made. This takes the short matching exponent through every fixed value below one half.

## 1. The short support and the changed inequalities

Use the hypotheses of [the matching-support fan](expander_wired_fan.md#1-statement-and-scales), changing the short path allowance to
\[
                         d\le h^\omega,\qquad 0<\omega<1/2.
\]
The conclusion (1) there still holds. We use its original preliminary fan visits, each with just a bounded number of reserved choices. The logarithmic refinement by holding a whole menu at one visit is not needed.

Take fixed exponents with
\[
          \omega<e<1/2,\qquad e<\gamma<1-\omega,\qquad
                           2e<b_0<b_1<1.
\]
Use \(r=\lceil h^e\rceil,\ D=\lceil rL^{12}\rceil,\ K=\lceil h^\gamma\rceil\),
\(M_i=\lceil h^{b_i}\rceil\), and the same \(L,f,f_0\) as there. We have
\[
   |U|/r=o(f),\qquad Kd L^{16}=o(f),\qquad
   D^2=o(M_0),\qquad M_0=o(M_1),\qquad M_1=o(f),\qquad
                              D L^{10}=o(K).                    \tag{1}
\]
No comparison between \(M_1\) and K is used. Physical endpoint-edge pruning, the terminal counts, anchor inheritance, the linked cycle and all gate cleanings in [the working domains](expander_wired_fan.md#2-working-graphs-geometric-trials-and-terminal-counts) use just the first two comparisons and the bound \(\ln(2|U|)=O(L)\).
## 2. Which reservations have to be charged to each law

Each newly held tree is chosen from P **off all current off-tree commitments**, including every option that must remain available. These sites are supplied as physical losses before constructing the tree and its law, in addition to all earlier trees still held. This costs \(O(M_1)\) plus the whole orders of a constant number of trees and the temporary endpoint-edge exclusions in [the later-tree rule](expander_wired_support.md#4-choosing-a-later-tree-off-the-earlier-suffixes). By (1) this fits inside the same operation budget. Thus the suffix law of this tree gives probability **zero** to every such old commitment. Sites off P are also avoided automatically.

Suppose at the time of a free join or an exit sampling, every held tree was made either in this operation or in the immediately preceding operation. If the new commitments in those two operations together cost \(O(D)\), the probability that a sample meets any forbidden off-tree site is
\[
                              O(DL^5/K)=o(1).
\]
This uses [the walk law](expander_wired_support.md#3-an-inexpensive-suffix-law-at-any-k-terminals). It covers new off-tree commitments made out of parts of retired trees too. Whole trees still held are handled by the separate high-hit edge test. The other sampling comparisons are unchanged: two suffixes meet with probability \(O(dL^{10}/K)=o(1)\), and the \(3/a\) estimate per original terminal allows ends in any current \(a-o(h)\) list. The eight-endpoint test after two losses uses \(|U|^2(L^3/h)^8=o(1)\) also at \(\omega<1/2\).

In forming the new supporting graph for a join, exclude the **entire** current list and all held trees, irrespective of age. These lists cost \(o(f)\); see (1). Its missing terminals therefore still number \(o(h)\). A law need not avoid all sites absent from this new graph. Only its endpoint must be in the indicated set, and its suffix must avoid actual reservations and the required tree sites.
## 3. The two moving ends

Use the initial query and [two actual contacts](expander_wired_fan.md#3-keeping-the-actual-contacts-available) as the first operation. Retire the temporary tree except where used. Hold the same physical contact on each of the two actual trees for every choice. At either end the entire current route meets its held tree only at that contact. The retained off-tree price and order are \(O(rL^2)\).

In a subsequent operation call the two ends left and right. The right one advances through the free join, exit trees and switch as in that construction. Keep the left tree reserved. Retire the old right and the used departure tree and any spare tree, keeping all used or still required portions as actual commitments. From the arrival tree renew to a new right tree by the common-rank rule: make the new tree off all current commitments and both entire held trees, and use a private free join. Connect inside the arrival tree to that join, trimming at the new tree. The same exterior contacts work for the two switch alternatives, since the selected pair of exits is fixed. In a no-switch step one can simply join the old right tree to a fresh one.

**Now renew also the left end.** Keeping the entire new right tree reserved, take a fresh tree off all current commitments and both held trees. Use a free join from the old left tree, beginning at its old route contact and otherwise disjoint from the earlier route and the new right tree. Stop at first hit of the new left tree. Keep the same left extension for every choice. Charge the portions used on retiring the old tree, as on the right. Continue with these two new held contacts. In a no-switch operation both joins have positive length because their trees are disjoint.

The two new contacts are fixed before any later operation. They have both been made in this operation. Neither held tree meets any partial route elsewhere. At all times free joins used only for testing a completion can be discarded after the test. Every actual operation uses a constant number of joins and trees and a switch at cost through \(rL^2\), with at most a constant number of retained versions. All its newly committed sites, including required alternatives and the used portions of retired trees, cost \(O(rL^2)=o(D)\). Thus the age and size assumptions of §2 hold inductively, with no union bound over the number of operations.
## 4. Return and consequences

In [the stabilization and activation](expander_wired_fan.md#4-congruences-and-actual-activation) we still have \(H\ll d L^4=o(r)\). Every new left extension is in P, and therefore in the graph of the stabilized ordinary potential. It contributes no exterior correction. In each completed cycle the portions between successive exterior offers are still simple paths between the corresponding anchors in that graph. Disabling all exterior choices except the initial one still leaves a single return inside it. In particular the two choices on an ordinary cycle have precisely the old arc difference, since **all** renewals are common to both.

There are \(O(D)\) operations before the final extensions, including the subgroup phase, the ordinary correction phase and the single-option preliminary visits of [the fan proof](radial_terminal_fan.md#5-a-logarithmic-number-of-labels). Their total committed order is \(O(D^2)=o(M_0)\). Advancing both ends by no-switch operations until the baseline first reaches \(M-4D\) still increments it by a positive integer below D at each step. The final join also costs less than D. The same divisibility and correction through \(4D\) apply. In the extension phase only actual sites used on these two extensions are kept; their total is bounded by the final price plus a constant. Hence all current off-tree material costs \(O(M_1)\), as used in §2. This gives (1) of the fan result, including the same link matching size and subpower arm prices.

Substituting this allowance in [the physical width application](expander_wired_fan.md#5-consequence-at-polynomial-width) gives the same two alternatives for every fixed
\[
                       0<\lambda<1/2,\qquad 0<\tau<\lambda/3.
\]
Here the first branch uses the \(w/\ln^3(2w)\) count. Thus under those inputs, without a bound on maximum degree,
\[
                   \boxed{w\le (1+\Delta(X))^6 n^{o(1)}} .
\]
Indeed a fixed power excess would give polynomial w and one could use \(\tau\) arbitrarily close to \(1/6\) below it. The two alternatives would both fail. This bound alone does not give a lower bound on w.
[Finite checks](expander_renewal_check.py) and [receipt](expander_renewal_check.txt) test the remaining power margins and tree ages under mixed operation schedules. The route and law arguments above use the stated support hypotheses.
