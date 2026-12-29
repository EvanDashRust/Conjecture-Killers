# Routing through large three-contact pieces with a bound on the number of changes of rail

29 December 2026 UTC. Written argument for the large scales in [the halving construction](halving_owners.md). The metric used to **choose** a route has nonnegative auxiliary costs. All payments in the proof are on actual simple physical paths. Neither deletion of the entire star of an exterior label nor a bound on its degree is used.

## Setting and claim

Use a growing sequence of ordinary 2-connected bodies strictly below the [one-defect minimum](terminal_comparison.md), with maximum terminal price p. The actual occurrence tree and physical slots are those in [the decomposition](general_pole_geometry.md). Set
\[
          Q=\lfloor p/\log_2^2(2p)\rfloor,\qquad
          H=p^{.99},\qquad T=p^{.10}.
\]
All scales refer to this same p. Apply the halving procedure with a fixed bound R on the original maximum-to-minimum ratio. Use the original stopping rules at \(Q\) and \(R'=10R\). In particular a raw body of maximum above Q can be stopped at its minimum if its own ratio is too large. A small raw body or small two-terminal shore is kept with its actual menu. The purpose is to produce a large interval in the total price on one route. We must allow **the choices of large children to depend on the route**.

Use the following original owners. At a continuing rigid body V with at most one slot above \(p_V/2\), take the logical opening, deleting that one slot if present. Its terminals are the two poles. At a two-large-slot split choose the same continuing crossing as in [the halving note](halving_owners.md#rigid-with-two-very-large-slots), and treat either required nonsingleton side of maximum above Q as an owner. Every original owner has at most four damaged sites in its 3-connected logical host. Its true terminal maximum is at most \(p_V\), and every slot in it has actual maximum at most \(p_V/2\). A slot can be used as a whole independently of other slots on a simple route.

This proof modifies the choices **inside** each owner. It sometimes creates new owners inside that same logical skeleton. The two special adjustments are as follows.

* At a large activated section there are many first contacts a on the section, with private connectors to a three-terminal physical region W, and two exits from W to distinct outside sites y,z. We can generally use **one chosen exit** such that the W turn needed costs at most half the maximum of the current owner. We will keep that W turn as a whole small menu, or if its maximum exceeds Q make W with the indicated terminals a new owner. The remaining approach and exit consist of genuine slots in the old skeleton.
* The number of such jumps taken at full arm price at least H over the **actual selected tree** is \(O(p/H+\log^2(2p))\). Unused choices cost nothing. This permits disregarding all active sections cut only partly and all small-scale remainders very near a used junction.

Specifically, the sum of the logical lengths used on owner spines **in large active sections** at nominal scales \(D\ge T\) is \(o(p)\), as is the total number of logical steps on the approaches and exits actually selected. The remaining portions are in small final sections, apart from \(o(p)\) ordinary losses. We give the data for their separate analysis at the end.

## 1. Preparing one owner

In any owner, original or new, write b for its true physical maximum at the designated terminals. Take a shortest unweighted logical path P between these terminals, of length n. For \(n\le p^{.999}\) keep P as it is and do not create new owners there. Otherwise use the [logical geodesic split](logical_geodesic_split.md#one-moving-split) with [uncapped prices](uncapped_logical.md#2-one-more-test-on-a-child), down to nominal size in \([T,kT)\) for its fixed large splitting factor k. This split is made before changing the route on that owner. Its graph can first be restricted to the terminal core by the original trimming procedure.

Here are the exact estimates used from the split. We spell out the change of normalization because \(b/n\) can diverge in this application.

1. Every bound for the **number** of parents at scale D uses \(O_k(n/D)\le O_k(p/D)\). The root satisfies \(p\le n^{1.005}\) eventually and in particular its initial power cap is valid. For each level the sums charged to simultaneous physical passages are at most b, hence at most p. The extended-cycle test still has bound \(O_k(pD^{.02})\) by its overlap coloring. The same substitutions work in the large-rank test for oversized slots at that level, whose individual costs exceed \(D^{5/4}\). Thus the ordinary discarded spine length, including gaps, is \(O_k(pT^{-.005})+o(p^{.99})\) per owner. Here and below a bounded number of initially damaged sites costs at most \(O_k(p^{.01})\) after the mark recurrence. End edges of different surviving intervals can also be discarded at cost \(O_k(p/T)\).
2. At any one scale D the total number of different exterior labels in that owner is \(O_k(pD^{-.08})\), by the [label bills](logical_geodesic_split.md#rank-accumulated-costs-and-the-escaping-sections). This includes actual P labels. Off-P labels are never restored. At the final cutoff keep the split data for the surviving sections, including whole slot incidences to exterior labels at unmarked sites. The bounds on the physical price cap, the hanging components, initial marks, and the two label counts are the original ones with p in place of the total spine length.
3. Each active section has a full interval of P of length between \(D/3\) and D, with at least \(D^{.97}\) distinct starts a leading to private records. All active intervals in the split are disjoint and no active child is subsequently split. The supports are disjoint off P and the exterior labels. In particular the records at different active sections in this one owner are private away from these contacts. A P label is outside the interval of its own record. No compatibility between different owners has been used in these three estimates.

For each record denote by W its three-contact network from [the successful fold](logical_geodesic_split.md#testing-the-hanging-parts). It is logically 2-connected and a subgraph of the same simple 3-connected host with at most three damaged sites. Its genuine expansion is 2-connected with minimum degree at least two and with at most three possible bivalents, all at the indicated contacts u,v,w. A passage from a to either exterior label h uses an approach to u, a through turn inside W from u to the corresponding one of v,w, and one exit slot. The approach uses \(O(D^{1.005})\) logical edges. It has no vertex internal to W, and no other P site or exterior label occurs internally in the arm. Both the approach and exit consist of genuine original slots. Let B be the W turn maximum and A the whole arm maximum at h, adding the genuine maxima along the approach and exit. Uniformly,
\[
            A\ge B\ge c_0 D^{1.02},\qquad
            |a-f(h)|=o(B),                                    \tag{1}
\]
where \(f(h)\) denotes logical distance from the initial site of P in this owner, so it agrees with position on P. The first inequality about B uses two disjoint approaches to a long cycle in W. For the second, the **logical** distance in W is \(o(B)\) by [uncapped logical detour](uncapped_logical.md) when the distance diverges, and trivially so on a bounded subsequence. The approach and final edge are also \(o(B)\). The distance bound uses an alternative route when necessary and makes no claim that the maximizing W passage is shortest.

Every active interval in which we keep a record below satisfies
\[
                              D=O(p^{1/1.02}),                  \tag{2}
\]
since we will choose a turn with \(B\le b/2\).

## 2. Getting a half-size turn without bounding a hub degree

Make the choices at one scale. Keep at most one chosen exit at each start. The following tests only compare paths in that original owner and use its original price bound b.

* If there is an off-P label, assign one such h. Two records assigned to h with \(B>b/2\) give a path of price above b by replacing the intervening P portion with the two arms. So discard at most one record per label to get \(B\le b/2\).
* For two P labels on one side, take the nearer y and write z for the farther. Orient so \(a<y<z\). There cannot be three records with the same y and \(B>b/2\) for that turn, and with starts \(a_1<a_2<a_3<y\). Take the initial P segment through \(a_1\), use the first two arms via y to \(a_2\), follow P to \(a_3\), use the third record to **its own farther label** \(z_3\), and finish on P. The first two turns alone exceed b. This is a simple terminal route by the displayed order, record privacy and avoidance of the unchosen label in every arm. The reflected orientation is identical. At most four discards per nearer label suffice.
* For P labels straddling a take the smaller of the two W maxima. Two records with both maxima above half are impossible. In order \(a_1<a_2\), use the left label of the first to enter at \(a_1\), follow P to \(a_2\), and leave via the right label of the second. Neither unused label needs to be avoided by the other portions of P.

In particular this test does **not** first insist on the dearer exit at a given record. We classify the remaining records by the chosen **whole** A into large (\(A\ge H\)) and small (\(A<H\)). Remove singleton off-P labels in either class at this scale. The total record discards so far are \(O_k(pD^{-.08}+1)\).

Ignore entire intervals left with fewer than \(D^{.97}/2\) records. This costs \(O_k(pD^{-.05}+D^{.03})\) P positions. Every other interval has at least \(D^{.97}/4\) records of one of the two classes. Declare it of that class. Keep the small records of **all** intervals as potential partners for use below, even when their intervals were ignored in this last count. No new pruning of partners is needed.

## 3. Zero-cost shortcuts

Form an auxiliary graph on P and the actual off-P label sites. Add an edge from a to h for every kept large record, including all scales together. Keep each edge identity. Give each such edge auxiliary cost zero and each P edge cost one. Take one simple shortest path from the start of P to its end in this graph. It lifts physically. It visits each named site once, and uses the fixed choice of exit on each record that it touches. In particular it never has to connect y to z in a record available from a. A shared off-P label on the path connects two different arms. A shortcut may skip a whole previously proposed child occurrence. All subsequent decisions refer **only** to this newly chosen path.

Let \(\pi\) denote auxiliary distance from the initial terminal. On the chosen path \(\pi\) increases by one per P edge taken in either direction, and does not change on a shortcut. At each possible shortcut start \(\pi(a)=\pi(h)\), whether or not the shortcut is taken. Consequently on the interiors of all complete P intervals followed by this route, at most one such site on the route per **distinct value** of \(\pi(h)\) can occur. More explicitly, all vertices followed immediately by a P edge have different values. Ignore the final vertex of each complete interval in making that test, losing at most one of its listed starts. Thus the total length of **fully traversed** large-record intervals at scale D is at most
\[
               O_k(D^{.03}pD^{-.08})=O_k(pD^{-.05}).            \tag{3}
\]
No control on the order of appearances of the labels or on pair multiplicity was used. Partial intervals are addressed below.

## 4. The adaptive tree and the global jump count

Replace each actually used W turn of maximum at most Q by its entire two-terminal menu. It has a unit change and the one-spare margin, just like a small cut shore. A used W turn above Q becomes a new owner, with those two terminals, still in the same original skeleton. Reapply the owner procedure there, with its own maximum b and \(B\le b/2\) for the next new owner. Unpack the other traversed slots into their ordinary children and real joins. The ordinary activation and ratio stops follow [the halving construction](halving_owners.md). This is finite. W nesting strictly decreases the maximum, and whenever we pass from such an owner to an ordinary child, that child's maximum is at most half the maximum of the original rigid body whose skeleton was being used. We charge per such original body, even if the child need not halve the maximum of the immediately preceding W.

Across every parent with designated child actions the sum of child maxima is at most the parent maximum. They can be used simultaneously in a physical terminal route using that parent, with every intervening ordinary step included. In particular on the rooted decision tree of actions above Q, whose weights are these maxima, there are \(O(p/Q)\) leaves, branching nodes, and children of branching nodes altogether. The sum of the losses b minus total child weight, including the weights of leaves, is p. This pays \(O(p/Q)\) unary edges losing at least \(Q/2\).

For clarity, use an extra node for the first-kind owner with a very large slot removed if needed. A unary step entering this node need not halve, but leaving it to any ordinary child halves relative to that initial rigid body. If the first transition is instead from this node to W, it halves relative to the owner. If that first-kind owner's maximum is already at most Q, its rigid parent has no ordinary child above Q on the selected branch and is itself charged as a leaf. The total number of first-kind owners is therefore \(O(p/Q)\), by charging to branches, ends or loss over at most two successive edges. Large cut shores are counted by the same original account: each occurs alongside the large crossing, whose true maximum on its whole slot exceeds \(p_V/2\), even if the crossing contains no single activated body. In that case its whole mass is available in measuring the unary loss. Every W-to-W transition halves. The possible final step from W into an ordinary child costs at most one extra visit per such W.

It follows that the total number of owners in use, including the new W owners, is \(O(p/Q)\). So is the number of traversed slots **in these owners** with an activated ordinary child, counting separately those on approach and exit paths. Indeed the number of owner-to-child edges is bounded by the number of owners plus the total degree at branching nodes. The argument does not require \(O(p/Q)\) for the entire population of small-advance unary nodes in the original halving selection.

For the jumps actually selected in an owner, their full A prices sum to at most the owner maximum b. Thus the total of these prices over owners is \(O(p^2/Q)\). In view of (1) the number of logical steps over all selected approaches and exits is at most
\[
                O_k(T^{-.015}p^2/Q)=o(p).
\]
Counting **jumps** needs a better estimate. Separate out jumps containing any activated ordinary child or new W owner. These number \(O(p/Q)\) by the edge count. Every other selected jump can take its maximum **simultaneously over the whole tree**, since it enters no activated piece and belongs to a specific route through private pieces. These other jumps cost at least H each. Thus the total number J of jumps satisfies
\[
                           J=O(p/Q+p/H).                       \tag{4}
\]

One jump has at most two P contacts. Every active interval partly traversed by the selected path, meaning that some but not all of its P edges are used, contains a contact with a used shortcut. This follows by the path degrees at consecutive sites. Thus by (2) and (4) such intervals cost at most
\[
                  O_k\big((p/Q+p/H)p^{1/1.02}\big)=o(p).
\]
The strict inequality \(.01+1/1.02<1\) matters. Already ignored intervals were charged separately. This pays even for a label restored inside a section of a different scale. It avoids estimating the sum of the lengths of *untraversed* owner spines by p, an estimate which would not be justified after changing the tree.

## 5. Small-record intervals on the chosen path

It remains to pay fully traversed intervals of the small class. For every small record the full price \(A<H\). Uniformly over all these records and owners, for some \(\eta_p\to0\),
\[
                 |a-f(h)| + D \le \eta_p A                    \tag{5}
\]
by (1), since \(D\ge T\). We may increase \(\eta_p\) slowly. Each owner has a coordinate line along its P. Mark the two ends, every P endpoint of a used jump, the coordinate \(f(h)\) of each used off-P label, and both ends of every used P slot whose contents include an activated ordinary child. Use the original coordinates of that owner. There are \(O(p/Q+p/H)\) such marks in all.

Discard from this count whole small-class intervals within \(10\eta_p H\) of any such mark. As they have length at most \(\eta_p H\), their total length is \(o(p)\) by (4), taking \(\eta_p H\to\infty\) if necessary. The surviving intervals lie in uninterrupted runs of P on the chosen route, possibly traversed backwards. Take a small arm in each. If its label is on P, take that arm as a candidate replacing its span. Otherwise use it together with a same-scale small partner at that off-P label. Such a partner was retained in Section 2. This label is unused by the chosen route. Both endpoints of the resulting candidate lie on the same uninterrupted run. Its entire affected span avoids marked positions, by (5). In particular a partner whose interval was not designated for payment may still be used.

Give the candidate value A, or the sum of both A's for a pair. These are actual maximizing prices. The span between P ends is at most \(\eta_p\) times the value. Each candidate's active interval and, for a pair, the coordinate of its off-P label, are within twice that distance allowance from its initial start.

Within each owner select greedily in decreasing value, preventing intersection of the closed P spans or reuse of an off-P label. Any blocked candidate's assigned active interval is within \(6\eta_p\) times the selector's value of the selector's start, either by a span conflict or by the two inequalities at the common label. Since the original active intervals are disjoint, the total assigned length paid by a selector is at most \(O(\eta_p)\) times its value.

All the selections are simultaneous in one physical terminal route. Within an owner this follows from disjoint spans, use of separate records and the fact that no occupied label is used twice. A record serving as a partner cannot be used a second time, since it has one chosen off-P label. A used large arm uses one of the other records. A record's support, including its full W and the open interiors of all its slots, is private outside the listed contacts. Across owners an activated subbody on the current P is not crossed by a replacement. A new W owner inside a selected arm occupies the reserved record, which the small arms miss. Conversely a chosen W owner is connected to the rest only at its two used turn ends **on this route**, with other exits unused. The same argument works inductively inside that owner, including when the parent route traverses that W turn in reverse. One can traverse a whole section or W turn in reverse. Thus the sum of the selected values is at most p. This proves the \(o(p)\) claim on all the surviving small-class intervals.

## 6. The remaining small sections

After the estimates above, any remaining positive linear use of P edges would have to occur in final sections of the original splits at nominal scales in \([T,kT)\). Use only uninterrupted portions of the new route in each owner, deleting the activated P slots. Their count is \(O(p/H+p/Q)\). The total visited P length is \(O(p)\): apart from \(O(p/Q)\) activated slots all those edges lift simultaneously with price at least one each. Buffer the ends of these portions and the occupied label coordinates by \(10 k^4 T^3\), dropping every final section touched. This costs
\[
                   O_k\big((p/H+p/Q)T^3\big)=o(p).
\]
All remaining traversed final sections are used in full, and are clear of an activated P slot and of every used jump endpoint throughout this buffer.

These are the hypotheses of [the adaptive pool argument](adaptive_owner_pool.md), with its \(M=T\). More explicitly, the earlier large active sections have disjoint interiors from all the surviving sections. Their separately occupied labels are on the list just buffered. Each remaining section may use every passage internal to it in place of its spine. Nearby extensions in the pool are on the same uninterrupted run, avoiding activated slots and other junctions. Any extra off-P label reached by an \(O_k(T^{2.04})\)-step approach has coordinate within that distance and consequently misses every occupied off-P label. Actual choices using this rule and disjoint spans and labels within each owner are simultaneous across owners by the same reserved-interior argument as in Section 5. The pool does not require the altered path to be a geodesic. It uses the original P in each owner for all isometry tests.

That argument excludes linear total length in the last surviving sections as well. In total, the logical steps on the chosen spines, approaches and exits, over the final assembly, number **\(o(p)\)**. The estimate includes selected steps whose slots could be very expensive. It is a bound on their number. Actual choices of price within those slots have not been fixed.

## Consequence for price width

Combine this result with the [original halving account](halving_owners.md#counting-visits). If \(p\to\infty,\ p\le Rd\), and the maximum width of a true interval in the terminal spectrum were \(o(p)\), all small terms would have total maxima \(o(p)\). Each offers a unit pair and width at least half its maximum between its extremes. For ordinary terms use the ordinary margin, and for small three-contact turns use the one-spare result. The [explicit sum loss](route_trim.md#an-explicit-interval-loss) at Q is \(o(p)\), since the signed count applies with at most three deficient sites. The same estimate includes the additional small W turns selected in this proof. All those terms are independent on the one chosen physical route.

For avoidance of doubt, the number of ordinary or owner actions above Q in this argument is \(o(p)\) under the assumed width failure. Beyond the owner counts of Section 4 and the \(O(p/Q)\) leaves and branching visits, a nonplain unary expansion either pays an entire other small raw body, pays a nonsingleton small cut shore, or was already counted among the owners. Two singleton cut shores in the rigid case would not give a simple 3-connected skeleton. Each small term is paid once. By [binary steering](binary_frontier.md) the chosen plain runs have bounded length depending on \(R'\), so their total length is \(o(p)\) as well. This proves the count. The unit joins between or outside children of nonbare slots number \(o(p)\), since one chain with k children has at most \(k+1\) joins. This also covers the crossing chains in a two-large-slot cut and the leads in parallel expansions.

Use the minimum in each ratio stop, of total at most \(p/R'\) by disjointness of these stopping nodes and the sum-of-maxima bound. Use any selected prices of the small terms. All remaining unit steps are among the \(o(p)\) steps just charged. We have a terminal route of length at most
\[
                           p/R'+o(p)<p/R\le d,
\]
an impossibility. In particular:

> For every finite fixed R there are \(c_R>0,p_R\) such that every actual ordinary body below N with \(p\ge p_R\) and \(p\le Rd\) has an interval of integer terminal prices of width at least \(c_R p\).

This is a width assertion. The location of that interval is not supplied. The conclusion also holds with one initial owner of the stated three-contact type in place of the ordinary root: start the procedure at that owner and retain exactly the same ratio stops on all ordinary descendants. Its additional visit and the possible first transition to an ordinary child cost only one in the count, even if that transition does not halve the price.
