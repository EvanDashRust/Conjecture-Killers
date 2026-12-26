# A bound on the entire terminal core with congruent passage prices

This strengthens [the congruent distance bound](congruent_section_distance.md). Besides the superseded distance-only estimate, the new ingredients are [direct contacts in a unary run](direct_unary.md), with its [finite test](check_unary_core.py), and [the two chain arguments](moving_chains.md). Use all the one-defect comparisons needed there and in [short strands](unbounded_group_strands.md). For clarity we take \(N=\infty\), where N is the [one-defect minimum](terminal_comparison.md), as is automatic **inside a contradiction** with unbounded orders at most N. This is a written conditional result with a finite calculation. It does not exclude a finite N.

## Statement

In a finite simple dyadic-free X take vertex-disjoint terminal cores K. A core consists of the union of all simple paths between its two distinct terminals, so adjoining the terminal edge makes it 2-connected, with the single-edge case allowed. All its terminal lengths agree modulo an integer \(g>2\), allowed to vary between cores. Mark a total of u exceptional sites, including all terminals. At each other bivalent of a core take one private decoration to a set Y of actual vertices outside **all** the cores. Allow repeated exterior contacts across decorations, and keep all other sites of decorations mutually private and off the cores.

A decoration is a direct edge to Y, or a connected hanging component with its edges to its base and to Y. In the latter case require each site of the component to have degree at least three counting those edges, and require at least two different actual Y contacts. This is the usual setting after moving any mark in a hanging component to its joint. The **order** below counts only sites in the cores. Let \(L=1+\lceil\log_2(2+M)\rceil\), where M bounds the length of every simple path in one core with its private interiors, before adding Y. Then
\[
                      \sum_K |K|=O((u+|Y|)L^{8}).              \tag{1}
\]
For a nonempty family \(u\ge2\). There is no degree bound. The estimate is for the sum, without repeating the charge for Y in each core. On one core it includes the longest simple path as well as the order, even if the two terminals are adjacent.

## Opening and marking budgets

For any set S of actual sites, a family of paths of price two or a dyadic up to \(M+2\), between different elements of S, with disjoint interiors off S, costs \(O(|S|L)\). Indeed two parallel paths at the same price give a dyadic. The simple graph at one price has no dyadic by lifting, so is 2-degenerate by the comparison, and we sum over the prices. We use this [opening count](congruent_section_distance.md#paying-for-failures-of-individual-folds) also with core sites in S. All charged paths below are contained in one physical core with its attachments except possibly the two terminal edges to Y.

Apply the initial marking steps of the distance proof, pooling the openings over the family. We recall what we use.

* A failed individual fold of the contacts at a bivalent to one apex gives an opening on Y. After marking those bases we have D or W decorations at the others, with an individually successful fold. The one-defect argument prunes a possible leaf at the joint.
* Mark all bare sites of a maximal disjoint family of violations of the local strand rules off the marks. Each violation has bounded bare size and forces an opening on Y. Thus we may use the no-three-consecutive-bivalents rule, the no-three-bivalent-neighbors rule and the other tests in the [rigid-band argument](congruent_section_distance.md#an-inexpensive-route-through-a-rigid-node) whenever all indicated sites are unmarked.
* Root the reduced series, parallel and rigid decomposition of each core at its added edge. Every expansion inherits congruence by substitution. As in [minimal subtrees and a shared pole](congruent_section_distance.md#minimal-subtrees-and-a-shared-pole), mark both poles of a maximal vertex-disjoint family of unmarked minimal expansions other than paths of at most three edges. These force openings on Y. At a remaining minimal such node with just one pole marked, fold that pole too. This supplies an opening involving only Y and the old marks as possible ends, with interior avoiding both. Take one per distinct other pole and mark those other poles. This is the second logarithmic charge.

The resulting set B of marked sites satisfies
\[
        |B|=O((u+|Y|)L^2).
\]
Every expansion with no internal B site that is not a path of length at most three now has **both** poles in B. Indeed it contains a minimal such node, with no marked site available other than the two external poles.

We need an additional neighbor count. There are only \(O((|B|+|Y|)L)\) unmarked bivalents with a neighbor in B. At each choose a single such neighbor. A direct decoration supplies an opening of length two on \(B\cup Y\). For a W with lead e zero or one and folded pole prices P, take a power in \(P+1+e\), allowing two. With no lead add the terminal edge to the pole or use its existing edge for price two. With a lead add a fresh path of length two. The forced power unfolds at some actual label. Adding the edge from the B neighbor gives the stated opening. Interiors are private since every other site besides the base is inside its own decoration. Write
\[
                         A_0=(|B|+|Y|)L .
\]

## Keeping the nodes to be counted

In the expansion forest of the cores retain the nodes with a B site in the open interior, and also all nodes not representing a path of at most three edges. Single physical edges are leaves not counted as nodes. An unretained child represents a path of at most three edges whose internal sites are unmarked bivalents. Retention is hereditary upwards, since a short path cannot contain a nonpath or longer path. Whole unretained cores cost \(O(u)\).

Write k for the number of retained children at a retained node and j for the number of B sites introduced there, meaning its nonpole skeleton vertices in B. We have \(\sum j\le |B|\). A retained leaf with \(j=0\) has its poles in B. Its open interior is nonempty. Ignore a possible direct pole edge and fold both poles with Y for all its interior incidences and decorations. This forces an opening on \(B\cup Y\), since all internal degrees are at least three and the sole new site can be pruned if a leaf. A duplicate incidence gives price two. The interiors, including all decorations used, are disjoint for the different leaves. This charges \(O(A_0)\) leaves. Thus the number of nodes with \(k\ne1\) or \(j>0\), and the sum of k over them, are \(O(A_0)\). Between them there are \(O(A_0)\) unary runs.

## Price and order of one layer

Count at a node all its nonpole skeleton sites and all internal vertices in unretained children. This accounts for each core site once apart from the two original poles. We claim the per-node bound
\[
                      O(k+j+1+e_i)                            \tag{2}
\]
where \(e_i\) counts ordinary stretched links at that node incident to a B site, with a stretch meaning a path of length two or three. Their bivalent interiors are unique to the node, so the additional neighbor count gives \(\sum e_i=O(A_0)\).

At a series node cut at the retained children and marked joints. A string of ordinary links between such cuts has unmarked bivalent internal sites, hence bounded length. At a parallel node there is at most one ordinary unit or length-two bypass in total by congruence, simplicity and square exclusion. Ordinary length-three bypasses either pay \(e_i\) or are bounded by the three-neighbor rule.

At a rigid node call the k retained links holes. Use the [rigid-band argument](congruent_section_distance.md#an-inexpensive-route-through-a-rigid-node) with these holes. There are \(O(k+j+1)\) bands since there are no three consecutive bands disjoint from all marks, ends and holes in that test. Put into a set S the two poles, all j marked vertices, hole endpoints and seam endpoints. Thus \(|S|=O(k+j+1)\). Every other vertex has a unit edge to S. Indeed all internal links of a band satisfy \(g\mid2w\). Ordinary internal ones are therefore stretched. An unmarked nonhub with no unit edge would have three unmarked bivalent neighbors, forbidden. Any remaining unit link is an arm at a pole.

At most \(O(|S|)\) nonhubs have two unit edges to S, by the price-two projection. At most \(2|S|+O(e_i)\) nonhubs are incident to a stretch ending in S, since an unmarked hub has at most two such edges. Each still uncounted site needs at least two ordinary internal stretches to other nonhubs. If internal stretches have length three, two at this site violate the common-end rule. Otherwise they have length two. In the graph of these length-two links between **all** nonhubs take a maximal matching. Each matched link with the unit edges from both ends to S gives a path of price four, with interiors disjoint off S. Equal ends would already be a square. There are \(O(|S|)\) matching edges by projection. All nonhubs have at most two incident stretches, so this counts all sites incident to these links up to a constant factor. This proves the skeleton site bound. The number of ordinary stretches is now bounded by the same argument at their endpoints. Ordinary unit links contribute no interior, proving (2).

These tests use local rules only at unmarked sites. In particular the two first bivalents on two length-three paths from one site and their next bivalents give the common-end exclusion, without using the far endpoints. At a seam the test in three ordinary consecutive bands uses the unmarked central neighborhood. We have not bounded the degree at a marked terminal.

Remove the exceptional nodes already counted and those paying any \(e_i\). Their entire cost is \(O(A_0)\). What remains has \(O(A_0)\) runs with \(k=1,j=e_i=0\). Every node now has bounded bare size, including its unretained links. Between two nonseries entries there is at most one series node. It gives the two flanks in [moving chains](moving_chains.md), and either nonempty flank has length at most three by the unmarked internal bivalents. Pay the two ends of each run directly, including any leftover series nodes. Use the transition description of that note on the rest.

## Charging recurrences of one pole

We give the disjointness details because multiplying a per-run logarithmic loss by every occurrence of a persistent pole would not give (1).

Fix an integer threshold \(h=\lceil C_0 L\rceil\), with \(C_0\) a sufficiently large absolute constant. In each remaining run take, for each vertex x, the interval of indices with \(x\in A_i\). Intervals of at least h indices will be called long. Let r count the long intervals over the forest and let X* be the set of their vertices. Write Z for the sum of the long interval lengths, so \(rh\le Z\). Two different pole intervals in the same run overlap in at most two indices. Indeed if the same entrance pair persisted through two complete transitions there would be two consecutive parallel entries without intervening motion. A dropped pole cannot return.

Trim the first and last five pairs of each long interval. On the rest x is fixed. Divide into consecutive 12-transition chunks as in [the persistent-pole argument](moving_chains.md#a-pole-persisting-through-many-transitions), leaving a bounded leftover. In an individual chunk fold x with Y, keeping the indicated ordinary decorations away from x, and excluding contacts at the moving ends. Successive chunks share just x and the moving interface site, so work in two index parities to count failures.

The parts kept in different long intervals are disjoint off X*, and do not meet X* except at the particular fixed pole. Here is the reason even for poles shared across different runs. An interior occurrence other than x cannot extend across the discarded buffer of pairs at either end. It would be a second pole there alongside x for at least three successive pairs. A site internal to an unretained path occurs only there. Otherwise appearances outside the interval would have to continue through its boundary pairs by connectedness of the occurrences in the expansion tree. There is no branching into another retained subtree in these unary runs. Within the same run a different long pole could meet only the first two or last two pairs before trimming. This proves the required privacy, including from every other x that will be used as a label.

Each failed chunk gives an opening on \(Y\cup X^*\), by lifting the cycle at the apex or a duplicate edge. A physical vertex x is used only as a possible endpoint. Over the two parities there are \(O((|Y|+r)L)\) failures. An absolute number of consecutive successes is the most possible by the persistent-pole argument. The trims, leftovers and one initial successful string per long interval therefore give
\[
                         Z\le C_1(|Y|+r)L .
\]
All constants here are independent of \(C_0\). Taking \(C_0>2C_1+20\) proves \(Z=O(|Y|L)\), by \(r\le Z/h\). This charges the **entire** long intervals, not just a bounded region in each one.

## The rest of the forest

Drop the transitions touching those intervals. This costs \(O(A_0)\), leaving \(O(A_0)\) chains in each of which no vertex belongs to more than h entrance pairs. Partition each into consecutive groups of \(C_2(1+h)^5\) transitions for a sufficiently large fixed integer \(C_2\), plus a shorter leftover. In each full group trim \(2h+4\) transitions at each end. The remaining groups are pairwise disjoint, by the same occurrence argument, since a pole cannot persist across either buffer. Here there is no X* in the test. Fold all the decorations used inside each trimmed group to one apex, with exterior ends in Y only. In particular take the decorations along all its ordinary links and flanks, and no attachments at its boundary poles.

Every such group fails by [the moving-pole lemma](moving_chains.md#moving-poles). Its opening has endpoints in Y and interior within its group and private decorations. There are \(O(|Y|L)\) full groups in all. Including the leftovers, the number of transitions is \(O(A_0(1+h)^5)\). Restoring the bounded layer charges, the exceptional nodes, and the original poles gives (1).

## Shared marked sites

The same estimate holds for a family in which core intersections are allowed **only at vertices marked in every occurrence**, counting u with multiplicity. Retain the common external set Y off the union. All decorations at unmarked sites remain private. The individual and local tests avoid the original marks, the second minimal-node test folds the involved marked pole, and the leaf and neighbor tests use marks only as possible ends. The projections inside an R node are per node. In the chain tests, removing the buffers excludes every old shared vertex from the charged interiors. Indeed an original marked vertex present in a unary run was already a pole at its beginning since no mark is introduced in the run. It can persist across the trimmed portion only in the fixed role x which is treated as a label there. No new multiplicity arises in the global projections. The tree counts and root charges already use occurrences.

## Scope

The bound pays only for the terminal cores. It does not bound the order of the private decorations, require any common fold of different cores, or assert that the same exterior prices can be counted twice. The rigidity assumption concerns **all** ordinary simple terminal paths in each respective core. It does not follow from a statement about just one parity or about a gap in an interval of prices. The proof is a written deduction under the stated inputs, including [the finite unary test](check_unary_core.txt). [Separate controls](check_unary_shapes.py) recover both possible internal-hole profiles in the tested size range and check the arithmetic and endpoint selection in the moving argument ([receipt](check_unary_shapes.txt)). No Lean certification of this graph argument is claimed.
