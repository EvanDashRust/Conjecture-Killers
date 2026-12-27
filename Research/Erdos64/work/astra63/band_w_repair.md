# Bounding a single band with arbitrarily large W decorations

Work inside the marked bare block B of [untagged reduction](untagged_reduction.md) with a valid physical common fold and all finite comparisons. Suppose all relevant through changes are divisible by a common \(d>2\), so the usual rooted decompositions and band congruence of [large congruent](large_congruent.md) apply. Each internal bivalent has a private D, W or V arm in the sense of [varying with w](varying_with_w.md). The following properties suffice of V.

* Every V gives a power at least four.
* Two different D/V sites at bounded B distance have bounded maxima, with a bound depending only on that distance and the fixed data. More quantitatively \(q_x+q_y=O(1+\operatorname{dist}_B(x,y))\) for these D/V sites. Here \(q_x\) means the arm maximum, counting the outer leads.

These follow from the direct-slot interval and from the same interval calculation in a finite off-B group of bounded logical order. The latter uses the common apex cycle and the independent choices. No inequality of this form is assumed for W. If a bounded-modulus arm represented by a finite group has lead zero or one, simply include it in W. All tests after redistributing leads below concern ordinary finite-degree comparisons and true pair prices.

Take one rigid band. Delete up to two child links as holes. Assume all other child links of the band have bounded **bare** order, not necessarily bounded decorated order. Then the number of interior skeleton vertices in this band is bounded. The same statement holds for any fixed number of holes. The bound may depend on the common bare-order bound.

## Good paths in the skeleton

Internal band links are nonbare by the interior link congruence of [interior weights](interior_weights.md). Call a link bad if it is a pure path with an internal W. These are exact and have length at most four. All other links are called good, including varying links that have W at some internal bivalent.

Every simple path consisting solely of good internal links has bounded length. First, a run of two or more exact good links has two different D/V bivalents on nearby links, and every bivalent of such a link has another nearby. Therefore the elementary spacing and exact-arm count in [nonbare path](nonbare_path.md) apply.

Thus a long good path would have a positive density of varying links. In each varying link choose one through traversal of a minimal varying descendant and extend in that link. By [varying with w](varying_with_w.md) the descendant supplies both a bounded positive change h and a W-free power c with \(2^{\nu_2(h)}\mid 2c\). Such a power visits one D/V site before reaching z. Every such site has another one in a different varying link at bounded distance, since the intervening good exact runs are bounded and every link has bounded bare order. Thus c is bounded as well, including if the D/V site was the only one of its kind in its own descendant. The two alternatives of one change and the route exhibiting its power need not be simultaneous. These are exactly the data in the final integer selection of [nonbare path](nonbare_path.md), giving a contradiction. Hence good paths have bounded length.

## Truncating a bad link

A bad link can be used as a whole or truncated from either chosen end to supply that end with one incidence. Follow the strand to its first W, keeping the earlier internal bivalents and their decorations. Suppress the final W site, including its incoming bare step in the W payment. As in [exact two sites](exact_two_sites.md), a W has at most one lead, so distribution of the total of at most two over its two pole ends gives a full arm with no additional bivalent. The preceding site has retained all its incidences along this truncated direction, and the far skeleton endpoint is unused. Pair prices via z are literal prices from the original link. This substitution does not introduce an internal dyadic. The two choices of truncation of a single link cannot be used together.

At a skeleton vertex with all its incident links nonbare and no missing incidences, at most one incident link is bad. Otherwise use the two such truncations meeting there. Take any third incident link.
* If it is a nonbare pure path, keep its first bivalent with that site's decoration and the edge back to the center. This leaves at most that one bivalent.
* If it is nonpath keep it entirely, with its internal decorations. Only its far pole can then be low. If that pole is a leaf, prune it. At most one new bivalent remains.

The center has at least three incidences and z has at least one from each of the three directions. Thus this gives a forbidden one-defect comparison. The physical substitutions are simple because each suppressed site contributes at least one paid edge in its replacement arm, so no bare direct edge between the center and z is created twice.

Mark the interior vertices incident with a hole or with a link outside the band interior. There are boundedly many since there are two incidences per seam, two at an actual pole by the congruent nonpath comparison and at most two per hole. All other vertices are regular, so the bad edges induce a matching there.

## Depth-first bound without decoration sizes

Keep the good internal edges as a graph on the skeleton vertices, including isolated vertices. Every connected component contains a marked vertex. Otherwise restore its good links and their decorations, all bad links with both endpoints there, and one truncation of each bad link leaving that component. All sites except possibly z have full degree. Omit z if unused and prune it if a leaf. This is forbidden.

Use a DFS tree in a component of good edges, rooted at a marked vertex. Its depth is bounded by the good-path result. At a node the descendant subtrees rooted at distinct children have no good edges to one another. At most a bounded number contain marks. On the remaining children use induction from the bottom, so the size of each such subtree in **skeleton vertices** is at most a fixed C. Form the conflict graph by joining two such subtrees when there is a bad link directly between them. Its maximum degree is at most C, since every vertex in those subtrees is regular. Keep an independent set containing at least a \(1/(C+1)\) fraction.

For every kept subtree restore all incident good links, whose other endpoints are inside it or on the ancestor stack. Restore whole internal bad links, and truncate every bad link leaving the subtree from the included end. Distinct retained subtrees share no restored link. There is no conflict at z, which is a boundary site. All other possible boundary sites lie on the bounded ancestor stack. Every nonboundary site has degree at least three. This includes all the actual interiors restored at the selected subtrees, independently of their orders.

The comparison graph is dyadic-free since each occurrence of a shortened bad arm uses at most one entire pole between its attachment and z, apart from cycles internal to one donor. All such uses lift to true pair prices in the original common fold. It is thus 2-degenerate by the full comparison assumption. A boundary site has degree at most two. Remove it and all the retained subtrees incident there, at most two. Every remaining subtree still has all its degrees. Repeat, obtaining at most twice the number of boundary sites in the selected list. This bounds all the children and proves the depth induction. Since there are boundedly many marked vertices and each component has one, the band order is bounded.

The argument also covers the infinite-torso obstruction under the additional assumption that all its links are nonbare and of bounded bare order, with all but boundedly many vertices regular and with a finite comparison license on every finite collection of truncated links. To use the finite-component argument in an infinite graph one must first justify finiteness of good components, for example by local finiteness and the bounded good-path length. It does not by itself bound the **number** of bands or every nested unary run in a general decomposition.
