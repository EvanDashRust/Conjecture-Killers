# A bounded all-pairs patch in a bare return core with sparse exterior labels

Use an actual opening G of a least ordinary weak-singleton failure. Write M for the global opened circumference and \(L=\lceil\log_2(2M)\rceil\). A patch here is a finite 2-connected graph on at least three vertices with **difference gcd one or two between every two distinct sites**, using its genuine internal simple paths. We only need bare patches.

## Claim

Consider a sequence with \(M\to\infty\). Let H consist of h actual sites including both marker ends. Let R be an induced return core in \(G-H\) on a specified set of sites A. We keep the sites of A, including any isolated ones, and all vertices and edges lying on paths between different members of A. Write \(r=|V(R)|\). Assume
\[
       H\cap A=\varnothing,\qquad
       h L^2=o(r),\qquad
       \#\{x\in R:\deg_R(x)<2\}=o(r).
\]
If all edges of R are bare, then R cannot avoid patches of every fixed bounded order. Equivalently on such a sequence some uniform order bound suffices for the presence of a patch eventually. The bound is not evaluated.

This adapts [the all-pairs supply](weak_all_pairs.md) to the case where arbitrarily large hanging components may be present. Their sites are not included in r. The difference from restoring all their stars as damage is important at a high label.

## A mixed projection estimate

We first record a consequence of the [power connector argument](signed_connector_packing.md). Let Y be another set of sites disjoint from H. Consider supports private outside \(H\cup Y\) giving genuine path prices from one fixed site of Y per support to H, with no label internally. The final H site can vary with price. Each support offers an integer interval \([a,b]\) of positive prices, with \(s=2a-b\le B\) for a fixed integer \(B\ge2\). Assume each contains an actual power at least two. Then their number is
\[
                         O_B(|Y|+hL^2).                         \tag{1}
\]

Use throughout the [private power projection](simultaneous_apices.md#joint-projection-budget) on the specified actual labels, including the polynomial root path bound of [the chamber argument](common_label_chambers.md#private-chambers-and-complete-physical-folds). A price exponent costs at most twice the number of labels. All powers here use \(O(L)\) exponents. For \(a<2B\) choose the first available power at least two, of size at most \(4B\). This costs \(O_B(|Y|+h)\).

For \(a\ge2B\), four supports at one \(y\in Y\) yield a power opening between H sites, using y internally. To check this choose powers \(p_i\) in their intervals. Equal powers immediately suffice in pairs. Otherwise sort \(p_1<p_2<p_3<p_4\). If no pair gives a power in its sum interval, that interval for \(i<j\) lies strictly between \(p_j\) and \(2p_j\), since it contains \(p_i+p_j\). Thus
\[
              1\le a_i+a_j-p_j<(s_i+s_j)/2\le B.
\]
In particular \(s_3\ge3-B\) and comparing \(i=1,3\) to \(j=4\) gives \(|a_3-a_1|<B\). But \(p_3\ge4p_1\) and \(p_1\ge 2B\), so
\[
              a_3-a_1\ge (4p_1+3-B)/2-p_1>B,
\]
a contradiction. In this test each endpoint can use the actual label realizing the chosen price. Equal H endpoints would give a true simple dyadic.

At most \(O(hL)\) sites of Y can therefore have four or more such high offers, since one power from each gives private H openings. Denote these sites by \(Y_0\). All offers at \(Y_0\) now use labels in \(Y_0\cup H\), so their own available powers cost \(O(hL^2)\) by projection. At the other sites there are at most three high offers each. This proves (1).

## Arms and a second deletion

Suppose there is no bounded patch along a contrary sequence, passing to a subsequence with least patch order tending to infinity or no patch present. An off-R component of \(G-H\) touching R has exactly one joint there. Indeed any two distinct sites in a return core admit disjoint links to different A sites, allowing trivial links. A one-site separator cannot block both starts, since the surviving start can reach A on one side of a defining path. So an excursion between two R sites would lie in R. This argument also puts every edge between R sites in R.

At each R site with an outside incidence, designate one offer to H. Use a direct incidence in preference, with its bare unit or weak interval. Otherwise use a hanging component at that joint. It sees H by the original three-neighbor condition. Retain all its edges and incidences at full physical prices, keeping the joint and merging the H ends to one new vertex. The [single-joint test](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives a true weak interval \([a,2a+1]\) on success, with a possibly varying actual H endpoint. Its order is strict since the other R sites are omitted. Every failure gives a real power opening by the [complete fold](common_label_chambers.md#private-chambers-and-complete-physical-folds). The supports, one per joint, are private off H and each meets R only at its own base. Thus there are at most \(O(hL)=o(r)\) failures, to be counted as exceptional sites.

The sum of degrees in R is at most \(4r\), by the subgraph comparison below N. Take a subsequence and remove a further set \(Y\subset R\) of \(o(r)\) high sites so that the degrees in \(F=R-Y\) are uniformly integrable. As in [the degree truncation](logical_clique_packing.md#deleting-a-sparse-set-and-taking-the-local-limit), take limits of the sums per r at each fixed degree in R. Increase a degree cutoff sufficiently slowly that the sums up to it converge to the sum of these limiting values. Delete the sites above the cutoff. The new degrees are bounded above by the old degrees on the retained sites, proving the assertion. For any \(o(r)\) sites of F their fixed-radius neighborhoods in F have size \(o(r)\), by iterating the degree-sum estimate.

Every missing incidence from F to Y offers an actual unit, since R is bare. Except at \(o(r)\) sites the following hold.

* At most one incidence to Y is present. Otherwise select two from each such site, giving private two-step paths between Y sites at cost \(O(|Y|)\).
* A site with an offer to H cannot also see Y. Indeed the two arms would give a private power from Y to H by adding one edge to the unit or weak arm. Apply (1).
* The degree in F is at least two. Apart from the first two exceptions, a failure requires degree below two already in R, or a bivalent of R losing one edge to Y with no H offer. Such a bivalent has an outside incidence by the original degree condition, so it was among the failed tests.

At every nonexceptional site with an outside incidence in G designate the H offer or the unit to Y. Call such a site a terminal. Include the original failures among the exceptional sites. Every retained bivalent outside the exceptions is a terminal.

## Passing the finite tests to one rooted law

For each fixed k, at most \(o(r)\) pairwise vertex-disjoint F paths of length at most k between distinct terminals can offer a dyadic after adding their two chosen arms. Paths using just H openings cost \(O(hL)\), since all open supports are private. Paths using just Y openings cost \(O_k(|Y|)\) since all such lengths are at most \(k+2\). For the mixed case the entire bare path plus two arms has signed cost at most \(k+2\), possibly with a different H name at each price. Apply (1) at \(B=k+2\). In each case a repeated final label closes an actual physical dyadic. Taking a maximal disjoint family gives \(o(r)\) sites hitting every such offending path, since k is fixed.

Choose uniformly in F. By degree truncation and subselection there is a unimodular locally finite limit of finite expected degree as in [the bounded-patch argument](weak_all_pairs.md#bounded-patches). Mark the terminals and record unit versus weak. For a weak arm allow the low to converge to infinity, using its finite truncations in the local convergence. This gives a consistent marking by positive integers or infinity. Almost surely every bivalent has an arm, every site has degree at least two, and no finite patch occurs. For each fixed k, the neighborhoods in F of the exceptional sites and the offending-path hitting set disappear in the limit. A finite occurrence can be checked in a sufficiently large rooted ball, using countable exhaustion over the radius and truncations.

In particular the elementary hypotheses of [the one-exception lemma](leaf_gcd.md#statement) hold, including for the moment marks with infinite low. No two terminals have a two-step path between them. Adjacent terminals must both have units, and two sites each in such an adjacent pair cannot have a six-step path between them. These assertions use tests which would fail at **all** positive finite weak lows. In the two-step case both units give four and with one or two weak arms the signed cost is at most two. In the adjacent case one weak arm already gives signed cost at most one. The paired six-step case gives eight. The bare graph has no square or octagon.

Therefore the rooted component is infinite and no one-site deletion has a nonempty finite side. Otherwise in a finite component, or inside such a finite side with its joint, take a nonbridge leaf block away from any prescribed joint. Such a block exists by minimum degree two, since any leaf block consisting of a bridge away from the joint would have a leaf vertex. If there is just one nonbridge block with no other block, take it. All bivalents in the block except at most one attaching site have the required arms and elementary exclusion tests. The one-exception proof uses only those tests, so the block is a finite patch, impossible. Every vertex now lies on a double ray by Menger to growing spheres and local finiteness.

## Removing infinite prices

There are almost surely no infinite-low terminals in the rooted component. Otherwise on the invariant occurrence event there are infinitely many. A finite nonempty equivariant set in an infinite unimodular component is impossible by sending one unit from every site to nearest members. For some fixed integer a on an event of positive probability there is a pair at distance at most a, by countable exhaustion. Apply the same transport to the sites of such pairs. There are infinitely many pairs, and local finiteness gives two pairs \(12,34\) at cross distances above \(10a\), all four marks having infinite low.

Take shortest paths for \(12,34,13,24\), of lengths \(d_{ij}\), and bound their lengths by some fixed k on a positive-probability subevent. This is a finite witness with arbitrarily high lower prices at the four sites. For example require \(l_i\ge 4k\) in the finite approximants. If no path gives a power, put \(P_{ij}\) the preceding power at low \(l_i+l_j+d_{ij}\) and \(r_{ij}=l_i+l_j+d_{ij}-P_{ij}\). Since both arms are weak,
\[
                    1\le r_{ij}<d_{ij}/2,\qquad P_{ij}>7k .
\]
Consequently
\[
\begin{split}
  P_{13}+P_{24}-P_{12}-P_{34}
    &=d_{13}+d_{24}-d_{12}-d_{34}
                      -r_{13}-r_{24}+r_{12}+r_{34}
\end{split}
\]
is positive and at most \(2k\), impossible by divisibility by the smallest power. Thus every such finite occurrence contains a violation within k. The four tests have no disjointness requirement relative to one another. Since all fit in a bounded ball on a further positive-probability subevent, this contradicts the disappearance of neighborhoods of the offending-path hitting set. This proves price finiteness.

## Closing the bare comparison

All the arm tests of [Theorem 1 of the marked apex law](weak_apex_law.md#data-and-conclusions) now hold in the limit, by countable exhaustion with finite prices. If terminals occur with positive probability, condition on this invariant event. The law remains unimodular with finite expected degree. Thus the component is 2-connected and one-ended, and the changes on double rays have gcd one or two. By [the finite collar argument](patch_menus.md#a-fixed-list-from-one-ended-graphs) it contains a finite all-pairs patch. Briefly truncate a finite set of witnessing changes at their first entrances to the remaining infinite 2-connected block beyond a connected hull of the changes. A finite 2-connected collar supplies two disjoint links to the two entrances from any pair of boundary sites. Infinitely many such finite regions occur at some fixed bound by unimodularity and countable exhaustion. Enclose three disjoint ones in a finite 2-connected subgraph. Any pair of sites misses one region and inherits its changes by two disjoint first-hit links. This is the prohibited patch.

It follows that the fraction of terminals in F tends to zero. Together with the \(o(r)\) exceptional sites, these are all the sites of F that can have lost any original incidence. Their complement has full stars in the 3-connected logical host. F is an actual bare subgraph below N with the three-neighbor condition outside this damage. [Bare embedded loss](embedded_loss.md) gives \(|V(F)|=o(r)\), contrary to \(|V(F)|=r-o(r)\).

This proves the claim under the cited limit and comparison inputs. No upper bound on the size or the degrees of the hanging components was used. The weak arms with varying labels were used only for private physical comparisons before taking the limit.
