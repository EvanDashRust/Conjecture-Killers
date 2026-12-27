# Prescribing both ends and the exact price in the stable graph

This proves items 2 and 3 of [the stable modulus theorem](stable_expander.md). Use E, T, H and the working expansion there. Let x,y be the requested distinct anchors and D the excluded sites. Assume the reachability test. Given
\[
              R^{40}\le m\le n/R^{14},\qquad
              m\equiv \phi(x)+\phi(y)\pmod H,
\]
we will construct one simple x,y path of length m in \(E-D\). All constants below are absolute. Costs measure vertices or edges as specified. A polynomial bound includes its fixed multiplicative constant. Take R sufficiently large throughout.

## Short disjoint paths

We recall the residual-path estimate from [core routing](core_routing.md#short-physical-linkages). In an expander here with expansion \(\Omega(R^{-2})\), designate \(O(R^b)\) sites as exceptional, including terminals, for fixed \(b\ge1\). This allows site additions and omissions, and changes in edges touching exceptional sites. Use vertex capacities one, splitting each vertex into in and out nodes. Ordinary undirected edges give traversal arcs in both directions of capacity larger than the total rank. There are no traversals into sources or out of targets. Repeated source or sink capacity up to three is allowed for fans. Include the endpoints of any deleted individual edges as exceptional.

Suppose flow already used has support \(O(R^b)\). In the expander delete that support and the exceptional sites and prune with factor one half. Outside \(O(R^{b+2})\) sites there is an untouched connected part of diameter \(O(R^3)\). A simple residual augmenting path entering it does so first at an in-node and leaves it last from an out-node. The unused arcs there can shortcut this whole portion, including intervening excursions. If necessary erase loops. Thus an augmentation, when possible, costs \(O(R^{b+2}+R^3)\). Cancel any cycles and decompose after augmenting. Iterating this bound up to the required rank gives short paths whenever the corresponding Menger test holds. All exponents in applications of this argument are below 30, even on a skeleton with more than \(R^{490}\) anchors.

## Keeping the two requested ends accessible

Before making reserves take \(R^{330}\) disjoint sets of \(R^{14}\) sites in \(E-D\) off x,y. For **each set separately**, there are two disjoint paths from x and y to distinct members, costing \(O(R^{18})\) in total. Indeed even after one site deletion the majority component contains some surviving source and a member of the target set. The sites outside that component other than the deletions total \(O(R^{12})\), by applying expansion to their union. Use Menger and two augmentations with the initial exceptional count \(O(R^{14})\). Protect the union of all these paths when choosing reserves. It costs \(O(R^{348})\) sites. Only two actual paths out of the endpoints will eventually be used.

Take \(R^{110}\) disjoint **small reserves**, each a tree on \(R^{200}\) sites and of diameter \(O(R^3)\), missing the protected union and D. Arrange that for each reserve at least half its sites survive pruning in E after deleting all other reserves. To see this, first choose \(R^{240}\) disjoint candidates by breadth-first prefixes of connected pruned graphs, deleting all earlier candidates, D and the protected union before pruning. These temporary deletions cost \(O(R^{440})=o(n/R^4)\) and need no modulus control. Sample the required number without replacement. For each position, condition on all others and use a deterministic half-expansion pruning on deleting those others alone. It loses \(O(R^{312})\) additional sites, ruining half of at most \(O(R^{112})\) candidates. The union bound \(O(R^{110+112-240})=o(1)\) proves the choice.

With at most \(R^{130}\) further forbidden sites outside the reserves, from any specified reserve one can reach all but \(O(R^{312})\) sites in E in \(O(R^3)\) steps avoiding other reserves and forbidden sites. Inside the graph from its survival test prune again after deleting the further sites. Additional loss \(O(R^{132})\) leaves sites of this reserve. A path can start at its last visit to the tree. Two specified reserves can consequently be joined with no interior visit to any reserve by intersecting the two large reachable sets, simplifying and trimming. More generally a bounded number of distinct reserves can send disjoint short tails to distinct members of any set of more than \(R^{490}\) sites, avoiding additional short supports within the budget. Draw the tails one by one.

For a working graph G always delete **from E** all small reserves, D and previously committed supports outside the reserves, including alternative choices. Prune with \(\epsilon=1/R\) as in the stability proof. The exclusions before pruning cost \(O(R^{310})\), below \(R^{320}\). This gives the same H and loses \(O(R^{313})\) sites including pruning. Write \(T_G\) for the resulting central skeleton. The reserve trees have no sites in G.

First take this graph before committing any paths. At least \(R^4\) protected pairs of target endpoints have both endpoints in G because all the target sets were disjoint. Keep \(R^4\) such pairs with their paths, at cost \(O(R^{22})\). Also draw disjoint short tails from two distinct reserves to G, avoiding these paths and D. Use G together with just the kept paths and the tails. Reachability from x,y to the two reserve contacts has rank two. Even after one site deletion, at least one path per pair survives to a distinct endpoint in G. All but \(O(R^2)\) of G are in its large component after such a deletion, by expansion and the small-union argument. At least one intact tail reaches that component if both its selected G endpoints are in the large component whenever they survive. To ensure this last property **choose the two tail endpoints in \(T_G\)**, possible by its order and the tail rule. Surviving anchors stay connected after one site loss. Now use the surviving paths and tail for the one-deletion test. Shorten by two augmentations in G with \(O(R^{22})\) exceptions. This supplies two actual disjoint stems costing \(O(R^{26})\) from x,y to distinct reserve trees, meeting no reserve before their ends. Commit them. Protection of unchosen paths is no longer needed.

## The available length changes

Form a new working graph G at each step. Inspect every simple cycle of \(T_G\) with physical lift of length \(c\le R^8\), allowing any choice of passages with that bound. Draw three disjoint short tails from three **fresh** reserves to distinct anchors off the cycle, avoiding the whole physical cycle and the forbidden sites. In G together with these tails there are three disjoint stems from three distinct sites of the lifted cycle to the three reserve contacts, missing the cycle elsewhere. Indeed after deleting any two sites some tail survives and at least one cycle anchor survives. In the skeleton each deletion loses at worst one anchor or disables one link. A simple 3-connected graph stays connected under any mixture of at most two vertex and edge deletions, by 3-edge-connectivity and 2-connectivity after a vertex loss. Follow a lifted connection to the surviving tail, simplify and trim to the last cycle visit. This proves rank three. The shortcut with \(O(R^8)\) exceptions gives total cost \(O(R^{14})\).

Let \(d_1,d_2,d_3\) be the successive arc lengths between these contacts on the cycle. Each nonzero
\[
                                  |c-2d_i|                    \tag{2}
\]
is offered as a positive change with the **same two reserve contacts** in either option. Use the corresponding two stems and either arc. The third stem is unused and the third cycle contact can be internal to an arc. For each cycle one system of three stems suffices. Different offers are inspected without reserving them. When choosing one, commit the whole system, both options and its reserves. Ordinary support of different committed systems is disjoint. Only the two used reserve trees are needed later in that system.

If a positive integer d divides every offer in a working graph, it divides H. To verify this, the sum of the three signed changes \(c-2d_i\) is c. For any link and physical price w of it, use a theta containing this branch. The other two branches are internally disjoint paths in \(T_G\) after deleting the link, with no direct edge remaining. Existence follows from connectivity after the link and any one internal vertex are deleted. Two augmentations give \(O(R^5)\) links. Lifting physically costs \(O(R^7)\), so all three theta cycles are tested. Adding the two cycle lengths involving w and subtracting the third gives \(2w\). Replacing w in just one short cycle by any other link price proves divisibility of their difference. Fundamental cycles from a breadth-first tree of depth \(O(R^3)\) cost \(O(R^5)\), so the tree-potential argument for (2) of [the modulus proof](stable_expander.md#the-integer-and-its-behavior-under-restriction) gives \(d\mid H(G,T_G)=H\). At least one positive offer always exists by the theta and the signed sum.

Start with \(d=0\). While \(d\nmid H\), select \(R^{50}\) disjoint systems in successive working graphs, each with a change not divisible by this d. For zero take any positive change. Select a value occurring at least \(R^{42}\) times by the bound \(R^8\), and replace d by its gcd with that value. The first positive d is at most \(R^8\), and subsequent changes reduce it by at least half. Fewer than \(R^{51}\) systems suffice. They cost fewer than \(R^{110}\) reserves and \(O(R^{65})\) sites outside them including the terminal stems. Thus the fresh selections were available throughout. The final d divides H. A smaller step than H would cause no difficulty in this construction.

Write d as a signed sum of at most \(2R^8+2\) of the selected frequent values, with repetitions allowed. For the smallest value s, take a shortest walk from zero to d modulo s using the values with either sign. Such a walk of at most \(s-1\) steps exists since they generate the subgroup containing d. Correct the integer by at most \(R^8+1\) copies of s. Take a separate system for each occurrence, using the longer choice as base for a negative sign. This gives an independent increment of d. Make \(R^{10}\) such groups with no repeated system.

## Laying out the short part

Start at x, follow its stem, go through all the selected groups in sequence and stop at the arrival in the last reserve A. Keep the stem from y ending in another reserve B. To go from one system to the next join the corresponding reserves by a short connection as above and use the unique path inside each intermediate tree between its two contacts. At every stage avoid all previously occupied sites outside reserves, all committed supports outside reserves, and D. Reserve transfers have length \(O(R^3)\). Each used tree is visited for a single turn, possibly of length zero. Each chosen system uses its two fixed contacts independently of the choice made on its cycle. The whole series and both stems cost \(O(R^{32})\), since each increment uses \(O(R^8)\) systems each of cost \(O(R^{14})\). All connector exclusions stay within \(R^{130}\).

Use base choices for now. Write b for their cost with all transfers and both stems. There are two disjoint partial paths whose free ends have just reached A and B, with no other visits to those trees. Outside A and B forbid D, the partial paths, all the connectors used, and every site required for alternative choices. Include the actual tree turns used in the intermediate small reserves. Unused vertices of those trees and unused reserves can now be released. The forbidden set F is disjoint from A and B and has size at most \(R^{80}\).

## Extending up to a nearly linear scale

We need a path between the two given contacts in A and B, avoiding F, with length in
\[
                         [r,\ r+O(R^3)],\qquad
                         r=m-b-R^6 .
\]
Here \(r>R^{12}\) for large R. We give the details because a short path from the new tip after many extensions would not follow from expansion alone. The extension will use the small reserves' reachability only at the beginning.

Take \(k=\lfloor n/R^{10}\rfloor\). Make \(R^5\) disjoint trees of order k and diameter \(O(R^3)\) missing F, A and B. Take breadth-first prefixes in successively pruned graphs, deleting earlier trees and F, A, B before each half-expansion pruning. Total initial deletion \(O(n/R^5)\) meets the pruning condition.

For each such tree draw a short path from A meeting it first at the path end, avoiding F and B. Use the reachability of the small reserves. Parts of F inside any other reserve are automatically avoided. The target is larger than the exceptional \(O(R^{312})\) set. Make the paths from B in the same way, avoiding the entire union of the A paths as well, at additional cost \(O(R^8)\) in exclusions. In each case join to the prescribed contact inside its small tree. Paths from the same side can intersect.

For any candidate right tree V, delete V from E and prune at half expansion. Denote this fixed graph by \(E_V\). It misses \(O(R^2 k)\) sites in all, so at most \(O(R^2)\) of the other large trees have fewer than half their sites in it. Each approach from either side meets at most \(O(R^3)\) other large trees. Thus among the \(R^5(R^5-1)\) ordered pairs there are distinct trees U,V for which

* U has at least \(k/2\) sites in \(E_V\),
* the approach from A to U misses V, and that from B to V misses U.

Indeed the number excluded is \(O(R^8)\). The two chosen approaches are disjoint and otherwise miss both selected trees. Keep V fixed and keep its approach. Grow only the path from A.

At each step the moving end is at a tree U of size k, diameter \(O(R^3)\) and at least \(k/2\) sites in \(E_V\). Both paths miss U and V except for their respective end contacts. Put in a set Z the sites of F, all sites of A and B, and the two current paths **except** their end contacts at U,V. Its order up to stopping is at most
\[
                  R^{80}+2R^{200}+n/R^{14}+O(R^3)=o(k/R^2).
\]
It misses U,V. We do not include the unused parts of earlier large trees in Z.

While the sum of the two path lengths is below r, choose a new tree \(U'\) of order k and diameter \(O(R^3)\) in \(E_V\) after deleting Z and U and pruning. The deletion has order \(O(k)\). Thus \(U'\) misses both current paths and both current trees. Separately prune \(E_V\) after deleting only Z. This loses \(o(k)\) sites, and therefore reaches both U and \(U'\). Connect them in \(O(R^3)\) edges in this last graph, trimming to a last U visit before the first \(U'\) visit. Inside U use its tree to join the current contact to this departure site. This turn has length zero if contact and departure coincide. The connection from U to \(U'\) has positive length since the two trees are disjoint. The whole extension thus adds between one and \(O(R^3)\) edges, without revisiting any used site or entering V. Now \(U'\subseteq E_V\) serves as the new U. The exposure estimate for Z concerns the actual paths and holds inductively, including the last overshoot.

At stopping, prune **E itself** after deleting just Z. This again loses \(o(k)\) sites. Join U and V by a short path in that graph, trimming to its last U and first V in order as above. Use the two tree turns. We have a single simple connection of length between r and \(r+O(R^3)\), including the approaches at both ends. No past unused portion of an intermediate large tree was promised for future use.

## Filling the exact deficit

The base x,y path in \(E-D\) has length in \([m-R^6,m-R^6+O(R^3)]\). By the endpoint rule its deficit from m is a positive multiple of H, hence of d. At most \(R^6\) independent increments are needed from the \(R^{10}\) groups. Use that many. The connecting path avoided all alternative supports, so changing the choices gives a simple path of length exactly m, as claimed.

The proof gives no simultaneous routing assertion for several different prescribed pairs. Its two stems at an individual pair are essential even when only one exact cycle length is desired. Covered hypotheses, consequences and local arithmetic and graph checks are in [outside residues](outside_residues.md).
