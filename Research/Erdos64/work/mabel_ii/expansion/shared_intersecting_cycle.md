# Intersecting two-exit records on an actual cycle

2 January 2027 UTC. At a bounded initial edge the other two paths need only be disjoint for **one record at a time**. They can have arbitrarily large overlap between records. We partition their physical union into small connected sets, then give each record a new fan using at most three of these sets. This lets the [two-exit comparison](shared_plain_tripods.md) use the [signed test with intersections](radial_ap_overlap.md) in its last panels. The price assumption on the two paths is replaced by a volume and incidence assumption on their union.

## 1. Result

Use the physical, arithmetic, bounded-reserve and signed donor hypotheses of [the private result](shared_plain_tripods.md#1-statement), together with [the growing-bin overlap proof](radial_ap_overlap.md#1-input-and-estimate). Fix \(0<a,c\le1,\ \sigma>0\). There is a fixed \(\delta>0\) such that the following cannot occur at arbitrarily large n.

1. A genuine simple cycle of order \(m\ge n^a\) has at least cm different starts x, each with an edge to a center \(c_x\) outside the cycle. Centers can repeat.
2. From each \(c_x\) there are two paths, disjoint except at \(c_x\), ending at two distinct sites of a union of at most \(m n^{-\sigma}\) disjoint simple donor paths. Donors are off the cycle and may be singletons. The center is outside all donors. These two paths meet no cycle site and stop at first donor visits.
3. The graph of the chosen edges, paths and donors has at most \(m n^\delta\) off-cycle sites. The degree of each off-cycle site **in this graph** is at most \(n^\delta\). The interior crossings of the selected continuations can be arbitrary. No upper bound on their total length with multiplicity is required.

In particular it suffices to have subpower off-cycle degree and subpower cost of the chosen continuations, with donor order at most \(m n^{o(1)}\). In §6 the donors come from another portion of a compact cycle. The assertion here tests two **distinct** donor sites. A long single continuation to one other contact is outside its scope.

## 2. Reducing the overlap to three connected sets

Use \(c_0=c/2\), an integer J with \(c_0(3/2)^J>1\), and
\[
        B=10^5(J+1),\qquad
        0<\xi<\min(a,\sigma)/(10^8B),\qquad
        p=n^\xi,\quad \delta=\xi/4.
\]
Every bound below is for sufficiently large order with these parameters fixed. Write \(b=\lceil p^B\rceil\). Partition the donor paths into consecutive disjoint groups of at most b sites, using their two endpoints as passive terminals, or their only site at a singleton. Off the cycle and donors use the components of the graph of the records. Keep each component of order below b as a small group. In every other component make **large** connected groups of order between b and \(p^{B+2}\).

For this partition take a spanning tree in the component and root it. Choose a deepest vertex with at least b descendants including itself, use that whole subtree and remove it. Each child subtree has fewer than b sites. Thus the chosen order is at most \(1+n^\delta b\). Repeat until fewer than b remain, attaching any nonempty last remainder to an adjacent chosen part. This proves the bounds. Give each large group one arbitrary site as a passive terminal, and give the small groups none. Write Z for all passive terminals. We have
\[
                         |Z|=O(m/p^{B-1}).
\]
Indeed this follows from total order and the donor path count. Discard all starts whose center is now a terminal, at cost at most \(n^\delta |Z|=o(m)\).

Each remaining record can be put in the following form:
\[
 \begin{array}{l}
  \text{its original first edge and two paths from its center to distinct}\\
  \text{passive terminals, disjoint after the center, avoiding the cycle}\\
  \text{and stopping at first terminal hits, in at most three groups.}
 \end{array}                                                     \tag{1}
\]
For a center in a small component keep the old two paths up to their donor sites. An edge from that component outside itself, on these paths, must reach a donor. If both hits are on one donor group, extend in opposite outward directions to different ends. Otherwise use an approach within each separate donor group to its first endpoint.

For a center in a large group A stop the two old paths when first leaving A. Approach their portions inside A from the designated terminal of A and stop at first hit on their union, possibly at the center. Join this approach back to the center on the hit portion, keeping the other original path up to its first step outside A. These choices are disjoint off the center. The latter exit cannot lead into a small group since the original component was large. Within the indicated different large group or donor group continue to its first passive terminal. Thus the new ends are different. The whole operation uses the original first edge, but the earlier outer tips are no longer prescribed.

Give (1) the labels of the groups it actually uses. Every group occurs on at most \(p^{3B}\) different records. It contains at most \(p^{B+3}\) original incoming starts by degree and order. It can be reached directly from at most \(p^{B+3}\) neighboring groups, each accounting for at most \(p^{B+3}\) further starts. These bounds also cover the small-component extensions. Two starts using one common group can be joined to one another through their own records and the common group, using no other cycle site. The price is at most \(p^{B+4}\), since the union has at most six such groups. Take a shortest path in that union. This is only a turn at the two starts. Distinct turns are disjoint off the cycle whenever all their respective group lists are disjoint.

## 3. Arithmetic with up to twelve labels

In [the bounded-divisor batches](shared_plain_donors.md#2-a-bounded-divisor-in-the-labeled-integer-argument) the following parameter changes are valid. We use up to twelve labels per offer, with no label needed at zero. Use a positive target T with
\[
                     p^{101}<T/W<p^{81B},\qquad
                        \ln W=O(\ln p),
\]
W the positive integer cap, polynomially large in p. Require the gcd bound through fixed g and \(|3(V-V)|\ge Wp^{-8}\) after any deletion of at most \(p^{1000B}\) labels. Supply at least \((T/W)p^{15}\) steps. Then a class of common divisor through g supplies every target within fixed additive distance of T divisible by this divisor, without any repeated label.

Here are the detailed changes to [the residue and integer counts](colored_savings.md#2-the-modular-reserve). Stabilize a common divisor per step by successive extra exclusions of at most \(p^{990B}\) sites and keep a frequent divisor, normalizing as in the cited bounded-divisor argument. With \(W'\) the normalized cap, the reduction of the normalized triple difference list modulo any \(m'\le W'\) has at least \(\kappa m'\) members, \(\kappa=p^{-9}\). The normalized list contains zero and has gcd one, so these differences generate the group.

Use \(\alpha=\kappa/10^5\), \(k=\lceil10\ln(2W')/\alpha\rceil\). In one block of k steps keep the running residue set S, with one representation per member. Delete labels used on more than \(\alpha |S|\) representations in the next step, costing at most \(12k/\alpha\) labels beyond any preassigned list of size through \(p^{600B}\). For every difference of two remaining offers, at least \((1-24\alpha)|S|\) old representatives avoid both lists, giving pairs at that difference in the enlarged set. If the set grows by at most \(1+\alpha\), any translation by that difference therefore loses at most \(25\alpha\) times the new order. A triple difference loses at most \(75\alpha\) in the same units. The Cayley diameter is at most \(3/\kappa\) by disjoint translates at every third point along a shortest path. Thus every translation loses below 0.05 of the new order, giving density at least 0.95 by averaging. Without such a step the set would grow beyond the whole group. This gives the required 0.95 coverage in one block.

In combining three blocks bar each label used in more than \(m'/(1000 k)\) chosen representations on any completed block. The additional exclusions cost at most \(12000k^2\) per block. Each of the three pairwise conflicts loses at most \(12(m')^2/1000\) triples at a specified residue sum. Hence the three blocks together cover the entire group. As before the full legal sums on this reserve cover every residue modulo **each** \(m'\le W'\), with different witnesses allowed.

For the integer stage use the normalized target \(T'\) and reserve. Add positive binary choices of size at least \(W'p^{-9}\) to first cross \(T'\), barring all their labels on the reserve. Including the reserve the step count is at most \(\lceil (T'/W')p^{11}\rceil=J'<p^{82B}\). The residue count by largest representatives gives all but \(3kW'=o(T')\) possible integer sums through the target, under preassigned lists through \(p^{400B}\). With three such batches change the heavy-label threshold to \(T'/(1000J')\), using at most \(12000(J')^2\) more exclusions per batch. The missing values cost \(o((T')^2)\) triples of prescribed sum, and each of the three pairwise conflicts costs at most \(12(T'+1)^2/1000\). These changes fit the stated deletion and step budgets. This proves the claim.

## 4. Two turns with disjoint groups

Keep p fixed at \(n^\xi\) for all stages. As in [the first-stop proof](shared_plain_donors.md#3-middle-positions-with-fixed-price-arms) use one bounded reserve with g consecutive options and initial insertion allowance p. At current order M take D the largest dyadic through \(4M/5\) and \(G_j=\lceil M/p^j\rceil\). Stop above D at excess between \(2G_{50}\) and \(3G_{50}\), preserving the reserved edge. All stages satisfy \(M\ge m p^{-154J}\ge n^{a/2}\) and \(M\ge p^{10^7 B}\). The total insertions in this round are \(O(p^{151})\), by the same tunable edit estimate with exponent below \(\xi/2\). Clear a **whole group and every record using it** if hit by any new vertex. Discard starts on insertion endpoints and clear contacts and groups hit by the bounded reserve as well. These losses are at most \(O_g(p^{151+3B})=o(M)\). Current groups avoid the whole current cycle, as every retained group did at the start of the round.

Take
\[
        \zeta=c_0/100,\qquad \rho=\zeta/(10^4 B),\qquad
                       g\ge\max(2000,\lceil1000/\rho\rceil).
\]
Suppose at least \(\zeta M\) valid records are still on the first stop. Use the panel divisions of [the middle-position test](mixed_savings.md#3-the-successive-middle-tests) from lengths near \(M/p^{1000}\) down to \(M/p^{80B}\), splitting into \(\lceil p\rceil\) equal shorter panels per step and dropping remainders and starts on seams. Floors and \(O_g(1)\) original panels intersecting the reserve cost \(o(M)\). A middle record is one using **some** group that also occurs in both an earlier and a later subpanel of this panel. Designate one such group.

At any level with \(\rho M\) or more middle records we have at least \(\rho M/(2W)\) full panels of length W each with at least \(\rho W/2\) of them. At one such panel, test the deletion of any \(p^{1000B}\) group names. Remove from consideration as designated groups all names used on a record meeting that deletion. This costs at most \(3p^{1003B}\) names and \(3p^{1006B}=o(W)\) positions. Every occurrence of a remaining designated group on another record now has all of its groups allowed. A subpanel has at least \(\rho W/(8p)\) of the remaining positions.

Omit positions within \(10p^{B+4}\) of the two subpanel ends. Fix the leftmost remaining j and an occurrence l of its designated group on a later subpanel. Choose one genuine turn using those two records. Also exclude all group names on records touching any of the at most six groups of this turn. This rules out at most \(18p^{6B}\) further positions. Thus there are at least \(\rho W/(20p)\) remaining k later than j and separated from it by more than \(10p^{B+4}\), for which a turn through the designated group at k from some earlier-subpanel position i uses completely disjoint groups from the first turn.

The two single turns and the interlacing reversal at \(i<j<k<l\) are genuine positive savings. Each turn uses at most six groups, and its reversal with a disjoint turn uses at most twelve, so the arithmetic in §3 applies. Using all nonnegative offers from these single turns or such reversals and zero, the signed combination of the three savings gives \(2(k-j)\) as before. This proves the triple-difference count and the bounded gcd by taking two nearby k. We are within §3 since \(T/W\asymp p^{u-50}\) at \(W\sim M/p^u\), \(1000\le u\le80B\). The good panels supply the required number of steps. The arithmetic with the bounded correction therefore gives D, impossible.

Consequently remove fewer than \(\rho M\) such records per level. There remain at least \(\zeta M/2\). Every one of their groups occurs on at most \(2^{80B}\lceil M/W_0\rceil\le p^{1001}\) final panels, \(W_0\) the initial panel width. Here B is a fixed integer chosen before n.

## 5. Full price at many starts without a packing hypothesis

Make the two auxiliary continuations of [the five-contact test](shared_plain_donors.md#4-two-final-stops-and-five-contacts), now at \(G_{15B}\). They insert \(O(p^{45B+1})\) edges. Keep final panels surviving whole on both cycles, and drop groups and records hit as before. The losses are \(o(M)\), since the partial-panel cost is \(O(p^{45B+1}M/p^{80B})\) and the group charge is at most \(O_g(p^{45B+1+3B})\). Wholly lost panels charge their missing edges, of total \(O(M/p^{50})\). Assign each group independently to a uniformly random final panel on which it still occurs. Each record has probability at least \(p^{-3003}\) of keeping all its groups on its own panel. Some choice keeps at least \(M/p^{3004}\) records.

At each final panel use all actual prices between its ends in the union of that panel, its retained records and their groups. Use only edges within groups and on the retained records besides the panel itself. All choices avoid both cycles outside that panel, all other open supports and the reserved portion. The maximum individual width is at most \(O(Mp^{-80B}p^{B+2})\). Indeed each start uses at most three groups of at most \(p^{B+2}\) sites each. The sum of widths is at most \(M p^{B/10}\), by the original total order bound \(mp\), disjoint assigned groups and \(M\ge m p^{-154J}\).

If a panel's difference gcd is zero or above g, its prices satisfy the signed hypothesis of [the overlap test](radial_ap_overlap.md#1-input-and-estimate). At most two records on that panel use the same center, since three initial edges with one center give twice one in two differences. Keep one per center and apply the overlap result with one active bin and the used passive terminals in Z. The two continuations at each center in (1) are disjoint and stop on first terminal hits. They may intersect other records arbitrarily. Use the whole n as bin allowance and an arbitrarily large comparison scale, for example \(n^2\), to make the volume term negligible. All paths in that support are in the panel test without a cap. Thus we pay a constant times one plus the number of passive terminals used. Different panels use different groups and hence different passive terminals. As
\[
                         |Z|\le M p^{-9B/10},
\]
these losses and the \(O(p^{80B+1})\) panels together cost \(o(M/p^{3004})\).

For the excess on the remaining good panels choose one of the two passive ends of every surviving record. While some choice occurs three times, take three such records. They lie in one panel. Use their three initial edges and the union of their approaches to the common site, taking a tree with the three starts as leaves and no other cycle visit. Some pair of leaves gives an ear with price different from its span, since using the middle leaf in the sum of the two adjacent distances always overcounts the outer distance. The ear costs at most \(p^{B+4}\). Discard all records touching any of those at most nine groups, at cost \(9p^{3B}\) per ear. At termination at most \(2|Z|\) records remain. Thus we have at least \(M p^{-3005-3B}\) ears with disjoint interiors and distinct tips. By [the short-change estimate](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions), total excess in the panel price lists is at least \(M/p^{5B}\).

Keep one common difference divisor through g at a factor at most g. The [two-direction sum comparison](shared_plain_donors.md#4-two-final-stops-and-five-contacts) has endpoint loss
\[
                O_g(Mp^{-80B+B+2}p^{B/10+5B})=o(G_{15B}).
\]
The total width dominates \(G_{15B}\). Using the protected correction gives D on one chosen cycle, impossible.

The number of intact starts at the first stop was thus below \(\zeta M\). As in [the density transfer](shared_plain_donors.md#5-returning-to-the-initial-density), transfer each missing start once to a simple member of a symmetric difference at its first disappearance. Keep its entire group list. The groups hit by inserted sites were discarded. Every remaining group still misses the chosen new cycle. Its length is at least \(M/p^{154}\) and the new density is at least 1.5 times the old density. The group labels, order and passive bounds all persist without constructing any new groups in the transferred cycles. After J such rounds this contradicts density at most one, proving §1.

## 6. Compact cycle form

Let C have \(m\ge n^a\) edges and subpower ambient diameter. At different x keep initial edges and two disjoint further paths per center to other C sites, internally off C. Allow repeated centers and arbitrary intersections **between** the records. Suppose the total off-cycle order is \(m n^{o(1)}\), and all participating sites have degree \(n^{o(1)}\) in the graph of these records. For example this holds for paths of subpower length in a graph left after a sparse high-degree deletion.

Then for every fixed c there is a fixed \(\gamma>0\) such that fewer than cm starts have **both** other tips at distance at least \(m n^{-\gamma}\) in circular order. To avoid losing many records in closing one subarc, perform §2 before that closure.

Use parameters for length exponent \(a/2\), density \(c/20\) and donor count exponent \(a/20\). Take \(\gamma<\min(\xi,a)/100\). Otherwise take a cyclic arc P of length between \(m n^{-\gamma}/4\) and \(m n^{-\gamma}/2\) with at least \(c|P|/2\) relevant internal starts, counting edges. Their two later contacts are outside P. Use the open complementary C arc as one donor. Apply §2 with these starts and the original off-cycle sites. The off-P sites have the required degree bound and occupy at most \(m n^{o(1)}\) sites. Thus the group sizes and loads there apply, with \(O(m p^{-B+1})\) passive terminals.

Join the ends of P by a shortest X path of subpower cost. Delete every group hit and all records using those groups, clearing at most \(n^{o(1)}p^{3B}=o(|P|)\) starts. Split P at every return visit, dropping starts there also. Gaps below \(m n^{-2\gamma}/4\) together cost \(o(|P|)\). Some remaining gap closes by its portion of the return into an actual cycle with at least \(c/20\) times its order in valid starts. This cycle has order \(m'\ge m n^{-2\gamma}/4\). Every retained group misses it. The initial volume now fits \(m'p\), and the terminal count is at most \(m'p^{-B+2}\), sufficient in §§3–5. Those sections apply directly with the groups and (1). In particular the two old donor contacts do not have to survive unchanged. This gives the contradiction.

[Checks](shared_intersecting_cycle_check.py) and [receipt](shared_intersecting_cycle_check.txt) concern the two-exit rerouting, record dependencies and price budgets. No numerical ambient order threshold follows.
