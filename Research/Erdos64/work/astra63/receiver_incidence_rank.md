# The deleted-receiver obstruction requires both a linear rank and many actual power spokes

31 December 2026 UTC. Written strengthening of [repeated receiver degree](repeated_receiver_degree.md#1-the-claim) at the same stopping linkage. The cut controls the number of active positions of an entire retained passage, rather than total lost degree in the component. The power observation uses actual receiver identities.

## 1. Scope and definitions

Use a stopping linkage and portion I of that result. Thus \(n=|I|=\Theta(M)\) and its retained assignments admit \(b_W=o(M)\). Choose the sparse bins with the refinement in §2 below. The same proof works under any hypotheses providing those bins and the uniform proper-maximum upper bound, together with the transfer estimates of the cited proof. No new assumption on the degrees of the receiving vertices is imposed.

For a bounded list T of actual labels in H on the two tracks, take a component W, an assigned fresh start x and another contact \(u\notin T\) different from x. Write \(d=d_T(x)\) for the maximum proper x-to-contact price outside T. Proper always means that no further contact is visited. Restore the entire physical W with its contact incidences.

* Define \(r(x,u)\) by taking a longest proper x,u passage P. Count a maximum family of paths from **distinct internal positions** of P to actual labels in T, internally off P and avoiding all W contacts. Require disjoint vertices except at the final T ends. Maximize the count over such longest P.
* Define \(s(x,u)\) on **any** proper x,u passage, maximizing over the choice of this passage as well. Again take a family of approaches to T from internal positions, internally off the passage and avoiding every W contact. This time require actual power lengths, allowing one and two. Count paths with private open interiors and distinct edges, allowing repeats at starting sites and labels in T.

The claim is that for some bounded T, fixed \(\eta,\alpha>0\) and a sublist on a subsequence of at least \(\alpha n\) different W at distinct assigned x, we have \(d\to\infty\) uniformly and can choose u as above with
\[
                  r(x,u)\ge\eta d,\qquad s(x,u)\ge\eta d.         \tag{1}
\]
The two passages need not be the same and no combined use of their witnesses is claimed. In particular the longest x,u price itself is at least \(\eta d\), and the first rank already forces at least \(\eta d/2\) different logical incidences into T, since a logical slot has at most two physical incidences at a pole. The power spokes can be taken to the same single label on a fixed fraction of this many occurrences, by boundedness of T. In the rank statement one can likewise select a single label, possibly different.


## 2. A slowly growing off-track cut

We may choose the sets of [sparse linkage bins](sparse_linkage_bins.md) with
\[
                              |Z|\log(2+M)=o(M).
\]
Only the off-track set Z is affected. To see this take the [finite outside cut](long_marked_linkage.md#1-results) at fixed small \(\epsilon>0\). It gives a bounded off-track set Z and an exceptional rail set E with at most \(\epsilon M\) sites so every remaining off-track component sees at most a fixed \(r_\epsilon\) rail sites outside E. Also include the parent boundary sites as in [the lexicographic transfer](large_three_socket_descent.md#4-transfer-of-the-linkage-estimates).

Among components off the two rails and Z choose a maximal list with one pair of nonexceptional contacts per used component, each pair on opposite tracks or on one track at logical separation at least \(\epsilon M\), with all tips distinct. Include direct nonrail edges as separate resources. There are \(o(M)\) members by [the full matching exclusion](linkage_matching_exclusion.md#5-all-vertex-disjoint-rungs-on-maximum-score-tracks) and [same-flank exclusion](same_flank_exclusion.md). Indeed the contacts may be joined inside their chosen components independently. Add to S all used tips and **all** nonexceptional contacts of the used components, an \(o(M)\) cost at this fixed \(\epsilon\). Include E as well. Every remaining component now has fresh contacts in just one \(\epsilon M\) range of one track by maximality. Let \(\epsilon\) decrease sufficiently slowly, retaining \(|Z|\log(2+M)=o(M)\).

This supplies the localized initial cut needed in the sparse-bin proof. The later enlargements there add only rail sites to S. The same construction may be chosen at each node before testing the [stopping condition](macro_receiver_stopping.md#3-stopping-quantifiers). Nothing in that choice of a node required the original simultaneous cut to be minimal. The interference property used in the exposure arguments remains true by the original fixed-tolerance finite cuts, not by imposing a bounded contact count per component on this final diagonal choice.


## 3. An individual counting test

Fix x,u and a longest proper x,u passage P with t edges, \(t\ge2\). The use below also allows the extra local deletions of [distant receivers §2](distant_price_receiver.md#2-many-tagged-prices-at-each-assigned-entrance). Thus one may choose additional contacts to drop, none in T and different from x,u. Remove those contacts and every component off the interior of P in the open W interior meeting one of them. A damaged site on P from these deletions has an original approach to a dropped contact, otherwise off P and with no further contact. Count such damaged sites by a. Keep the connected open part at the interior of P. Denote by F the surviving allowed labels outside \(T\cup\{x,u\}\), counting also any allowed original labels now unused with no harm.

We have
\[
 t\le C\left(1+a+|A_{xu}|+\sum_{v\in F}|A_{xv}|
                 +\min(r(x,u),s(x,u))+e_W\right),                 \tag{2}
\]
with \(e_W\) an aggregate error described below. In particular no deleted label occurs on a path now counted as proper. Extra deletions do not change the available longest price of P.

**First comparison.** In this physical open interior, before deleting any incidences into T, let N be the sites adjacent by an edge to a T label. Separate the internal vertices of P from N with a vertex cut C', allowing endpoints to be cut. The minimum size is at most \(r(x,u)\). Indeed take a maximum family of vertex-disjoint paths to N by Menger, trim at the last P visits, and append one edge at each target into its actual label of T. Trivial paths give direct arms. Distinct N sites guarantee the required disjointness and the paths meet no other contact.

In the open graph after removing C' keep the components touching surviving internal vertices of P. Restore C' with edges to them, and the internal part of P itself. Keep only the open component containing that part of P. Now retain x,u and F with all their original incidences to this open part; omit T. Apart from the original a sites, only vertices of C' can have lost degree. In particular no N site outside C' remains, and any component newly attached to a cut site but not retained could have cost degree only at a cut site. All of this is vertex deletion in a physical graph followed by restoring actual edges. No price comparison is made inside a contracted slot.


Apply [the proper terminal-count proof](proper_terminal_count.md#2-counting-all-the-extra-powers) on this actual longest P. The exceptional terms are powers between contacts other than x, counted in boundedly many families, private off their two ends in each family. This proves (2) with r alone. Every exceptional witness is a proper original passage between labels outside T.

**Second comparison.** Keep T and apply the very same proof to P. At each spoke test, on P itself or on the eventual replacement rail, take the power spokes into T separately. Those based internally number at most \(s(x,u)\) for each family. Indeed the replacement rail is still a proper x,u passage through this W, and all the restored choices unfold to actual arms with genuine outer endpoints. A spoke from **either** of x,u into T is instead an exceptional power between two original contacts. All other spokes are charged to the ordinary tagged prices at F as in the original proof, allowing the usual additional exceptions at u.

The charges of off-P components with powers between two extra labels can likewise include T among the possible labels. Each such witness misses P and is still proper. The rest of [the wide and narrow proof](proper_terminal_count.md#3-the-last-class) is unchanged: a remaining component has no power involving an extra label, and the through tests use no extra label internally. This proves (2) with s alone and with the additional exceptional terms involving T. Having selected one P per W, choose the cheaper of the two comparisons there. No comparison is assumed valid on a graph retaining a free substitute terminal for a removed label.

## 4. Aggregate exceptions, including powers much larger than d

Take any linear list with different W and \(d=d_T(x)\to\infty\) uniformly. Use one choice of P and dropped list per W. Across all W every exceptional family as in §3 is private off its **actual** terminal labels, since all such labels lie on the tracks or in Z, and the individual open W's are different components. Only boundedly many families per W are needed as in [the projection calculation](originating_rail.md#2-an-aggregate-projection-bound).

Between two labels outside T a proper witness has price at most \(2d\) by reaching its interior at first hit from x, or directly from the definition if one end is x. Hence for \(D\le d<2D\) all these exceptions cost \(O(M\log(2D))\) witnesses by the usual fixed-power projection. Summing the record losses with at least \(\eta D\) exceptions in such a band costs \(o(M)\) for fixed \(\eta>0\). The resulting uniform \(o(d)\) assertion follows by diagonalization.


For an exception touching T the price may be much larger than d. We count **all** these witnesses without dividing into d bands. Fix their end \(z\in T\) and one of the boundedly many families. Witnesses to Z cost \(O(|Z|\log(2+M))=o(M)\) since doubling prevents repeats at one power and all prices are \(O(M)\). For witnesses to track labels use coordinates on a fixed actual lift of each rail of total price \(O(M)\). Split the rail at z when necessary. At each remaining endpoint coordinate j put \(j+p\), p the witness power. These integers are distinct. Equal coordinates with equal power would double, except for impossible duplicate unit edges. At different coordinates equality forces a simple cycle with the two passages and the intervening rail gap at twice the larger power. Both witnesses are private off their endpoints and the chosen rail segment omits z. This works irrespective of the number of witnesses at j. There are \(O(M)\) possible integers in total, and T is bounded.

Thus all terms meeting T together cost \(O_T(M)\); this is \(o(d)\) per W after \(o(M)\) exceptions. Together with the first calculation, (2) has \(e_W=o(d)\) on the retained list. The estimates permit arbitrary choices of these single tests per record, even after a list of forbidden signatures is given.

## 5. Iteration

Replace \(j_T(W)\) in [the iteration](repeated_receiver_degree.md#3-delete-labels-only-in-the-counting-comparison) by
\[
             J_T(W,x)=\max_{u\notin T\cup\{x\}}
                              \min(r(x,u),s(x,u))
\]
with zero on an empty choice. Suppose (1) fails on all subsequences. Thus with any fixed bounded T on a list of uniformly diverging d, \(J_T(W,x)=o(d)\) outside \(o(M)\) records. Multiple assignments of one W can be split into at most four lists before applying the comparisons.

For the tagged lower count choose u attaining d, with no extra deletion, in (2). This gives tagged mass \(\Omega(d)\) outside T. For the two width tests on local labels outside T choose the stipulated x,u passage and extra deletions in (2) instead. In the local tests one still measures just routes through permitted incidences **outside T**. The max of all such proper passages is between d and \(2d\) by the first hit observation. No statement about small damage on the graph after deleting all of T is necessary: the replacement inequality (2) already supplies precisely the upper bound on t needed in those tests.


Explicitly, the [local sparse-bin and signature argument](distant_price_receiver.md#3-neighborhoods-on-the-same-track-cannot-take-all-the-tagged-mass) uses only x-to-label records outside T. Their proper menus are unchanged on omitting the other incidences. The original reference rail may of course retain a site of T. When discarding a further set of labels in that argument, the affected positions a on the specified longest R are bounded by positions of approaches to those labels exactly as in [its two cases](distant_price_receiver.md#4-selecting-two-usable-contacts). The cut or power term of (2) is separate and negligible in each. The other geometry, selection and guarded counts have the same simultaneous realizations. The proof of distant choices and their fixed positive density per record therefore applies with these inputs.

Finally the [bounded-price test](repeated_receiver_degree.md#2-no-bounded-list-can-exhaust-the-high-choices) did not use any assumption on \(j_T(W)\), and still gives a fixed positive fraction of assignments outside every successive threshold. The [iteration without multiplying losses](repeated_receiver_degree.md#4-iteration-without-multiplying-the-losses) now contradicts [the many-label test](many_distant_choices.md). This proves (1).

The conclusion requires two sorts of witnesses on the same W at the same pair x,u but does not assert their union is disjoint, that all powers are of order d or that all activated bases of power spokes are different.


## 6. Keeping the distinct position behind each power leg

In fact we can require a stronger additional conclusion in (1), decreasing \(\eta,\alpha\) if needed. For the same x,u take one proper x,u rail P, possibly different from either in §1. On it there is one label \(y\in T\) and one of the following two families of at least \(\eta d\) systems.

* At different internal sites of P there are private power spokes to y.
* P is longest. There are distinct internal sites \(v_i\) and other internal sites \(h_i\ne v_i\), the latter allowed to repeat but disjoint from all \(v_i\). For each i a tripod with feet \(v_i,h_i,y\) meets P only at the two indicated contacts and has no further external contact. Open tripods are disjoint. All the \(h_i\)'s are earlier than their corresponding \(v_i\)'s, or all are later. In genuine physical lengths, if \(q_i\) is its \(h_i,y\) length, \(l_i\) its \(v_i,y\) length and \(f_i\) its \(v_i,h_i\) length, then
\[
            q_i\text{ is a power},\qquad
            |l_i-q_i|< f_i \le |\operatorname{pos}(v_i)-\operatorname{pos}(h_i)|.
\]
In particular one obtains the actual arms of prices \(l_i\) with distinct starts and the arms of prices \(q_i\) from the other starts on that same rail. The two usages on one tripod may share a tail and are separate tests.

To prove this, in the second comparison of §3 replace \(s(x,u)\) by the largest size of either family just described, maximizing over y and both directions. A constant factor depending on the fixed cardinality of T is allowed on **this term only**. Equivalently, before pigeonholing y, allow different actual labels of T, retaining the absolute constant in (2). The latter convention makes all small exceptional comparisons independent of the number of labels. The checks are as follows.

* Direct incidences to T on the original rail have price one, with at most one per site for a fixed y.
* In charging the off-rail components with a power to T, keep just components receiving an assignment and a different chosen assigned site for each, exactly as in [the assignment proof](proper_terminal_count.md#2-counting-all-the-extra-powers). Their total assignment count is bounded by four times the number of these components plus an ordinary menu charge. A witness hitting an **end** of the rail is exceptional as before. Use the first family at a powered internal site which is itself the chosen assigned one.


* In each remaining such component let \(v_i\) be the assigned internal site, \(h_i\) the start of the power path. Reach the open part of that power inside the connected component, stopping at the first hit, using the assigned incidence to enter. This gives the indicated tripod since the hit is internal to the power. The strict inequality follows from the positive length of the common leg to y. The upper bound on \(f_i\) follows by replacement on the **original longest** P. These use different components. To make the two sets of positions disjoint, color the sites independently with two colors and retain one prescribed color at each \(v_i\), the other at \(h_i\). This retains at least a quarter for some coloring. Keep one orientation. The count losses here do not depend on the prices.
* In the last comparison on a replacement rail, the power offers to T in [the narrow construction](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path) already have distinct internal stations and private supports. The first family suffices. They avoid all the original external contacts internally after the final incidence is restored.

For every fixed T, a uniform little-oh bound on this stronger test therefore suffices in exactly the same iteration, including its local deletions. It is also possible to retain the longest-rail rank in §1: take the minimum with that rank in (2) as before. Family 2 gives its own disjoint longest-rail rank directly. Family 1 need not use a maximizing rail. At the very end one may choose a common label in T and one type of family on a positive fraction of the W by pigeonhole. Every one of these witnesses is in the old W, with no implicit use of a slot in a new physical location.
