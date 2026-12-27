# One unavailable exterior label in the signed descent

This note adapts the physical ingredients in [linear signed count](linear_signed_count.md), [slot signed](slot_signed.md) and [window gcd](window_gcd.md). The important distinction is between **one unavailable label outside the original section** and labels introduced while retaining branches of that section. An arm to any latter label is a path in the original section. Its price need not be small or even comparable to its span.

## A signed count without longestness

Take any simple s,t path P of length R in the graph whose complete s,t price set is E. Give distinct positions x on P one arm each, ending at vertices z outside P. No arm uses a rail edge or meets P after its start. Their interiors are disjoint and avoid every selected hub z. The same z may be used arbitrarily often. Write a_x for the actual arm cost, H for the number of hubs, and J=|3E−E|−1. The number m of arms is at most

                   4 ceil(log₂(R+1)) J + 6H.                  (1)

There is no assumption of geodesicity, order maximality, upper arm price, uniformity of lengths or dyadic exclusion in (1).

Use a balanced bisection of the ordered rail sites down to singletons. Assign each hub with at least two tips to the smallest node containing them all. It has tips on both sides of that split. For a node I write A_I for all signed changes to the price of the interval between its first and last site by simple traversals there using only its assigned arms and rail, including zero. Set q_I=|3A_I−A_I|−1. At each depth these menus add independently into E−R since both the intervals and the hub lists are disjoint. Integer sumset growth yields Σ q_I≤J at that depth.

Here is the scan on I as in [linear signed count](linear_signed_count.md), with a different treatment of repeated tips. For each assigned hub fix one of its right tips y. Scan all its and all other assigned left tips x together in increasing order. The associated ear x,y has cost c_x=a_x+a_y. A single replacement changes the price by

                       d_x=c_x−(y−x).

When y is strictly greater than the preceding minimum y_i, take an earlier minimizer i. Its hub is different. With x_i<x<y_i<y, using both ears and reversing the middle interval gives the change

                  r=c_i+c_x−(x−x_i)−(y−y_i).

The signature d_i+d_x−r=2(x−y_i) is strictly increasing and negative, paying for at most q_I such steps. All signatures are in 3A_I−A_I using the zero option.

The remaining weak minima occur in groups of constant right tip. Each group belongs to one hub. The groups have disjoint closed spans on the **left** and different hubs. Take a group with first and last left tips a,b. For an interior group tip x compare the changes through its common hub on a,x and on x,b. Their difference, in the latter-minus-former order, is

                     a_b−a_a+2x−a−b.

It is independent of a_x and strictly increasing in x. The group's local signed change menu therefore has four-term excess cardinality at least its group size minus three, allowing a possible zero signature. The group menus add independently in A_I. Thus there are at most 2q_I+3h_I left tips for h_I assigned hubs. Reflect to count right tips. Sum over levels and include the singly used hubs to prove (1). The use of the **untruncated** signed set matters. This argument does not assert a bound on the clipped band alone.

## Which arms are available

Take a logical section F as in [slot signed](slot_signed.md). Every unmarked logical star retains all incidences of the 3-connected host, counting real slot edges to its exterior. Assume at most one actual label y outside the original F. Work in the original physical expansion of F, with terminal spectrum E, under the same growing-sequence and fixed real-slot hypotheses as that note. Use L=log₂(2M), with M bounding B=max E, original mark count u, ten and two plus every simple logical path length of F. Assume the same one-defect comparisons. In the descent use physical prices, logical cuts and both direct-slot stopping rules. **Do not mark exceptional slots merely because of their incidence type.**

A fresh label comes from the discarded open rail at a minimum separator of a paid two-rail cut. It is an actual logical vertex of F. It is outside the retained task, outside all sibling interiors and terminal pendants restored later, and cannot be restored as a terminal. The open rail excludes the two old poles. All descendant choices remain inside the retained task and at splits the only shared sites are terminals. Thus no fresh label occurs on the final returned path or in its reassembly. Its lost incidences use the original complete slots of F. No comparison that has identified two exterior labels is needed to realize such an incidence.

Consider an exact connection between consecutive clean free choices, or the terminal core at the final exact reassembly. Every strict internal bivalent at an unmarked logical site is served by either a direct logical slot to an exterior label or an attached logical component off that core with all its exit incidences. A marked hanging component is first discarded and its attachment marked as in the descent. An unmarked hanging component has at least two **distinct** exterior labels by deleting its joint and a putative sole other exit in the 3-connected logical host. This uses the complete logical stars in the component and at least one other surviving site outside it. There is therefore a route to a fresh label from any such component. This includes the one-lead W case, irrespective of the actual price or order of the hanging part. Use the original route through the connected component, its entrance slot and its chosen exit slot, stopping at the first fresh label. It does not visit the unavailable label. For a direct slot to a fresh label use that slot alone.

These arms are internally disjoint across different selected bases whenever they use different hanging components or different direct slots. Only the fresh endpoints can coincide. An attachment meeting the terminal core only at its joint cannot appear inside another terminal traversal. A single use of an arm is enough, with any fixed actual price. A hub used at least twice automatically gives a terminal substitution for every pair of its selected tips on a common returned rail. The cost of those two arms together is then at most max E. There is no such price bound needed for singleton hubs.

## Exact pieces with only direct slots to y

Use a bare exact two-terminal core with its internal bivalents all decorated by direct logical slots to the single unavailable y. The supporting graph is a subgraph of the actual expansion with y restored. There are no hanging replacements. The same argument works inside an actual successful fold at one apex. There is an absolute length bound C depending on the fixed real-slot data and the stated comparison inputs.

For detail, use the binary exact decomposition of [exact line](exact_line.md). Each nonbare slot at a bivalent supplies a bounded-by-its-maximum power including possibly two. Strip a leaf at either contact as needed. At total lead zero use the terminal merger, at two attach a fresh bivalent, and at one add the terminal edge or use it if already present. A bare decoration costs one. The [interval first leaf](interval_first_leaf.md) test on the full binary tree of prefixes up to the first internal bivalent gives a bounded-distance bivalent of bounded decoration price from either end of every parallel part. Its hypotheses hold by using the true interval at large slot prices and a singleton below a fixed threshold. For large maximum p one can raise the lower endpoint to at least δ₀p/4, decreasing δ₀ first if needed and rounding; a fixed positive fraction of excess remains. Distinct prefixes from a split are private.

Any bivalent in a strand is either next to another bivalent or has access along the strand to a neighboring parallel part. A pair of distinct decorated sites at bounded bare distance bounds both maxima by the true circuit bound after adjoining the two chosen slots to y. In the isolated case use the bounded-distance first bivalent in that adjacent parallel part. This also applies inside a pure parallel alternative, whose length is at least three and whose two end incidences are single. An entire path of length at most two may be excepted. Thus the power and local spare hypotheses of [adaptive slots](adaptive_slots.md) hold. At each fixed span the binary bare orders are bounded, and an unused branch opening uses only bounded bare steps and one final bounded slot. Apply that theorem to obtain C. For a bounded-length link of at least eight, all these direct decorations are uniformly bounded even by using a second bivalent in the link and the circuit bound. There are at least two such sites, since a nonpath has an innermost parallel part and a path of that length has seven internal sites.

## Charge the links before the free-step estimate

Use the lookahead and clean runs of [exterior potential](exterior_potential.md), with the logical changes and opening costs of [slot signed](slot_signed.md). No estimate for the number of free steps is needed to **choose** the descent. Use these priorities at each clean free choice.

1. If some branch ends this run before another free node, take it.
2. Otherwise both branches have a next free node. If a left connection to such a node has a strict internal bivalent with an arm to a fresh label, choose such a branch and record one base and its arm.
3. Otherwise prefer a unit left connection. If neither is unit, prefer an alternative whose left connection contains a bounded exceptional two-lead decoration at a strict internal bivalent.

At this point the entire choice of a left connection means the concatenation of its constant series siblings, with their joints. They are exact terminal cores with all physical choices retained. Their first and last pole positions are not charged as internal bases. In a clean run all current internal sites are unmarked, and the next free node is reached before any further paid cut.

Every link recorded at step 2 is a factor on the eventual returned route. Indeed its constant siblings are passed once and never reentered by later choices. A later retained piece may meet the link at a pole but does not change any of its interior. At a series branching the two children are concatenated on the route. Thus all the selected links have disjoint interiors and any shared ends are just their prescribed poles. Choose the route of each such link through its indicated base. This is possible by the definition of terminal core. These simultaneous choices do not change any returned price or any attained extremum used in a previous decision. The arms just described avoid the entire resulting rail after their bases, and their interiors are private even for records at different depths of the descent. Apply (1) **once** to this returned rail. There are O(J) introduced labels by the truncated potential charge. The number of step 2 choices is O((1+J)L), independently of the unknown total free count. No shortestness of the returned route or price cap on the arms is used.

Cut the kept runs into portions also at these charged choices. The remaining central left connections and their hypothetical outgoing alternatives at step 3 have no such available bivalent. Hence their bivalent decorations use only original direct slots to y. All these left connections have the fixed bound C just proved. The right connections need not have that bound.

## Compatibility with the bounded-gcd count

The D,E bookkeeping in [exterior potential](exterior_potential.md) can be done after the descent. Retain the same guards at the beginning of each contributing piece, splitting additionally at charged choices. This costs O((1+J)L²) exemptions even if the dyadic bookkeeping is repeated per split. The earlier common fold still covers the retained choices. Use [window gcd](window_gcd.md) on the uncharged portions. The following points are needed.

* The left-link bound alone suffices. In the displayed formula there, g divides every central left movement and Δ is a left movement. These are the bounded quantities used to group the grids. Right movements need only be positive, and the prices h_ij are already in [D,2D) by their definition.
* If g=1 the original shifted closures through rung interiors still apply, including their guards. If 1<g and the 2-part q is at most four, the priority in step 3 above is precisely the bounded-V priority needed there. At two consecutive uncharged nonunit links, the alternatives that could defeat the three-neighbor test also lack fresh-label arms by step 2. If q≥8, the central left links have **no** uncontrolled hanging component at a required bivalent. All their direct-slot maxima are uniformly bounded. Thus the power-spoke count on the 40 links applies with no giant-decorator exception. Its two spokes use the one genuine y, so the arms of that closing do not require an accidental agreement of true labels.
* The turned links at step 2 are omitted only as windows. They remain genuine rail segments for the straight passages between used windows. The grids change nothing in the omitted segments. The common-fold no-new-mark argument for the retained rung interiors is unaffected by those omissions.

In particular, with the cited hypotheses and dependencies, the free-step bound is

                    f = O((1+J)L²) + O(R/L^11),

where R is the returned physical price. Reassembly therefore starts with O(1+u+JL^200+f) exceptional sites. The final count below is linear in these sites and does not need repeated whole-core folding.

## The final returned core

Keep one returned physical s,t path P. Every position on a nonbare replacement made at a stop is marked. All other through edges between unmarked sites are bare, by the unit change on a nonbare slot. Work in the exact physical terminal core K of the reassembly, omitting its genuine exterior labels and hanging decorations. The following two facts need only exactness of all terminal prices.

* Every component C off P in K has exactly two different contacts a,b on P. At least two are needed by the terminal-core definition. Three would give a tree in C with three rail leaves i<j<k. Every tree path between leaves must have length equal to the intervening gap, by substitution on P. This is impossible since the middle leaf has positive distance to the median. Chords between nonconsecutive P sites are also excluded by exactness.
* These contact intervals have no strict interlacing. Two interlacing replacements would have their own gap lengths as prices. The two-ear reversal increases the total length by twice the positive overlap. This contradicts exactness. Contact intervals may nest, coincide or share an endpoint.

Mark the terminals and all exceptional sites on P. Also mark both contacts of every C containing an exceptional site. This costs at most twice the original exceptional count off P. Among the remaining C with some internal bivalent having an available arm to a fresh label, charge **both** their contacts as follows. For each distinct earlier contact choose one incident such C and extend from that contact through C to the base of a chosen available arm. The extension has no other P visit. Different choices use distinct C, and their arms are disjoint off their hubs. Apply (1) to these choices. Do the same separately at the later contacts. Finally charge bivalents on P with available arms, by one more application of (1). These are O((1+J)L) additional marks on the rail. The three applications are separate. An arm need not avoid those used in another application.

Every remaining C with an uncharged endpoint and no exceptional site in its interior is now of bounded span. The graph on C with its two contacts and the incident core edges is itself an exact terminal core. Every one of its internal edges extends to a passage by the core definition in K. Its internal bivalents have only direct-slot decoration to y, so the bound C above applies. Write c for this uniform bound on span.

Take any gap [a,b] between consecutive charged rail positions. If a component interval starts strictly before a and ends strictly inside the gap, move a to the furthest such end. This costs at most c. Move b inward by the symmetric rule. If the two cuts touch or pass each other the gap is already bounded. Otherwise no component with one endpoint **strictly** inside the trimmed gap can have its other endpoint beyond that gap. On the left, an interval starting before the old a was already covered by maximality. One starting at or after a and strictly before the new cut would strictly interlace the witness for moving that cut. The right check is the same.

Use the trimmed rail and all components incident with its strict interior. All contacts lie on the trimmed rail. They form an exact terminal core, since any passage substitutes into P and all supplied edges lie on such a passage. Every strict internal position retains its whole bare core star and every internal bivalent has only direct decoration to y. The bound from [adaptive slots](adaptive_slots.md) applies again. Hence each charged gap has length at most 3c after increasing c to at least two. This gives

                    R = O(1+u+JL^200+f).

Absorbing O(R/L^11) yields n≤R=O((1+u+J)L^200), or the weaker exponent 202 with the earlier convention. Here n can be the logical terminal distance or any lower bound on all actual terminal prices. In particular this gives the signed lower bound at sparse loss when there is **at most one unavailable actual label**. It does not establish that a proposed two-flow or other preparation has only one such label. The proof uses the prior asymptotic comparison convention and the cited geometric dependencies, not an order claim at an unrestricted fixed minimum.

## Checks

Run python -B check_off_returned_arms.py and compare check_off_returned_arms.txt. It tests both scans against all actual simple paths in small weighted hub systems, including a choice making every first-to-variable gain in a group identical. All costs there are positive integer subdivision costs. It also checks the trimmed-gap property on laminar interval families through seven rail sites. The general assembly, comparison permissions and bounds are written arguments.
