# Physical growth after arbitrary deletion, with one joint charge for the labels

2 January 2027 UTC. The [two-sided cuts](expander_terminal_slabs.md#1-a-capacity-estimate-with-two-moving-cuts) can be measured in an actual punctured graph, even if the deleted sites have unbounded degree. The short-turn test and the low count are in the graph **before** deletion. We use one block-forest calculation to remove the new turns between different blocks. The loss is in height, so a very long subpath with a small change of level presents no difficulty.

## 1. Statement

Use X simple, 2-connected, dyadic-free on \(n\le2N\) actual sites, the strict numerical one-defect comparison and the [guarded path estimate](radial_uniform_all.md#1-statement-and-order-convention) at \(0<\delta\le1/4,\ p=1/(1-\delta)\). Take **any** set B of b sites of X. On \(X-B\) take any number of integer 1-Lipschitz functions \(f_i\) and intervals \([a_i,a_i+R]\) of a common integer length \(R\ge1\). Suppose their closed strips
\[
                     W_i=\{a_i\le f_i\le a_i+R\}
\]
are pairwise disjoint. One can work in separate components by extending the respective functions constantly outside the interval on the other components. Write

* \(m=\sum_i|W_i|\),
* \(c_i\) for the maximum number of vertex-disjoint paths between \(f_i\le a_i\) and \(f_i\ge a_i+R\) **in \(X-B\)**, with endpoints counted, and \(c=\sum_i c_i\),
* \(s=\max(3,\lfloor R/(100\ln(2R))\rfloor)\), and e for the total number of sites of the strips which in **X** are low or have more than one turn class at short-cycle threshold s, as in [the original growth theorem](physical_terminal_growth.md#1-statement).

Then
\[
     \boxed{\displaystyle
        c\ll \frac{m}{R^p}+
           \frac{m^{1-\delta}(b+e)^\delta}{R}+\frac{bs}{R}.}    \tag{1}
\]
The number b is not multiplied by the number of components, strips, neighbors or degree losses. In particular along growing scales with \(b+e=O(c)\),
\[
                              m\gtrsim c R^p .                  \tag{2}
\]
No star is represented by a substituted passage or an artificially folded apex.

## 2. Restore both cuts and the same real sites

At any step use the same relative subinterval of the original R steps in each strip, of length l at least \(200(s+1)\). Write \(c'\) for the summed capacity across the current subinterval. Use its two end thirds, each of length \(\lfloor l/3\rfloor\), with summed capacities \(t_1,t_2\), and put \(t=\max(t_1,t_2)\ge c'\). Take minimum cuts in the two end thirds separately in \(X-B\) and restore each with its reachable middle as in [the strip argument](expander_terminal_slabs.md#1-a-capacity-estimate-with-two-moving-cuts). This retains the full middle levels and gives all noncut retained vertices their actual \(X-B\) stars. Each retained part is within its own original strip.

In one subgraph H of X keep all these parts with their internal edges, put back the actual B sites once and retain every incidence from the retained parts to B. No edges between different parts or inside B are needed. There are at most \(2t+e+b\) low sites in H, since a noncut retained ordinary site keeps every X incidence. Its order is at most \(m+b\) and at most n.

Take the \(c'\) disjoint paths across the current subintervals, trimmed so as to stay in their own strips. Take on each a subpath travelling between the middle levels with a further margin s on both sides, staying within those new limits by first and last hits. The signed increase in its own height on each such path is at least \(l/4\). Delete all sites counted in e on these paths, losing at most \(2e\) in net height and producing at most \(c'+e\) vertex-disjoint ordinary paths. Each remaining internal site v has all its X neighbors in H, and its original short-turn graph at threshold s is connected. At v the successive edges need not lie in one H block. The following argument handles precisely this issue.

## 3. Charge every serial obstruction by one short path

Use the incidence forest of H with real vertex nodes and centers for all nonbridge blocks and bridges. The latter have a center adjacent to their two ends. A path in H gives the tree route of its ends after each maximal subpath within a single block is represented by a visit to that block center. Its successive changes of block occur at actual articulation sites of the path, in order. This holds because a path cannot leave a block and return to it without repeating the joint of that departure. In particular every **real** site node of the projected route occurs on the physical path. The route edges of different vertex-disjoint paths are disjoint since each is incident with a real site, even when the routes meet the same block center.

In each tree containing B sites take the minimal subtree connecting just those sites and call the union T. Split T at the B sites and at its nodes of degree at least three. This leaves \(O(b)\) segments with no split node in their interiors. Indeed every leaf is marked, and the number of branching nodes and the summed degrees of all split nodes are \(O(b)\). Singleton subtrees require no segments.

Consider any change of block at an internal v of one of the remaining paths. By connectedness of the short-turn graph at v there is a simple X cycle of length at most s using **two incidences at v in different H blocks**. To see this just follow a chain of turns connecting the two path edges, and use the first change of block along the chain. Every incident edge at v belongs to H. The short cycle must visit B at least twice. Otherwise its ordinary part is connected and within s steps of v in \(X-B\), hence in the retained middle levels. All its edges would then be present in H, contrary to the different blocks.

Take the arc of that short cycle between consecutive B visits containing v. Its endpoints are different and its ordinary part is in the current middle levels of the same strip, by the margin s on v. This is an actual simple H path. Its projected tree route crosses v between the two different H blocks, so v belongs to T. If v is not itself a split node, that route traverses **the whole T segment** containing v: interior nodes of this segment have T-degree two and neither end of the route is internal to it. In particular, for each such segment containing any change, choose one of these price-at-most-s paths. Its open part lies wholly in one original strip and contains all internal real nodes of the segment in tree order. Thus all changes at those internal real nodes, even from other paths, occur in that same strip. This uses disjointness of the original strips. It permits a single height function on the chosen segment for the next charge.

On each remaining path, for each T segment containing changes of block at its internal real nodes, erase the portion from the **first to the last** such change, cutting at both endpoints. A solitary change just splits the path. On one segment all these erased portions occupy disjoint ranges of the chosen short path in the following sense. Both end sites are on that short path. Every real node between them on the segment must occur on the path being cut. Interlacing or overlapping ranges for two disjoint paths would therefore use a real node twice. Hence the sum of the **absolute net height changes** of all these portions on the same segment is at most s, using the corresponding disjoint subpaths of the one short witness and the Lipschitz bound in \(X-B\). The erased portions themselves may have been arbitrarily long. The total net cost is \(O(bs)\).

There are only \(O(c'+e+b)\) splits and erased portions. On a projected route the intersection with its T subtree is connected, so the number of segments visited is at most one plus the number of relevant incidences at split nodes. In taking the sum, each such incidence is used by at most one projected route, by edge disjointness there. Changes at split nodes cost \(O(b)\) more individual splits, since changes occur at real sites. After each split omit its two bordering edges if needed to make the retained parts vertex-disjoint, and omit parts with fewer than two edges. These operations cost \(O(c'+e+b)\) additional height units. Each remaining part is contained in one actual nonbridge block of H.

## 4. Iteration

Suppose first \(m\ge b\) and \(c>0\). The path estimate in H and the preceding charges give an absolute coefficient \(C_1\) at the fixed path inputs with
\[
               c'l\le C_1\{m^{1-\delta}(t+e+b)^\delta+bs\}.    \tag{3}
\]
Indeed the retained parts live in H of order at most \(2m\), with the stated actual low count, at most \(O(c'+e+b)\) parts, \(c'\le t\le m\) and order at most \(2N\). The \(O(c'+e+b)\) lost steps are included in the first term. We used the signed height gain on the original crossing only. Each surviving piece contributes at most its actual length to that gain even when its orientation is reversed.

If at the first step \(cR\le2C_1 bs\) or \(t\le b+e\), (1) follows directly. Otherwise pass to the end third of larger **summed** capacity. At every later step \(c'\ge b+e\), so the \(bs\) term is absorbed for \(l\ge 2C_1 s\). As in [the two-sided product](expander_terminal_slabs.md#1-a-capacity-estimate-with-two-moving-cuts), through \(\lceil\log_{1/\delta}\ln(2R)\rceil\) steps the required lengths are available for all sufficiently large R, since \(3^k=o(\ln(2R))\) at that number k of steps. The product gives \(c\ll m/R^p\) in this case. Bounded R uses \(cR\le m\). When \(m<b\) that same trivial estimate is bounded by the second term of (1), as required. Finally if \(b+e=O(c)\), at large R the last term in (1) is \(o(c)\), so either remaining term gives (2).

## 5. Examples of simultaneous lower bounds

At an actual [selected lower block](nested_lower.md#1-physical-statement-and-the-returned-alternative) K, use its own order v in place of n. Put \(t=1/\min(1,\alpha(K))\), \(k=v/t\), and select \(h=\max(1,\lfloor k/16\rfloor)\) terminals Y with [the order retention of the single-cut argument](expander_terminal_scars.md#2-applying-actual-volume-retention). As there a single arbitrary terminal suffices at \(k<16\). The actual low count is \(O(k)\) and below \(\sqrt v\). Use the fixed-power local turn inputs so \(e=O(k)\) at every \(R\ge t^\rho\) at any fixed \(\rho>0\), or the quantitative threshold given there. No bound on the physical number of missing incidences after deleting B is needed.

**Avoid a prescribed small fraction of k.** Take \(b\le h/20\). For \(A\subseteq Y-B\) of size \(l\ge 2b+1\), put \(m=|B_R^{K-B}(A)|\). If \(m<v/2\), every ordinary cut in the deletion from A to the R layer costs at least a fixed fraction of l. Otherwise restore B to the deleted list, and a surviving component must contain one of A and have more than \(v/2\) sites, although it cannot leave that ball. This uses a cut of size below, say, \(l/8\), with \(b\le h/20\), hence the total loss is below both l and \(h/3\). Apply (1) of this note to the distance from A in the punctured graph, taking constant height above R on unreachable components. The last term is absorbed at large R since \(b\le l\). Thus
\[
                  m\gtrsim\min\{v,\ k R^p(l/k)^p\}.             \tag{4}
\]
For a fixed \(\eta>0\), after deletion of any \(b\le\eta h/10\), \(0<\eta\le1/2\), all but \(\eta h\) of the original Y can therefore receive disjoint allocations of \(c_\eta\min(R^p,t)\) sites **within reach in the punctured graph itself**. Indeed take a maximizing bad sublist as in [the allocation proof](physical_terminal_growth.md#5-simultaneous-allocation-inside-each-neighborhood) among the surviving terminals. Formula (4) excludes any bad list of size \(\ge\eta h/2\) at a sufficiently small fixed coefficient. This works separately for every deletion; the allocations are allowed to depend on the deletion.

**Allow every inherited mark to be deleted.** Here b may be any \(O(k)\), including all inherited marks. No survival of a Y majority under this larger deletion is implied. Instead take *any* list of metric annuli of width R in \(K-B\), with disjoint closed strips, whose ordinary crossing capacities sum to at least \(c_0 k\) for some fixed \(c_0>0\). They pay \(\Omega_{c_0}(k R^p)\) different vertices of K outside the entire B. For example, \(\Omega(k)\) different components may each have only one prescribed radial crossing. One can take a separate collection of sources in each such component and charge the union of their annuli. At \(R\asymp t^{1/p}\) this already costs \(\Omega(v)\) **inside those strips**; in particular, having \(\Omega(k)\) different components extending through radii \(\omega(t^{1/p})\) is excluded.

For any incomparable family of lower children in the original minimum one may test all of them after deleting their inherited marks. The ordinary sites used by those tests are physically disjoint across the family. The bound (1) inside each child pays its own b, not the product of b with the number of tested strips. The harder remaining case is concentration of the disjoint path demand in a small number of surviving regions, or all useful routes crossing the original marks. No substitution of induced expansion in the deletion for the previous ambient expansion is justified.

[Finite controls](expander_terminal_slab_checks.py) test 439 changes of block, their 226 disjoint ranges on 52 real short paths connecting labels, and two-sided cuts with 452 restored label incidences. [Receipt](expander_terminal_slab_checks.txt). The fixtures test the finite geometry and arithmetic only.
