# Light long returns with adjustable accesses to occupied sites

30 December 2026 UTC. A physical-cycle argument using [occupied incidence concentration](occupied_power_bins.md) and [power projection](SignedTripodSaving.md). The visits correcting residues will all be on **one** selected turn of one parent. No simultaneous occurrence of the receiver list in every tested chain is needed.

## 1. Conclusion

Use the stopping path A and domain of [the long matching](long_bare_stations.md), with size parameter n. Equivalently use a path with the score tests in [the occupied-bin lemma §2](occupied_power_bins.md#2-occupied-incidences) and \(O(n)\) physical length off \(O(1)\) protected steps. Let \(D\to\infty\), \(D=O(n)\), \(\log(2n)=D^{o(1)}\). Partition into \(t=O(1+n/D)\) disjoint bins of physical and score diameter at most \(D/128\), first splitting at the protected steps. Assume

* Each record has a baseline simple crossing of price at most \(C D\) between two different bins at two real sites x,y, avoiding A internally. At most C records use any unordered bin pair. Use fixed \(C\ge1\).
* It has an arbitrary list, possibly empty, of eligible receivers h in a third bin on A. For either of its two ends and any eligible h there is a proper return to h at **score at least D**. There are also two proper returns from that same end to h with price difference one or two, at prices at most \(D^{1+\alpha/100}\). The score choice, two prices, and choices at opposite ends can use different routes. Here \(0<\alpha\le10^{-8}\) is fixed. The score tests are at the true indicated tips.
* All choices for any one record are private against other records except at the receivers. They meet A only at the stated contacts. The x,y tips are distinct across records. At a single record different choices may overlap arbitrarily.

Put \(z=D^\alpha\). Apart from
\[
                        O(n z^{-.001})                            \tag{1}
\]
records, **all** eligible receivers are in a common set of size
\[
                       O(n D^{-2} z^{.159}).                     \tag{2}
\]
Also at each bin there are only \(O(z^{.08})\) possible receivers for the records incident with that bin. No upper bound on the number of eligible incidences of a receiver is assumed.

Here and below one can remove a bounded number of classes of choices separately. In particular if a power-saving label set with size \(O(n D^{-\sigma})\), \(\sigma\ge\alpha\), already contains all eligible h and is disjoint from the starts, the preliminary reduction of the next section is unnecessary.

## 2. Preparation and a capped incidence bound

First note the price-one-or-two-change variant of [repeated passive projection](occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts), with no extra visit to a bin. For t disjoint bins of at most B sites, take a simple bipartite bin graph with distinct active tips, allowing arbitrary reuse of passive sites, and two actual prices at most B differing by one or two at the same tips. The links are private except for passive coincidences. The number of links in a dyadic-free union is
\[
                         O(tB^{1-.0005}\log(2t))                \tag{3}
\]
when \(\log(2Bt)=B^{o(1)}\).

In detail, reduce the maximum passive-label degree to \(4B\) by the degree sampling of that lemma, the source of the logarithm. In the capped estimate take \(B'=4B,\ z'=B^{1/2},\ h'=B'/z'\) in the [parent construction](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts). Keep one common change size at constant cost and fix the lower of the two prices on every link. Use only the I (active) bins for the long interior turns and free contacts as in the repeated passive proof. Allow a zero turn at a repeated passive point. No distinctness at passive labels was used in that proof except for a cap on their total incidence count. Its list sampling can use ordinary price classes as in the power-link argument, without any clusters or left-list restriction. The sector peeling, progression process, and simple end graph counts apply with the same parameters. The needed logarithm bound holds by the present assumption.

Omit the modular correction there. Construct the simple end graph with the fixed link prices. Keep a common step W and a common initial residue modulo W and impose a common coordinate residue at each sampled label as in [the end argument](SignedTripodSaving.md#5-extracting-a-simple-end-graph). Take any **even** cycle in that graph, which exists by the same density even after keeping a bipartite subgraph with half the edges. Its progression has even residue since every chain has the same residue, and every sampled turn is zero modulo the even W. On one used chain vary W of its between-label links, using the two stated prices. These are ordinary links, not any of the internal links used to form a parent. The step-one or step-two changes add every even residue modulo W with total extra cost at most \(2W\). This fits well within the common window, so one reaches a power. There is only one visit to each passive label, repeated end sites merely giving a zero turn. This proves (3).

A matching of records to distinct eligible h, using one selected end per record, has size \(O(n D^{-.0003})\). Indeed use both available ends for the bin comparison. Trim conflicts if a receiver is the endpoint of another selected record. A fixed fraction survives since every record points to at most one other such record. On bin pairs used by at most three of the selected end-to-h paths, keep one representative and use (3) with \(B=\lceil C' D^{1+\alpha/100}\rceil\), after choosing an active/passive bin coloring. The other pairs form a noncrossing graph, and after discarding the first and last five receiver positions at each such pair nothing remains. For this last assertion use precisely [the three-tip argument](sparse_arm_labels.md#3-three-tips-on-c): at a receiver in a bin Z the two source bins X,Y are different. For cyclic order Z,X,Y take two earlier Z contacts of type ZX and two later Z contacts of type ZY, avoiding any record repetition. Within each pair of contacts the orders at their source bin are reversed. The four-ear improvement is impossible. The count of extremes is \(O(t)\). Neither path from the same record is used at once. A maximal matching therefore pays this many records and leaves all remaining receivers inside a set of size \(O(nD^{-.0003})\). If a receiver in that set is a source of some record, delete that record as well, at the same order of cost.

Assign any one receiver to each of any remaining subfamily, in any way. By the proof of [the occupied incidence theorem](occupied_power_bins.md#2-occupied-incidences), for either source role the number of distinct (bin,h) assignments is now
\[
                         O(nD^{-.0003}).
\]
Use the same heavy hulls and (3) for the light pairs. We can use the larger price parameter B in (3) with the old bins. In particular this is \(O(n z^{-1/2})\). This last weaker bound alone is needed from now on. A prior label bound \(O(nD^{-\sigma})\) suffices as stated in §1.

## 3. A local supply of changes at many receivers

Fix an arbitrary assignment. In each of its two source roles, all but \(O(n z^{-.001})\) records have multiplicity **greater than** \(D z^{-.08}\) at their assigned pair of source bin and h. We prove this at one role, called x.

First drop from this test any source bin with more than \(D z^{-.08}\) distinct assigned h. By the last count this costs \(O(n z^{-.42})\) records, using the contact cap D in a bin. Suppose the records on the remaining bins assigned to pairs of multiplicity at most \(D z^{-.08}\) exceed a sufficiently large constant times \(n z^{-.001}\). Keep one per original x,y bin pair, and by independent three-coloring retain a constant proportion with x in I, y in J and h in a third color. All chosen h now lie **off both kinds of working bins**, regardless of the number of times a label is requested. The whole argument after this coloring constructs cycles, without taking an order comparison under deletion of those labels.

In each I bin sort the retained links by x and split into consecutive chunks of
\[
                  R=\lfloor D z^{-.01}\rfloor
\]
contacts, leaving a possible shorter last chunk. In each whole chunk select \(4W_0\) disjoint closed intervals between two contacts each, with their assigned receivers equal at both ends of an interval and different across intervals of that chunk. Here \(W_0=\lceil z^{.014}\rceil\). Indeed take the shortest initial sequence up to any repetition, then remove that prefix and all later positions with the chosen label. A step removes at most \(2D z^{-.08}+1\) positions by the two bounds at this I bin. Stop when the remainder is a list of different labels of length at most \(D z^{-.08}\). This supplies \(\Omega(z^{.07})\) intervals, sufficient for the selection.

Reserve the two records of each interval, omitting their baseline links from the next parent construction. This costs at most \(8W_0\) records per whole chunk, a vanishing fraction. The only choices used from a reserved interval are a passage from its first x to h and back to its second x. They are genuine simple paths because of privacy and their one shared receiver, of lengths at most \(2D^{1+\alpha/100}\). Fixing one side and using the two adjustable prices on the other gives a positive change of one or two. The different intervals in the chosen chunk can make these changes simultaneously, with all interiors off the active and passive bins. Different chunks need not have disjoint receiver sets.

## 4. Correcting on just one parent

On the remaining simple bipartite x,y graph use the arbitrary baseline prices. Repeat [the parent construction](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with
\[
      B=\lceil C'D\rceil,\quad h'=B/z,\quad N=\lceil z^{.004}\rceil,\quad
      D_0=\lfloor B z^{.002}\rfloor,\quad U=\lceil B z^{.005}\rceil,
      \quad L=\lceil z^{.120}\rceil .
\]
Here \(C'\) is a sufficiently large fixed constant. The surviving density exceeds the initial threshold \(tB z^{-.001}\) by the assumed fixed large factor. Again \(\log(2Bt)\le z^{.0001}\) eventually. Use only internal I bins of each initial N-edge path to provide its long turns and free contacts. The turns at those bins each contain at least \(B z^{-.001}/100\) unselected intermediate contacts of the original working graph, hence at least one **whole** chunk from §3 strictly in the turn. This uses \(R=o(B z^{-.001})\), and the contacts counted for the turn are among those defining the chunks. Each parent has at least three different such I bins for large z.

Follow the cited sector and class peeling, list sampling and variable progression until the step W, \(2\le W\le W_0\), is reached. As in §2 omit the final residue correction and keep all link prices fixed. In the remaining freely assigned part of each chain set aside one further internal active turn, placing it on its **long** arc. Use one I bin turn as a sector, with the incoming and outgoing links of this particular visit in the same sector, as usual. Holding this one parent independent of every other variation changes the starting cost by at most \(U=o(L D_0)\) and loses at most one position from the extension procedure. Consequently the progression between the two external list entries still begins below \(LD_0/16\) and ends above \(3LD_0/4\). All short sector turns are at most \(D_0/128\) and all links have price at most \(B=o(D_0)\).

As before form the simple end graph. Keep a common step W and initial residue modulo W, and equal coordinate residues modulo W on each sampled bin. Choose one even projected cycle of length k. The sum of the actual chain lengths and linear sampled turns includes every number in
\[
                         [k L D_0/8,k L D_0/2]
\]
in a particular **even** residue class modulo W. The external entries are now fixed.

Use just one chain on this cycle. Its reserved long arc passes through all the other I turns of its reserved parent, so it contains a whole chunk from §3. Each of its \(4W_0\) changes replaces an interval on this turn by one passage via the indicated receiver. Sort by the parity of the change of **baseline** from the unmodified rail to the lower price, and by the step one or two. At least W intervals share both data. Install their lower choices at once. Since W is even, the total baseline change is even. Their independent positive changes now attain every even residue modulo W. The modification, including any choices, has absolute value at most
\[
                    O(W_0(D+D^{1+\alpha/100}))=o(LD_0).
\]
Thus choose a dyadic in \([kLD_0/7,kLD_0/3]\) and correct the initial residue accordingly. The necessary original price lies within the indicated window and is attainable. Every corrected path is at the same two surrounding contacts, and the reserved parent was already fixed on the long arc. These modifications are simultaneous with the progression and all sampled turns. No other chain uses a receiver. This produces one actual dyadic cycle, a contradiction proving §3.

## 5. Counting whole clusters and making the conclusion uniform

By §3, \(O(n z^{-.001})\) records of a given assignment can be discarded so that all others have original multiplicity above \(D z^{-.08}\) at **both** endpoint bins with their h. View a record as an edge between \((X,h)\) and \((Y,h)\) where X and Y are its two bins, keeping ordered source roles separately if needed. Peel any vertex whose remaining degree is below \(D z^{-.08}/5\). At a step removing a positive number of edges, the previous loss at that vertex is at least four times the number now removed. Summing the previous losses counts any deleted edge at most twice, so these additional deletions at most double the initial loss. Each surviving h now accounts for at least
\[
                          c_C D^2 z^{-.16}                      \tag{4}
\]
records by the degree bound on both parts and multiplicity cap C.

The assertions so far hold for **every** one-label assignment on every subfamily. Process records in any order and whenever possible assign any eligible h used fewer than \(\lfloor c_C D^2 z^{-.16}/2\rfloor\) times already. In this assignment no h can meet (4), so at most \(O(n z^{-.001})\) records were assigned. For every remaining record all its eligible labels are saturated. Their number in total satisfies (2). Similarly, impose capacity \(\lfloor D z^{-.08}\rfloor\) on each pair of source bin and h in just one role. The assigned count is small by §3 and all remaining pair choices are saturated. The contact bound per bin gives \(O(z^{.08})\) labels there. Apply to each role and take all three exceptional record sets together. This proves (1) and (2).

The conclusion does not constrain an arbitrary number of arms to a **single** label shared by an entire cluster. Earlier count losses are also needed if proper paths are taken from different private supports rather than from the stated matching. An arm that must use another rail site before its last label is not among the alternatives of §1.

## 6. One local interval already suffices

Suppose an eligible receiver of a record meets one more requirement. From x to h there is a step-one **or step-two** progression of at least \(2W_0+1\) terms, \(W_0=\lceil z^{.014}\rceil\), all at the same endpoints and within the price bound of §1. The y-to-h requirement remains unchanged. It suffices to make this assumption on either one of the two source roles of each record, with no requirement to use the same role globally.

Then the number of records with such a receiver is \(O(n z^{-.001})\). In this variant complete concentration at one label is allowed.

Indeed assign such a receiver to each, using one common rich role at constant cost. Use §2 and discard the same high label-count bins as in §3. There is no need to discard large individual multiplicities. Take the same chunks and choose **one** interval per chunk whose two x sites have equal labels and equal parity of coordinate plus initial price of their progression. Such positions exist since \(R>2D z^{-.08}\). Reserve the two records of that interval. Use the same long fixed parent turn of §4. At the reserved interval install both initial arms toward the common h. The baseline change is even since the subtracted rail span is the difference of their coordinates. On one arm keep the whole progression. Thus every even residue modulo W is available at total cost \(O(D^{1+\alpha/100})\) on this one interval. The same actual dyadic contradiction follows.

For a concrete application take a matching of bare proper returns of lengths between \(4D\) and \(C D\), of bounded multiplicity per bin pair. At one site on each return at distance at least D **along the return** from both tips, suppose a further private simple path leads to an actual site of A outside the two tips. It avoids A and the old returns otherwise, except for starting at its own middle site. It offers a step-one or step-two progression as above, with largest price at most \(D^{1+\alpha/100}/2\), as well as a change of one or two within that bound. The two paths to this receiver obtained by appending the old tails retain the stated progression and have score at least D. For large D the two price caps still fit the bound in §1. The receiver must be in a third bin, or a one-gap comparison improves A. If some receivers coincide with other records' tips, each such record, after assigning its one receiver, has an outgoing conflict to at most one other record. Thinning at cost three removes these conflicts. Therefore this kind of return costs (1) in total, even when many of the extra private paths end at a single site.

This use of an interval requires actual prices at its **fixed** receiver. A merged terminal offering a different label on every price does not suffice.

The [finite controls](check_occupied_light.py) and [receipt](check_occupied_light.txt) check the disjoint repeated-label intervals, parity adjustments, loss under degree peeling and bounded ownership counts. They do not certify the asymptotic projection argument or the comparison inputs.
