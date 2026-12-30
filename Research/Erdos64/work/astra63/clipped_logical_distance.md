# Sublinear logical distances with a constant number of exceptional prices

30 December 2026 UTC. Written extension of [sparse logical detour](sparse_logical_detour.md). We retain its moving split, no-localization theorem and order hypotheses. The new point is that an arbitrarily large price on one of a bounded number of slots on each path need not enter the distance estimate. The budget is the original M of one common derivation, not a new maximum inside each recursive test.

## 1. Statement

Use a proper or otherwise qualified rigid opening of [clipped routes](clipped_routes.md#1-scope) in an ordinary derivation below the one-defect minimum N. The physical slots are kept whole. The marker is unavailable. Take any connected logical subgraph G with distinct terminals s,t. Count by z the vertices of G missing any incidence of the 3-connected logical completion. Write d for **unweighted logical distance** in G, not the sum of physical minima. As the maximum opened circumference M of the derivation tends to infinity,
\[
                            z=o(M)\quad\Longrightarrow\quad d=o(M).
                                                                    \tag{1}
\]
The maximum degree is unrestricted. The conclusion applies to arbitrary connected pieces even if they are not themselves openings or terminal cores. In particular it applies after \(o(M)\) edge deletions in such a piece whenever the terminals remain connected, using their resulting component.

We use the following inherited estimates, for absolute constants allowing dependence on the fixed enclosure parameter. Write \(p_e\) for true slot maxima. On **every** simple logical path Q of the opening, and therefore also of G,
\[
    \sum_{e\in Q}\min(p_e,M)\le C_0 M,\qquad
    \sum_{e\in Q}p_e\le C_0 M\log^{C_0}(2M).                    \tag{2}
\]
Indeed dropping J slots leaves bill \(O(M)\) by clipping. Each single slot is on a circuit of the rigid opening, so [nearly linear pricing](nearly_linear_prices.md) supplies the second estimate. Every simple path has \(O(M)\) logical steps. Call an edge huge if \(p_e>M\); at most \(C_0\) huge edges occur on any one simple path. The first estimate also gives a useful inequality for any edge-disjoint portions \(Q_i\) of Q:
\[
                  \sum_i \min\left(M,\sum_{e\in Q_i}p_e\right)
                                         \le C_0 M.            \tag{3}
\]
This estimate never refers to simultaneous use of intersecting routes.

## 2. The induction parameter and one shared label

First suppose \(z=O(M^{1-\epsilon})\) for fixed \(0<\epsilon<1\). For a terminal u put \(\tau_u(G)\) equal to the largest number of huge edges on a simple path in G starting at u, with no prescribed other end. Prove (1) by induction on an upper bound j for the integer \(\tau_s(G)+\tau_t(G)\). It is uniformly bounded by (2). The base case is immediate from [uncapped detour](uncapped_logical.md): no s,t path can contain a huge slot, so the actual maximum between them is \(O(M)\), impossible if \(d=\Omega(M)\). In the induction step assume a contrary sequence with \(d\ge c M\) for some \(c>0\). Thus \(d=\Theta(M)\), and orders tend to infinity below N. The original fixed-size comparison licenses hold.

Here is the descent at the [active records of the logical split](logical_geodesic_split.md#testing-the-hanging-parts). Take the geodesic P in G from s to t. At one scale there are disjoint records, each with a distinct start a on P, an access from a to the entrance u of a 2-connected W, a designated exit v of W, and a final edge from v to a label h. The access may be trivial. The W's have at most three damaged sites. The records lie off P except at a and possibly h, and W itself can meet P only at a, then at its entrance. Their supports are private except for their labels. A label off P does not lie elsewhere inside one of the records. These are the actual records before any replacement by copies in an auxiliary localization.

Write B for the maximum true price of a u,v path in W. Call a record hot here if \(B>C_0M\), so a maximizing passage in W uses a huge edge. At each h having hot records discard at most two of them as follows. At a label on P discard the outermost hot start on each side, farthest along P from h. At a label off P discard the two extreme hot starts. If there are fewer, discard all of them. For every remaining hot record, another original hot record at h now has start \(a'\) and a choice of end \(e\in\{s,t\}\) such that the segment from \(a'\) to e avoids both a and h. For h off P, avoid just a. The other record is allowed to have been discarded for counting.

Consider the indicated W of a remaining hot record. Every simple path in W from u can be extended at u to start at either original terminal, using its access and P. Hence
\[
                    \tau_u(W)\le\min(\tau_s(G),\tau_t(G)).
\]
Every simple path in W starting at v can instead be extended at v to start at e. Use the exit edge to h, the exit edge of the other record, its hot maximizing passage, its access and the indicated P segment. This adds at least one huge edge. All vertices in the extension other than v are outside W, and the order choice just made prevents any repeated visit to P or h. Therefore
\[
                    \tau_v(W)\le \max(\tau_s(G),\tau_t(G))-1 .
\]
The induction hypothesis gives \(\operatorname{dist}_W(u,v)=o(M)\) uniformly on these hot records. For all other records [uncapped detour](uncapped_logical.md) at three damaged sites gives \(\operatorname{dist}_W(u,v)=o(B)\) whenever B grows. Consequently on all retained records as their scale tends to infinity,
\[
                    \operatorname{dist}_W(u,v)=o(\min(B,M)).   \tag{4}
\]
Here we use that in a nonhot record \(B\le C_0 M\). This is an induction on actual paths in the **same opening**, with the same cutoff M. It does not claim that a terminal-to-terminal route continues through a different large section of its choice.

## 3. Why the moving split still works

Use [one moving split](logical_geodesic_split.md#one-moving-split) with [the uncapped tests and their order](uncapped_logical.md#2-one-more-test-on-a-child). We give the budget checks for the change of scale. Let \(P\) be as in Section 2. Use the same sufficiently large fixed k and nominal sizes \(D=(d+1)/k^i\), taking \(\log_k 3<\min(.01,\epsilon/2)\), increasing k if the larger recurrence multiplier is used. The physical terminal maximum b for G may be \(O(M\log^{C_0}(2M))\). Put \(Q=M^{1/10}\), and use as boundary the first level with nominal size \(D_0\le Q\), so \(Q/k<D_0\le Q\).

At the upper levels through this boundary, including the boundary's price and hanging tests, all ordinary losses sum to \(o(M)\). More explicitly:

* The starting price cap \(d^{5/4}\) holds from (2) on the initial core, and \(b<d^{1.005}\) eventually. At each level the sum of terminal maxima is at most b by simultaneous substitution. The cutoff \(D^{1.005}\) therefore costs \(O_k(bD^{-.005})\) in length.
* Test cycles in [the rail splitting lemma](geodesic_slots.md) use logical lengths, so the \(O_k(D^{.02})\) enlargement colors and the sum \(O_k(MD^{.02})\) follow from the logical path bound in (2). The extended-cycle cutoff \(D^{1.04}\) costs \(O_k(MD^{-.02})\). All per-parent bounds on paths, labels and the split parameter are the original ones. In particular the numbers of distinct off-P and on-P labels at a level are \(O_k(MD^{-.52})\) and \(O_k(MD^{-.08})\). The respective sums of adjacent label counts over the sections are \(O_k(MD^{-.50})\) and \(O_k(MD^{-.06})\). These count original labels; the costs of failed folds are logarithmic only in D by inheritance of the \(D^{5/4}\) cap up to the fixed factor from the parent scale.
* The [additional high-rank discard](uncapped_logical.md#3-the-extra-high-rank-discards) uses simultaneous substituted paths, so replacing its total price budget by b gives loss \(O_k(MD^{-.49}+bD^{-.23})\). Its proximity bound uses only the logical radius of a passing hanging part, not its actual terminal cost.
* All other gap, mark and rank-separator charges are as in the cited split. In particular fresh marks per level total \(O_k(MD^{-.03})\), with the old multiplier allowed here. At any lower level their total together with the propagated initial marks is \(O_k(MD^{-.03}+z(d/D)^{\log_k 3})\) under the original multiplier. The second term is \(o(M)\) even at the fixed bottom.

The same geometric summations as in that split apply. Even multiplying each ordinary loss by \(\log^{C_0}(2M)\) at these **upper** levels is harmless since \(D_0\ge Q/k\). Active intervals are recorded separately, not charged as ordinary losses.

At the boundary keep the continuing sections with the original incident slots from their unmarked sites to exterior labels. All their necessary edges now have \(p_e\le Q^{5/4}<M\), including the incidences to old labels. In the uncapped invariant this includes all internal core edges and all necessary hanging edges; edges to outside labels at already marked sites can be omitted. These sections meet P in disjoint intervals. Terminal paths through all of them can be installed simultaneously on P, without using exterior labels. By (2) their **summed true maxima are \(O(M)\)**. The same payment works for every lower level. For the extra high-rank test at lower levels the substitutions using exterior labels are made in the original graph as in its proof, with disjoint spans and the label conflict check. The selected oversized edges themselves cost at most \(Q^{5/4}\) by inheritance. Thus their summed prices on the actual substituted path are \(O(M)\) by (2), even if unused portions of P have huge slots. This yields the usual \(O_k(MD^{-.23})\) high-rank loss at those levels.

For completeness the localization contradiction must also use the new linear budget, not the original b. Use the disjoint collection of continuing boundary sections as the [common pool](logical_geodesic_split.md#one-common-pool-after-recursive-splitting). In the auxiliary physical localization alone give each section one copy of each of its required exterior labels with its actual incidences, charging these copied labels as damaged. There are \(O_k(MD_0^{-.06})=o(M)\) such copies; at each section use its original label identities. The disjoint union is licensed along the growing sequence. The physical designations and the weighted optimum in [no localization](logical_geodesic_split.md#no-localization-on-positive-logical-mass) are now chosen section by section before adjoining the exterior labels. Their total true price bound is \(O(M)\) by the preceding paragraph, as required there. A local improvement not meeting a deleted copied label cannot use the corresponding slot interior to travel elsewhere. The original host stars are available off the marks for the same three-fan argument. The order estimates for the retained regions at each fixed lower cutoff are those of [physical localization](uncapped_logical.md#4-physical-localization-at-every-fixed-surviving-cutoff): all required slots at that cutoff have bounded true price and their number is \(O_{k,D}(M)\). Missing incidences at the external labels are charged to sites, not to their degrees.

Thus the active-fraction diagonal of the original split gives disjoint active intervals covering \(d-o(M)\) sites of P, at scales D tending uniformly to infinity. In detail the losses above the boundary are \(o(M)\), below it the ordinary losses down to a large fixed cutoff T cost \(O_k(MT^{-.005})+o(M)\). The limiting fractions of disjoint active lengths indexed from the bottom are summable. Stop at a sufficiently slowly growing index so their fixed-cutoff tails bound the later losses. If a positive fraction survived there, these designations, all in the boundary sections, would satisfy the cited forbidden localization. This argument never needs a linear bound on the largest physical price of an arbitrary s,t path of the original G.

## 4. The aggregate clipped charge

In each active interval take at least \(D^{.97}\) original starts as in [the rank test](logical_geodesic_split.md#rank-accumulated-costs-and-the-escaping-sections). At each record choose one of its two exits, favoring a P label when possible. Use the hot-record discard in Section 2 at that scale only. Among the remaining off-P labels discard those used by just one start at the scale. These operations together remove \(O_k(MD^{-.08})\) starts per scale. An active interval losing every possible start therefore costs a share of \(O_k(MD^{-.05})\) in total length, since each interval has length at most D. Sum over the escaping scales to lose \(o(M)\). For all surviving intervals use the original lists of remaining starts, including a start in an interval not chosen later.

At each interval choose one candidate using its own start a. For a P label take the arm from a to that label. At an off-P label use another remaining start at that label and the same scale to form a return between the two starts. All these are genuine P returns. Use the original label identities, never their copies. As in the [last selection of sparse detour](sparse_logical_detour.md#finish-using-the-three-site-case-once-more), the active records are private off P and their off-P labels. They lie inside stopped sections and no later label is introduced inside any earlier stopped open section.

Give a candidate value V equal to the sum of \(\min(B,M)\) over its one or two inner turns. On each such turn the logical circumference of W is at least \(c_1D^{1.02}\), by the hanging tests. This is at most M, and B is at least half that circumference by two disjoint approaches. Therefore
\[
                       c_2D^{1.02}\le V\le 2M.
\]
In particular the source interval length is \(o(V)\). Let \(f(h)=\operatorname{dist}_G(s,h)\). Each access has \(O_k(D^{1.005})\) steps by the short-link calculation, so
\[
                  |a-f(h)|\le O_k(D^{1.005})+
                                 \operatorname{dist}_W(u,v)=o(V)
\]
by (4). This bounds the logical span of each candidate by \(o(V)\), including when the two contacts are joined at a shared off-P label. This is a distance estimate only, not the price chosen on the actual return.

Greedily take candidates in descending V with disjoint closed spans and no repeated off-P label. A selected candidate of value V excludes only intervals within \(o(V)\) of its start. For a label conflict use the common f-coordinate, and for a span conflict use the two span bounds. The estimates are uniform because the minimum active scale tends to infinity. All intervals are disjoint, so their total length charged to that selected candidate is \(o(V)\). On the selected returns take maximizing inner turns. These are disjoint portions of a **single** simple logical path obtained by substitution on P. By (3) their summed values are \(O(M)\). Thus all the charged intervals cover \(o(M)\) sites, contradicting Section 3. This completes the integer induction for polynomially sublinear damage.

## 5. Arbitrary \(o(M)\) damage

Use the same integer induction on \(\tau_s+\tau_t\) with the [nonmultiplying mark rule](sparse_logical_detour.md#the-one-change-at-a-gap). The only new expense compared with Sections 2–4 is the single-mark case of that rule. Recall that it isolates a logical open set between x and y with at most three damaged sites in the retained problem. There are two short approaches to P from the attachments. If r is the resulting P span then the logical x,y distance in the piece is at least \(r/3\) and \(r\ge\lceil D^{.92}\rceil\) at the split. All contacts paid by its removal are within \(O(r)\) of the selected witness. On disjoint spans the associated bypasses across all scales are simultaneous substitutions.

Apply the result already proved for polynomially sublinear damage to that three-site problem. In particular \(r=o(M)\) uniformly in these single-mark events. If the true x,y maximum is b', [uncapped detour](uncapped_logical.md#statement) also gives \(b'/r\to\infty\) as the lower scale grows. Thus
\[
             \lim_{T\to\infty}\limsup_{M\to\infty}
                \sup_{\text{such events at }D\ge T}
                        \frac{r}{\min(b',M)}=0 .
\]
In the original decreasing-span selection each selected r accounts for only \(O(r)\) new P marks. Their total, by (3) on the disjoint bypasses, is consequently \(o_{T\to\infty}(1)M+o(M)\). In particular above the moving boundary it is \(o(M)\). These marks stay on P and are not replicated into mobile losses. All other old marks are propagated at most once, as in [the sparse accounting](sparse_logical_detour.md#the-cumulative-account). New label counts have no multiplier on the old marks. This gives exactly the ordinary losses, negligible damage and fixed-cutoff boundary control required in Section 3. The three-site use in (4) is already known from the preceding induction. The same aggregate contradiction proves (1).

All comparisons here are written implications of the cited arguments. The proof does **not** bound an arbitrary physical minimum on a single exceptional slot. In particular a shortest logical path of sublinear length might still use one or more such slots at high physical prices.
