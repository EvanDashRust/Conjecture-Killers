# Pass 580 — restore the common receiver on entire narrow pendant chains

30 December 2026 UTC. Follow-up to [Pass 579](Pass-579.md). The latter proves a physical volume bill on an arbitrary nearly exact marked exterior at small defect budget. We can get a **bank of genuinely long, disjoint cycles** without that low-defect premise in the special but important actual common-receiver exterior of [Pass 576 §3](Pass-576.md#3-good-bases-yield-a-fixed-receiver-deleted-exterior-bank). The key is a new physical restoration lemma: each entire two-contact pendant chain, not just one narrow block, meets the common-receiver decoration conditions of Mabel's [narrow decoration theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/narrow_decorations.md). The cycle conclusion below depends on that written theorem, not a new independent Lean replay of its dependencies.

## 1. Exact scope of the receiver-deleted exterior

Work in the genuine finite one-defect minimum G=H_N: simple, dyadic-free, 2-connected, all vertices full (degree at least three) except its one allowed bivalent site. Let y be an actual receiver, and let k>=3 actual slots have pairwise distinct bases A={x_1,...,x_k}, common other terminal y, private open interiors, and no exterior incidences except their two contacts. Each selected slot has nonempty open interior. Let J be the connected component containing A after removing all selected open interiors and their slot edges and deleting y. The hypotheses below include that all A lie in one component. Every retained vertex in J other than y, A and the possible original defect retains all of its original incidences **except for a possible edge to y**. This is stronger than a generic comparison of order below N.

If the working bank is a subset of a larger deleted bank, restore every unselected slot before defining J (still delete y). Such a slot can attach only at its unselected base in the receiver-deleted graph. An actual simple path between two selected bases cannot enter and leave a one-contact piece. Thus this change does not alter the selected pair menus; it restores the bookkeeping that the *only* possible removed-slot incidences at surviving vertices concern the selected marked bases. One must not silently treat all former deleted bases as full unmarked sites.

Assume each marked pair has actual simple path spread <=W in J and contains a power >=H. Require H>48W+8, as in [Pass 578](Pass-578.md). These are additional narrow-bank hypotheses, not an assertion about all good bases in Pass 576.

## 2. Whole genuine two-contact pendant chains

Use the active block-incidence subtree of J and its rooted weighted star tree T from Pass 578 §§2–3. It supplies at least k-1 distinct marked-leaf pendants, with weighted lengths >=(H-7W)/2. Stop the pendants at their first branch vertex or the distinguished marked center. On each there is at most one branching-block star edge, at its far end, weighing <=3W/2. Delete that edge if present. The remaining chain consists entirely of distinct actual two-contact blocks or unit bridges. Its through minimum is at least
~~~
                            H/2-5W.                      (1)
~~~
It is nonempty by the separation premise. Let F_x be their union with the real chain contacts, taking the leaf x and the final real contact as terminals. Every edge and vertex of F_x is on a simple actual terminal path, by 2-connectivity in each nonbridge block and block-chain additivity; unit bridges cause no problem. The full terminal minimum and maximum in this F_x are the sums of the constituent minima and maxima, with total spread h_x<=W. Put b_x=max length, so
~~~
                        b_x >= H/2-5W > H/3.             (2)
~~~
No abstract star spoke is treated as a physical terminal path.

Every internal vertex v of F_x is unmarked and has **all its active block incidences in F_x**. For an internal cutvertex contact this follows from its degree two on the pendant of T: any other active block incident there would contribute another edge in T, or a branching spoke would have been on the chain, which has already been excluded. For a site inside a two-contact block other than its two chain contacts, an active continuation would supply a third marked projection onto that block, which is impossible by its selection. No mark occurs on the open pendant by the leaf/center property. Thus every component of J-v attached outside F_x at such an internal v is inactive and contains no selected mark. This is the genuine block-incidence separation, not mere disjointness of priced paths.

Across different pendants the F_x open interiors are mutually vertex-disjoint. Their possible shared contact is a stopping terminal, not an internal site. An inactive branch attached to any internal chain site is disjoint from the whole active subtree except at that site. Distinct internal attachment sites throughout the active subtree have disjoint inactive branches.

## 3. Physical common-y restoration at every bivalent, with at most one exception globally

Consider any internal v of one F_x with degree exactly two in F_x. If the actual physical G has the edge vy, use it as a direct decoration from v to y. Otherwise, unless v is the original defect, there must be an actual G incidence at v outside F_x. It cannot be an edge to a selected slot, as v is not a selected base or y; and there is no other active incidence at v. Hence it enters an inactive component Q of J-v, attached to v and missing the rest of the active subtree. Use one entire such Q, with its edges to v.

By the physical separation at v and the original two-contact slot hypothesis, every vertex u in Q has all its original G incidences within Q union {v,y}. In particular Q cannot touch a removed selected open slot or another marked base. Since G is 2-connected, Q must have an original edge to y: otherwise v would be its sole connection to the rest of G and a cutvertex. Restore all original edges from Q to y and take this real graph on Q union {v,y} as the decoration. Both terminals have positive degree, all internal sites have their full original stars (except if the unique old defect lies in Q), and the only meeting with F_x is at its gate v.

If v itself is the old defect and no genuine decoration is available, mark v exceptional. If the chosen Q contains the old defect, mark v exceptional rather than asserting its decoration is full. These exceptions total at most **one over the whole pendant bank**, not one per block, because all relevant inactive interiors and all internal chain sites are mutually private. If the original defect is in no chosen interior or gate it makes no exception.

All decorations for a given F_x are disjoint off y, including the distinct bases. Decorations on different pendants are mutually private off y as well, by the block-incidence separation in §2. A direct edge is allowed. The union of F_x with its decorations and y is simple, dyadic-free, and strictly smaller than N: it is a physical subgraph of G and misses the nonempty open interiors of all selected slots. Its actual order license does not require any replacement, copying of a raw type, arbitrary identification, or an abstract repeated terminal label.

This establishes exactly the structural hypotheses of Mabel's narrow decoration theorem at the real **same receiver y**, for an entire long bare pendant chain. Here “bare” means its physical unit-edge through graph F_x; the attached decorations can have arbitrary size and terminal maxima. It is unnecessary to discard the bivalent sites that were genuine low vertices of the receiver-deleted J. They are precisely sites that commonly have the direct y incidence available, rather than unchargeable defects.

## 4. Conditional bank-wide long-cycle bill, independent of the unmarked defect count

Invoke the written [narrow decoration theorem, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/narrow_decorations.md#1-the-statement). It gives absolute positive constants c,b_0 (unevaluated) such that for a decorated through graph of maximum b>b_0, spread h and k_0 exceptional interior sites with h+k_0<=cb, at least cb different decorations have internal cycles of length at least cb/log(2b), missing both terminals; independently at least cb decorations have actual terminal maxima at least cb.

In our application b=b_x>H/3, h<=W, k_0<=1. Require H/3>b_0, W+1<=cH/3. In particular for any sequence H->infinity, W=o(H), these hold eventually for the unevaluated absolute c. This also covers W=0, unlike the division-by-W form of Pass 579's general volume bound. We may decrease c harmlessly and choose H sufficiently large. The function b/log(2b) is increasing for large b. Thus **each** of the at least k-1 genuine pendants has at least cH/3 selected decorations containing an actual cycle of length at least cH/[3 log(2H)] (real inequalities on integer counts and lengths). The cycles live strictly inside their decorations, hence in J, outside y, outside F_x and indeed outside the whole active subtree. By §3 they are mutually vertex-disjoint across the entire bank. Consequently, conditional on Mabel's written theorem,
~~~
     #private cycles of length >= cH/[3 log(2H)]
                     >= c(k-1)H/3;
     |V(J)|          >= c^2(k-1)H^2/[9 log(2H)].          (3)
~~~
Independently there are at least c(k-1)H/3 mutually private actual decorations with true terminal maximum >=cH/3. The cycle-rich and large-price decorations need not coincide.

The new point is the physical **inactive** location and the whole-pendant scale. We did not require a low count of unmarked degree-two vertices in J, a uniform bound on the number of nonexact blocks, or a lower bound on each local block spread. The single restoration receiver is genuinely the original y for every gate; it is not an introduced common label.

Several clean consequences:
* Any independently established upper bound P on the number of disjoint cycles of the specified length **off the active subtree** would give (k-1)H<=3P/c in this narrow regime. The lower packing bound in (3) can also be tested against a transversal for such long cycles.
* If all inactive branch interiors had circumference bounded by G_0, the same theorem would imply H=O(1+G_0 log(2G_0)) in the small relative spread regime. In the general reduction we must actually supply that circumference cap; a cap on the active chains alone does not suffice.
* A genuine upper bound |J|<=Lambda (k-1)H for fixed Lambda contradicts (3) for large H, at any relative spread tending to zero, even if the receiver-deleted low-site budget is large.

This is a transfer to a concrete long-cycle packing obstruction, not an unrestricted ceiling. In particular the inactive branches of J might themselves be very large. We have not yet bounded that escape or shown that every candidate enters this common-receiver narrow-bank branch.

## 5. Separate physical controls

[check_pass_580.js](check_pass_580.js) and [receipt](check_pass_580.txt) independently exercise the restoration construction on 350 synthetic block-star hosts: 1,822 actual pendant chains, 26,093 marked-for-service full gate stars, 12,973 direct y decorations, 12,893 inactive-component decorations, 227 actual old-defect exceptions and 51,572 distinct decorated interior sites. All full original internal star, real receiver, strict-order and global privacy checks passed, including at most one exception per host. These hosts may have dyadic cycles; the tests verify the structural transformation, not Mabel's delicate length theorem or the existence of an eligible minimal counterexample.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The physical restoration lemma is proved directly above; the cycle/volume inequalities rely on the named written decoration theorem. The next target is to connect this inactive long-cycle bank to a truly bounded packing or force genuine dyadic return through it. No unrestricted vertex ceiling, full proof, verified counterexample or new Lean closure.
