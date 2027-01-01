# Two event types suffice for an arbitrary vertex boundary

1 January 2027 UTC. The count in [clean boundary](clean_boundary.md) allowed a charge for triangles. Here even that charge is unnecessary at the actual minimum. Neither a radius factor nor any degree-excess term remains. The proof uses the block structure of a partially retained shortest-path tree. Every counted site is a physical vertex.

## 1. Actual expansion test

Let G be a globally order-minimal counterexample of order n, secondarily minimizing edges. Its high vertices (degree at least four) are independent by deletion of an edge. Write N for the [one-defect order](../../astra63/terminal_comparison.md#exact-reduction), so \(N\le n\le2N-1\). Root G at any o. Let X be the long mergers (mandatory jump at least five), E the deep horizontal edges (mandatory LCA height greater than two), as in [the hull theorem](radial_audit.md).

For every nonempty **proper** S whose closed neighborhood \(S\cup\partial_G S\) contains neither a vertex of X nor an edge of E,
\[
                      \boxed{|S|\le111505\,|\partial_G S|.}       \tag{1}
\]
In particular this holds when the exterior label set is small but some of its vertices have arbitrarily many incidences. The argument never treats an ancestor link skipping layers as a graph edge. A separate test at a new root on the graph induced by a closed region is possible by the same proof. In §§1–4 it suffices for G to be connected and simple with no square, no octagon and no adjacent high vertices, with all sites of S having degree at least three in G. The full minimum assumptions are needed again in §5.

## 2. Retaining the right part of a shortest-path tree

Choose one shortest-path spanning tree T in G at o. Every ancestor mandatory in the original graph belongs to that vertex's T path. A non-tree edge between consecutive spheres with both ends in the closed neighborhood enters a short merger, since a unique incoming edge belongs to T. Its T path from the higher endpoint to the lower rises at most three steps from the higher and two from the lower, meeting no higher up the tree than the common mandatory ancestor. Indeed the path through **any** first predecessor of the merger must use that ancestor. A horizontal edge in the closed neighborhood needs at most two steps on either side.

Put \(B=\partial_G S\). Take the graph Y on \(S\cup B\) with all edges incident to S. Include also the first three actual T steps toward o starting at each site of B, or all steps available when fewer, and the sites on these steps. No other edges are needed. Every retained non-tree edge has its T path retained. Along either ascending part from S all steps are present up to a first visit to B, and the stated padding supplies the rest. Thus the retained tree edges span each connected component of Y. Mark all sites of \(Y-S\) and the topmost site in each component. Every component touches B by connectedness of G and properness of S. The number m of marked sites is at most \(5|B|\). Every unmarked site has its whole original star.

Take **any** nonbridge block P of Y. The retained spanning tree restricts to a spanning tree of P, since any simple path between two sites of a block stays in the block. Let s be the topmost vertex of this tree. The tree path from s to any v of P has length \(d_G(o,v)-d_G(o,s)\). Thus every shortest path in P from v to s extends by the fixed T path above s to a shortest path to o in G. An original compulsory vertex between those depths stays compulsory on every such shortened path. In particular if v is a multiple-parent site in P it has an incident inward non-tree edge there. That edge had both ends in \(S\cup B\), so its higher end was a short merger in G. Its closest mandatory ancestor is at most three layers earlier in P as well, with s itself sufficient if the former ancestor was above s. The same reasoning bounds horizontal LCA heights by two. This is a **one-way** transfer. An arbitrary induced subgraph at an arbitrary new root would not justify it.

Consequently P has no long merger or deep edge when rooted at s and inherits high independence. By [the arbitrary-degree shallow theorem](arbitrary_shallow.md) we have
\[
                             |P|\le1000+7100 z_P                \tag{2}
\]
where \(z_P\) counts vertices of degree two within P.

## 3. Why a serial string cannot consume the estimate

Use the incidence forest in Y on all its blocks, including bridges, with vertex nodes for articulation sites and marked vertices. Keep each incidence between these two kinds of nodes. A vertex of P that is low in P is one of its incidences, since otherwise it is unmarked with no other block at that site. The top vertex s of P is also an incidence. Indeed either it is the marked component top or its tree edge to its parent outside P makes it an articulation.

If P has at most two incidences, it has at most two bivalents. Zero or one is impossible by [the one-bivalent hand proof](radial_no_spare.md). Alternatively in a true minimum with \(N>15200\), (2) bounds its order by 15200 so that zero or one would contradict the one-defect comparison. With two, both incidences must be bivalent, including s. This is impossible by [the shallow pole theorem](shallow_pole.md). One may use either [the hand proof](radial_pole.md), which needs only C4 and C8, or [the independently replayed radius certificate](check_shallow_spare.txt). In particular we did not bound the number of successive two-contact parts merely by counting the ends of their chain.

All nonbridge blocks therefore have at least three incidences. Both endpoints of every bridge are retained, since an endpoint without any other incident block would have degree one and hence be marked. All leaves in the forest are marked vertices. A marked singleton component can be paid separately and need not be put in the forest. Thus the number of nodes of degree at least three is at most m and their total degree at most \(3m\), by the forest degree sum. Equation (2) bounds the total order of the nonbridge blocks by \(22300m\). Every unmarked site not included in any such block has at least three incident bridges and therefore costs one more branching node. In total
\[
                  |\{\text{unmarked sites}\}|\le22301m,\qquad
                              |Y|\le22302m.                       \tag{3}
\]
For (1) there may be marked tops inside S. In fact
\[
           |S|\le 22301m+|\{\text{tops in S}\}|
                  \le 22301(4|B|+|\{\text{tops in S}\}|)+|B|.
\]
To keep the slightly sharper stated coefficient, observe that every component of Y with at least one block has at least one marked leaf, and the count of nodes of degree at least three in such a tree is at most its number of leaves **minus two**. A component whose top lies in S has an edge since all sites of S keep a full star. The spare unit per such component pays for these tops in (3), giving \(|S|\le22301m\le111505|B|\). This proves (1).

## 4. Explicit charge per omitted incidence

For **arbitrary** S in G, including the whole graph, repeat the construction omitting just the deep edges incident with S and the non-tree inward edges into long mergers incident with S. In this description an incidence with S means an edge with **at least one** end in S. Mark both ends of every omitted edge, in addition to the previous marks. If f is the number of distinct ends of these omissions, we have
\[
                  |S|\le22302(4|\partial_G S|+f+
                                   |\partial_G S|+f+1)           \tag{4}
\]
Indeed every component has a site outside S or an end of an omitted edge, unless there is just the one component. Its top costs one. All newly damaged sites are marked, and the retained tree still spans each component. Equations (2) and (3) use no other hypotheses. At \(S=V(G)\) the tree is intact and only the root needs to be added to the f marks. In particular
\[
          n\le 22302\left(1+2|E|+2\sum_{v\in X}(p_v-1)\right)
 ,                           \tag{5}
\]
with \(p_v\) the number of genuine inward parents. A long merger with many actual parents is not yet counted once here.

## 5. A vertex charge at every weak cut

Use the [finite boundary program](../../astra63/boundary_certificate.md) with \(\rho=1/111506\), sparsity parameter 2. Call its outputs \(C,k\). Its termination is a written consequence of the cited limit arguments. No numerical evaluation is claimed.

Fix any nonempty region A of G. Let S be tested inside \(J=G[A\cup\partial_G A]\), and mark in J every exterior vertex, every long merger of A and any vertex cover of the deep edges **inside A**. If the region is the whole graph mark o also. A nonempty S with its entire closed J-neighborhood off these marks is proper in G and has its actual G neighborhood in J. Thus (1) gives the strict rate required by the program. For the sparsity and one-deletion guard use [the checks for the actual minimum](clean_boundary.md#6-a-transversal-version-at-the-true-minimum). We get
\[
 \boxed{\displaystyle
 |A|\le C\big(|\partial_G A|+|X\cap A|+\tau(E[A])
                     +{\bf1}_{A=V(G)}\big)
                     \quad(n>2k-1),}                            \tag{6}
\]
where \(\tau\) is minimum vertex cover size. The last term can be omitted on the whole graph if there is already a mark. No incidence count appears. In particular either a linear number of actual long-merger sites or a linear **matching** of deep edges is required on any side with \(|\partial A|\le |A|/(2C)\), for sufficiently large order. The same constant applies throughout. No arm disjointness is inferred from this matching, and no lower bound on the fraction of a path with a given jump size follows from the count.

All statements permit instead any new root in each connected component of J if the whole calculation is made in J from the start. In the application of (1) to test sets inside such components keep all boundary vertices marked. A component of J entirely free of the original exterior would have to be the entire G, by the full stars of A. The proof uses only the inherited high independence, the true orders and the actual vertex boundary.

The remaining incompatibility is precise. A root and a proper region with fewer than \(|A|/C-|\partial A|\) long-merger sites and deep-edge cover sites in total would now give a ceiling \(2k-1\) in that case. The separator theory gives small exterior sets. It has not bounded either surviving exception type at this scale.

[Local checks](check_two_events.py) and [receipt](check_two_events.txt) include independent recomputation of the shortest-path labels in every retained block. They check the binary branch charge, the count at high sites and the actual padding on 2,555 cuts. The graph fixtures are not putative order minima. The [four streamed verifications](check_shallow_spare.txt) are independent of those fixtures.
