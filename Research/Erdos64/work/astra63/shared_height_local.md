# Paying for repeated cut labels in a shared fan component

31 December 2026 UTC. This continues [the truncated fan test](fan_distant_truncation.md) without a degree or incidence assumption on any site of the cut. The key additional fact is that a cut site surviving in a part hanging at one joint cannot occur in a second such part of the **same** component. Across components its repeated occurrences instead permit an actual replacement.

## 1. Statement

Take the data of [the truncated test §§1–2](fan_distant_truncation.md), including its assumptions on the cut S, assigned heights on X and the proper crossings to other arms. Require also the usual \(|C|=o(n)\). The count n is of **assignments**, with different heights but arbitrary repetition of the open component. Then for every fixed \(\eta>0\) all but at most \(\eta n\) assignments eventually have bounded truncated price p, with a bound depending on \(\eta\) and the sequence. In particular there are \(\Omega(n)\) disjoint crossings of bounded logical length from X to one of the other arms, without requiring distinct arrivals in the initial list.

Assume otherwise on a linear sublist where p tends uniformly to infinity, and keep the original n in all scales. Apply [the large-price exclusion](fan_distant_truncation.md#2-conclusion), discarding \(o(n)\) assignments. Thus
\[
       p<8H\log^2(2H)=o(T),\qquad p\to\infty .
\]
Use \(B_W,f_x,T_0,H,T\) in the cited notation. Write \(W^+\) for W with the nearby S sites kept as internal sites, retaining **every** incidence between W and these sites, and A its allowed fan contacts. Its **core** J consists of A with all proper A passages. It contains the designated x,y passage. Off J every remaining part of \(W^+\) attaches at a single joint, as usual by adding a fresh vertex joined to A. Every core site lies on some proper passage from x. For a nonincident passage link x to it at a first open hit and continue toward the chosen site.

## 2. Every fan contact is retained

Every site of J has \(f_x\le p\), by the preceding observation. Let b be an omitted fan contact. Its neighbor in W cannot be in J since \(f_x(b)>T\). Thus it belongs to an open part D off J with one joint u. Restore D with u and every omitted contact neighboring D, with all their incidences into D. This graph may have missing stars only at those contacts, u and the reinstated cut sites within D. Their combined count is \(O(T_0)=o(H)\). Some route through D from u to b exists. There is an approach from x to u in J missing every other A site.

This gives two actual complementary approaches from the marker ends to u and b, with no D interior used. For b on X, including either end, replace the X interval between x and b by the new passage, using another whole arm to v. For b on another open arm take the prefixes of X and that arm. For a different C site take the prefix of X followed by the passage to b. As always join the two distinct C sites by the arc through e and omit e. All remaining omitted contacts other than b that appear on the approaches have \(f_x>T\).

Keep the graph of D just described and the two approaches. Take a shortest logical u,b path avoiding their interiors and marker ends, except when these are themselves u or b. This is the geodesic off the exterior in [sparse thinness §8](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals), with the approaches minus u,b as that exterior. The path passes from \(f_x\le p\) to \(f_x>T\), using only \(B_W\) until b. A site near \(T/2\) is at distance \(\gtrsim T\) from both ends and that exterior in this graph. Indeed any approach to an exterior site from this portion first meets u or an omitted contact, and until then the unit bound on height change applies using \(f_x\). Here the global f is unnecessary. The two approaches are allowed to have missing stars. With \(w\le H\), \(L\le H^{2-\epsilon/8}\), this contradicts thinness.

Thus A includes all the original fan contacts of W. In particular they are ordinary arm sites rather than C sites or v since all A sites are near the assigned height. The **only** remaining omitted contacts are among S. This conclusion concerns the actual chosen assignment, even if truncating another assignment in W would have reinstated a different set of S sites.

## 3. A disjoint list with large total price

Keep one qualifying assignment in each W. Its A sites include every assigned X site there, so their f-values are within p of the chosen height. Greedily, in decreasing p, select disjoint closed intervals of radius \(10p\) in f centered at these chosen X heights. Each winner accounts for \(O(p)\) original assignments, since their integral heights are all different. Use a fixed set of participating axes on a positive fraction of the weight. We have
\[
        \sum_i p_i=\Omega(n),\qquad
        p_i\to\infty\text{ uniformly},\qquad
        P_*=\max_i p_i\le 8H\log^2(2H)=o(n/\log n).             \tag{2}
\]

For every pair of A contacts in such a box there is a proper route of logical length at most \(p_i\). In particular the contact span on each arm is at most \(p_i\) by relative geodesicity. Even for the routes using S internally, the open part lies off all arms and C. The J cores of different boxes are disjoint because the actual f-height of every site of \(J_i\) is within \(p_i\) of its center. The separate hulls of the boxes are therefore disjoint on each participating axis. Their orders agree by the inversion argument of [the three-arm setup](three_rail_diameter.md#2-short-crossings-on-two-different-pairs-cannot-both-have-large-rank), since inverted crossings would have logical endpoint gaps exceeding their combined cost. The same-arm spacing also follows directly from f.

## 4. Reducing the damaged joints to two-label comparisons

Let \(z_i\) count sites of \(J_i-A_i\) lacking a star of R in the actual core. We claim
\[
                      \sum_i\min(z_i,p_i)=o(n).                    \tag{3}
\]
There is no charge for the number of incidences from one such site. The S sites in these cores cost at most \(|S|=o(n)\) in all, by disjointness. If a different site in \(J_i-A_i\) has lost a direct incidence to an S site, that site belongs to \(W_i^+\), since \(p_i+1<T\). It lies off the core, and belongs to the component hanging at the damaged site. Distinct such joints in the same box give different S sites, and over different boxes these S sites are in the disjoint height intervals of §3. This costs at most another \(|S|\).

For every remaining such joint u choose one nonempty component D of the **original** open \(W_i\) off the core attached at u. Its exterior neighbors in R consist of u and some S sites. Indeed no second joint is allowed in \(W_i^+\); all ordinary contacts were restored and included in the core, and removing the S sites can create only S contacts. At least two different S sites occur by 3-connectivity. Restore these sites at the incidences into D only and merge them to one label, retaining u.

A failed merge by duplication or new dyadic gives a proper power passage between different S sites, allowing two and a visit to u. These passages are private off S since the original \(W_i\)'s are different and we kept just one test at each non-S joint. At each power repeated pairs or a projected dyadic would give actual dyadics. Thus the projected edge count is at most \(2|S|\) by the comparison strictly below N. The loss is \(O(|S|\log(2+(L+2)B))=o(n)\). By the [one-joint comparison](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons), success leaves just two S labels with one physical incidence each, and at most two at u.

Both S labels can be reached from u in their individual comparisons at logical distance \(o(H)\), uniformly by [the exterior linkage test](mixed_distant_pressure.md#2-the-ordinary-terminal-test-from-a-hanging-part). Indeed u has two different neighbors outside D on a passage of J through it, and each label has its single incidence to D. It follows that **both** labels have \(f_x\le p_i+o(H)<T\), using \(f_x\) of this box, since the individual short paths use only its original incidences. In particular they are in \(W_i^+\) and lie in the part hanging off \(J_i\) at u. Two different remaining joints in the same box therefore cannot use a common label. Reinstatement at this stage is what licenses this conclusion.

If one of these two logical distances is at most \(4p_i\), charge the joint to its corresponding label. That label is in the height interval of §3. This again costs at most \(|S|\), with no bound on physical price. For the others choose one label h per joint. Write r for its actual logical distance in the individual comparison,
\[
                              4p_i<r=o(H).
\]

## 5. Using a repeated cut site

Discard the first occurrence of each h in increasing r order. Thus every remaining joint has an anchor in a different box at the same label with no larger r. If (3) fails there are boxes of total \(p_i\)-weight \(\Omega(n)\) carrying at least one remaining joint each. This is why (3) clips the losses even when a single box has many more joints than \(p_i\).

Choose one remaining joint in each indicated box. From its X start use a proper prefix through J to the joint and then an individually shortest passage to h. The prefix has at most \(p_i\) logical steps since it lies on a proper passage. The combined length is at most \(5r/4\). Use the same rule at the earlier anchor, giving a further \(5r/4\) steps at most. These passages meet just at h. Their J prefixes are disjoint, their open parts in the two original W's are separate, and h is off both cores. Thus they give a proper X return of length at most \(5r/2\), so the anchor start is within that logical distance of the selected start on X.

Greedily in decreasing r order take disjoint closed X intervals of radius \(4r\) centered at the selected starts. The winning radii sum to \(\Omega(n)\). Indeed each rejected start lies within \(8r\) X steps of a winner of that radius and its own \(p_j\) is at most \(r/4\). The corresponding disjoint height intervals from §3 all fit within radius \(11r\) in f about the winning start. This charges \(O(r)\) total \(p_j\), including the winner, with no ordering assumption on f along X.

Install every winning return on X, holding its anchor fixed. The replacements are simultaneous. All box indices used by different winners are different since the two X starts involved in each lie in its own interval. A repeated h, or a hit between such an h and another J prefix, would give a proper X path between the corresponding two winning starts of logical length at most \(5(r+r')/4\) by taking first hits along the two chosen short routes. Both selected starts are ordinary, the prefixes and turns are off the full fan internally, and S is off the fan. This contradicts the spacing and relative geodesicity. More generally even if a short route from an **anchor** creates an intersection, trace the two whole returns from their winning starts to a first meeting, each of cost at most \(5r/2\) or \(5r'/2\), still contradictory.

Now vary the winning joint-to-h passage over its full true menu after deleting its other label. The only S site it can visit remains h. Its open D is in its original \(W_i\), never used by another box, and it can meet its own J prefix just at u. All variations are therefore still simple and private. By [the ordinary one-joint count](width_distance_power.md#4-both-real-exit-choices) these menus have unit pairs and uniform positive density at their own maxima, since their maxima are at least \(r\to\infty\). Using Y as the unchanged return arm and the C arc through the marker gives a genuine terminal lift. The [width list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) yields
\[
                O(1)\ge \frac{\sum_{\rm winners}\min(w,r)}w
                       \ge\frac{\sum_{\rm winners}r}
                               {\max(w,\max_{\rm winners}r)} ,
\]
impossible since all radii are \(o(n)\). This proves (3). Consequently on a sublist retaining (2) we may take \(z_i=o(p_i)\) uniformly.

## 6. Interior slots unbounded

The cores in (2) are now genuine resources with only \(o(p_i)\) internal losses per core. The number of A contacts is \(O(p_i)\) by the same-arm span bound and the three axes. Discard the boundedly many boxes meeting a rail slot of maximum above w and then those whose rail hulls have summed physical uplift above \(\delta_n p_i\), taking \(\delta_n\to0\) sufficiently slowly. This costs \(o(n)\) total weight by the disjoint hulls, the [width list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) on each arm and \(P_*=o(n)\).

Suppose first that on a sublist of weight \(\Omega(n)\) every core has a slot of uniformly diverging maximum. Each therefore supplies a legal diverging run on a proper A passage by the definition of J. Use the [two-mode comparison](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component) with \(o(p_i)\) additional damaged internal sites. Here are the needed qualifications.

* Every original proper A passage in \(W_i^+\) is in \(J_i\). Thus all contacts are usable and there is a longest proper passage between two particular different axes of length at least \(p_i/2\), going to a longest passage at its first open hit from a contact on another axis if necessary. The open core is connected. In fact the open part of \(W_i^+\) is connected, and no path joining open core sites can lose connectivity by removing parts attached at single joints.
* On a longest such passage of length m count stations admitting an exit to another A contact, off the passage after that station. If its proper price count is \(k\), the exceptions cost \(O(k+z_i+1)\). The charge of [the two-mode proof](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component) still holds since damaged stations and components enclosing damage cost \(O(z_i)\) assignments plus the usual \(O(k)\) tree estimate. A component seeing no deleted contact and carrying no damage is full after the other contacts have been omitted. Thus either one mode has a positive fraction of \(p_i\) prices or a positive fraction of \(p_i\) positions have the required exit.

* The two options at one exit from position j have difference \(2j\) up to a translation and sign after matching their variable tail. These are the same choices as in [mixed pressure §3](mixed_distant_pressure.md#3-charging-every-additional-rail-exit). A fixed fraction has one common pair of modes. Their individual price diameters, ignoring constant translations, are \(O(p_i)\), since all proper passages have price at most \(p_i\), each hull has at most \(p_i\) logical steps and their uplift is now \(o(p_i)\). Hence the sum of the mode difference sets has \(\Omega(p_i)\) members by translating the pairwise differences by one fixed difference.

As in [the three-rail placement](three_arm_boxes.md#3-ordered-boxes-and-independent-guards), use one preceding guard and one following guard per active box. These boxes can realize any necessary ordered switch because they have the same participating axes. In the two-axis case just keep the unused third rail straight. Hold out one initial triple as a run reserve and retain one index class modulo three of the remaining boxes as active with \(\Omega(n)\) weight, omitting a terminal box when necessary. Use [the incompatible-mode estimate](mode_reserve.md) on the active boxes, signed order one. Its width parameter in each box is \(\Theta(p_i)\), and \(P_*\log(2+P_*)=o(n)\). It gives a fixed mode choice per box and a bounded-step progression of width \(\Omega(n)\). Attaching the resulting guards and using the initial reserve contradicts w.

Privacy here uses only the J portions, not the whole enlarged \(W_i^+\). Contact hulls are ordered, core interiors miss all rails, and cut-site visits in different cores are disjoint by the height windows. Nontraversed real incidences do not require physical visits.

## 7. Bounded interior slots and a reserve outside the chosen supports

Otherwise pass to a sublist still carrying (2) with all slot maxima within J uniformly bounded. Indeed if no fixed bound works then a slowly diverging lower threshold gives §6. [Marked slot loss](marked_slot_loss.md) with A and all internal losses marked gives
\[
            |J_i|=O(p_i),\qquad |A_i|=\Omega(p_i),
\]
where \(|J_i|\) counts logical sites. For the second bound, a longest passage of price \(p_i\) itself requires \(\Omega(p_i)\) sites and \(z_i=o(p_i)\). Fix one participating axis receiving \(\Omega(p_i)\) contacts on a sublist still carrying (2). Use the [signed geodesic tree test](geodesic_tree_rank.md#2-signed-rank-on-a-geodesic) on a tree in the open core with these contacts as pendant leaves. Its actual hull costs \(O(p_i)\) by the span and uplift bounds, and every traversal in the tree and hull has price \(O(p_i)\) by bounded slot maxima on the tree. Relative geodesicity follows from minimum fan length. Thus the X-only conclusion of that test, on the chosen axis, gives a menu of diameter \(O(p_i)\) with \(\Omega(p_i)\) elements in its threefold signed differences. The other participating axes are entirely free on these choices.

Take five successive groups with total weight between \(\delta n\) and \(2\delta n\) in each, reserving two gap boxes between consecutive groups. This is possible for fixed sufficiently small \(\delta>0\) by (2). Every group admits a bounded-step progression of width \(\Omega_\delta(n)\). Indeed each difference gcd is bounded, so take a common gcd with a positive fraction of the summed weight, divide after translation, and apply [signed interpolation](signed_reserve_growth.md) with order three, \(P_*\log(2+P_*)=o(n)\). It remains to obtain a separate reserve on one of the groups.

One cannot simply regard the disjoint cores as whole components off the fan. Use this adjustment to [the reserve theorem §2](fan_reserve.md#2-choosing-a-resource). First fix a step bound g from the uniform signed tree constants, independent of \(\delta\). Choose a cutoff large enough to force g consecutive prices on one slot above it. Take as framework the fan, C, and the chosen cores including the gap boxes. Mark C, v and every site of those cores. This costs \(o(n)+O(\delta n)\) marks. Keep all the framework sites, all edges between them except between marks, and all components off the framework with an unmarked contact, with every incidence to the framework. Unmarked stars are full. The order is \(\Omega(n)\) by the initial X sites, whether or not kept in a box. At the fixed cutoff, marked slot loss therefore gives the required slot by choosing \(\delta\) small enough.

The slot lies on an arm or on a passage between framework sites with one end at an unmarked open arm site, by the same formal-vertex argument as in the cited proof. If its other end is in an open core, extend within that core to a rail contact. This differs from the unmarked first site, since all such contacts were marked. Only one chosen core can be touched off the arms. Drop its group if needed and the groups containing either end of the resulting reserve. Two remaining groups have a gap pivot using a different core. The routes of [the reserve theorem §3](fan_reserve.md#3-routes) now preserve a complete group with this independent run. They use the untouched rail contacts of the actual pivot, without using any further core. Filling its step contradicts \(w=o(n)\). This proves the bounded-price conclusion.

At least a positive fraction of the original assignments consequently have p bounded by some K. Their designated crossings are retained since their logical length was at most \(T_0\). They have logical length at most K by p. Choose a common other rail and thin the integral start heights to gaps exceeding \(2K\). The whole crossings are then disjoint by the height bound, even if their original components agreed. This proves §1.
