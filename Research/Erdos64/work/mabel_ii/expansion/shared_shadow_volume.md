# A common volume payment for rigid skeletons after actual deletions

2 January 2027 UTC. In a physical graph with low sites deleted, the links of a remaining rigid skeleton need **not** have full open stars. They may have many incidences to the deleted sites. Here is an estimate at the *logical* path scale, with the number of actual deleted labels entering linearly. It holds in aggregate over incomparable occurrences, so the number of exceptionally large skeletons can be bounded over the entire graph. Original open parts are never duplicated in the power projections.

## 1. Statement

Let X be simple and dyadic-free with order at most \(2N\), with strict one-defect comparison below N. Let S be a nonempty set containing every site below degree three in X. Write \(s=|S|\) and let \(L\ge3\) bound the number of edges of a simple path in \(X-S\). Use the [physical component and treedepth estimates](radial_relative_volume.md#2-blocks-across-many-components), [the common cut construction](radial_branch_volume.md#5-one-threshold-with-linear-loss-cost) and [the marked logical bound](expander_light_volume.md#1-statement) with their stated finite inputs.

In each nonbridge block of \(X-S\) root its [reduced tree of skeletons](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces) arbitrarily. Choose any family of f rigid skeletons T, with the chosen occurrences **in each block** incomparable in its rooted tree. Different blocks may be anywhere in the same component. Use the entire skeleton T, including its possible formal entering edge, to measure its logical circumference. With \(3\le c\le L+1\) an upper bound on all these circumferences,
\[
 \boxed{\quad \sum_T |V(T)|\le (s+f) A(c,L),\qquad
        A(c,L)=\exp\!\left(C[\ln(2L)+\sqrt{c\ln(2L)}]\right) .\quad} \tag{1}
\]
Here C is an absolute constant. Only the skeleton orders are counted. A cap on the block circumference is sufficient for c by real lifts inside the block.

Consequently **in all the trees at once**, the number of skeletons with circumference at most c and order at least \(2A(c,L)\) is \(O(sL)\). Their total order is \(O(s L A(c,L))\). If only blocks of circumference at most c are considered the factors L outside A can be replaced by c. In particular at \(c\le C_0\ln(2L)\) the threshold for this exception count is polynomial in L, even if the numbers of other rigid nodes and of deleted incidences are large.

For this deduction first use (1) on just the exceptional members in each antichain. Its cardinality is at most s by absorption. Use each tree depth as one such antichain across all blocks. The number of depths is \(O(L)\) by the [leaf-to-leaf cycle argument](shared_fan_packing.md#2-a-linear-payment-for-lost-sites-in-a-bounded-degree-graph). In a block with circumference at most c that same argument gives \(O(c)\) depths. This step controls exceptional sizes. It does not bound the number of small occurrences.

## 2. Restoring the full physical support at each logical test

Root each occupied component of \(X-S\) at one of its sites. For each block B with a selected T put the entrance vertex of B, meaning its first joint towards the root or the root if contained in B, in an additional list I. There are at most f such vertices. Moreover
\[
                               \sum_B|I\cap V(B)|\le 2f .
\]
Indeed membership of sites in blocks makes an incidence forest, including the block–joint forest and nonjoint leaves. No path in \(X-(S\cup I)\) can join remaining sites of different listed blocks. For two such blocks their tree path uses the entrance of at least one, including the case of a shared joint.

At each selected skeleton omit its entering link if present, marking both poles. Keep all other links with their genuine expansions in B. These include real links and entire closed sides of child links. Distinct such expansions in one T have private interiors. Their open components attach to both poles, since the block is 2-connected. Incomparable selected occurrences in one block have disjoint supports except for possible common entering poles. Indeed each lies on a different descendant side at the first split, and a site shared with any outside occurrence must be a pole of its entering edge by connectedness of its occurrence subtree.

Mark every occurrence of an I site in T. Omit a further link whenever an I site lies inside its open support, marking its two ends. In one block any I site appearing in several selected occurrences is already covered at the repeated entering poles. Otherwise it can cause at most two new marks. Thus the total marks are \(O(f)\). Pad to at least three marks per skeleton. All marks on shared sites apply to every occurrence. Keep the omitted edges for **logical connectivity statements in T only**. Every omitted edge has both ends marked.

Also restore hanging material to every available B site. In \(X-S\), components outside a block attach to at most one site of that block. At an available site w keep all off-block material reachable from w without another B site and without I or S. This includes each available internal site of a link. Missing incidences from this restoration can only go to I or S. The exclusivity of the attachments and the separation by I just proved make the restored material disjoint for different tested pieces except at already marked anchors. No hanging material will be needed at a marked logical site itself.

At any subsequent stage let R consist of \(S\cup I\) and all logical marks and later cuts in the selected skeletons. Its initial size is \(O(s+f)\). In each T take an open connected set U of sites avoiding R. Its restored physical set consists of

* those U sites,
* the open supports of **every** link touching U, even those with other endpoint outside U,
* all the hanging material of these physical sites.

This is a connected set of \(X-R\). Its only possible outside neighbors are actual S or I sites and the actual logical contacts of U in T. Each logical contact is a physical outside neighbor by a real through path of its link. Every incidence of the restored open sites in X is therefore accounted for, and no site inside is an original low. Restorations of nonadjacent disjoint U's do not meet or have edges between them. The same holds across different chosen occurrences.

Two consequences are useful.

1. Different components of the unmarked logical graphs are represented by distinct **whole components** of \(X-R\), since all their possible contacts have been deleted. The same statement holds on adding any list of further logical cuts to R. Thus their number in aggregate is \(O(|R|)\) by the physical component estimate.
2. In a component H of a remaining logical graph, root its block tree at x. For each block D, including a bridge, let v be the entrance and U its open side, namely the component of \(H-v\) beyond this block. The physical restoration of U has no possible neighbors off R other than v. This is the assertion about open sites only. No full star at v is required.

## 3. Count heavy sides and remove the light ones

Put \(s'=|R|\). Call a block D heavy when at least three physical edges go from the restored open side into R, **excluding** its possible incidences to v. There are
\[
                          O(s' L\ln^2(2L))                         \tag{2}
\]
heavy blocks across the current logical components. Here are details of the [simultaneous projection](radial_relative_volume.md#2-blocks-across-many-components) with this physical convention.

Take the minimal heavy sides by inclusion down the rooted trees. Their logical open sets are disjoint and nonadjacent, with none of their entrances in another open side. Their physical restorations are therefore disjoint. If \(s'\ge N/4\), counting blocks by total remaining logical sites suffices. Otherwise set aside the at most eight sides with open physical order at least \(N/4\). From the rest select one per distinct entrance. Retain a side with its v, the actual R labels and all edges meeting the open part. Identify the R labels appearing there to one site. A duplicate gives a proper two-edge passage between distinct R labels. Otherwise the identified site has degree at least three. The only possible low site is v. If it is a leaf, prune it, losing at most one incidence elsewhere. The comparison is strict, so a dyadic is forced. It uses the identified site and lifts to a path between different labels, since a single-label use or a cycle missing that site would be physical in X. The path interiors in this selection are disjoint, since v was used only at one side. Each price is a power at most \(L+2\), as all internal vertices avoid S.

At each price the projection to R is simple and dyadic-free by the physical cycle lift. Since \(s'<N\), there are at most \(2s'\) edges by 2-degeneracy. Thus there are \(O(s'\ln(2L))\) different entrances. Add all those entrances to the label list temporarily. If this list reaches \(N/2\), direct counting by physical order suffices as before. Otherwise repeat on **all** remaining minimal heavy sides, identifying the actual neighboring labels, now including v itself. No open site is a label. The same power test and projection apply with disjoint open parts, paying \(O(s'\ln^2(2L))\) sides. Every heavy block has one below or was over a set-aside occurrence. Each root path has at most \(L+1\) blocks by simple lifting of logical paths. This proves (2).

On any light side the unmarked logical sites have their complete T stars. The at least three R sites in T and 3-connectivity give at least two different T contacts in R besides the possible entrance v. They use the entire two-edge budget in R. In particular no extra incidence to S or I is available unless it is one of those two actual contacts. Any such edge to a logical contact must be the only one reaching that contact and lies on a genuine through realization, since its link already supplies such an incidence. The two contacts and v are therefore the only physical outside sites. A descendant open side can have no new R incidences, since all its restored sites already belong to its ancestor's restoration. Two disjoint descendant open sides would each need two edges into R. Hence a maximal light side has a single chain of at most \(L+1\) blocks.

Consider a maximal light side of physical order below \(N/2\). Its restored subgraph, with the three contacts and just the edges meeting the open part, is strict for large N. There is no extra hanging material at an open site in this graph. It would have a single joint, since all edges into R were already needed for the true logical contact links. Keeping that material with its joint and pruning a possible leaf would give a strict one-defect contradiction. Thus each internal or exiting logical link here is a genuine private expansion with full interior stars. Its maximum is at most \(L+2\) by real through paths off S except for endpoints.

Apply [the logical volume theorem](expander_light_volume.md#1-statement) to U with v and its two other contacts, marking those three sites. The simple 3-connected host is T. All edges touching U in T are genuine by §2. Every simple path of T has at most \(5c/2\) edges by [Locke's cover](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound). Only **here** use its sharper logical length scale instead of L. The volume estimate gives
\[
             |U|\le \exp(O(\ln(2L)+\sqrt{c\ln(2L)})).           \tag{3}
\]
There are at most four other maximal light sides at this stage by disjointness of their physical restorations. Keep all their logical blocks as candidates, at most \(4(L+1)\) more. This avoids an order comparison on any such whole side.

## 4. Pay long extensions in the skeleton

Let \(h=\lceil\sqrt{c\ln(2L)}\rceil+2\). Use all heavy blocks and the additional candidates of §3. Select all first blocks in each rooted component among these with logical circumference at least h, ignoring branches after a first selection. There are \(s'(2L)^{O(1)}\) selections. This convention also works if \(h>c\), when there is none.

All preceding candidate blocks, including those on branches with no selection, have combined logical order \(s'(2L)^{O(1)}C_1^h\) for an absolute \(C_1\). This is [the simultaneous small-block calculation](radial_relative_volume.md#2-blocks-across-many-components). In brief, charge and remove their entrances temporarily. The remaining sites in different listed blocks are separated in the block tree, and an excursion outside one block cannot join different block sites. Use the elimination forests of height at most h for blocks of circumference below h. At each round delete a minimum-depth vertex per nonempty remaining component in those blocks. The total number of components for the round is bounded by a constant times the current cut size, by §2 item 1, with the other parts of the logical components attached only through individual joints. This proves the combined estimate. No temporary deletion here is inherited. Every unselected light side of type (3) outside the selected open sides attaches at an earlier candidate site or at an original entrance x. Temporarily deleting these sites, including x's, makes the light sides separate whole components, again with §2 item 1. Multiply their count by (3).

At each selection use a path from x to the entrance v and a cycle of length at least h in the selected block with the usual two disjoint first-hit approaches from v, taking the cycle itself if v is on it. Include all these sites in R. This is a **logical** payment of \(O(L)\) vertices per selection. Throughout the argument no physical support vertices have to be added to the cut when a logical site is deleted. Each remaining component inside a selected open side is an entire component for the new cut. Every such component can be entered by extending its saved simple logical path by at least \(h/2\) steps. Indeed use an attachment to the selected cycle and approaches different from v, with a path from v over the longer cycle arc, using the other approach if starting towards a point of one approach. Two attachments exist for a surviving part of the selected block, and a descendant at a deleted nonentrance site needs only that site. No approach to another selection can pass through the open side. This is precisely the [common cut extension](radial_relative_volume.md#3-the-first-blocks-reaching-their-thresholds), with simple paths in a fixed T. Initially save the single vertex x. The new entrance is the first surviving site, all earlier sites of the extended path lying in the enlarged cut.

The charged logical order at this step is \(s'\exp(O(h+\ln(2L)))\) by (2)–(3), the preceding candidate count and the selected deletions. The new cut size is only \(s'(2L)^{O(1)}\). Along a retained history the logical path in its original T has at most \(5c/2\) edges, hence there are at most \(1+5c/h\) stages. Summing the bounds and adding the original marks gives
\[
                \sum_T |V(T)|\le (s+f)
                         \exp(O(h+(1+c/h)\ln(2L))).
\]
This proves (1).

## 5. Scope

At \(c=O(\sqrt L\ln(2L))\), for instance, the logarithm of the exceptional size threshold is \(O(L^{1/4}\ln(2L))\). The savings require paying the length on the *logical* path while measuring heavy incidents, true prices and all order guards on physical sites. A tree may still have many smaller polygon, bundle and rigid occurrences. In particular a price descent in which large child slots keep sharing a pole cannot automatically charge that pole twice on a path. A separate aggregate count of such occurrences would be needed for a whole-block bound at the same logarithmic scale.

[Finite controls](shared_shadow_volume_check.py) and [receipt](shared_shadow_volume_check.txt) test component restoration, physical contact multiplicities under logical cuts, the light-side condition, and absorption over different scales.
