# Turning individually accessed short targets into simultaneous adjustable returns

30 December 2026 UTC. This is a physical conversion for the [incidence-width access theorem](incidence_width.md#4-near-linear-packing-and-access-at-polylogarithmic-lengths). The adjustable piece is at a target **before** it is routed toward another object. Thus even a forest of distinct target names does not prevent the construction. The remaining alternatives are a highly reused site and holes at multiple old contacts.

## Finite statement

Let G be finite simple dyadic-free of order at most the [one-defect minimum](terminal_comparison.md) N. Let X contain all sites of degree below three. Let A be a specified source set disjoint from X. A can be the available sites of one physical rim or path, or those of a bank of such paths with deleted sites. Suppose that \(k\ge2\) vertex-disjoint target cycles \(T_i\) in \(G-X\) have lengths in \([L,K]\) with \(L\ge3\). Meet each by a separate access from A as follows.

* At a target meeting A, designate one old common site \(t_i\) and use a trivial access there.
* To a target missing A, take an actual simple access from \(t_i\in A\) to that target. All accesses are disjoint including their ends. Nontrivial accesses avoid X and meet A and the entire target bank only at their indicated endpoints.

Put
\[
        B=\bigcup_i((V(T_i)\cap A)-\{t_i\}),\qquad A_0=A-B.
\]
We call B the holes, meaning sites unavailable for any subsequent source turns in this construction. They are **not** deleted from the ambient graph. In particular they can be used inside the selected target passages.

For any integer \(b\ge2\) there are at least \(k/(12b)\) records of the following types, with the stated conclusion holding on their **whole supports**.

1. A return between distinct \(A_0\) sites.
2. An arm from \(A_0\) to an X label or a site of a new set Z. Each new site is used by at least b arms. It may be on \(A_0\), which has to be respected in applications.

The ordinary tips, namely the two ends of each return and the starts of arms, are pairwise distinct and avoid \(X\cup Z\). All supports avoid \(A_0\cup X\cup Z\) off their respective tips and actual end labels. Different supports are disjoint apart from possible repeated end labels of arms. Each record uses an actual designated source tip \(t_i\), has two same-endpoint simple options with prices differing by one or two, and also has an option of price at least \(L/2\). The long option need not be one of the small-step options. Each step is realized within a block containing the donor's own target cycle. In a return formed by joining two donors, one can vary the two steps **independently**, and the long option has price at least L.

In particular at zero or single old contact per target there are no holes. Simultaneous privacy does not assert that arbitrary interlacing returns can all be put on one simple cycle, or allow one cycle to visit a shared terminal twice.

## 1. A private region for each donor

Let \(I_i\) be the sites of \(T_i\) and its access including the designated tip. These sets are mutually disjoint and
\[
                     I_i\cap A_0=\{t_i\}.
\]
Put \(A_f=A_0-\{t_1,\ldots,t_k\}\). Temporarily remove the mutually disjoint sets \(X,A_f,I_1,\ldots,I_k\). Enlarge each \(I_i\) to \(V_i\) by adjoining every complementary component whose outside neighbors are nonempty and entirely in \(I_i\). Different \(V_i\) are disjoint. Each enlarged graph, induced on \(V_i\), is connected and strictly below N because at least one other target is omitted. An edge leaving \(V_i\) must start in \(I_i\).

Let \(D_i\) be the nonbridge block of \(G[V_i]\) containing \(T_i\). Use the [preferred-entry proof](preferred_exit.md#1-a-cyclic-component-or-a-repeated-preferred-label). Enter \(D_i\) from \(t_i\) at its attachment x or take \(x=t_i\) if it belongs to the block. Fix the approach to x with no earlier block hit. The block has at least two bivalents by the strict one-defect comparison. By [arbitrary movable entrance](arbitrary_movable.md) some bivalent \(y\ne x\) in the block has two simple x,y options differing by one or two. Also this same pair has an option of length at least \(|T_i|/2\). Indeed take two disjoint first-hit links from x,y to the cycle in the block, allowing trivial ones, and use its longer arc.

The site y is full in G. Follow one missing incidence out of \(D_i\). It either leaves \(V_i\) immediately or goes into a component of \(G[V_i]-V(D_i)\) attached to \(D_i\) only at y. This component does not contain \(t_i\) since \(x\ne y\). It must have an edge out of \(V_i\). Otherwise, restoring y gives a smaller one-defect comparison after pruning y if it is a leaf. Thus there is a fixed continuation to the first external site, meeting the block only at y and missing the initial approach. We have produced one record start at each \(t_i\), with all its choices inside \(V_i\) until its last edge. Its actual destination is in X, in \(A_f\), in another \(I_j\), or in a remaining complementary component W adjacent to at least two of the named sets. No assertion about using two starts of one donor is needed.
## 2. Turning arrivals in an actual tree

Consider a connected receiver disjoint from all chosen open donor supports. A donor arrives by an edge at a site of this receiver. Several donors can arrive at one site. Take any spanning tree and root it at a specified site w. Its edges will be used only within this receiver. There are two versions. In one version all its sites are free. In the other version w is the receiver's unique \(A_0\) site and can only be a terminal.

Process upwards. At a site v combine the donors arriving there with at most one unfinished donor from each child. The unfinished routes reach v via their actual last tree edges and meet only there. For their number r use these rules, except at a protected root.

* If \(r=1\), pass that donor upward. If v is the free root, drop it.
* If \(2\le r<b\), pair any two through v and drop the remaining donors there. The result is one return between the two distinct source tips.
* If \(r\ge b\), make v a new hub in Z, stop all r donors there and pass none upward.

At a protected root use the last rule if \(r\ge b\). For \(1\le r<b\), complete exactly one return to that root and drop the rest. No pair may turn through a protected root. Empty lists do nothing.

No occupied site is offered upward from a completed group. Thus each pair uses one simple tree path, every hub is the end of at least b private arms, and the operations are mutually disjoint away from the named hubs. For u incoming donors the free-root version makes at least \((u-1)/b\) records, and the protected-root version at least \(u/b\). Indeed each nonempty completed group gives at least a \(1/b\) fraction of its size in records. Only the free root can drop a final singleton without a charge.

## 3. The three locations of the receiver

Consider the remaining complementary components W from §1. If just one donor arrives in W, extend its fixed terminal edge within W up to the first hit of one of the **other** named sets. Such a hit is possible by the second adjacency. Interiors of these extensions for different donors are disjoint. For a component with multiple arrivals leave the arrivals in place.

Divide the k donors into three lists, and use only a largest list.

* **Multiple arrivals in one free component.** In each such W use the free-root rule. Its \(u\ge2\) donors give at least \(u/(2b)\) records.
* **Destinations in X or \(A_f\).** Keep every arm to X. At a site of \(A_f\) with at least b arrivals stop all as a hub. At every other used \(A_f\) site keep one arriving donor for a return and discard the others. This gives at least a \(1/b\) fraction.
* **Destinations in another \(I_j\).** Independently color the indices red and blue with equal probabilities. Keep donors of red index whose destination has blue index. Some coloring retains at least a quarter. At each blue receiver \(I_j\), root a spanning tree at \(t_j\) and use the protected-root rule. We may choose the tree on the target and access alone. Only this receiver uses any of \(I_j\), and no route will pass through \(t_j\) internally.

This proves the bound, including the possibility of a direct edge between two initial regions chosen in both directions. At most one direction survives the color test. Every extension is fixed off the chosen donor blocks, so the variation and long-price conclusions of §1 all apply on these very supports.

**A useful variant for blue receivers.** In the last list one can keep *all* sites of \(I_j\cap A\) protected on a blue receiver. Split a spanning tree of \(I_j\) into rooted trees each containing exactly one such site, for example by nearest-site assignment with a common tie order. Use the protected-root rule on each tree. The count \(u/b\) still holds after summation. In this version define B by taking only those i that actually supply a retained donor passage in §1. Use this smaller B to define the new \(A_0\), since an end on a blue receiver may now be at a common site other than its initially designated one. Each retained crossing uses either one or two donors. In particular every extra contact of the source on a retained support other than an end or an on-source hub is in one of its own donor regions. [The variable-turn test](transition_activation.md) handles many of these contacts without requiring a globally hole-free source.

## 4. Application at a polylogarithmic scale

Use [incidence width §4](incidence_width.md#4-near-linear-packing-and-access-at-polylogarithmic-lengths). In a graph there with circumference c, protect X including the deficiencies and take source sites from a bank of vertex-disjoint cycles and paths of total length m. Use A equal to their sites remaining outside X. Assume the stated upper bound of half the price coefficient on excess for each path and no source cycle shorter than L. Let t count source paths. Take
\[
                  K=\lceil C L^d\log_2(2c)\rceil
\]
at the indicated absolute constants. In \(G-X\) fix any inclusion-maximal disjoint packing of cycles in this band. Use the actual target cycles as the capacity-one groups of the access argument, with singleton source groups. The number of accessed targets is at least
\[
                 k\ \ge\ (m/(C'L^{d'})-|X|-t)/K.             \tag{1}
\]
Access interiors miss all sources and targets. If some accessed target already touches A and was reached by an exterior access, simply replace that access by a trivial one. No other access can use that second site of this target. All old contacts are distributed on the same actual sources.

Thus if \(c\le m^{O(1)}\), \(L=\lceil\log_2^\beta(2m)\rceil\) for a fixed \(\beta>0\), and \(|X|+t\le m^{1-\epsilon}\) for fixed \(\epsilon>0\), one obtains
\[
                    m/\log^{O_\beta(1)}(2m)
\]
simultaneous long adjustable records for every fixed b, also for b bounded by a fixed power of \(\log(2m)\) with the exponent adjusted accordingly. No ambient vertex-order ratio occurs in (1).

One may also use **any** subbank of the accessed targets as input to §§1–3. If half of them have at most one contact, this gives the same order of magnitude without target holes. Otherwise at least \(k/2\) disjoint targets have two or more actual contacts. Those with exactly two can independently give either target arc between those contacts without any holes, but these lengths need not differ. In the general construction the cost in deleted source sites is at most \((K-1)k\), and the incidence-width estimate does **not** show it is negligible. One must not invoke a longest-path comparison through an on-source hub or internal hole as if it were an exterior site.

**One actual rigid rim.** In [the private rigid descent](private_rigid.md#1-menus-and-conclusion), use the genuine body Y of price at most the enclosing arm price p, at order below N. The conclusion \(m_Y\ge p/\log^{O(1)}(2p)\) concerns a circuit of its own opening. Fix any simple physical lift of that circuit in Y. Its length m is at least \(m_Y\) since every step has positive price. Every cycle in Y has length at most \(2p\), using two disjoint approaches from the genuine poles and the longer arc. With those poles in X and up to \(p^{1-\epsilon}\) protected sites, (1) therefore gives \(p/\log^{O(1)}(2p)\) simultaneous records, choosing b fixed. This is an application to a **single physical lift**. Its contacts may lie inside slot interiors, and no assertion that an activated passage preserves the choice of a different logical lift follows.

This is a positive answer to the routing issue for a forest of target returns, with the stated alternatives. It does not force a simple high-density projection among distinct pairs of bins, nor force a power of two on the resulting supports.

## 5. A completely hole-free application on the large optimal members

In the notation of [short optimum](short_optimum.md#quotas-to-different-globally-optimal-short-cycles), take all large packing members as the source, of total perimeter M. There are at least \((M/B_*-|X|)/R\) direct accesses to distinct short members, with \(B_*\) the local payment constant there and R its short-member cutoff. All targets are disjoint from the source, and no access needs another packed site. When this lower bound is at least two, the present argument gives at least
\[
                       \frac{M/B_*-|X|}{12bR}
\]
private records on those large sources, with **no holes**. They are long adjustable returns or arms to the stated labels, and each new hub receives at least b.

For maximum degree \(\Delta\) one may take \(b=\Delta+1\). The hubs are then impossible, since the arriving paths have different last edges. At most \(\Delta |X|\) arms can end in X. Thus all but that many records are adjustable returns between distinct large-source sites. In particular this is a near-linear-in-M count up to logarithms when \(M\ge c^\epsilon\), \(L=\lceil\log^\beta(2c)\rceil\), \(\Delta\) is polylogarithmic in c, and \(|X|\le M^{1-\epsilon}\) for fixed \(\epsilon,\beta>0\) as M tends to infinity.

This is not a packing-rank license. The variable passage inside the target and the extension to a receiver may use sites of the short members. Any packing exchange using those sites must pay the displaced members. The [rank cut](target_rank_cut.md) gives separate control on how many source sites can be hidden when the two original families are allowed to overlap.

[Finite controls](check_source_activation.py) and [receipt](check_source_activation.txt) test the tree sweep, ordered contacts, arbitrary transition parities and the rank-cut supports. These are finite checks, separate from the graph-theoretic comparison arguments.
