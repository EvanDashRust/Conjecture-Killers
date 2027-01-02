# Matching supports through a one-third path exponent

2 January 2027 UTC. Keep the endpoint paths in [a balanced support](expander_balanced_paths.md) and give every reserve tree the **same** rank using [the path laws](expander_wired_support.md). No additional matching is demanded of the ambient host. In particular a potential obstruction at high degree is covered by the separate concentration branch of the timing proof.

## 1. Statement and scales

Use the host, comparison, and short fan inputs of [the physical width result](timed_width.md#1-result). Suppose \(h\ge n^\beta\) for a fixed \(\beta>0\), and we have the [matching realization](expander_wired_support.md#1-a-connected-physical-graph-with-specified-paths) on h sites at
\[
                     d\le h^\omega,\qquad 0<\omega<1/3.
\]
In this proof \(L=\lceil\log_2(2h)\rceil\). There is one actual site y receiving at least
\[
                           \Omega_k(h/L^3)                        \tag{1}
\]
short arms from different sites in the physical support U, disjoint off y even including the alternatives. Each arm has k genuine independent unit changes for any prescribed fixed k, and all its choices cost \(n^{o(1)}\). With [menus at the preliminary visits](expander_fan_choices.md), this strengthens to
\[
                   \Omega_k\!\left(\frac{h}
                             {L^2(1+\ln\ln(3h))^2}\right).       \tag{2}
\]
The proof uses [the activated fan](radial_terminal_fan.md#1-result-and-scales) with the new scales and geometry below. It does not apply the original support-size guard at a larger exponent without altering the construction.

Take fixed exponents
\[
         \omega<e,\qquad 2e<b_0<b_1<\gamma<1-\omega,
\]
possible precisely with power room at \(\omega<1/3\). Put
\[
   r=\lceil h^e\rceil,\qquad D=\lceil r L^{12}\rceil,\qquad
   M_i=\lceil h^{b_i}\rceil\ (i=0,1),\qquad K=\lceil h^\gamma\rceil .
\]
Use \(f=\lfloor h/L^{12}\rfloor,\ f_0=\lfloor h/L^8\rfloor\) for the usual operation and first-stage budgets. In particular
\[
  |U|=O(hdL^2),\quad |U|/r=o(f),\quad Kd L^{16}=o(f),\qquad
  D^2=o(M_0),\quad M_0=o(M_1),\quad M_1 L^{10}=o(K).             \tag{3}
\]
These estimates have fixed power slack. In contrast, \(|U|/r=o(K)\) is not required. We verify where the stronger earlier inequality had been used.

## 2. Working graphs, geometric trials and terminal counts

Use nested histories with **physical** losses and [endpoint pruning](expander_wired_support.md#2-losses-in-a-history). The optional deletions of logical edges of high hit probability are only for making individual reserve trees in §3. They do not occur in a permanent or trial history. Each physical loss is added to an explicit list including all actual sites required for avoidance in the host. A listed site off the current graph costs one on that list but no physical vertex needs to be removed from the graph.

For a permanent history of \(O(L f_0)=O(h/L^7)\) explicit losses, and any further operation budget as in (3), the current active terminal set is missing at most \(O(L^2\cdot h/L^7)=O(h/L^5)\) of the original \(A_0\). A current working graph is induced in U on its restored sites. Its terminal set is the active one, a subset of its actual sites. An original terminal still present only as an ordinary site on another lifted path counts as zero mass. All later designated terminal sets in a history are subsets. Every subsequent reference to the terminals of a suppressed graph uses **the designated set restricted to it**.

The following consequences of the original terminal proofs remain valid.

* Current terminal expansion and retention have loss coefficient \(B=C L^2\) by (2) there, with no additive loss after a further deletion. In particular any site set containing at most \(a/2\) current terminals and with one or two exterior sites has terminal mass \(O(L^2)\). Use the two rounds of [maximal parts and anchor projection](expander_terminal_trials.md#2-the-skeleton-and-short-connections). Their proofs need just this mass bound and its application after attachments are restored. Inheritance of anchors holds because later terminals are earlier ones, all but \(o(h)\) still present, and a site inside an old private part with one or two poles cannot be protected by the later giant after deleting those poles.
* Interleave [gate cleaning](expander_gate_slabs.md#4-a-cleaned-graph) for up to 20 losses, and removal at their poles of the private openings and hanging parts with simple paths of order r. The explicit cleaning cost throughout one history is \(O(|U|/r)=o(f)\) by (3), using disjoint paths wholly lost at successive steps. After each deletion the connected induced realization of the pruned endpoint graph is a permissible retained subgraph. In particular it cannot stay inside a cut-off private part, by the current terminal count. These are the only long-path charges needed in cleaning. They need not be negligible compared with K.
* Each cleaned graph has the previously required demands through \(O(rL)\) after the indicated suppressions and link prices at most \(r+1\), since \(\ln(2|U|)=O(L)\). The [linked cycle argument](expander_terminal_trials.md#3-a-fresh-cycle-and-a-short-tree-of-prescribed-capacity) gives a cycle through \(\Omega(h/L^2)\) actual anchors in every cleaned graph. Indeed for fewer than \(c h/L^2\) deletions its terminal giant has anchors, the projected anchor sets are connected in the skeleton and intersect pairwise by considering two deletion lists together. These are the hypotheses used for the hitting path and cycle. Only its linked-anchor assertion is needed, not the tree construction from that cycle.
## 3. Keeping the actual contacts available

Every tree in the [closing construction](expander_terminal_closing.md) is now a rank K tree from [the later-tree rule](expander_wired_support.md#4-choosing-a-later-tree-off-the-earlier-suffixes), with arbitrary root. Construct the trees successively from P, the fixed cleaned graph at the end of stabilization, restricting the endpoint graph as in that rule for **each new tree**. Require avoidance of all earlier trees still held and all present off-tree commitments. Do not require the terminal graph used to make one tree to contain the terminal graph used to make a later tree. All must lie inside P. Keep each tree with the law obtained in its own restricted graph. The later-tree rule uses the laws of every still held earlier tree, regardless of how old that law is.

At each stage a constant number of whole trees costs \(O(KdL^3)=o(f)\), and the off-tree material costs \(O(M_1)\). The temporary edge exclusion in making the current tree fits by (3). Sampling from the earlier laws with [the final sampling estimates](expander_wired_support.md#5-sampling-after-later-choices) gives the following.

1. A suffix misses all other held trees except with probability \(o(1)\). Its probability of hitting the off-tree material is \(O(M_1 L^5/K)=o(1)\). Independent samples meet with probability \(O(dL^{10}/K)=o(1)\). No avoidance of the whole list of sites implicitly discarded in a new graph is required.
2. Each endpoint has probability at most \(3/a\) per site. Current and witnessing terminal sets of size \(a-o(h)\) can therefore be required for a constant number of samples. The resulting free joins cost \(O(dL^5)=o(r)\) using the same pruned path support. They do not require a prescribed root in a new tree.
3. At the [initial two contacts](expander_terminal_closing.md#2-an-initial-query-with-a-temporary-tree), include the same suppressions, and explicitly retain the additional exclusions of the indicated poles and joints, ends and prescribed passage during the temporary-tree test, both actual tree selections and their free joins. The terminal graph on the surviving endpoint lifts cannot enter any of the cut-off small parts, by connectivity and terminal count. Hence all the reserve trees and their suffixes are in the required suppressed graph. The preliminary path from the prescribed entrance to the temporary tree still uses the gate diameter there. The two witnesses to each side, Menger in their small union and the eventual two actual contacts follow as before.
4. At [a new ordinary or optional switch](expander_terminal_closing.md#3-short-exits-at-subsequent-switches), select the two or three new trees off all current held material and prepare the fresh cleaned graph off **all** trees and commitments. The same sampled suffix argument applies. For clarity, require the endpoints to be in the active terminal set of the witness after its suppressions. That set still misses \(o(h)\) terminals, counting \(O(rL^5)=o(h)\) possibly suppressed at first joints. Requiring that at least eight endpoints per tree belong to the giant after each list of up to two further losses uses at most
\[
                      O(|U|^2(L^3/h)^8)=o(1)
\]
failure probability, since \(\omega<1/3\). The estimate is before conditioning on the other tests. The sublist construction thus yields short disjoint exits to the needed trees with the previously required contact rules. Gate bounds, not the random-walk lengths, are used inside the indicated suppressed witness.

Change the renewal rule as follows. At the arrival tree, still keeping the permanent tree and present commitments, make a fresh tree of the **same** rank off all of them including the whole arrival tree. Its root can be arbitrary. By the rule above a free join between these last two trees is available, missing the permanent one and all other commitments. Connect the arrival contact to its departure inside the arrival tree, then follow the join to first hit of the new tree. This is the new moving contact. Charge the used pieces when releasing retired trees. The connection costs \(O(dL^5)=o(r)\). With several alternatives at an arrival we can take the same join for all and the separate connections inside the arrival tree. Thus there is no dependence on a prescribed root or a sequence of increasing tree ranks. No-switch extensions between disjoint trees have positive length. Every provisional close is made by the same free joins.

For comparison with the sampling rule, the explicit cleaning losses of a new trial may exceed K. They enter the **terminal endpoint** loss in item 2 and the witness estimates, not the set its suffix must avoid. The latter consists of the genuinely occupied material only. Treating all newly absent sites as occupied would not be justified by (3).
## 4. Congruences and actual activation

Here are the transfers to [the return theorem](expander_terminal_congruence.md). For every cleaned restriction use the graph of §2 with its active names as terminals.

* The short-cycle integer H has the same potential and link-divisibility rules, by the link prices and the gate diameter under two suppressions. Every cycle through \(\Omega(h/L^2)\) anchors has at least that many real transits each costing at least \(H/2\). Therefore \(H\ll |U|L^2/h\ll d L^4=o(r)\). Its monotonicity by divisibility uses anchor inheritance and nested physical realizations, both verified. With parameter \(f_0\) the ordinary changes fit the permanent history bounds.
* In [the exterior subgroup stabilization](expander_terminal_congruence.md#3-stabilizing-the-exterior-subgroup), allow a witness W to have its **own designated subset** of \(A_0\) on its sites with size at least \(a-h/L^3\). Use all the same geometric witness requirements relative to those terminals. The same W with this same subset must certify the offer, including the suppression and eligible starts. This existence condition is monotone by graph inclusion as before. Every canonical current cleaned graph can serve, by the terminal mass bound of §2. Sites that occur as ordinary but inactive terminal names in one graph do not force a change of designation in a witness. Giant and suffix arguments in §3 use only the declared witness terminals and their original physical names.
* The cumulative explicit cost of the subgroup histories at operation budget f is \(O(L f)=o(f_0)\), with room for a further trial. Actual trees and off-tree reservations fit by (3). Every selected route in a later ordinary step uses the same two live contacts after renewal for all its choices. Thus the provisional closure, potential comparison, and [ordinary integer finish](expander_terminal_congruence.md#5-ordinary-prices-and-exact-finish) are unchanged. Switch cycles and initial and optional queries through \(rL^2\) fit. The \(O(D)\) steps before extension cost \(O(D^2)=o(M_0)\), and all later positive extensions together reserve \(O(M_1)\) sites. No new law need avoid more than this off-tree volume.

A bounded stabilized divisor s is excluded as in [the single-block wave argument](timed_width.md#3-a-somewhat-larger-allowance-for-a-compact-support), using the subpower ambient input and polynomial h. The initial block cycles through a chosen edge cost \(O(rL)\), and the additional wave cost is subpower, so the query budget \(rL^2\) suffices.

At \(s\to\infty\) use [service and optional trials](radial_terminal_fan.md#3-service-on-any-list-of-old-passages). The short arms use \(n^{o(1)}=o(r)\) true sites. Each fresh matching can use \(\gtrsim h/L^2\) current links by §2. The preliminary \(O_k(\ln(2s))\) optional visits cost \(O_k(rL^3)=o(M_0)\), and each trial's complete actual reservation is \(o(f)\). Thus the original list of \(O(h/L^7)\) explicit losses and the \(o(h/L^3)\) discarded links in that calculation still fit. The resulting single receiver proves (1) since \(\ln(2s)=O(L)\). Old anchor and opening confinement there only use the stabilized distance rules, the gate cost, and the incidence topology.

For (2) keep the [whole menu per optional step](expander_fan_choices.md#3-the-common-pair-of-trees). Its total extra off-tree cost is \(O_k(t s(q+1) rL^2)=h^{e+\omega+o(1)}\) at most, with \(t,q\) as in [the additive proof](expander_label_batches.md#1-statement), since \(s\le H\ll d L^4\). This is \(o(M_0)\) because \(e>\omega\). The number of touched old openings is \(O_k(t s(q+1))=o(h/L^3)\). All alternatives use the common renewal of §3. Thus the selection with no repeated physical label applies unchanged.
## 5. Consequence at polynomial width

Write \(w=1+\operatorname{tw}(X)\). At \(w\ge n^\beta\) take the \(h\asymp w\) real terminals from [one metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag). At fixed
\[
                     0<\lambda<1/3,\qquad
                                   0<\tau<\lambda/3 ,
\]
at least one of these holds on the stated inputs.

* One site has \(\gtrsim_k w/\ln^3(2w)\) short arms as in (1), and even the lower bound from (2) under its additional proof. The starting sites are in a genuine subgraph of order \(O(w^{1+\lambda}\ln^2(2w))\).
* Sites of degree at least \(w^\tau\) receive at least \(w^{1+\lambda-o(1)}\) short activated arms in total with disjoint supports off their last sites. The last sites have gate duration at least \(w^\tau\) on one minimum linkage.

Indeed test every balanced demand as in [the width proof §4](timed_width.md#4-applying-the-two-tests-at-the-original-width) at order cap \(w^\lambda\). A failure gives the second branch by [the marginal cost bound](timed_width.md#2-numerical-form-of-the-linkage-alternative) and [the long-gate proof](expander_timed_gates.md#1-result) with \(c_e=3\) from [targeted editing](edit_target.md#3-unit-windows-and-numerical-consequences). Otherwise use [the partial matching construction](expander_balanced_paths.md#1-statement) with the individual order cap on every path and \(k'=\lceil\lceil10^{-6} h\rceil/2\rceil\) paths per matching. It supplies the endpoint graph and lifts in §1 with \(d\le w^\lambda\). Choose a fixed \(\lambda<\omega<1/3\), then the input \(d\le h^\omega\) holds at large n.
In particular
\[
              \boxed{\quad w\le (1+\Delta(X))^{9} n^{o(1)}.\quad}        \tag{4}
\]
Otherwise \(w\ge(1+\Delta(X))^9 n^\eta\) along a sequence with fixed \(\eta>0\). Choose \((1-\eta)/9<\tau<\lambda/3<1/9\), contradicting either branch by \(w\le n\). With only the fixed-ratio edit of exponent four the corresponding power is 12. The bound on internal expansion times order of every physical subgraph follows by [the same centroid argument](timed_width.md#5-measured-expansion-and-order-consequences). The proof places no maximum degree assumption on X and gives no independent lower bound on its width.
[Finite controls](expander_wired_check.py) and [receipt](expander_wired_check.txt) cover endpoint pruning, exact lifted walks with overlapping physical paths, the charge on high-probability edges and the common-rank exponent inequalities. They do not replace the graph and law arguments.
