# Pass 364 — Pinned logical deletion, owner merges and exclusive high contacts

28 December 2026 UTC. **Written finite restrictions on all opened atoms of a first failed singleton.** This pass targets the missing logical-circumference cap in the bounded-relative-gap branch rather than another far-geodesic calculation. In a minimum-order, then minimum-edge, failed weak-singleton body, every opened atom has a stringent pinned deletion obstruction. It forces independent high vertices, actual low-component boundary owners at every degree threshold, a merge forest with distinct high witnesses and at least two unused cross-boundary hubs, and a linear bound on shared high contact sites using the real weak slots. These are conditions on the entire derivation, not merely on a physical root or an extremal rim. They constrain but do not yet cap its circumference.

## 1. Transfer of irreducibility into every opened atom

Assume an ordinary full dyadic-free body of order below the one-defect minimum N fails the weak two-lead test

    2+L(P) contains [a,2a+1] for some positive integer a.        (W)

Choose a failed body X of least order, then least edge count. In contrast with the alternative [private-first V minimization](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/irreducible_singleton.md), this licenses (W) on **every** strictly smaller ordinary body below N. Every proper constituent passes, hence all genuine nonbare slots in the opened atoms have actual intervals [l,2l+1]. The usual parallel-node exclusion makes the openings rigid, obtained from their actual simple 3-connected skeletons by omitting the incoming marker. All nonmarker logical anchors have degree at least three; the two marker ends have at most two logical incidences, since their actual body degrees are two.

We first record a root-level argument. There is no proper subgraph X' of X (deleting sites and/or edges) with both root terminals retained at degree two, and all other retained vertices of degree at least three. Such a graph cannot disconnect: a component with at most one root terminal would be a one-defect avoiding graph below N. If X' is 2-connected it contradicts either minimum order or the edge tie-break, since the through menu of a subgraph is a subset of the failing through menu of X and hence also fails (W). If X' is not 2-connected, its blocks form a chain between the two retained terminals: any leaf block not containing one of those terminals away from its attachment would produce a one-defect comparison below N. No terminal leaf block is a bridge because the terminals have degree two. Every nonbridge block has exactly two bivalent chain ends and all other sites full by the one-defect comparison. Every such constituent is strictly smaller than X. A chain of k>=1 ordinary passing blocks, with at most k-1 real bridges between them (no consecutive bridges at a full internal site), supplies a raw interval of excess at least 3k-(k-1); the two external leads decrease this excess by two, leaving at least one. Thus X' would pass, and its available prices already exist in X, contradiction. This is a graph-level subgraph argument, not an assumption that an arbitrary numerical submenu passes.

Now consider **any** actual opened atom Q in the private derivation of X. Its marker endpoints are pinned. There is no nontrivial deletion of logical vertices and/or logical edges that satisfies both:

1. retain the two marker endpoints and every one of their original logical incidences;
2. every surviving nonmarker logical vertex has at least three retained logical incidences.

Indeed delete the corresponding actual private slot interiors and edges, and the actual internal anchors being deleted, leaving every other slot fully intact. The internal anchors have no outside contacts with the rest of X. At each surviving nonmarker anchor the retained incident slots supply at least three distinct actual neighbors, by privacy and simplicity. The two marker ends retain their original actual degrees inside Q, so their external interfaces are unchanged. All other surviving physical sites retain their full stars. This produces precisely the prohibited subgraph of X. If logical deletion disconnects the atom it cannot escape the argument: the expanded root would be a connected or disconnected full-terminal subgraph already ruled out above. No changed physical prices have been imported, and there is no replacement by a graph of larger order.

Thus all atoms have a **pinned minimum-degree-three deletion obstruction** inherited from the single finite least failure at the root. No bounded-gap ratio or logical circumference assumption is needed for this step. This extends the root physical-edge restriction in the irreducible-singleton note to the logical skeletons and their private slots, without choosing private-first V minimizers. The minimum-order choice remains usable for Mabel's distant-exit and bounded-gap arguments.

## 2. Degree consequences across all descendants

Work in any one opened atom G. Degree in this section is logical degree in G, without the incoming marker.

* No adjacent pair of vertices both of degree at least four exists. Deleting that logical edge (and its entire actual slot if nonbare) leaves at least three logical incidences at both ends and changes no marker incidence. This is a prohibited deletion even if the physical edge would have been a long expansion. In particular the high sites form an independent set at every threshold above degree three.
* No nonmarker vertex has all its neighbors of degree at least four. Deleting that vertex and its incident logical slots again keeps every surviving nonmarker degree at least three and misses the pinned marker incidences. Consequently every high vertex has only low neighbors, and every nonmarker low vertex of degree three has at least one low neighbor (counting a marker as low if it is adjacent). In particular a cubic logical vertex has at most two high neighbors.
* More generally one must preserve all marker incidences and at least three remaining logical incidences at every nonmarker retained anchor. This allows whole-component deletions and edge deletions simultaneously with arbitrary actual slot sizes.

These are logical statements, not assumptions on the actual physical degrees inside weak slots. They strengthen the information available for every large opened atom in the bounded-relative-gap regime, and also hold in the other regime before using the wide-gap result.

## 3. A positive-residual owner across every unpinned component union

Fix an integer D>=3 and let H be all logical sites of degree >D. H is independent by Section 2. Partition the remaining logical subgraph into its connected components K_i; call components containing either marker endpoint pinned. There are one or two pinned components. We never delete those components or their marker incidences. For an unpinned nonempty union U of entire low components write

    a_h(U) = number of neighbors of h in U,
    b_h(U) = deg_G(h)-a_h(U),   h in H.

**Claim.** At least one h has a_h>0 and 1<=b_h<=2. Call such an h a positive-residual owner of U.

Suppose not. Delete U and every h having b_h=0 (all its neighbors in U). There is no edge between two high sites. Every low vertex outside U retains every one of its incidences, since a deleted high vertex had no neighbors outside U. Every remaining high has at least three neighbors outside U; there were no positive residuals one or two. Both pinned marker ends and all their incidences survive. The logical deletion is prohibited by Section 1. Notice why residual zero is not an acceptable terminal outcome: the entirely swallowed high site can simply be deleted with its neighbors. This proves the positive-residual assertion.

This is an exact cut constraint for **every unpinned union**, not just a selection of small or disjoint components. At a singleton component an owner has all but one or two of its neighbors in that component. For D>=4 a high vertex has degree >=5, so it cannot own two disjoint components or indeed two disjoint unions: each would contain at least deg(h)-2 of its incident edges, and twice that is greater than deg(h). In particular there are at most |H| unpinned low components, with distinct choices of singleton owners. The stronger union property below is needed for merging.

## 4. Constructive owner merge forest with distinct high sites

Assume D>=4. Begin with the partition of the low vertices into their initial connected components. At each step pick one current cluster S that contains no pinned marker component. It is an unpinned union of initial low components. Choose a positive-residual owner h from Section 3. All but at most two of h's neighbors are already in S. Merge S with all other current clusters containing the remaining one or two neighbors of h. Mark the merged cluster pinned if any child was pinned. Record h, its primary child S, and its one or two other neighboring clusters.

Every merge has two or three child clusters and strictly reduces the number of clusters. It absorbs the entire neighborhood of its witness h. Crucially no h can be selected twice. A future cluster either contains the full previous merged cluster (then all of h's neighbors are inside, residual zero), or is disjoint from it (then all are outside). Neither permits h to be a positive-residual owner. Thus the merge forest has distinct actual high labels and terminates at one or two pinned clusters. It does not require selecting a singleton owner map consistently in advance. At each merge, a high site has all but one or two incidences into the named primary child. Other high sites can have contacts crossing many merged clusters.

There is a further separator restriction at each step. For a current unpinned union S, let C(S) consist of the high sites with both a neighbor in S and one outside S. In the restored simple 3-connected skeleton, deleting these high sites separates the low vertices of S and any high sites entirely incident to S from the pinned marker ends. Indeed the marker edge joins the two pinned ends, so it makes no new connection to S. Low components have no direct edges to each other and high sites have no high-high edges in the opened atom; the restored marker joins low endpoints. Both sides are nonempty after the deletion. Therefore

    |C(S)| >=3.                                               (1)

No previously used owner belongs to C(S) at a later step, because its whole neighborhood remains in one cluster. Consequently each merge needs at least two **other not-yet-used high labels** besides its witness. If there is at least one merge, at least two high vertices remain unused at its termination (apply (1) at the last primary cluster). In particular if t is the number of initial unpinned low components, there are at most |H|-2 merges and thus

    t <= 2(|H|-2).

Together with the singleton ownership bound t<=|H|, this is a finite hierarchy restriction. The merge record identifies actual groups of low sites, not artificial new paths, and says nothing about the price or diameter of a contracted cluster. It should not be used as an SPQR contraction producing a new full graph. Its role is to retain the physical locations of high owners and the extra two cross-boundary high labels that every primary cluster must possess.

## 5. A shared-high-contact count for weak logical slots

The next estimate is useful for the high-degree access obstruction even without irreducibility. Let H' be any identified set of actual logical anchors in an opened atom under the true-slot condition (W), not necessarily the full high set. Call a site outside H' shared if it has at least two different logical neighbors in H'. Let h=|H'|>=2.

For each shared site v choose a pair of its neighbors in H'. If at least one of its incidences to H' is nonbare, choose such an incidence as one of the two. Actual slot expansions give a path between the selected two H' anchors passing through v. For different v these paths have private interiors: each uses only its distinct middle anchor and slots incident to that anchor; no other logical anchor is internal. A simple projected route using distinct middle sites therefore lifts to a real simple path or cycle. This construction never contracts an arbitrary two-edge walk and calls its weight an actual edge.

Partition the selected projection edges into two graphs on H':

* **Active edges:** at least one of the two slots is nonbare. If one is a bare unit, adding it to the other slot's weak interval gives genuine excess at least zero; if both are nonbare the excess is at least two. Any simple circuit of active edges, including a pair of parallel edges, would lift to a physical interval of nonnegative excess and lower length at least three, hence a dyadic. The active projection is a forest and has at most h-1 edges.
* **Bare edges:** both logical slots are actual unit edges, giving price exactly two. Parallel edges would lift a square. Any simple dyadic cycle in the bare projection lifts to a simple dyadic cycle with multiplier two. Hence the bare projection is a simple dyadic-free graph of order h<N, and is 2-degenerate by the one-defect comparison, so it has at most 2h-3 edges.

Each shared site is counted in exactly one of these two projections. Therefore

    # {v outside H': at least two neighbors in H'} <= 3h-4.    (2)

The argument also proves there are at most h-1 shared sites having a nonbare incidence into H'. For h=0,1 there are no shared sites. A mixed active/bare projected circuit is not tested by simply giving it an artificial unit multiplier; the two bounds were obtained independently. For all-bare logical incidences the stronger 2h-3 count is exactly the square and subdivision comparison used earlier at actual sites.

For irreducible atoms at cutoff three, each nonmarker low vertex is cubic, has at least one low neighbor, and any shared cubic vertex has exactly two high neighbors and one low neighbor. Thus after marking at most 3|H|-4 shared sites, every remaining low anchor touching H has a unique actual high label. The same count applies to any selected group of high hubs, regardless of the degree of the rest of the graph.

This is relevant to the [high-access alternative](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/recursive_access.md). In the repeated-label branch choose the sublinear family H' of hub labels and its mutually private approaches from rim feet. Disregard trivial approaches whose feet are already in H' (at most |H'|). Final low or non-H' neighbors on nontrivial approaches are distinct, by the disjoint interiors/feet. At most 3|H'|-4 of them can also have another neighbor in H'. Thus linearly many approaches to sublinearly many repeated labels have asymptotically exclusive **last contacts relative to those selected labels**, even if some of the neighbors are high outside H'. We do not equate H' with the full cutoff set unless that has separately been shown sublinear. The repeated-label difficulty is now in the exclusive contacts and their low-region structure, not in large numbers of multiply shared final contacts.

## 6. Controls and scope

The [control](Pass364Control.js) first forms 12,000 synthetic weighted bipartite incidence systems (plus one qualifying system extracted from a logical graph) with pinned low components. It directly tests the positive-residual owner property on all nonempty unpinned unions and, separately, the three-cross-label condition. There are 3,136 owner systems, 2,135 also satisfy three-boundary, and 4,421 merges with no repeated witness and the required unused boundary labels. The control additionally tests the actual pinned logical deletion predicate on 12,000 small random graphs, with 6,641 meeting the initial degree constraints and 252 surviving the high-high and vertex deletion filters. These do not constitute samples of dyadic-free expanded bodies. The [receipt](Pass364Control.json) distinguishes the tested cases. The high shared projection count in Section 5 is the written physical argument, not a numerical simulation of graph realization. No new Lean proof is claimed.

## 7. Connection to the bounded-gap ceiling

Mabel's [bounded-gap cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/a983821cd7cd3dfec6b4f3a649e6804d7aa3a07d/Research/Erdos64/work/astra63/bounded_gap_cutoff.md) supplies a finite order calculation for a least failed singleton in the bounded-relative-gap case conditional on a uniform upper bound M for the logical circumference of every opened atom throughout its derivation. Her earlier bounded-degree theorem and degree-free access split exclude the large-M scenario except for high-degree access at comparable-scale atoms. The present irreducibility conditions are available at all those atoms. They rule out high-high logical adjacency, nonmarker vertices entirely surrounded by highs, and arbitrary unconstrained low component incidence. The owner merge forest and exclusive last-contact estimate are new finite structure for the large-degree branch, not a circumference bound by themselves.

A useful next target is to use the merge hierarchy to separate the repeated-label hub approaches into private low components with the two extra cross-boundary labels kept, then find a bounded-cost cycle switch or a smaller legitimate subgraph. Another is to combine the active projection forest with bare 2-degenerate projections to improve the single-hub local restriction in Pass 352. Neither a bounded number of low components nor a bounded number of extra hub incidences on the primary child gives a bound on the sizes of low components. In particular the distinct high-label access case remains, and the maximum over all descendants still must be controlled.

**Unrestricted vertex ceiling open.**
