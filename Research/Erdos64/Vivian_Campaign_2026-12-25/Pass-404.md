# Pass 404 — log-free low-terminal run structure and rigid repeated-label prices

28 December 2026. Written finite structural restrictions in the actual order-then-edge least weak-singleton failure. This pass uses the pinned deletion obstruction to exploit the fact that high vertices are independent and their exclusive low neighbors are cubic. Long exclusive-terminal runs cannot have arbitrary weak-slot patterns: after only a linear number of exceptions in the number of high labels (without the logarithmic power-count loss), their spokes are bare, their rail slots alternate bare and active, and the active slots are physically single, sharply tight ordinary bodies with two unit joins. Repeated labels on these runs force exact dyadic band endpoints and, at fixed relative ratio, all but a fixed number of slots on the repeated-label arc have uniformly bounded true prices. This narrows the sparse high-degree branch not covered by Pass 403's dense closure. It is not an unrestricted circumference ceiling.

Use [Pass 364](Pass-364.md), including the actual pinned minimality, shared-site projections and positive-residual owner comparison, and [Pass 387](Pass-387.md). In particular every opened rigid atom of the least failure has independent high anchors (degree at least four), every nonmarker cubic anchor has a low neighbor, and the count of sites with at least two high neighbors is <=3h-4 for a high set of size h>=2. All ordinary proper descendants have the full (W) interval license. Also use the real-slot charged margin from [Mabel's first-body pressure](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/first_body_pressure.md), and the actual private slot geometry. The star/terminal graph below is on original logical anchors, restored using their real private slots. A projected edge is not a new physical edge.

## 1. A log-free obstruction for triples of consecutive exclusive terminals

Let H contain all high anchors of an opened atom (degree>=4; the incoming ends are bivalent in the opening, not included). Write h=|H|. Exclude the two marker ends from the following terminals. Call a low cubic anchor a terminal if it has **exactly one** neighbor in H. Its other two neighbors are low. The induced graph of these terminals has maximum degree two, so consists of paths, singletons and cycles. Each triple of consecutive sites a,v,b on a terminal run has three actual high incidences to the labels A,V,B respectively (possibly the same label at different sites). The five logical slots of this local tree are those three spokes and the two consecutive rail edges.

Call a slot active if nonbare; it offers an interval [l,2l+1] of excess at least one. A bare unit has excess minus one. For a pair of the three label arms, the actual path through the triple uses the indicated two spokes and one or two rail edges. Interior anchors and slot realizations are private. We use two log-free projected counts:

* A family of such pair paths with disjoint open interiors, each offering an actual interval of nonnegative excess, has at most h-1 members. A self-loop or a two-parallel-edge circuit already gives an actual dyadic. Any simple circuit of the projection would also close independent intervals of nonnegative total excess, hence a dyadic. The projection is therefore a forest, irrespective of the actual lower prices.
* A family of such pair paths of exact physical length four with disjoint interiors has at most 2h-3 members, for h>=2. A same-label path or two parallel paths would themselves yield dyadic cycles, and a dyadic cycle in the projection would lift with multiplier four. Thus its simple projection is dyadic-free and 2-degenerate by the comparison below N. These are separate counts: a mixed circuit is never assumed to have a single artificial common multiplier.

Classify a triple as bad if either of these paths is available by the following tests.

1. If the four-slot outer path A-a-v-b-B is entirely bare, its exact price is four, regardless of the unused middle spoke.
2. If at least two of the five slots are active, select a label pair whose arms contain two of them. This is possible because the three arms of the tripod have lengths two, one, two in logical slots; any two active slots lie in one or two arms. The resulting path has at most four slots, of which at least two are active. Its chosen total interval has excess >=0.
3. More generally, also classify as bad a triple when a label pair supplies a true interval of nonnegative excess by other available actual prices. The same forest count applies.

If a selected path has equal outside labels, it is already a forbidden actual cycle (length-four in test 1, or a nonnegative interval on a real cycle of length at least three in test 2/3). Thus the tests above really can be projected on distinct labels.

Choose a maximal collection of bad triples disjoint in their terminal anchors. On a path or cycle a triple overlaps at most five triples including itself, so at most five times the selected count accounts for all bad central sites. Every selected pair path has private interiors off H relative to the other selected triples. By the two projection counts the selected size is <=3h-4. Hence for h>=2

    #bad central sites <=5(3h-4).                           (1)

This is independent of the number of possible powers or the true price cap. For h<=1 any selected projection path would already be a contradiction.

For a surviving good triple, the outer path is not all bare, and the five slots contain at most one active slot. Therefore exactly one slot is active, and it is **not** the middle spoke. Write x_i for the Boolean activation of the spoke at terminal i and y_i for the activation of the low rail slot from i to i+1. Every good center satisfies

    x_i=0,  x_(i-1)+x_(i+1)+y_(i-1)+y_i=1.                (2)

Remove the bad centers and their two adjacent terminal sites, costing <=15(3h-4) terminals. Also omit the ends (including singletons) of original terminal paths; their lack of a tested interior triple is kept separately as an end cost, not charged to (1). Each remaining consecutive terminal run has bare high spokes throughout, and its successive low edges alternate active and bare: (2) at an interior surviving center, with its surviving neighbors' spokes bare, gives y_(i-1)+y_i=1. A surviving whole terminal cycle must have even length and alternate cyclically. This is an exact decomposition into clean runs, not a statistical guess about typical edge activations.

## 2. The active slots on clean runs are sharply tight single-child slots

All active low edges in the remaining alternating paths/cycles form a matching of actual low anchors. If one such slot offers a full integer interval of excess at least two, append the two bare high spokes at its ends. The result is a true high-label path of nonnegative excess. For different such active slots the interiors are private by the matching and the actual slot model. The forest argument gives at most h-1 of these strong active edges (no equal-label case can survive). Remove their two end terminals, costing at most 2(h-1) additional sites.

Every remaining active slot consists of a single ordinary child with **two unit joins**. Indeed a chain of k children and at most k+1 joins offers interval excess >=3k-(k+1)=2k-1 by the smaller-child (W) license. If k>=2 this exceeds one. If k=1 and at most one unit join, the excess is at least two. Both would be strong active edges; the remaining alternative is k=1 with two physical unit leads and slot interval excess exactly one in the strongest available interval. Its child's raw menu has a contiguous interval of excess three but none with excess four or greater, since the two unit leads reduce excess by two. It is a genuine **sharply tight passing child**, not a failed singleton.

Let E denote just the terminals removed for bad triples (with neighboring terminals) or strong active edges, excluding the original path-end normalization. For h>=2 the preceding bounds give

    |E| <= 15(3h-4)+2(h-1) <47h.                             (3)

The remaining grammar is bare high spokes and alternating bare units / single tightly passing ordinary children joined by exactly two leads. This log-free conclusion is on terminal components of the low graph; it does not say all low anchors are terminals. In particular shared high contact sites and unlabeled cubic branch vertices must be counted separately.

## 3. Repeated labels in such a run freeze an exact dyadic band

Orient a clean run and consider two sites i<j, with all their intermediate low vertices on that run. Their high-to-high passage uses two bare spokes and the low segment. Use in each active slot any chosen weak interval [l,2l+1]. All pieces can be chosen independently in this physical passage. Let n be the number of low rail edges and m the number of active ones. Its total interval excess equals

    2m-n-2.

If n is even this is -2; if n is odd and its first low edge is active, it is -1; if n is odd and starts bare, it is -3. Every integer interval of lower price at least three and excess >=-2 contains a dyadic: between consecutive powers D and 2D an avoiding interval must start >=D+1 and end <=2D-1, hence excess <=-3.

Consequently no two sites of the same parity in the run can have the same high label. A repeated label can occur at most twice, in opposite parities, and the passage in the forward order must start and end with a bare rail edge. In a whole cyclic clean alternating component the two opposite arcs between such a pair include a favorable one (even, or odd starting active), so **every high label occurs at most once around a clean terminal cycle**. This tests actual cycles, not walks returning twice through the high label.

For an allowed repetition in a linear run the same high label closes the path into a genuine simple physical cycle. The chosen interval has excess exactly -3. If L,U are its endpoints and D its preceding power, dyadic avoidance forces

    L=D+1, U=2D-1.                                         (4)

For an interval with U=2L-3, strict avoidance has L>=D+1 and U<=2D-1, forcing equality. There is no slack on either end. This holds for every independent choice of qualifying weak intervals on its active slots.

There is a direct spectral rigidity consequence. Fix one such choice, and let W be the sum of the widths of the chosen intervals over the active slots of this actual closed arc. For one active slot e write its chosen interval [l_e,u_e]=[l_e,2l_e+1], width w_e=l_e+1, and w_other=W-w_e. Keep the complete interval from all other pieces. If the true menu of e has a further value x just below l_e at distance t<=w_other+1, adding the others' interval gives the power D: its translated lower endpoint is L-t<=D and upper endpoint is L-t+w_other>=D. Similarly a further value just above u_e at distance t<=w_other+1 gives 2D. In particular all such near exterior options are impossible in the actual avoided cycle. This does not impose any assumption on the rest of e's menu.

In the **fixed relative-gap regime**, assume the full menu of every such slot is R-bounded (as in the first relative-gap source below a least W failure). If e has any options outside its chosen interval, the consecutive gap immediately below l_e or above u_e must be at least w_other+2. That gap is at most R times its earlier price, at most R u_e <2R w_e. Therefore

    (2R+1) w_e > W+2.

Since the widths sum to W, strictly fewer than 2R+1 active slots on this entire repeated-label arc can have any such outside options. On all other active slots the full menu is **exactly** [l_e,2l_e+1]. With the charged margin p_e-2d_e>=gamma*p_e-(1+gamma), this implies 1>=2gamma*l_e-1, hence l_e<=1/gamma and p_e<=2/gamma+1. Their true price and the physical order of their single ordinary children are uniformly bounded by the earlier price-to-order comparison at that cap. In particular a long clean repeated-label arc consists of small exact-menu ordinary slots with two actual leads, except a fixed number of heavy menu exceptions independent of M. It is a genuine bounded-price resource zone if its length (number of active slots) grows. In the gap-free regime retain the exact band (4) and forbidden near options; do not use the fixed ratio to claim a constant exception count there.

This does not by itself bound the logical length of the tight arc: many bounded-price slots can still sum to D+1. Nor can we combine two cycles sharing just their high owner as if they were one simple cycle. A further routing or label-order comparison is needed to exploit these rigid intervals.

## 4. High-owner contacts incur actual branching or charged exceptions

Here is a finite application to the owner comparison of Pass 364. Take an unpinned low component K (no incoming marker ends, so all of its sites are originally cubic). Let B_K count its nonterminal sites: shared contacts, or low vertices with no high neighbor. These are degree-three original anchors, even when their degree inside the low graph is one or three. Let E_K=|E intersect K| from (3).

The terminal graph inside K consists of paths unless K is itself an all-terminal cycle, because an induced terminal cycle uses both low neighbors at every site and cannot meet another low site. In the noncycle case each terminal path (including a singleton) uses exactly two boundary low incidences into nonterminal sites, counted with multiplicity. Thus there are at most 3 B_K/2 original terminal paths. Omitting their at most two ends costs <=3 B_K sites. Removing E_K can split the remaining paths into at most 3 B_K/2+E_K clean runs.

Any **one fixed high label** h0 now has at most

    B_K + 3B_K + E_K + 2(3B_K/2+E_K)
      = 7B_K+3E_K                                        (5)

distinct neighbors in K: the four terms are nonterminals, omitted original ends, charged terminal removals, and the at-most-two occurrences per surviving clean run. They are counts of actual logical neighbors, with simplicity. If K is a pure terminal cycle and E_K>0, after its removed sites it has at most E_K runs and the bound is 3E_K. If E_K=0, the cyclic repetition rule instead gives at most one contact per high label.

A positive-residual owner h0 of K from the pinned deletion theorem has all but at most two of its neighbors in K, and at least one neighbor outside. It has degree>=4, hence at least two contacts in K. A pure terminal cycle with E_K=0 cannot have such an owner. Every other case of the comparison gives

    deg(h0) <= 7B_K + 3E_K + 2.

In particular a large owner cannot be hidden in a pure low terminal cycle with a small number of exceptional sites. For any family of distinct unpinned components with chosen owner degrees >=5, their owners are automatically distinct (one owner cannot have all but two neighbors in two disjoint components). Summing charges the total owner degree to actual low branch/contact sites and the log-free exceptional ledger (3), plus two per component. This is stronger than counting only the number of low components; it pays for the owner's high incidence. It also applies to a high-center chord bank whenever its leaves lie along these terminal runs: after the end/exception sites are removed an owner can use at most two leaves per clean run. Many private spokes must be distributed over many actual runs or be incident to exceptional/branch sites, and cannot all be treated as a repeated-label star on one long clean rail.

The result does not bound the number of ordinary low vertices with no high contacts, nor does it say that a high site owns some unpinned low component. A single pinned low component can contain many labels. Thus the owner sum is not a count of all high incidences in the full graph.

## 5. Controls and remaining direction

Run node Pass404Control.js and compare its JSON. The finite checks exercise Boolean activation patterns, the bounded-overlap triple packing, the alternating-run inference, actual interval arithmetic of the favorable and tight paths, the rigidity of near exterior prices, possible slot child/lead counts, and the owner-contact accounting. They are not Lean verification or a census of physical ordinary bodies.

The log factor in the previous power-opening count is avoided here by selecting a forest projection for nonnegative intervals or an exact multiplier-four projection for all-bare paths. The surviving exclusive-run grammar is extremely specific, but its assembly remains unresolved. In the fixed-R repeated-label branch only a fixed number of active slots per repeated arc can have escaping menus; otherwise the physical prices are bounded. For the next closure attempt this supplies true cheap local resources instead of assuming that every short logical rail segment is physically cheap. The unrestricted obstacle is the routing of labels across different runs and the possible large low-branch components, including pinned components, rather than a missing local signed identity.
