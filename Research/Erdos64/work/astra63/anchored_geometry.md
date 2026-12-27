# Strings of bounded pieces in a marked law

This note supplies the volume and resampling steps for [localization between marks](marked_path_localization.md). It uses [the first-leaf lemma](interval_first_leaf.md) through the [change-gcd proof](interval_gcd.md). We state the geometric data first. The application to true two-terminal cuts and its finite comparison licenses are separate.

## Geometry

Consider a connected, locally finite, simple graph L with marks M. It has degree three counting one extra incidence at a marked site, and joining all marks to one external vertex z gives a dyadic-free graph \(L^+\). We assume comparison (T). Every finite simple graph of minimum degree at least two with at most one bivalent, embeddable in L after deletion of at most one vertex, contains a dyadic cycle. We call a graph embeddable here if it occurs as a subgraph. We use only ordinary vertex-disjoint paths with physical edge lengths. There is a distinguished set of **anchors** H in L. For a fixed C assume
\[
        |U\cap H|\le C|\partial_L U|
   \quad\text{for every finite nonempty }U\text{ missing }M.          \tag{1}
\]
Outside H the graph consists of strings with block size bounded by an integer \(b\ge4\). We specify the string hypothesis on the components we use, all containing at least one anchor.

* Each component outside H is finite with either two distinct neighboring anchors or one neighboring anchor. At an anchor end the string has a single attaching edge. The two-anchor case consists of a chain of disjoint full two-port units linked in series by single edges, with no extra edges and no marks. Each unit is connected, has two bivalent ports and is otherwise cubic, with order at most b. Each unit's port-edge completion is 2-connected. Any length in its simple port-path set can be used independently on a traversal. The maximum is at least twice the minimum plus two, the differences have gcd one, and a difference one or two is available.
* A one-anchor string has the same structure starting from its anchor, possibly ending in a single extra connected fragment of at most b sites in place of its last unit. All its marks are at this far end, in that last fragment or at the terminal of the last whole unit. The last fragment need not be a full unit. Ordinary edges directly joining anchors and marks at anchors are allowed.

These assumptions also permit a direct marked edge to z. They exclude an infinite string incident with an anchor. In the applications the finite-string assertion follows by mass transport.

### Price and order estimates

There is a constant K depending only on \(b,C\) with the following properties.

1. A physical simple path of length l in L which meets a total of \(a\) anchors and \(l\ge K(a+1)\) offers an entire interval of lengths \([u,v]\) with
\[
                    u\ge l/K,\qquad v\ge 2u+l/K .                \tag{2}
\]
   Only whole constituent traversals away from the ends of its runs outside H are modified. The same argument applies to a path to z after appending its fixed last edge. One can keep every anchor on the path and every visited fragment that is not traversed wholly.
2. Every physical simple cycle of L and every simple path between different marks in L has length at most \(K(a+1)\), counting \(a\) anchors on it.

For (2) use the [string cost calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string). In detail at most \(a+1\) nonanchor runs occur. In each keep the first and last units fixed, counting a partial end fragment as one of them. A run follows the linear order of the intervening units, since the joining edges cannot repeat. If a string is used at both ends of the path the runs cannot overlap on a unit traversed wholly between joins. Every varied unit uses both its joining edges, leaving no third entry. The number p of varied units satisfies \(l+1\le bp+2b(a+1)+a\), and the fixed cost is at most \(p+(2b+1)(a+1)\), increased by one for an appended last edge. The sum of the p menus, for \(p\ge b+1\), contains every integer between the sum of minima plus \(b(b+1)\) and the sum of maxima minus \(b(b+1)\). The excess above twice the lower endpoint after adding the fixed cost is at least
\[
                       p-(2b+2)(a+1)-3b(b+1).
\]
Enlarging K gives (2). For two different marks the interval closes via z after adding two. For a cycle, remove one edge before the calculation, freezing the two end units as above. Restoring that edge gives a simple cycle for every choice. If a cycle were internal to a single unit its order would already be bounded. Thus item 2 holds after increasing K. A useful point throughout is that (2) is a **lower bound on available variation**, not a claim that all prices from the minimum to the maximum occur.

## The infinite bare block

Now suppose L has a unique one-ended infinite 2-connected block B and only finite single-site attachments. Let \(A_0=H\cap B\). Every edge of B is on a simple double ray by 2-connectivity and local finiteness. Any such ray through an off-anchor string must traverse it from anchor to anchor. Conversely every edge of such a traversed string belongs to B. Indeed every edge of an individual unit is on a port passage by the terminal-edge completion, and all the passages can be substituted. More explicitly the old string traversal lies in B, and the rest of B connects its ends outside the string. Otherwise a joining edge would be a bridge there. Every substituted traversal then lies on a cycle with that outside path. A one-anchor string cannot meet B. In particular B has anchors, all nonanchor B vertices have their full degree three within B, and the total order of any open B string is at most b times the number of interior sites of any passage.

Let \(E_x\) consist of a base x in B and all components attached there. The marked bases J are the x with at least one mark in \(E_x\). There is a mark in each nontrivial group away from its base, and at most two, by the [finite-side comparison](apex_limit.md#finite-sides-and-the-number-of-ends). Thus
\[
         J=\{x:\deg_B x=2\}\subseteq A_0,\qquad
                  |E_x\cap H|\le3C+3.                            \tag{3}
\]
For the latter inequality omit x and the interior marks, applying (1) to the rest. In the nontrivial case x itself is not marked since its B degree is two and L has degree at most three. There is a private power arm at every marked base by [joint fusion](apex_limit.md#power-costs-at-the-actual-physical-joints).

For \(x\in J\) let \(q_x\) be the maximum price from x to z inside its group. We have, increasing K as necessary,
\[
 |E_x|\le K(1+q_x),\qquad
             q_x+q_y\le K(1+d_B(x,y))\quad(x\ne y\in J).             \tag{4}
\]
For the first, all internal sites lie on x,z paths. Otherwise a side off the terminal chain of the group with z attached has a single contact and no other incidences. Taking it with that contact, pruning a leaf contact if necessary, gives the forbidden comparison. To justify the single contact assertion one can take the blocks on the x,z chain and their bridges. Every edge of their union belongs to an x,z path, since two distinct entrance sites in a nonbridge block can be linked disjointly to the ends of any prescribed edge. A part off the union has just one joint. If that joint is z its deletion still leaves the required physical support. Equivalently the group without z was connected, and any such part off the chain must be unmarked away from its joint.

Each off-anchor component inside the group is a whole string, since its base is an anchor and no such component can straddle B and a private group. There are at most \(3(3C+3)\) of them by counting at anchors. A string between anchors is traversed on an arm meeting it internally, since it has no mark and no other exit. A one-anchor tail leading to a mark is traversed to its last unit. Its number of whole units is at most \(q_x+1\). These bounds prove the first estimate. For the second, use the two maximum arms and a shortest B connection. They give a simple cycle through z with at most \(d_B(x,y)+1+2(3C+3)\) anchors, and item 2 applies to the marked path before closing.

Finally a marked group with sufficiently large \(q_x\) supplies an interval of private prices \([u,v]\) with \(u\ge q_x/K\) and \(v\ge 2u+q_x/K\), by (2) and (3). All varying units lie in the group. In particular \(v\ge(2+1/K)u\) because \(u\le q_x\). At bounded \(q_x\) a single available price always suffices for uses permitting it. These assertions are deterministic. On the bare graph B, (1) holds with \(A_0\) and J in place of H and M since every unmarked base has all its L incidences in B.

A path between distinct marks uses at most two groups off B. Thus by (3), increasing K again, its **order** is at most \(K(1+\#\text{sites of }A_0\text{ on it})\). This includes paths wholly within one group.

## Trimming with the anchors fixed

Use outside vertex boundaries. For any finite \(V\subset B\), put \(S=A_0\cap V,\ s=|S|,\ h=|\partial_B V|\). We obtain
\[
   S\subseteq V'\subseteq V,\qquad |V'|=O_{b,C}(s),\qquad
                  |\partial_B V'|=O_{b,C}(h).                       \tag{5}
\]
Use a finite multigraph on S. Keep each intact link in V, either an edge or a whole string from anchor to anchor. Record each anchor with a missing B direction as damaged. There are at most \(3h\) damaged anchors. Follow a passage to the first exit. Different lost directions hitting the same exterior site can use different edges there, or the two opposite directions of a single link, and a nonanchor exit serves at most two directions. Add a vertex * and one edge to it from each \(x\in J\cap V\), representing an arm from x to z in \(E_x\). There are at most \(3s\) edges in all.

On every simple circuit, including a parallel pair, the sum of orders of the open strings on it is bounded by a constant times its edge count. Lift to B or use the two separate private arms and z for a circuit involving *. This is a simple cycle. Two distinct direct edges with the same ends cannot occur. In the first case use the cycle bound above, and in the second use the path bound between marks. The number of traversed interior vertices pays for each full string up to a factor b. A uniform even edge set contains each nonbridge edge with probability one half, by toggling a circuit through it, and decomposes into edge-disjoint circuits. Hence the total open order of all nonbridge strings is \(O_{b,C}(s)\).

There are only \(O_C(h)\) bridges in the augmented graph. To see this contract the components after removing the bridges. Mark forest nodes containing * or damage. Every leaf must be marked. Otherwise lifting the anchors in the leaf with all their internal strings gives a nonempty finite part of B with just one exit edge, impossible. The same reasoning excludes an isolated unmarked node. As \(h\ge1\) for nonempty V, the number of leaves and branching nodes is \(O(h)\). Consider any maximal path of unmarked degree-two nodes between the marked or branching nodes. Its anchors together with all their internal strings have at most two missing link incidences. In fact at most two of these anchors are marked bases since every such base has its edge to * leaving this run. Remove those bases at cost at most two more boundary vertices. Apply (1) on B to the rest. Thus at most \(4C+2\) anchors were in this path, and it has at most that many nodes. Suppressing these runs gives the bridge bound. This also treats components away from *.

Take \(V'\) to consist of S and the interiors of all the retained nonbridge links between anchors. Only damaged anchors and bridge ends can lose a B incidence. This proves (5), including \(s=0\) by taking the empty set. Possible direct edges between retained sites may always be restored.

## Sampling small-boundary sets

Here and below the marked-law inputs are exactly those of [the infinite-block step](patch_t3.md#the-infinite-block) on the **marked** event. They use unimodularity with finite expected degree, physical minimum degree counting the marks, apex dyadic exclusion, and the finite comparisons. They do not require T3 on a finite host, or a bound on group order for the one-ended conclusion.

Consider a sequence V with \(s\to\infty\) and \(h=o(s)\). Keep (5). For each component of \(B[V']\) with exactly one marked base discard that base, paying at most \(3|\partial_B V'|\) sites in total, since each component sees a boundary neighbor. The resulting set W has all but \(o(s)\) sites of S and still has \(o(s)\) boundary in B. Restore the whole groups of W inside L. The resulting physical graphs have order \(O_{b,C}(s)\). Indeed on a component with at least two marked bases, (4) makes the intrinsic balls of radius \(\lfloor q_x/(8K)\rfloor\) at its marked bases with \(q_x\ge 8K\) disjoint. Each ball has at least its radius plus one sites by a path to another such base or any second marked base. Thus the sum of all \(q_x\) there is at most a constant times the component order. Unmarked bases have trivial groups.

Sample uniformly among the physical sites, retaining the bare tags (W), marks and anchors. This gives subsequential unimodular limits by bounded degree. A bare anchor has positive root probability. Missing incidences occur at \(o(s)\) bare sites, invisible at every fixed radius. Thus (1) and all the finite tests persist, by checking finite sets together with their stars. An anchor almost surely sees a mark somewhere. Indeed sum (1) over the sets at distances at least j from marks or damaged sites, for \(1\le j\le l\), in the finite samples. The outside layers are disjoint, so the proportion of anchors farther than l from either is \(O_C(1/l)\). Let l increase after taking the limit. Visibility by mass transport gives the assertion everywhere.

In a component with a bare anchor every off-anchor string is finite. The finite forms transfer by inspection of a whole component and its contacts. To exclude an infinite one, note that even such a component can see at most two adjacent anchors, since any three would have a finite witness. Each of its vertices can send a unit shared by those anchors, contradicting unimodularity and visibility. All conditions on strings thus transfer on this event.

The bare tags designate precisely the infinite block in such a component. Here are details, since an attachment must never be counted as a bare patch. A visible bare site retains a finite entire private group almost surely. The probability that the root is bare and its group has order above T is at most \(1/T\) by counting whole groups in the sample. Use the same finite connected group test excluding other bare vertices with a size cutoff and then visibility. Each group has only its base for contacts, and every off-bare site in the component belongs to a group, by following a path to a bare site. The visible bare graph is connected and has no nonempty finite side behind at most one site, including no finite component. This is a full-star test on B transferred away from the losses, using that B was infinite and 2-connected. On the marked event there is a unique one-ended infinite block with only finite attachments by the marked-law inputs. It must be entirely bare. A bare vertex outside it would belong to a forbidden finite side in the bare graph. This proves the assertion.

## The patches with two bounded arms

By [the change-gcd argument](interval_gcd.md), in each such new infinite block the gcd of the changes on arbitrary double rays is one or two. In the bare-root law, obtained by restriction of transports and conditioning the root to be bare on the event with a bare anchor, there are infinitely many marked bases almost surely. A nonempty finite invariant set would receive infinite mass from the infinite bare graph. Their groups are finite.

Use the [finite collar proof](patch_t3.md#transfer-and-uniform-threshold-order) within this block. A finite collection of changes realizing this gcd gives a finite region carrying the gcd on each boundary pair. Invariant occurrence gives three disjoint such regions. Enclose them in one finite 2-connected patch with **two distinct marked bases**, enlarging by finite ears to include the bases. Any pair in this patch misses one region and links to it at two distinct first hits in the patch. Hence it has a menu of difference gcd one or two. This uses no joint realization across pairs.

There is one finite bound L giving a positive density per s of disjoint such bare patches of order at most L with both \(q_x\le L\) in W. Otherwise take failures with size and price bounds growing, density tending to zero, \(h/s\to0\) and s growing. In the limiting law just constructed, some bounded ball displays one such patch with positive probability, including both entire marked groups. The complete stars establish the upper bounds on their prices in the original graph. Transfer and thin the bounded balls greedily, a contradiction. The bound is uniform over all test sequences in this B. Fix the finite list of menus obtained by shifting to minimum zero, with at least two lengths and difference gcd one or two, from patches through this order. On enlarging we require a translate of a listed menu on each pair.

For any fixed r, the bounded patches just obtained persist with positive probability in any further limit, in the infinite block by the bare-tag verification. Enclose one along with a cycle of length at least r by finite ears in that block. Such a cycle exists by 2-connectivity between distant sites. Hence eventually some such patch in W has a 2-connected envelope of circumference at least r, by transfer of a finite witness on a positive event if necessary along a failure sequence. The bound L on the patch stays **unchanged**. The samples W are formed by the same rule once per original V. We use positive density in those very samples on taking the next limit, never a fresh trimming of an earlier patch. All witnesses thereby hold in V. This gives the patch hypothesis of [localization](marked_path_localization.md#setting).

## No anchored marked law

Suppose a unimodular law of L as above has positive probability of an anchor in a component containing a mark. Condition on this invariant event. We obtain B with the stated properties by the marked-law inputs. Root in B by restricting transports. By visibility its anchors have positive intensity, since B has anchors. Use [the increasing exhaustion](one_end_marks.md#exhaustion-by-invariant-sets-with-finite-components) by invariant sets with finite induced components in B. The probability of being an included anchor tends to a positive number. The expected number of exiting edges from an included root tends to zero by bounded convergence. On any finite component, redistribute each of these two counts equally over that component by mass transport. Hence for arbitrarily small positive ratios some component with anchors has boundary divided by its anchor count that small. More precisely one can work on a single sample. If the infimum ratio over all finite sets with anchors were positive with positive probability, condition on its exceeding some fixed positive number there, and repeat the transport comparison. The invariant exhaustion persists, giving a contradiction. Thus almost surely there are sets V with ratios tending to zero, and their anchor counts diverge since B is infinite connected.

The geometry, (5), and the patch argument give all hypotheses of [localization between marks](marked_path_localization.md) on that same B. It forbids these sets. This contradiction proves the exclusion. The proof only uses positive anchor intensity together with mark visibility. It makes no assertion for unanchored components.
