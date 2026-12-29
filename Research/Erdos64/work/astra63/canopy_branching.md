# Arbitrary slot prices and unbalanced trees of marked leaves

29 December 2026 UTC. Written argument for a rooted tree in the finite-side alternative. The key new input is [pruned tree entropy](pruned_tree_entropy.md). The conclusion is uniform in the chosen prices and in the lengths of the root-to-leaf paths. It needs the specified full tree and control of the names on unary sites.

## Statement

Use a finite rooted logical tree of diameter at most \(H\), \(H\ge2\), with disjoint bounded marked leaf blocks meeting the tree at their respective joints. All other vertices have at least two children, with the following relaxation. Unary sites may have a retained direct spoke to a label. Assume distinct unary sites cannot be joined by a two-step path. All slots are bare or offer the chosen weak intervals \([l,2l+1]\).

Use these requirements.

* Every descendant subtree satisfies the rare-label condition from [the pruned estimate](pruned_tree_entropy.md). It follows here by full physical restoration below \(N\) when every nonroot keeps at least three incidences including its block or unary spoke, and the root at least two. Extra unused edges do not matter.
* The leaves obey the actual bounded-block hypotheses of [terminal tree entropy](terminal_tree_entropy.md) and each offers the stated width-three terminal interval. Inter-arm tests through the tree hold on the chosen menus for every pair of different terminal sites, including unary spokes. The logical sizes, spoke counts and arm length bounds of the leaf blocks are uniformly bounded by a fixed \(B\). There is no cap on the chosen lows.
* Every interior label of a leaf can be used as an anchor by a route from its joint, as in [replica tours](replica_tours.md). Use one occurrence per selected name and per selected block. For an active passage take its low, full interval and unit increment. Otherwise take a bounded bare menu of difference gcd one or two. Thus after translating by the low the increment menus come from a fixed finite list. Each chosen interval has signed cost at most \(B\).
* Use the finite replica transfer in [moving label stations](moving_label_stations.md) with the same actual names and one additional exit at a time. In a typical limiting component this applies to every fixed finite tree with its leaf blocks and the individual additional exits. A whole physical tree below \(N\) is used for the degree comparison, with its actual unary spokes. Copies used in a projected cycle are private off the chosen labels. No simultaneous repetition of all the direct unary names is needed.

Let \(k\) be the number of different labels on the **leaf blocks**. Suppose the total number of names on the unary spokes is \(O(k^{1-\eta})\), for some fixed \(\eta>0\). There is no bound on the number of occurrences of one name. Then for every \(\epsilon>0\),
\[
                             k=O_{B,\epsilon,\eta}(H^\epsilon).      \tag{1}
\]
The constants can also depend on the implicit unary-name bound. This includes trees having no unary sites.

In particular, suppose the tree has a rooted binary subdivision of branching height \(d\) and \(H\) is bounded by a fixed polynomial in \(d\). At each branching point choose a name occurring at most twice in its entire descendant subtree. Of four grandchild subtrees of the subdivision at least one misses that name. Descend to it and repeat. This gives at least \(\lfloor d/2\rfloor\) distinct names on the whole tree. As the number of unary names is \(o(k)\) when \(k\to\infty\), (1) rules out unbounded such \(d\). The subdivision can have arbitrary spacings within the diameter bound. Its omitted branches must be available in the original full rooted tree when making the rare-label comparisons.

## Keeping all occurrences of almost all names at finite scale

Suppose (1) fails along \(k\to\infty\) with \(\log H=O(\log k)\). Attach a formal twig at the joint for **each** leaf-label occurrence. Give it the low of its particular route or menu, and every tree edge its chosen low, giving a metric \(\delta\). Also assign each twig its available interval width on an active route, zero on a bare menu, and each tree edge its chosen width. Write \(W(p,q)\) for the sum of these widths on a tree path. It is at most \(2\delta(p,q)\). When the path represents a link between different leaf blocks, the width is physically available.

We can discard only \(O_B(1)\) names and have **all** remaining occurrences of diameter \(O_B(H)\). Put \(s=H+2B\). Greedily choose mutually \(2s\)-separated occurrences with distinct names and different blocks. There are at most three by the six-copy seven-interval test. Discard all names in the chosen blocks. Every remaining point is within \(2s\) of one of the centers, by maximality. Assign each to such a center. One of the classes uses many different names. Any class whose center is farther than \(10s\) from that center has at most \(3B\) names. Otherwise choose three roles of different names on different leaves there and another three, disjoint in both respects, in the large class. Every cross distance exceeds \(6s\). Use separate replicas for the nine cross paths. This gives a subdivision of \(K_{3,3}\). Its \(K_4\) subdivision takes two branch vertices on each side and uses the other two for the two same-side links. Its branches have signed cost at most \(2s\) and lower at least \(6s\), impossible. Discard the names of the far classes, proving the diameter assertion.

## Classifying the width at one center

Choose one role per remaining name. In the tree with those twigs choose a vertex \(r\) whose branches each have at most half these chosen roles. It is an actual tree site. Retain the full occurrence metric for later choices. All remaining roles have radius \(O_B(H)\) from \(r\), since \(r\) belongs to the span of the chosen roles. Fix
\[
 0<\theta<\min(1/200,\eta/4),\qquad
 T=k^{2\theta},\qquad m_0=k^{1-\theta}.
\]
Call a remaining name wide if **some** occurrence has \(W(r,z)\ge T\).

**Many wide names.** If there are at least \(m_0\), choose one such occurrence of each. Any subtree off an anchor-to-anchor path has an exit at logical distance \(O_B(k)\) by the depth part of [the pruned estimate](pruned_tree_entropy.md). Use \(b=O_B(k)\) for the needed mesh and signed arm cost bounds.

**Few wide names.** Otherwise set aside all wide names, previously discarded names and names on unary spokes. There are \(O_B(k^{1-\theta})\) in total. A descending side subtree not containing \(r\) has the path-width assumption of the pruned estimate. Every path from its root to a leaf carrying a name outside the set-aside list is contained in the tree path from \(r\) to that occurrence, so its width is below \(T\). By (2) of that estimate there is an exit within
\[
                   O_B(k^{1-\theta}+T^{60})=O_B(k^{1-\theta})
\]
logical steps. Use \(b=O_B(k^{1-\theta})\) in this case. For the role selection below use one chosen role per remaining name, with no width lower bound.

In either case along any tree path an interior vertex other than the projections of the original root and \(r\) either has a direct unary spoke or has a descending side child missing the entire path and \(r\). Use an exit in that child through a private arm to the chosen terminal. Include its initial tree edge. Enlarge \(b\) by a fixed factor, if needed, so along the path every interval of \(b\) logical steps has an exit and each such route has signed cost at most \(b\). Exits from different sites have disjoint interiors off the labels. If a terminal offer could reach different labels choose one route with its actual final label and use its intervals. At most two exceptional projections were omitted. No assumption about the root orientation relative to the path is made.

## Two sets of labels in different branches

There are two disjoint sets of chosen roles in disjoint collections of branches from \(r\). On one side take the wide-role choices in the first case or the unrestricted choices in the second. On the other side take the original choices used to define \(r\). Indeed color whole branches red and blue independently. Every role in the first list has at least half the second list outside its branch. The expected number of ordered red-blue pairs is at least one eighth the product of the list sizes. A suitable partition thus retains at least an eighth of each list. To have all names and blocks distinct, choose a sufficiently small fixed fraction of the first list greedily, losing at most \(B\) candidates per block. For each such choice discard at most \(B+1\) entries of the second list. Thin that list too to one per block. This still retains fixed positive fractions depending only on \(B\).

Separate by dyadic bins of radial distance and radial width on each side, treating zero width as one class. This costs \(O_B(\log^2(2H))\) in each count. Let \(m\) be the smaller retained size. Let \(W\) be the largest retained radial width. The sum of radial widths on **any** cross pair is between \(W/2\) and \(2W\). The path crosses \(r\), so this whole width is available. In the first case \(W\ge T\) and \(m=\Omega_B(k^{1-\theta}/\log^2(2H))\). In the second \(m=\Omega_B(k/\log^2(2H))\). Thus in both cases
\[
                  1+b/(W+1)=o(m/\log(2H)).                      \tag{2}
\]

Call the sides \(A,B'\) with larger maximum radius \(D\) on the \(B'\) side. Write \(r_z=\delta(r,z)\), so \(D/2\le r_z\le D\) on \(B'\) and \(W\le 2D\). Root the tree temporarily at \(r\). Choose a deepest point \(w\) with at least \(J=1000\lceil\log_2(2H)\rceil\) descendants in \(A\), maximizing distance from \(r\). This is a tree site, possibly \(r\). Put \(x=\delta(r,w)\le D\). Any \(A\)-roles with a common ancestor strictly deeper than \(w\) lie in a class of fewer than \(J\) roles. More precisely partition at depth \(x\) into open descendant branches beyond that depth and singletons at or before the depth. If an edge straddles the depth use its far endpoint. Each class has fewer than \(J\) members. Selecting one per class makes the depth of every pair's last common ancestor at most \(x\).

## An additive mesh despite arbitrary tree prices

Take the path \(P\) from \(w\) through \(r\) to the base of a role at radius \(D\) in \(B'\). Including that role's twig the distance is \(x+D\). The total interval width along this path with the twig is at most \(2W\), by extending at \(w\) to one of the descendant roles of \(A\). The final twig costs at most \(B+W\).

The calculation of [moving stations](moving_label_stations.md#finding-a-net-of-inexpensive-exits) has a useful stronger form here. In every \(24b\) consecutive logical steps of \(P\), including nonbare slots, take four exits at the stated four subintervals. At least one has lower price at most \(256(b+W)\). Indeed the error for the tested pair \(i,j\) is below \(b+d_{ij}/2\) for its **logical** separation \(d_{ij}\), since each path slot has signed cost at most one. The four-power cancellation has twice the **physical lower** middle gap in place of twice the logical gap. This is at least twice the logical gap and at most \(2(24b+2W)\). The difference of power sums is positive and below \(100(b+W)\), impossible if all four low prices exceed \(256(b+W)\).

Choose one such station per full interval of \(24b\) steps. Sort by the physical coordinate from \(w\), including its exit low. There are at most \(H+1\) stations. With
\[
                           \Delta=1000(b+W+1)
\]
their minimum is at most \(\Delta\), their maximum at least \(x+D-\Delta\) and at most \(x+D+\Delta\), and successive gaps at most \(2\Delta\). If there are no stations then \(x+D\le\Delta\). Indeed each such interval of the path has low at most \(24b+2W\), and only one short interval and the terminal twig may be omitted. The signed-cost restriction on the arms, even on routes through unbounded prices, is sufficient for this argument.

## Moving and inserting the labels

Use the random half-set of names and its longest run as in [moving stations](moving_label_stations.md#keeping-names-disjoint). Exclude the first station name from the half-set. With positive probability each side and the \(A\)-descendants of \(w\) retain at least a quarter of their names and every all-retained run in coordinate order uses at most \(4\lceil\log_2(2H)\rceil\) distinct names. Set aside the names of the all-retained run of largest span. This leaves a fixed fraction of each side and at least four descendant \(A\)-roles at \(w\) in the remaining permitted set.

Arrange an initial cycle of \(O_B(1+b/(W+1))\) permitted roles as follows.
* Reserve disjoint consecutive cross pairs for a large even width, separately keeping enough additional anchors of a common translated menu for an even activation interval. More precisely if \(W\ge1\), take \(\lceil 200\Delta/W\rceil\) such pairs, each giving width at least \(W/2\). Keep a fixed number of additional roles of one menu to supply the initial even span starting at a fixed \(E=O_B(1)\). If \(W=0\), use \(O_B(\Delta)\) common-menu roles alone. In either case the combined even reserve can have span \(40\Delta\) starting at \(E\).
* Keep two other pairs of \(A\)-descendants of \(w\), consecutive for the moving insertions. Give priority to these four names. Finally keep one consecutive \(a_0,b_0\) with \(a_0\in A,\ b_0\in B'\).

All requirements fit by (2). The prescribed pairs are disjoint units in the order. For the moving insertions, paths from the four descendant anchors toward a station go through \(w\) and along \(P\) until that station. The exit is on a private branch of the tree or a direct spoke there. Use the longest run in the first position and the stations outside the half-set in the second. A station contributes twice its coordinate plus a fixed even shift at that position. As in [the two moving stations](moving_label_stations.md#two-moving-stations), the first sweep covers twice the run span and pays for the gaps of the second. They yield a common interval of even prices of span at least \(2(x+D)\). With an empty station list the reserve alone suffices. If \(x+D\le\Delta\), omit both insertions. Otherwise all used coordinates are \(O(D)\).

Choose \(\Omega(m/J)\) additional permitted \(A\)-roles with pairwise last common ancestor depth at most \(x\), including \(a_0\), by taking one per remaining depth class. There are enough permitted \(B'\)-roles to pair them. Start with the reserved edge \(a_0,b_0\). When \(a_{i-1},b_0\) are consecutive, insert \(a_i\) just before \(b_0\), then \(b_i\) between \(a_{i-1}\) and \(a_i\). Writing \(z\le x\) for the last common ancestor depth of \(a_{i-1},a_i\), the two individual baseline increases are respectively
\[
                         2(r_{a_i}-z),\qquad 2(r_{b_i}+z).
\]
They lie between zero and \(2(x+D)\). Their sum is at least \(D\). This uses only the actual tree metric and the separation of the two sets of branches at \(r\).

The mobile increments and reserve remain available in every order. The intervals join by the individual jump bounds. The initial low is at most \(O_B(D(1+b/(W+1)))\) and the final low at least \(\Omega(Dm/J)\). By (2) the final cost is more than twice the initial one. A dyadic is realized on an actual cyclic list, a contradiction. This proves (1).

The theorem does not cover a long sequence of unary sites using an uncontrolled new collection of labels. Nor does it turn arbitrary nonbridge blocks into single tree slots or account for unretained degrees at internal sites. The assertions about repeated copies are made only with the physical disjointness and transfer hypotheses above.
