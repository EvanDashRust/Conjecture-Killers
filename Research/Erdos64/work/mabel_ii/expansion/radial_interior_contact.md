# Every interior contact has its own long branch to a joint

2 January 2027 UTC. In the [angular test](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale), owners can have many different P contacts and unbounded incidence multiplicity at a contact. Here is an additional restriction that works **above** the square-root scale on every owner all of whose ordinary prices fit the four-price test. The two extreme contacts are genuinely different from the rest.

## 1. Setup

Use a true geodesic P off one vertex y, and one clean interval J of at most B edges from that test. In particular prices of replacements of J in \(X-y\) of cost at most \(2B\), missing all P positions outside J, satisfy
\[
      a,b\in S-S,\qquad a\ne b\quad\Longrightarrow\quad
                           |a-b|>g_0                            \tag{1}
\]
for \(S\) that price set, with \(g_0\ge10^5\). Take a component W off P and y, every site full in X, with all its P contacts in J, at least three different contacts, and \(|W|+3<N\) under the strict one-defect comparison. Require that every simple path between two different P contacts, with nonempty open part in W, costs at most T with \(T\le B\). Use the [ordinary unit theorem](../../astra63/spare_unit.md) and [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence).

Let p be any contact other than the first and last. For **every** foot in W of a p incidence there is a connected part V containing that foot, with the following properties.

* Its only neighbors outside V are p, y and one site q in W. There is no bound on the number of incidences at y, but there are at most two incidences each at p and at q. Different such parts are either equal or disjoint. No q is inside any other part.
* All proper p-to-q prices through V satisfy \(g_0/2<l\le T\) and obey (1) on their own menu. At least one true power arm to y from p, allowing price two, exists using only V and possibly q internally. It may use q. From p through V to q an actual route with power service at over \(0.98\) of its positions is available by [signed service](shared_signed_service.md). These latter arms have the matching-conflict convention there and avoid both ends of this p,q route.
* There are at most \(2(1+\log_2 n)\) such different parts at any fixed p, even summing over owners satisfying these hypotheses, provided their interiors and joints lie in their respective W.

The proof also shows how shared q sites can be used without treating two arms through a common q as private.

## 2. The label tree

For p take C to consist of the ordinary sites of all paths in W between feet of contacts earlier and later than p. A coincident pair of feet counts as one site. This includes **every** foot at a contact other than p. It contains the common nonempty core of passages between the extreme contacts.

No p foot belongs to C. Indeed take an earlier-later path in W through such a foot, with its two P incidences appended. The extra p incidence makes a tripod with middle leg one. More generally a tripod through W with ordered labels \(a,p,b\) and middle leg l has \(2l>g_0\). Its three path prices are at most T. Each is a replacement on J by adding the two P flanks, costing at most \(B+T\). The respective **savings** from J satisfy
\[
                     d_{ab}-d_{ap}-d_{pb}=2l .
\]
As in [the four-price tripod test](radial_four_prices.md#3-exits-from-a-whole-component-without-a-common-modulus), (1) applied to \(d_{ab}-d_{ap}\) and \(d_{pb}-0\) proves the assertion.

Any component of \(W-C\) has only one joint with C. For a direct proof add two temporary terminal names to W, adjoining the first to all earlier feet and the other to all later feet, and join the terminals by a marker edge. The union of the marker and their simple passages is 2-connected, since each passage closes with that edge. If a component outside it had two different contacts, adding a path between them through that component would keep 2-connectivity. A simple cycle through the marker and a new edge would enlarge the passage core, impossible. This test uses no physical comparison on temporary labels.

Use the component V of a given p foot. Its only contacts besides y are p and its joint q. Choose a fixed earlier-later path through q as above. Every p,q passage in the test on V can be used as the middle leg with that same outer path. It has length above \(g_0/2\), and at most T since the continuation gives a proper passage in W. The fixed continuation and unchanged P flanks also transfer (1) to its own menu.

These parts are branches behind single joints in W, missing the common extreme core. Root W at any site of that core. Each V is a component off its joint q not containing the root. Two such components in a rooted graph are nested or disjoint. If they meet, take a simple path from a common site to the root. A joint occurring first must be inside the component for the later joint, and that entire first component lies there as well. At coincident joints the components are equal or disjoint. Containment for different p is impossible because the outer part has only its own p as P contact. At the same p the parts are components off the same C. If one joint were inside another part, a simple path from any member of the first part to the root through its joint now has to encounter the other joint afterwards, giving exactly the same containment.

## 3. Real stars and powers

Keep V and its incidences to p and q, and take the through core with y absent. Each component off the core has one joint in it. Every such component has an edge to y since otherwise adjoining its joint and pruning if needed would violate the strict comparison. At every internal bivalent in the core there is thus a direct edge to y or a full private decoration to y, chosen from the hanging parts. These choices are disjoint off y for distinct bivalents.

There are at least three such bivalents. If the core is a path, this follows from its length. Otherwise use [the nonpath calculation](shared_signed_service.md#clean-pieces) on the through core, since the two-spare bound would give a difference of one or two if it had at most two internal bivalents. In particular y has at least three incidences into V.

Restore y with all its contact edges from V. A degree above two at p or q now gives a one-defect comparison after pruning a possible leaf at the opposite terminal. Therefore each has degree one or two in this test. To obtain a p-to-y power arm, take the two-edge route if they have a common neighbor. Otherwise identify them. The merged vertex has degree at least four, and q is the only possible loss. If q is a leaf, prune it first. Strict comparison gives a dyadic through the merger, opening at the two different physical contacts p and y, since a return at the same contact is already forbidden. This arm might pass through q. The p,q route with near-total service follows independently from [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence) at no exceptions. Indeed its length w exceeds \(g_0/2\), so \((110w/g_0+200+2)/w<0.02\).

At fixed p choose just one V for each q. Their power arms are disjoint off p and y. Equal powers would give a simple dyadic cycle by doubling, since each uses at least one ordinary site. Thus there are at most \(1+\log_2 n\) choices of q. At most two different parts can have the same p,q. Three of them would have total degree at least three at both p and q. Their union with p,q,y and the indicated contact edges, of order at most \(|W|+3<N\), would violate the comparison. This proves the stated count with a factor two.

## 4. Using several contacts sharing a joint

Choose one available V at each of any list of different p positions, spanning any number of qualifying W. Group starts by their q. As long as some group has two remaining starts, choose a pair of maximum P separation over all groups and set aside its closed interval and all starts in it. All surviving starts of this chosen group are gone. In any other group the remaining positions cannot straddle that interval, since this would give a longer pair. Thus all future selected intervals are disjoint from it. Stop with at most one remaining start per group.

At each selected interval replace its P portion by two serviced passages to the common q in its two actual branches. They meet only at q. They avoid y, and their combined price w is at least the replaced P displacement by geodesicity. They supply at least \(0.98w\) power offers at their internal positions, with the permitted conflict pairs. At each remaining singleton start use the p-to-y power of §3. Its joint q is not used elsewhere, even by other arms. All the substitutions therefore give one simple rail with real simultaneous privacy, apart from y and the stated conflict pairs. Every pair from distinct conflict groups closes with the intervening rail to one simple cycle.

In particular suppose at least \(0.9|J|\) sites of J are eligible p positions, counting also any direct y incidences on P as singleton offers without a joint. If a fraction is written with \(|J|\) here, it counts sites. Keep direct offers only at sites not already selected for a branch. The resulting rail of length M has \(M\ge |J|-1\), and at most \(0.1|J|+0.02M+O(1)\) unserved positions. Thus for growing \(|J|\) a positive proportion of M offers have least power above \(M/100\) on their fixed bare approach and last decoration, by [the two-image count](radial_apex_arms.md#4-least-powers-at-the-same-last-piece). The same conclusion without a coverage assumption holds if the total replacement length alone is at least \(10|J|\).

In the last assertions take the last decoration of a singleton power arm in its own p,q core. Before reaching y it follows that core and possibly enters one part hanging from it, which then supplies the decoration. For a served route use the final decoration in the service theorem. In both cases all choices at that last piece respect the same privacy. Individual bare prefixes have cost \(O(T^2)\) by the circumference bound on a two-terminal core with through maximum at most T. There is no conclusion that the power has to be expensive in the decoration itself when \(T^2\) is comparable to M or larger.

## 5. Counting owners with many different contacts

If \(\mathcal W\) is the full family of qualifying W on J, the part count gives
\[
             \sum_{W\in\mathcal W}(k_W-2)
                          \le 2(1+\log_2 n)|J|,
\]
where \(k_W\) counts distinct P contacts. In particular for those with \(k_W\ge K>2\), at most \(4(1+\log_2 n)|J|/(K-2)\) positions are extreme contacts, counting even multiplicity between owners. If \(K/\ln(2n)\to\infty\), only a vanishing fraction of J can be incident to such owners without getting an interior branch from one of them.

[The finite controls](radial_interior_check.py) and [receipt](radial_interior_check.txt) check the laminar branch relation in rooted graphs and the disjoint-interval selection with repeated destinations.

## 6. A service test between the two extremes

For a qualifying W let a,b be its extreme P contacts. Keep W and only its contacts to a,b,y. This loses at most
\[
                        h=4(1+\log_2 n)(k_W-2)
\]
incidences by §§1–3, since every part at a discarded contact contributes at most two. Now remove y and take the through core at a,b. The passage menu satisfies (1) on adding the fixed flanks on J, since all prices are at most T. An internal bivalent of the core has an available direct edge or private full decoration to y except for at most h positions. Indeed a missing incidence on the core can pay once. Otherwise a hanging part at that site without any loss has a y incidence by strict comparison at its single joint. The hanging parts used to charge an exceptional site are disjoint between sites and pay one lost incidence each.

Consequently [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence) gives a passage of length \(w\ge b-a\) in P coordinates missing at most \(110w/g_0+200(h+1)\) internal offers. This works with the same proof at \(k_W=2\), with no interior-contact losses. Thus if \(b-a\ge 2\cdot10^4(h+1)\), at least \(0.98w\) positions have offers. Any collection of these choices on disjoint closed P intervals for different owners is simultaneously usable. An assertion about a very large terminal maximum alone would not give the same lower bound on w.
