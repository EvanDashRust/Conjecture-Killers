# Simultaneous signed counts without an ambient interval assumption

30 December 2026 UTC. Joint version of [the label cut proof](label_edge_cut.md) with [the unsupported-base rule](unsupported_bases.md) and [the failed-arm refinement](weak_two_lead_strands.md#4-consequence-at-actual-deleted-labels). It is a signed bound for **separate actual labels**, with the boundary paid just once. The only additional term lists actual failures in the given geometry. We use [the earlier simultaneous setup](simultaneous_apices.md), and no (V) or (W) predicate on smaller graphs.

## 1. Statement

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Take h actual vertices H and a nonempty family of pairwise vertex-disjoint physical subgraphs \(U_i\). At \(U_i\) choose connected distinct roots. Mark \(d_i\) sites including its roots and all members of H inside it. At every other site require degree at least three using the actual edges of \(U_i\) and any specified additional edges of G to H. Use each edge at most once in that star. Edges not in \(U_i\) are only label incidences. They are never ordinary steps in its terminal price set.

Take \(m_i,K_i,q_i\) for its maximum terminal length, savings including zero, and \(|3K_i-K_i|-1\). Define \(t_i\) by the following local procedure.

* In the actual terminal core of \(U_i\), mark the originally marked sites and the joints of discarded components containing an original mark, at cost at most \(d_i\).
* At a remaining internal bivalent with a direct additional edge to H or two attached components there is no cost. Likewise if one attached component has more than one incidence at the base or more than one specified label edge. All components here are taken after removing the actual terminal core inside \(U_i\). Unmarked ones must see at least one additional label unless they would already violate the smaller one-defect comparison at their joint.
* Otherwise its only restoration is one component with one incidence at the base and one at the label. Charge this base only if every join between the successive ordinary blocks uses a unit edge **and** the entire arm including its two leads offers no \([a,2a+1]\) of consecutive integers. Let \(t_i\) count the charged bases.

Take L large with \(2^L\ge 16(2+\mu)\) where \(\mu\) bounds all simple path lengths in the individual \(U_i\). Then
\[
     \boxed{\displaystyle
        \sum_i m_i\ \le\ C L^{260}
           \left(h+\sum_i(q_i+d_i+t_i)\right).}                \tag{1}
\]
The same bound holds on every subcollection with its own count of labels. Every charged base gives a distinct disjoint raw ordinary block **inside \(U_i\)** with no interval \([a,2a+3]\). Indeed it is a two-lead arm and all its blocks cannot pass, by [the serial calculation](two_lead_spread.md#which-arms-require-the-charge). In particular this conclusion concerns failure in the actual chamber, not a different graph reached by a small-order comparison.

## 2. Restrict first

Use the trimming proof of unsupported bases individually, marking the charged bases and omitting their attached parts, retaining whole permitted restorations elsewhere. Put \(b_i=d_i+t_i\). Each terminal price set is unchanged. For a label in \(H\cap U_i\), distinguish throughout an edge of the original subgraph from an extra edge. Even if the same physical vertex occurs in two roles, every original subgraph edge between retained sites keeps its ordinary role. The local tests use ordinary older P incidences as in the tripod proof. A missing incidence ending on P is an **initial label edge**, not an available ordinary path to P.

Write \(n=\sum_i m_i\), \(Q=\sum_i(q_i+b_i)\). Suppose
\[
                           h+Q<n/L^{260}.
\]
Keep chambers satisfying \(q_i+b_i<m_i/L^{240}\). The loss of length is at most \(L^{240}Q=o(n)\). In particular all retained \(m_i>L^{240}\).

On a longest path \(P_i\) in each, take the preliminary local labels and the greedy five-foot step of [positive matching](positive_matching.md#two-elementary-charges). In particular include \(H\cap P_i\), already marked. Full or exceptional off-path components have all their feet protected by that step. Those still being considered miss H and have at least one specified **additional** incidence to H, or they would have been full in \(U_i\). We keep all additional edges in a chosen whole side, so its single or doubled end test remains valid.

For any union J of H and current additional path labels, use [joint projection](simultaneous_apices.md#joint-projection-budget). A failed fold on a support disjoint from J opens into a power path between distinct sites of J with length at most \(\mu+2\), since the open interior uses only its subgraph's edges. Disjoint supports therefore cost \(2L|J|\) in total. The strict label-order check holds because whenever there is a witness at least one internal vertex of it is outside J. The short auxiliary comparisons have enough order slack by omission of all but twenty sites of a retained path. Nothing here identifies an in-use label with a second copy assumed to preserve dyadic avoidance.

## 3. Obtaining the matches

Use a maximal positive pair matching separately in each chamber. Call a chamber sparse if the matching has fewer than \(m_i/L^4\) records. Suppose the sum of m on sparse chambers is at least \(n/4\). On these chambers form \(J_1\) as the union of all preliminary labels, H and the feet of all matching components. Its size is
\[
                 j_1=O(h+LQ+n/L^4).
\]
On each path all components now having two fresh feet are exact. As in [the corrected small matching proof](label_edge_cut.md#3-the-small-matching-after-new-labels-are-introduced), take a maximal family with disjoint pairs that either fail their fold or touch an old path label by an **ordinary edge** in that chamber. Failures cost \(O(Lj_1)\) altogether.

For a successful one with such a contact, use the three real savings at its tripod. At a fixed depth in a fixed chamber its count is \(O(|J_1\cap P_i|+L^2 q_i)\), since all the path edges in this test are ordinary even when an extra edge also leads to the same label vertex. Sum over the depths and chambers, using disjointness of the physical \(P_i\)'s. After adding both feet of selected bad components, the resulting label count is
\[
                  j_2=O(Lj_1+L^3 Q)=o(n/L).
\]
As before, two-fresh-foot survivors see no previous ordinary P contact. Their one-contact restorations just use original label edges. They must be exact three-spans by [the strengthened short-strand theorem](weak_two_lead_strands.md). In one-fresh-foot components an extra ordinary P contact gives a second folded incidence in addition to the initial label edge. All other needed restorations are the ones certified by [persistence](unsupported_bases.md#3-persistence-of-both-incidences).

Use the twenty-site group comparison separately along these paths. Excluding groups touching \(J_2\) and short remainders leaves \(\Omega(n)\) disjoint groups. The groups' internal supports are outside all labels by the local choice and the marked-site convention. All retained ordinary label contacts, even those at an older H site, were outside the intervals. If two edges of a local support end at an identical physical label from one site they would have duplicated a physical edge, which is disallowed. Failures cost \(O(Lj_2)=o(n)\) groups by joint projection. Success is impossible by the same exact-core test as in the single proof. Thus the sparse chambers account for less than \(n/4\).

## 4. One final fold per selected record

Drop the temporary sets of §3. On nonsparse chambers use the initial labels and [the remote-foot refinement](positive_matching.md#remote-contacts-cost-only-a-signed-signature) and take their union with H as J. Then \(|J|=O(h+LQ)\). In each chamber the ordering at one fixed depth and discards up to the last individual folds retain at least \(m_i/(40L^5)\) records, with disjoint fresh sets and one occurrence per component. Apply the last folds jointly. Only \(O(L|J|)\) records can fail success across the entire family. Drop chambers with more than \(m_i/L^8\) failures, costing \(O(L^9 |J|)=o(n)\) total path length. By [the tripod scans](ancestral_signatures.md#two-scans) and the prescribed-exit pricing in the label cut proof, the cost of removing all records with any additional **ordinary** P contact at J is at most \(O(L^2(q_i+b_i))\) per chamber. Thus the last proper-price selection by one dyadic scale \(D_i\) and the geometric binning are available, giving at least \(m_i/L^{15}\) records with
\[
                      D_i\ge m_i/(L^{10}(q_i+b_i))>L^{230}.
\]
One may reduce the right side by a factor two to include an additive 1 in the denominator. These comparisons use the order of sites on the actual paths only.

Keep the two through four fresh contacts as marked sites of that record's nonapex graph. Its internal stars are retained up to their original additional label edges. No other ordinary P contact remains. The maximum of all simple paths in that graph is at most \(\mu\). With the outermost feet as roots, [persistence](unsupported_bases.md#3-persistence-of-both-incidences) verifies that no new unsupported sites are needed in the successful fold. The single-apex version gives at least
\[
                         D_i/(2C L^{200})-4
\]
signed values there.

Apply [the separated signed-range calculation](unmerged_t3_count.md#signed-count-including-the-first-record-in-every-node) within chamber i. It applies also with a smaller absolute coefficient on \(D_i\). The full passage between outermost feet substitutes in \(P_i\), so the shifted signed sets on a subsequence starting at the first record and with spacing \(20D_i\) in list rank lie in disjoint intervals. This gives \(q_i\ge c m_i/L^{215}\) with an absolute positive c. The surviving chambers account for at least half of n, contradicting \(Q<n/L^{260}\). This proves (1).

## 5. Consequence for hidden long menus

For any subfamily whose members all have \(m_i\ge T\), (1) gives
\[
       \sum_i t_i\ \ge\ \frac{\sum_i m_i}{C L^{260}}
                              -h-\sum_i(q_i+d_i).
\]
No power of the number of chambers is paid. In particular if all other terms on the right after the leading one cost less than half of it, a single simultaneous collection of disjoint failed raw blocks of at least that remaining cardinality exists. This is a volume and occurrence restriction. The order of a block is not a certified minimum price. Neither a repeated use of a folded site nor a root interval assertion is implicit.
