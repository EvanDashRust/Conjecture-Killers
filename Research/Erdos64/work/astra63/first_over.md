# The first logical path over a cutoff

31 December 2026 UTC. This extends [the signed local operation](signed_jump_tiles.md) to terminal paths of minimum logical length **subject to a lower cutoff**. Such a path need not be a geodesic in the graph. Only the resulting price comparison is claimed. In particular the operations may end on paths below the cutoff.

## 1. A setup allowing power scales

Use the setting of [the joint proof](signed_joint_arms.md#1-a-local-test-inside-one-rigid-opening). Work in one physical rigid opening below N, on a connected marker-free logical subgraph G with at most six damaged stars, retaining full slots. Let p bound its prescribed terminal maximum and be large enough that every simple logical path in the opening costs at most \(20p\) at true slot maxima. Use
\[
    S\to\infty,\qquad S\le p^{1/10000},\quad T=\lfloor p/S^2\rfloor,
      \quad D=\lfloor p/S^{40}\rfloor,\quad
      A=\lceil p/S^{100}\rceil,\quad B=\lceil p/S^{160}\rceil .
\]
Let \(1\le k\le p/S^{200}\) be an integer. Suppose some logical path between the two prescribed terminals has length at least k. Take a shortest **among those paths** and let m be its length. The [output of the local operation](signed_jump_tiles.md#1-local-conclusion) still exists with
\[
                         \Phi\ge4m-O(p/S^{18}).                 \tag{1}
\]
This statement concerns the output *before expanding heavy raws*, with the same contribution zero from each newly exposed raw of maximum above T. No full binary height estimate occurs here. In particular one may take S to be a fixed small power of p, even though [the global estimate](signed_global_tradeoff.md) presently uses the slower scale.

The proof gives the following immediate uses.

* Suppose there is no exposed heavy term (in particular this is automatic if G contains none), and write \(E_G\) for the greatest upper endpoint minus twice lower endpoint of a consecutive physical terminal interval, \(d_G\) for the physical minimum. For \(E_G\le Q\), \(Q\ge0\),
\[
                    4m+\gamma d_G\le Q+O(T).
\]
Indeed add the complete intervals in the operation and interpolate all other terms together at cost \(O(T)\) as in [the global calculation §3](signed_global_tradeoff.md#3-total-expansion-loss). At *every* k in the range, if the maximum logical length reaches k, some actual logical traversal has length between k and \(Q/4+O(T)\). This last path is the defining path for m. The optimized interval may use other paths.
* With p bounding the starting raw maximum and \(S=2^{\beta\sqrt{\log_2 p}}\) as in that calculation, the same bound holds without the exposure condition. For any test of maximum between p and \(20p\) one may start with \(20p\) as common bound and adjust the cutoffs accordingly. Expansions of exposed raws produce the same additional error as before.
* The same statement with no cutoff (or \(k=1\)) uses the original proof. The restriction \(S^{O(1)}=p^{o(1)}\) in the local calculation can be relaxed here. In that proof \(|Z|=O(S^{900})\), the counts of dropped records and failed joints are \(O(S^{1800}\log(2p))=o(D)\), and \((1+p/A)(1+B)=O(p/S^{60})\). Also \(p/D=O(S^{40})\), \(D p/T=O(p/S^{38})\) and \(Ap/D=O(p/S^{60})\). These are the comparisons to the spatial scales and aggregate errors. Every needed limit on the sparse detour ratio still uses distances growing to infinity and only fixed loss factors. No polynomial rate in the sparse detour theorem is being assumed.

## 2. Interior contacts and two extra cuts

For \(m<p/S^{20}\) just unpack the defining path by [the local charging inequality](signed_jump_tiles.md#1-local-conclusion). Otherwise index this path P from 0 to m. Call the sites with indices in \([k,m-k]\) central and the others end sites. Every proper P-ear, including a chord, with **at least one central tip** has logical length at least its span. A shorter ear would leave a substituted terminal path of length at least k, since outside the replaced segment at least k P edges remain. No assertion is made about ears between two end sites.

On the graph obtained by deleting the end sites the index function of the central sites has a 1-Lipschitz extension f in unweighted steps. Indeed every path between central sites has length at least their separation by splitting at its contacts. Take the minimum of index plus distance from a central site, setting a constant on any component without one. Put \(f(i)=i\) at the end sites too. We do **not** claim this extension is Lipschitz on edges at end sites. Instead we have for every central x and path of j steps from x to y internally off P
\[
                             |x-f(y)|\le j .                    \tag{2}
\]
For y an end site this is precisely the ear test, including adjacent P steps.

Cut for long returns as in [the joint proof §2](signed_joint_arms.md#2-localizing-contacts-at-the-cost-of-a-small-set-of-sites), on the central list in the graph with end sites deleted. The packing argument uses only the \(20p\) path bound. All surviving proper central ears have f-diameter at most \(10B\).

Additionally cut all P-ears between the left end sites and the central interval \([k+2B,m-k-2B]\), and similarly on the right. Each has length at least B by (2). Use Menger in the graph off P with just the two sets of tips and their incidences back to the graph and to each other. The same packing estimate pays \(O((1+p/B)^3)\) sites for each cut, allowing tips. If a disjoint linking path has further tip visits, trim between the last one of the first set and the next of the other. Include the original damaged sites and the two global ends. The resulting cut Z still costs \(O(S^{900})\), without a term proportional to k.

Use as fresh sites the central sites off Z. Discard from the local core analysis every component of \(G-(P\cup Z)\) having an incidence at an end site outside Z. Its fresh contacts can only be within \(2B\) of the boundary of the central interval by the new cuts. Every other component used in the core analysis has only fresh contacts and Z as possible exterior neighbors. Thus the price exclusion for costly proper passages and the \(O(p/S^{60})\) bound on their contacts are unchanged. All core sites are within \(20B\) in f-value of the relevant fresh contacts. There are no chords at fresh P sites since such a chord would have to span at most one.

## 3. Checking the far jumps

Use the hanging components, selected joints, failed identifications, entrances and compatibility comparisons of [joint arms §§3–6](signed_joint_arms.md#3-what-can-be-missing-at-an-ordinary-joint). We spell out the changes.

1. A direct edge from a core site to a Z site y at an end of P cannot count as a far exit. The core site is either a fresh site itself or can be reached from one on a proper passage of at most A logical steps, since the costly components were removed. Thus (2) bounds the height difference from that fresh site to y by \(A+1\). The difference from the core joint is at most \(A+1+20B=o(r)\), \(r=\lfloor\delta D\rfloor\). Direct edges to other labels satisfy the original estimate.
2. On a far arm via a hanging part to a label y the price test inside J starts after at most \(2A+1\) logical steps from the fresh x, with one exit edge after the measured passage. For *any* J choice apply (2) to this path. It proves the identical bound \(m_J\ge |f(y)-x|-2A-2\), also for an end-site label. All three alternatives for the inner physical menus and the decrease in maximum at every recursive call hold as before. Each auxiliary call uses a genuine shortest path in its own test, so we need no further cutoff or new labels there.
3. Group starts and use the interval subcover in [the tile proof §2](signed_jump_tiles.md#2-choosing-and-joining-intervals-on-p) on the **whole** list, including any jumped-to end sites. The required radii sum follows from \(f(i)=i\) on P. A jump to a global end can serve as the first or last jump, and the explicit maximum comparisons in the joint proof still use disjoint or interlacing intervals in the same linear order.

Restore independent tiles only outside the jump union and inside \([k+2B,m-k-2B]\). The extra end loss \(2(k+2B)+2=O(D)\) is absorbed in the existing tile loss. In particular no retained tile needs an incidence to a discarded component except possibly in its already marked end strips. The metric f need only be Lipschitz on restored direct edges from core sites to Z, where item 1 gives the required bound also at end sites. A restored hanging part at a joint without a selected or marked failure uses only Z contacts within r in f-values by the definition of relevance. Thus the same disjointness and the same missing-star count \(6r+o(D)\) hold. Each tile subpath is geodesic in the retained graph since both ends are central and the restored pieces do not visit end sites. The reversal costs on overlaps and all unpacking estimates refer to the full P. [The local summation](signed_jump_tiles.md#5-accounting-through-the-recursion) now gives (1).

This proof does not control gaps far above the first scale, or assert anything about the minimum cost of a path through an arbitrary specified slot. It concerns the first qualifying *logical* length. The [finite controls](check_first_over.txt) check only the new local path and cut assertions.
