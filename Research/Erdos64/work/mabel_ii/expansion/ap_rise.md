# Counting lengthening powers on the original paths

2 January 2027 UTC. A strengthening of [the laminar count](radial_ap_laminar.md) in the presence of a disjoint-path budget. In particular an on-rail label can be very close to a served position relative to the price of the arm. This is a true path issue, since a projected image may otherwise pass through that label internally.

## 1. Data and conclusion

Let I run over disjoint consecutive intervals of one or more disjoint bare paths, of summed length m, in number b. For any subinterval use the [whole-interval guard](expander_ap_segments.md#1-statement) at a common allowance H on the physical cost off the original path, with \(t\ge4\), \(g\ge2000,\ H\ge g\). Use a set of records on each I as follows.

* At different starts there are private proper ears with their second tips also in I. The open parts miss all the original paths and one another, and no edge used by an ear belongs to the original paths or another ear. The second tips may repeat. For a record of span s take one true price \(a\le H/4\), permitted by the interval guard. Its underlying path in our application is a bare logical path with its physical length a.
* Require also an alternative at the same ends, usable against any passage made from other records in this interval, such that its price plus a is a dyadic. Only these single-closure comparisons have to hold for this alternative. In particular it may just be the given ear itself when a is a power of two at least two.
* Let W bound the **sum of the prices a** on any list of these records with disjoint rail spans in edges, counting over all intervals simultaneously. No cost bound on the unused complementary options is needed.

For spans above \(h=\lfloor g/8\rfloor\), the total number of records is
\[
                      \boxed{\,O\big(b+(m+W)/g\big).\,}         \tag{1}
\]
The coefficient can be absolute. There is no requirement that \(a\le s\). If all second tips lie in a list of y actual sites, smaller spans cost at most \(2hy\) starts, since each such label occurs at only one position. This additional price is independent of the degree there.

## 2. Count the maximum expenditure below a node

After the bounded loss in [the ordering argument](radial_ap_laminar.md#2-laminarity-up-to-a-small-charge), use its two laminar color classes per orientation. Its subtraction of two crossing identities used only the price bound and distinct starts at spans above h. The omitted count is \(O(b+m/g)\). Work in one class and orientation, separately inside each I. The children of a node i are the maximal intervals strictly below its own. Write \(c_i\) for the number of edges outside its child intervals but inside the node. The physical menu
\[
                     A_i=\{a_i\}\ \cup\
                               \left(c_i+\sum_{j\text{ child}}A_j\right)
\]
includes the unchanged span, using \(\{0\}\) for the empty sum. Every entry is individually realizable, by composition on edge-disjoint intervals, also with a shared tip. The first value cannot belong to the second set by closing that route with the indicated complementary option. Thus
\[
                     |A_i|-1\ge1+\sum_{j\text{ child}}(|A_j|-1).
\]
Use only the physical graph for this disjointness assertion. The construction has not yet been subjected to the price cap.

Write \(M_i=\max A_i\), so \(M_i\ge s_i\) and \(M_i\ge\sum_j M_j\). For any antichain over all the forests together,
\[
                             \sum_i M_i\le m+W .                 \tag{2}
\]
Indeed choose an attaining menu entry at each such node recursively. The actual ears used are an edge-disjoint-in-span list. They avoid the intervening rail edges and each other openly. The unchanged edges cost at most m, proving (2). This is why we need W on a selection and not on the formal sum of every proposed price.

Call a node small when \(M_i\le H\). Its descendants are all small. On a maximal small node, **all** recursive entries are genuine comparisons through the allowance on the replaced part. The unchanged ends and the original flanks are valid even if the surrounding original path crosses the paid set. Every two different prices there differ by more than g. Thus by the excess count, and summing (2) over the maximal small nodes, at most \((m+W)/g\) nodes are small in this class. Using just the old span in this step would fail at a collection of lengthening ears.

The other nodes form a forest with at most \((m+W)/H\) leaves by (2). Break into at most twice that many chains by continuing only to a sole remaining child. On one chain all savings \(s_i-a_i\) are distinct. Indeed if i strictly contains j with equal saving, the j-only change and the remaining outer edges give an option of price \(a_i\) on i, ruled out by its complement. These comparisons are single substitutions on the same whole I, so the savings are g-separated even when \(M_i>H\). If the chain drops by u in original span, the savings have range at most \(u+H/4\). The summed u over these chains is at most m by disjointness of the removed portions. This gives
\[
               \#\{\text{large nodes}\}
                       \le 2(m+W)/H+(m+(m+W)/2)/g .
\]
Combining the classes proves (1). The same proof without complementary prices bounds the number of **small** nodes at which the proposed price is absent from the child sum. Charge a unit only when the union in that node is disjoint. This last assertion does not automatically charge all large nodes when savings may repeat.

## 3. On the terminal family

Take the [maximum family](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together), initially q paths of exactly \(\ell=D^{1-o(1)}\) links in T, and let \(m_*=q(\ell+1)\). Work with their retained bare pieces and the [whole intervals](expander_ap_segments.md) on them at allowance \(H=D^{1-\delta}\), decreasing the fixed positive \(\delta\) if necessary. Take the I of §1 to be the resulting unbroken intervals. Assume \(b\le qD^{o(1)}\). For a family of **bare** ears with open parts missing all the original q paths, the W in (1) can be \(2m_*\). Indeed substitute any list with edge-disjoint spans in those q paths. Two of the spans can touch at an endpoint, but their substituted path uses that joint just once. The resulting q paths are vertex-disjoint, so [the original packing count](expander_ap_returns.md#1-path-budgets) bounds their total order by \(2q(\ell+1)\). This is an estimate on **logical** simple paths and their bare sections. Neither the old paths outside the intervals nor the new ones need to be terminal routes, and a long nonbare price cannot be charged in this manner.

In particular, on-interval power arms to a set of at most \(qD^{1-\epsilon}\) paid sites, with all open parts missing the payment set and those q paths, number \(O(m_*/g)+o(m_*)\) in the bare case. A price of one is harmless. It prevents price one on the child sum since that would require a **different actual edge at the same pair**. The simple graph condition suffices in that case. Small spans cost \(O(gqD^{1-\epsilon})=o(m_*)\) by the fixed g. The assertions can be applied to a bounded number of separate systems with a corresponding constant in the loss.

The same calculation applies on **edited** rails under the following literal requirements. Carry the tested intervals on \(O(q)\) actual pairwise disjoint paths in T. The edges of the tested intervals and each replacement charged to W must be bare, with interiors of the replacements avoiding the whole carrying family and one another. Require the signed test for these new paths, for instance by making the [interval selection](expander_ap_segments.md#1-statement) again on their bare portions of eligible lengths. The total W is still \(O(m_*)\) by the same count. Sites in an earlier removed piece can now be used if absent from the new paths, including their connectors. The number of **intervals** can be \(q D^{o(1)}\). Merely having this latter bound on the number of carrying paths instead of \(O(q)\) would lose a subpower factor on \(m_*/g\).

## 4. Restore arbitrary landing positions in the name count

Use [the off-rail name lemma](expander_ap_names.md#1-setting-and-result) and take \(m=\Theta(m_*)\) sites in \(qD^{o(1)}\) disjoint bare rails of eligible lengths, carried on at most \(Cq\) disjoint T paths, C fixed. At distinct starting sites outside Y take power arms through \(D^{1-\nu}\), \(\nu>0\) fixed, to any \(y\in Y\) where \(|Y|\le qD^{1-\epsilon}\). Y sites can be on these rails. The selected arms have disjoint open parts off the carrying paths and all of Y. Require edge privacy off the rails and genuine simple logical realizations with the physical choices in the price test. Assume no arm uses a marker or an original rail edge. The asserted estimate counts one given list of arms. Then at most \(qD^{o(1)}\) **actual labels** receive all but
\[
                                O_C(m/g)+o(m)                    \tag{3}
\]
of them.

Take the whole-interval test for the bare rails through \(H=\lfloor D^{1-\nu/2}\rfloor\). It leaves \(qD^{o(1)}\) intervals and a common blocking set of order \(qD^{1-\delta}\) at some fixed positive \(\delta\). Put every omitted rail site on the output list as a potential label and discard starts there, for subpower cost per rail. At arms with both ends in one surviving interval, the blocking set can interfere with the interior of at most its own size in arms. Visits to the blocking set on the *tested rail* are permitted. The bare arms of this type are now covered by §§1–3. Among the remaining arms of this type, take a marked one per different label. They are vertex-disjoint including the tips, so each interval through \(J/4\) edges costs only \(O(k^3)\) such labels, by [the short marked-return bound](puncture_rigid.md#4-every-short-marked-return) and the arbitrary-path input. If needed split rails into parts through \(J/4\) **before** the whole-interval test, \(J=D^{1-o(1)}\). For a hypothetical traversal with \(6k\) marked arms the extra length at minima is \(D^{1-\nu+o(1)}\), within \(J/2\) together with the rail. Pay all these labels once.

There remain arms to labels outside their own intervals, possibly on other intervals of the same original path. Color intervals red or blue independently with equal probabilities, and keep the arms from red intervals to sites outside all red intervals. Every remaining arm has probability at least one quarter. Use the off-rail name lemma on the red intervals as disjoint bare paths. For a deterministic choice retaining at least one quarter, if the residual list has size above a fixed multiple of \(m/g\), the summed red order is \(qD^{1+o(1)}\) since g was fixed. Thus the hypotheses of that lemma apply. It pays \(qD^{o(1)}\) labels and an error \(3000m/g+o(m)\) at this stage. Remove **all** arms reaching the paid labels and repeat with a new coloring. If the current list is larger than \(30000m/g\), the list decreases by a fixed factor at large D. After \(O(1+\ln g)\) such steps the remaining size is within (3). The number of steps is fixed for each chosen g and costs no factor of \(\ln g\) in the final error because the arms outside the paid lists remain in the next trial. This proves (3).

The proof uses a bounded number of applications also for a fixed number of separate systems fulfilling these requirements. In particular a matching of private-arm conflicts can be split in two. It does not authorize an open contact with another carrying path. [Checks](ap_rise_check.py) and [receipt](ap_rise_check.txt) include the maximum versus span truncation and coloring estimates.
