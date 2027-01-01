# Using both the physical order and the distance of a long link

1 January 2027 UTC. This is a further finite-test argument after [five elevenths](expander_five_elevenths.md). A link can have high minimum price but low order for its price scale. A sequence of many such links joined at small total cost can be used for the same aggregate comparison as a list of separate links. In a second working skeleton we distinguish the remaining expensive links from those tested sequences. We count the occurrences of a good link in two ways, charging both the actual installation count of a signed request and the actual total interface length in a cycle.

## 1. Parameters and new request

Use the [finite-test hypotheses](expander_five_elevenths.md#1-result-and-qualifications), with the following slightly changed parameters:
\[
    2/11<\rho<\theta<\gamma<1/5,\qquad
          k=u/t\gtrsim t^{1+\gamma},\quad L=\lceil\log_2(2u)\rceil .
\]
Take \(x=y-\rho\) in the remaining range
\[
                        2\rho\le y\le (1-\rho)/2,\qquad
                      A=t^x,\quad B=t^y.                         \tag{1}
\]
Choose fixed exponents
\[
       0<\lambda<\mu<\nu<\rho,\qquad
       \lambda+\mu>1-2y,\qquad 2\lambda+\nu<2\rho .
\]
These exist by taking \(\mu,\nu\) sufficiently close to \(\rho\) and \(1-5\rho<\lambda<\rho/2\). Write \(\ell=\lceil t^\lambda\rceil,\ s=\lceil t^\nu\rceil,\ U=t^{1-\mu}\). Rounding a threshold in an \(O(\ )\) estimate will be harmless.

The new request is one positive signed sum of value p between \(aA\) and B, using at most \(C a L\) currently available offers, with an integer \(1\le a\le C\ell\). The fixed coefficient C can be chosen sufficiently large for all the finite calculations below. Here and below allowed individual offers are the ordinary ones and the fresh exterior-ear turns of [the activation proof](expander_activation.md), including any such genuine test in a further comparison graph when its exits are available in the current P. Only one chosen offer is actually installed. At most \(t^\theta L^{10}\) exterior labels Y have been occupied.

Suppose this request fails. In particular all the individual-price, two-price and reached-position exclusions in [the signed test](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial) apply, using \(a=1\). The original T links of minimum price \(>B/2\) will be called heavy; all others cost \(<A/2\) at minimum. The total number m of heavy links obeys [the aggregate count](expander_five_elevenths.md#2-counting-links-when-a-signed-range-is-absent)
\[
                   m=O(k t^{1-2y+\zeta})
\]
for any small enough \(\zeta>0\). Its proof uses only the individual links, independently of the later cuts in that note. Take \(0<\zeta<\lambda+\mu-(1-2y)\). Among heavy links call those of open order above U costly. There are at most \(u/U=k t^\mu\) such links. The others are called good. The word light will always mean an original T link costing below \(A/2\).

## 2. Excluding short routes with many good links

Remove from consideration the preliminary exceptional anchors of [the actual-chain argument](expander_chain_scale.md#2-selecting-the-heavy-parts). These are \(o(k)\) sites. In particular a remaining heavy link has at most \(B^{-1/2}d_e\) original marks internally and the reached-site count is \(o(d_e)\). Keep the original prices and the actual T graph for all arithmetic tests.

We can exclude \(o(k)\) further T anchors so that no surviving simple path **without costly edges** contains exactly \(\ell\) good edges and light length at most B. Indeed take such paths greedily, disjoint on every T vertex, deleting their anchors. Each costs at most \(B+\ell+1\) anchor sites. A list of \(b=\lceil t^{\theta+\sigma}\rceil\) such paths, for a sufficiently small fixed \(\sigma>0\), is impossible by the following argument. In particular \(b(B+\ell+1)=o(k)\).

Expand each chosen path as a literal chain. Use the actual trimmed good parts with their shortest passages, keep the minimum light routes, and restore only the actual incidences to the common Y as in [the heavy-chain test](signed_shift_gap.md#4-a-single-physical-cycle-and-one-distance-measurement). The chains are disjoint off Y since distinct physical links are private off their ends. After deleting Y, take the one end pair in each chain. Their summed distance D is at least \(b\ell B/2\). The original low bill on these components is \(o(D)\), since the entire light cost and the number of visited poles together cost \(O(b(B+\ell+1))=o(D)\). The order of the combined test is at most
\[
               w=O(b\ell U+b B+|Y|)=O(Dt^{1-\mu-y}).
\]
Choose \(H=\lceil t^{r}\rceil\) where
\[
             \max(x,1-\mu-y)<r<y+\lambda .
\]
This fits by \(\lambda+\mu>1-2y\). Hence for small fixed \(\epsilon>0\),
\[
           wH^{\epsilon/20}=o(DH),\qquad
     (1+b+|Y|)H^\epsilon\log^{1000}(2H)=o(D/H).
\]
Apply [aggregate arming](long_links.md#3-obtaining-many-long-clean-portions) to these b components, with the actual Y as common labels. In all the bins keep the [partial visits](expander_chain_scale.md#4-partial-link-visits-suffice) of length at least \(\min(\sqrt{AH},B/4)\). Only two per bin can be lost in this last trimming. They cost \(o(D)\) altogether including ends of components. An ordinary visit core with \(o(l)\) internal bivalents at length l contradicts the absence of doubled price differences in \([A,B]\) by linear cardinality. All bin and projection order tests are the same as in the cited proofs: the graph is a literal subgraph of X, \(w\le u\le2N\), \(b+|Y|=o(N)\), and tests individually reaching N are dropped. This proves the exclusion.

Call the set of all preliminary and greedy deletions D. Thus \(|D|=o(k)\). In particular **every** simple path off D without costly edges and of total light bill at most B has fewer than \(\ell\) good edges, by taking a subpath if needed.

## 3. A second skeleton retaining the old paths

Remove D in the current physical graph P, and prune afresh at the quarter rate, obtaining \(P'\) with actual skeleton \(T'\). The new implicit losses have at most \(O(|D|)\) neighbors Z in \(P'\). It has expansion at least \(1/(16t)\) and order \(u-o(u)\), and its anchors are old anchors. The use of \(P'\) is a **separate comparison** inside one ordinary trial. Its simple cycles of length \(O(tL)\) with at least three new anchors are usable prices in P. Its exposed-position calculation with one additional label already in E is likewise a price in E, as in [the station argument](theta_prices.md). When a fresh label outside E is needed on an actual new link, the individual augmented-cycle exits can be tested in the larger P. After two lost sites the surviving new anchors reach the giant in \(P'\), hence the giant in P; the proof for one or two anchor contacts uses the same unused legs of the two chosen \(P'\) passages. All the actual flow and termination data use P, its original held and fresh trees and its original off-tree reservations. No part of D needs to be restored on a physically selected exterior switch through a fresh label.

For each link f of \(T'\) keep its old T anchors and the old T edges for which a transit is present in this link, including its private hanging groups. This forms an old anchor graph \(H_f\), with the same two new poles. An old anchor path inside this physical region projects to \(H_f\) and is simple there. Include the old anchors in any attached groups of the interior too. Old link interiors are private off their poles, so a T edge with both old endpoints in use can occur in at most one such \(H_f\). Distinct \(H_f\) share at most common new poles. In each \(H_f\) use the **old minimum prices**, even if a former minimum transit has since been lost in \(P'\). Choose a minimum-price route \(R_f\) in \(H_f\) between the poles. Its price is at most the actual new minimum, at most \(32t+1\). All such choices together form a subdivision of \(T'\) in T. Replacing any old transit by its old minimum in P is legal on that subdivision. In particular every simple circuit used on the subdivision lifts in P and its minimum-price accounting is genuine.

Color a new edge red if \(H_f\) contains a costly edge or at least \(\ell\) original heavy edges, and the selected \(R_f\) has total price above \(B/2\). We will also permit \(o(k)\) exceptional new edges, colored red just for counting and deleted at their poles before the final cycle. This gives at most
\[
                       k t^\mu +m/\ell+o(k)=O(k t^\mu)           \tag{2}
\]
red edges. If a selected \(R_f\) costs at most \(B/2\), twice its price is tested on the short theta of \(T'\) with all projections taken at the old minima, so it costs less than \(A/2\). This argument still applies even if some old option was absent in the physical \(P'\), since the three cycles are lifted in P. In particular such a blue edge uses no original heavy link along \(R_f\).

For the other blue edges write r for their number of original heavy steps and w for the light cost along \(R_f\). Then \(r<\ell\) and those r steps are good. We will prove that, apart from the exceptions allowed in (2),
\[
                             w\le C A(1+r).                       \tag{3}
\]

## 4. Reaching a costly spot from a light stretch

First every old T site is joined to an **old heavy endpoint** by light edges costing \(O(A\ln u)\) in total, possibly by a trivial path. Use the incidence graph I and its light part \(I_0\) in [the incidence calculation](expander_five_elevenths.md#3-a-light-forest-inside-small-diameter-incidence-groups). The light part has girth greater than \(2B/A\), and every nonsingleton light class has diameter below A. In I every degree-two site node touches a nonsingleton class, and all nonsingleton centers have degree at least three except possibly one. The exception with all other edges a single complementary edge is impossible here, since through a class of diameter and circumference below A every simple path has at most \(A^2\) steps by the displacement calculation, whereas T has a cycle of length \(\Omega(k)\). Thus a region of \(I_0\) missing the heavy endpoints has degree at least two and only a bounded number of consecutive degree-two nodes on any path. A ball of radius \(C\ln u\) missing heavy endpoints would be a tree growing at least by a factor two every five levels, impossible at the polynomial order of I. For an unshared site first use its own class. Lifting the incidence path gives the stated distance. This uses the old T before the preliminary deletions.

Next consider an old anchor b internal to \(H_f\). Every incident T link not ending in D has a transit in \(P'\), except at \(O(|D|)\) exceptional such b in total. Indeed otherwise start along a chosen old transit at b until the first site outside \(P'\). This is not in D, which consists only of old poles and misses the far end. Thus the predecessor is in Z. If it is b itself charge b to Z. Otherwise charge the two ends of an old open part containing a Z site, paying at most twice per Z site by privacy. A retained transit from such a b is in its own \(H_f\), because a physical excursion outside the new link has to meet one of its poles first. Both those poles are old anchors. Exclude the new edges containing exceptional internal b. For a T vertex in D meeting the interior of just one \(H_f\) by an old T edge also exclude that f. Those two rules cost \(O(|D|)=o(k)\) new edges, allowed in (2).

On the chosen route \(R_f\), mark the two poles and every internal old anchor having an approach to D by an old T edge at that site, or by a component of \(H_f-V(R_f)\) followed by such an edge. The approach can be priced \(O(t)\), using an actual path in the \(P'\) part of order at most \(32t+2\) and one more old transit to D. More explicitly, for a route in \(H_f\) off the chosen anchor list, lift each of its distinct old links using its transit present in the physical region. These transits are private. Their total length is bounded by that order, and they miss every prescribed route vertex except the intended endpoint. Use the disjoint old minimum transits of \(R_f\) where relevant.

Each internal marked coordinate i doubled is a signed sum of \(O(L)\) current offers. The same actual old anchor in D has an approach from another new link. For this argument the other new link must have a through route meeting that approach at one station. It does: take a route between its poles in its old anchor graph, then approach the old contact by a shortest route from this chosen pole-to-pole path. If the only possible departure were from a pole, this would not be an interior station. In fact choose the route by projecting an actual new transit. The old contact is an internal anchor of this new link. If off the through core it belongs to a part hanging at an internal joint of that core. If on the core take a transit through it. In the former case use a transit through the joint followed by the hanging approach; if the joint is internal to an old transit, its branch reaching the old anchor must pass through one of the old transit poles, impossible in an off-transit branch. Thus a suitable station is an internal old anchor.

The two approaches miss the route interiors except at the selected stations, and form a private added ear with one actual D vertex outside \(P'\) but inside P. Use [the station theta](theta_prices.md#2-a-short-theta-with-three-usable-gates) on \(T'\) using the two designated old-anchor routes as transits of its subdivision in T. The alternate two short routes off those new links are found in \(P'\) and projected onto old T links. Each of the three lifted cycles in P has at least three old anchors, so the price identity applies. The fixed route \(R_f\) chosen by old price is a simple path of old links in the indicated region. No unstable old vertex is being required as a physical exit. Consequently in any interval of at most \(B/2\) in the full cost coordinate on \(R_f\), these marked internal coordinates have span below \(A/2\), by the failed request at \(a=1\).

Drop every off-route component used for marking and regard each marked site as an allowed loss. The other old anchors retain every T edge. Each remaining unmarked route site has a light path of cost \(O(A\ln u)\) to a mark, a pole or a heavy endpoint of \(H_f\): follow the old light path of the first paragraph to the first such event. Use the **geodesicity** of \(R_f\) for the old prices in \(H_f\). All route sites reaching a given heavy endpoint this way lie within a coordinate interval of length \(O(A\ln u)\), as do those reaching a given marked site. In any one light run of length z, the marks there occupy \(O(1+z/B)\) intervals of length at most A. Marks from other runs close enough to be used can be charged instead to the two run ends. Thus summing over the \(r+1\) possible light runs and at most \(2\ell\) heavy endpoints gives
\[
                         w=O\big(A\ln u\,(\ell+w/B)\big).
\]
The individual light edges have length below \(A/2\), so charging edge intervals instead of endpoint coordinates only enlarges each covering interval by A. Since \(\lambda<\rho\), this gives \(w=O(A\ell\ln u)=o(B)\).

Twice the full old cost of \(R_f\) is available by a theta at its two new ends as in §3. Subtract twice the price of each of its r heavy transits separately, using the old theta test for each. If \(2w\ge A(1+r)\), this is a successful request at \(a=1+r\). Otherwise (3) holds. All the computations use actual simple T cycles of cost \(O(tL)\).

## 5. Measuring the blue classes

Use on each blue edge of \(T'\) the auxiliary price \(w+A r\), retaining its fixed subdivision from §3. This is positive. In the blue graph group edges by chains of cycles of auxiliary price at most \(B/4\), with singleton classes also. For each such cycle its old subdivision has light cost at most \(B/4\), hence fewer than \(\ell\) good heavy steps by §2. Indeed if it has at least \(\ell\), a proper subpath with exactly that many good steps exists unless the cycle consists of exactly \(\ell\) good steps and no light step. To cover the latter case, in §2 exclude paths with \(\lfloor\ell/2\rfloor\) good steps instead. This changes all its estimates by a constant factor only. We use this smaller count in the rest of the proof.

The actual cycle price in P is at most \(B/4+\ell(U+1)=O(t)\) by \(\lambda<\mu\), since every good edge has a private open part of order at most U. Doubling this cycle price and subtracting twice the prices of its r individual heavy steps yields the doubled total light cost w by \(O(1+r)\) signed terms. Therefore \(2w<A(1+r)\). In particular these generating cycles all have auxiliary price \(O(A\ell)\), as do single blue edges by (3). By [the marker and shortening argument](gap_support.md#2-how-many-shared-sites), each nontrivial class has diameter and circumference \(O(A\ell)\) at these prices, since \(A\ell=o(B)\). Every one of its simple cycles has the same ratio constraint \(2w<A(1+r)\).

In particular between two specified contacts of a class one can take a passage satisfying \(w\le A(1+2r)\) for its **own** number r of good steps. In a nontrivial class take a cycle through the two sites and use the arc containing at least half its good steps. The route may have many good steps but its light cost is paid against those very steps. At a singleton edge use (3) with its sharper bound \(2w<A(1+r)\).

Consider the incidence graph on these classes and all the red singletons. Its blue incidence graph has girth \(\Omega(B/A)\), **not** just \(\Omega(B/(A\ell))\). First distinct blue classes have at most one common site. Two contacts would yield an even edge set from two short passages, nonzero in one class's contact parity, of auxiliary length \(O(A\ell)<B/4\). Next take a shortest incidence cycle through v blue centers. The participating classes meet only at successive prescribed contacts. An extra contact between two of them gives either a repeated pair of common sites or a shorter incidence cycle. Thus the favorable passages just chosen form one simple cycle in \(T'\), also simple on subdivision in T. If \(v\le c B/A\) for small fixed c, its light cost is at most \(A(v+2r)\). For \(r\ge\ell\), partition the r good occurrences cyclically into successive groups of \(\lfloor\ell/2\rfloor\), losing one remainder. One complete group uses at most
\[
                         O((\ell/r) A (v+2r))<B
\]
in light costs, by small c and \(A\ell=o(B)\), contradicting §2. If \(r<\ell\), the whole auxiliary cost is below \(B/4\), contradicting the use of different classes. This proves the girth claim.

## 6. A cycle in the second skeleton

The treewidth of \(T'\) is \(\Omega(k)\) by the same physical balanced-separator argument as for T. In particular it cannot be a single blue class, since the latter has circumference \(O(A\ell)=o(k)\). As in [the incidence size proof](expander_five_elevenths.md#3-a-light-forest-inside-small-diameter-incidence-groups), the number of incidences is \(O(k t^\mu)\) by (2), three-connectivity and the girth estimate of §5. Partition the blue incidence nodes into groups of diameter at most \(2s\) by deleting crossing incidences at cost \(O(k t^\mu L/s)=o(k)\). Charge only their actual site endpoints. These groups are trees and the union of their whole classes has auxiliary diameter \(O(A\ell s)\) and circumference \(O(A\ell)\). Each simple path there has at most \(O(A^2\ell^2 s)\) edges by the displacement test. Indeed every edge has auxiliary price at least one, and comparison to a shortest route bounds both the number of excursions and their individual displacements in path positions.

In the second graph \(P'\) add to the preliminary deletion the two ends of every exceptional new edge of §4 and the exceptional new anchors from [the station and old-mark calculation](expander_chain_scale.md#2-selecting-the-heavy-parts) applied **to the real links of \(P'\)**. Their number is \(o(k)\). The surviving neighbors of all earlier implicit losses including those outside P and after deleting D cost \(o(k)\) in total. The explicit list can include D. The reached-station assertion applies to an interior label contact on a real new link since its individual activation can use the original P as checked in §3. No repeated use of the label in a committed operation is needed. Old marked vertices of X cost \(O(k)\), so new heavy links bearing a fraction above \(B^{-1/2}\) of their minimum in marks cost \(O(k/\sqrt B)=o(k)\) further exceptional anchors.

Prune afresh off those new anchor losses, take a long cycle in the final skeleton and project to \(T'\). Each blue run belongs to one surviving group. Thus there are at least
\[
                       j\gtrsim k/(A^2\ell^2 s)                  \tag{4}
\]
red edges. In particular \(j\to\infty\) since \(2x+2\lambda+\nu<2y\le1\). Each of these j red edges uses a **real** \(P'\) link of minimum price above \(B/2\) by §3, and misses all preliminary exceptions.

### Charging the repeated visits

The blue runs can be reoptimized so that the total old light bill, writing r for the total number of old heavy steps in the final blue runs, is at most
\[
                          O(A j s+A\ell j+A r).                  \tag{5}
\]
Here is the bookkeeping. Keep the sequence of classes visited in each run, as well as all its contacts between different classes. Count all external contacts between the participating **groups**, including the retained red endpoints. As in [the group intersection bound](expander_five_elevenths.md#4-a-cycle-and-the-actual-cost-of-its-light-visits), their total incidences with groups are \(O(j)\). The girth used there is \(\Omega(B/(As))\) from the stronger incidence girth proved in §5. Each group has the tree incidence property even when all its classes are restored to their full vertex sets.

Within a group, the class sequences of its different runs give walks in that tree. Include the red endpoints and the external contacts just counted as site nodes, adding leaves if needed. A projected run is a simple tree path. A return would have repeated a site or used two consecutive portions of the same class, which were merged. Different paths cannot share an internal site node by simplicity. The total number of class visits over all groups is \(O(j s)\) by the group diameter. In a group with a runs and b counted external contact sites, retain just the minimal subtree joining their ends and these external sites. Its leaves are among at most \(2a+b\) sites. The sum of degrees of all branching centers is \(O(a+b)\), as are the degrees of the specified sites and of branching site nodes. Call a visited class exceptional here if its center is branching or touches one such specified or branching site node. The total degrees of these centers are \(O(a+b)\). Hence the total number of visits to exceptional classes is \(O(j)\).

An ordinary visited center has degree two in this retained tree, and its unique passage can use the favorable arc of §5. Such an arc cannot meet any other class in use except at its prescribed consecutive ends. Any extra common site or counted external contact would have been in the retained tree. For an exceptional class keep the indicated pairs, forbid all other contact sites in the retained tree at that center except sites internal to its original visit. At any exempted internal site forbid its use in all other relevant classes and groups, following [the visit convention](expander_visit_cost.md#2-substitution-on-one-prescribed-cycle). More explicitly, a shared site used solely as an unprescribed interior by one group is assigned to its original class in that group. The exception for that class is compatible with its original passage; every other class using that site as a possible contact must avoid it. All required common sites stay prescribed. Thus the total visit and forbidden count for exceptional classes is \(O(j)\). Use [the minimum linkage bound](expander_visit_cost.md#1-the-linkage-lemma) at diameter and circumference \(O(A\ell)\) in auxiliary prices, costing \(O(A\ell j)\) in total. Together with the favorable single visits this proves (5). In particular the factor \(\ell\) is not paid on all \(O(j s)\) visits.

## 7. Returning to real links

Keep each red edge as a whole real \(P'\) link, and every blue edge as its fixed old projected route \(R_f\). The whole red link supports used for arming are disjoint from the old slots of blue routes except possibly at consecutive poles. Indeed if an old open part used by a blue edge has a site in a real red open part of \(P'\), reach that site within the red link from each of its contacts when on its through core, or first use its unique joint if in a hanging part. The old open part has only the two old poles as exits in P. Both old poles of the blue slot belong to the blue region and at most one can be a common new endpoint with the red region. Thus every piece of the old open part seen from the red region would have to hang just at this one common endpoint, impossible since a hanging group at a pole is excluded from the open link. Equivalently take an actual through path of the red region containing the disputed site or the joint of its hanging component. It cannot enter and leave the old part using at most one old pole, and an internal joint inside that old part would give the same conflict. A hanging component entering it from outside would have to cross the common pole internally. The other old blue slots are private from each other by their own two-pole decomposition. Restoring earlier Y incidences does not change any of these open-vertex assertions.

Any old heavy link on a blue route has endpoints off D since its two poles are old anchors still present in \(P'\). Even when the blue reoptimization visits a site excluded in §6, it does not restore D. Thus the original reached-site and mark tests apply at every such old heavy step. For red steps use the new working graph tests in §6. Incidences to Y are restored to their actual vertices. Each heavy portion has order \(O(t)\), whether old or new, and its outside losses other than at its poles are charged at \(o(d_e)\) of its sites. The two arming arguments need only the stated working trial and the unavailable list Y, with the uniform orientation and label tests from §3.

The j red and r additional heavy edges have summed minimum price \(D_*\ge B(j+r)/2\). The bill (5) is \(o(D_*)\) because \(\nu,\lambda<\rho\) and \(x+\rho=y\). Omit the cheapest heavy link and run [the actual-chain comparison](expander_chain_scale.md#3-geodesic-tests-at-the-smaller-volume). The distance after deleting Y in the retained chain is \(D'=D_*+o(D_*)\). Its initial low bill is \(o(D')\), its order is \(O(D't^{1-y})\), and
\[
                     D'\gtrsim t^{1+\gamma+y-2x-2\lambda-\nu}.
\]
Thus one can take the bin exponent b with
\[
             1-y<b<1+\gamma+y-2x-2\lambda-\nu-\theta
\]
since \(2x+2\lambda+\nu<2y\). We have \(b>x\) since \(x<y\le1/2\). The same partial visits on a surviving unarmed bin contradict the doubled difference exclusion; at a new red link its actual alternative prices are usable by the short theta of \(T'\) projected inside P. This ends the contradiction for the weighted request of §1.

## 8. A variable signed cost still pays for one geometric step

For one interval \(A=t^x,\ B=t^y\) of (1), classify each current request of §1 by \(2^i\le a<2^{i+1}\). At this scale keep a separate unfinished batch for each i. Whenever a request is obtained at i, continue that batch by [one real selection](expander_signed_scale.md#1-an-adaptive-batch) using the signed count \(O(2^i L)\). Its target is the whole interval \([2^i A,B]\). The proof by translation growth uses only steps assigned to this batch. Hence after \(O(2^iL^2)\) such steps it gives two real variants differing by \(p\ge2^i A\). Finish it and start another in the same class. Other batches may be interleaved arbitrarily because their contacts are fixed physically before either variant is chosen.

Let h be the bounded step of [the small initial grid](expander_activation.md#2-a-protected-small-grid), using h here for the step alone. Keep finished batches at each i until there are \(h^2\) to choose from, then take a nonempty zero-sum sublist modulo h of their **pairs** of lower offsets and increases, just as in [the offset-preserving argument](expander_activation.md#3-coarser-scales-with-arbitrary-offsets). An installed group raises the grid's width by at least \(2^i A\) per used batch and at most \(h^2 B\) in total, with a baseline still divisible by h. Stop at width \(100h^2 B_{\rm next}\), where \(B_{\rm next}\ge B\) is the next scale. Unused unfinished batches and all unused finished ones revert to their internal choices. The total cost in actual activations is
\[
       O_h\left(L^2 B_{\rm next}/A+
                L^2 \sum_{2^i\le C\ell}2^i\right)
                      =O_h(L^2 B_{\rm next}/A).
\]
Indeed each paid unit of price progress costs \(O(L^2/A)\) selections, the last overshoot is \(O(h^2 B)\), and at each i fewer than \(h^2\) completed batches and one unfinished batch remain. The final equality uses \(\ell=o(B/A)\). This justifies the variable term count without multiplying all steps by \(\ell\).

## 9. Consequence for the trial

Use the same iteration as [the previous ladder](expander_five_elevenths.md#5-the-bin-volume-and-the-activation-ladder) with \(2/11<\rho<\theta<\gamma\). At \(y<2\rho\) the earlier request \(2x<y\) holds. In that range \(3x<3\rho<1+\gamma\) and \(4x<1+y\), so the [original partial-chain estimates](expander_chain_scale.md) apply. At \(2\rho\le y\le(1-\rho)/2\) use the weighted request just proved. At \((1-\rho)/2<y\le1/2\) the [incidence-group request](expander_five_elevenths.md#1-result-and-qualifications) applies since \(x<3y-1\). At \(y>1/2\) use the [aggregate high-price request](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half). Keep the bounded positive request for the initial grid. The total actual step cost of §8 fits \(O(t^\theta L^2)\) on each scale since \(B_{\rm next}/A\le t^\theta\) eventually, choosing \(\rho\) so equality is not needed in the last exponent reaching one. All unchanged physical and label budgets of [the finite-test transfer](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites) follow, and the same argument would give expansion \(O_a(d/u+u^{-a})\) for each \(a<11/24\), from \(1/(2+2/11)=11/24\).

This strengthening uses both the order and price of individual spots. The separate [five-elevenths proof](expander_five_elevenths.md) does not require the second-skeleton projection, the change of geometry within a blue class or the variable-cost arithmetic. The hypotheses on local arming and ordinary cardinality remain the same. The argument concerns the uniform finite-test rate, without an effective constant.

## 10. Mixed-lift controls

Run `python -B expander_projection_checks.py` with NetworkX. [The script](expander_projection_checks.py) creates genuine 3-connected old graphs with two common high contacts and re-expands their edges, then loses the contacts and selected old transits. It compares minima by independent path enumeration and shortest distances and checks 9,520 lifts of individual simple circuits with arbitrary old and new selections. [Receipt](expander_projection_checks.txt). These controls do not demand dyadic avoidance, do not test arbitrary prunings, and do not imply the asymptotic arming bounds.
