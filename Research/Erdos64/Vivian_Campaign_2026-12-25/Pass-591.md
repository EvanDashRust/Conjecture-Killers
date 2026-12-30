# Pass 591 — Boundary-base ledger for a sparse single deletion, and the high-hub alternatives

30 December 2026 UTC. Mabel has supplied two major written updates at [af55a632](https://github.com/EvanDashRust/Conjecture-Killers/tree/af55a632d8099d7d7581456ae10e8a21c2477543/Research/Erdos64/work/astra63): the [single-deletion exact-fan or active bare-component dichotomy](https://github.com/EvanDashRust/Conjecture-Killers/blob/af55a632d8099d7d7581456ae10e8a21c2477543/Research/Erdos64/work/astra63/one_deletion_fan.md), and the [one-spare parity descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/af55a632d8099d7d7581456ae10e8a21c2477543/Research/Erdos64/work/astra63/spare_parity_descent.md). The latter gives a genuinely linear chosen-parity count at bounded degree, including through each edge of a minimum, with the unbounded shared-mark degree left as a specific charge. These are written rather than fully formally verified results. This pass improves the denominator of the single-deletion count and makes the actual large-hub alternative quantitative. It also gives a per-parity charge for a collection of decorated returns without presuming ordinary-count sparsity.

## 1. Scope and new budget

Keep exactly the single-deletion opening, ordinary terminal pair, true longest physical path \(P\) of length \(m\), skeletal path \(L\), and whole ordinary length count \(k\) from Mabel's single-deletion theorem. In the ordinary body alone use the prescribed surviving ports whenever both survive; if a port was deleted use its permitted surviving pair. The extension with a true *ordinary* slot in place of the marker is as in that theorem; an arbitrary exterior network is not silently assumed ordinary here. Regard the chords of \(L\) and open logical components \(W\) off \(L\) in the deletion \(D\) as its records. Contact incidences are actual logical slots, not fictitious marker edges.

For a component \(W\) set
\[
 s_W=\#\{v\in V(W):v\text{ has an actual logical slot to }y
                           \text{ or to a site of }L\}.
\]
These are distinct **internal boundary bases**, not edge multiplicities, nor merely the number of different receiving labels on \(L\). Let \(s=\sum_W s_W\) over all off-rail components. They are vertex-disjoint, so
\[
        s\le n,\qquad
        s\le \deg_R(y)+\sum_{x\in L}\deg_R(x),
\]
where \(n=|V(R)|\). Indeed \(s\) is the size of a specific exposed neighborhood outside \(L\cup\{y\}\). It may be far smaller than both bounds.

Let \(q_y\) count actual incident \(y\) slots having a cycle of length at least \(c m\) strictly inside the slot, for the small absolute \(c\) in Mabel's theorem. Our quantitative refinement is
\[
                 \boxed{\quad m\le C(k+\sqrt{s\,k}+q_y).\quad}       \tag{1}
\]
All constants here are absolute, unevaluated, with the same written counting inputs. Mabel's §6 used \(n/T\) long active components at threshold \(T\); the new proof charges them to \(s/T\) instead. No estimate on the total physical volume of a slot is required.

## 2. Sparse proper menus consume actual boundary bases

For a record \(W\) write \(b_W\) for its maximum bare step count in a proper L-to-L passage, and \(a_W\) for the greatest summed nonbare slot maxima on such a passage, as in Mabel §3. These maxima need not occur simultaneously. Keep one distinct assigned contact \(x\) from each used record.

Discard the class \(a_W\ge b_W,\ a_W>0\), already charged at \(O(k)\) by the dense-menu proof in Mabel §3 using the fixed ratio one. In the remaining class a passage attaining \(b_W\) can be approached from \(x\) within \(W\) to a first hit at a logical site, then followed toward the side with at least \(b_W/2\) bare steps. If \(x\) is a tip of that passage, just use it. This gives a proper route to some **one actual destination** \(z\ne x\) of maximum price at least \(b_W/2\); its whole proper \(x,z\) menu has maximum at most \(2b_W\) since \(a_W<b_W\). For chords the bounded-price charge suffices. No merging of different destination labels is used here.

Consider the graph \(J\) consisting of the open physical expansion of \(W\) with its internal slots, plus **only** its full incident slots to \(x,z\) and these two labels. Remove every other contact slot, including those incident to the deleted \(y\), completely. Thus its \(x,z\) paths are exactly the proper \(x,z\) passages through \(W\), with all choices of the retained slots. It is connected and a genuine subgraph of the original graph. Its only new low sites outside \(x,z\) are at open logical bases in \(W\) of omitted contact slots, a subset of the \(s_W\) sites. Interior vertices of every retained slot keep their full incidences. This remains true if deleting one incident expanded slot loses two physical edges at its base: the ordinary count uses the number of low *sites*. There can also be at most two original deficient ports; hence the total low-site number in \(J\) is at most \(s_W+4\). There is no degree assumption at the selected terminals. Apply the [ordinary linear terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/af55a632d8099d7d7581456ae10e8a21c2477543/Research/Erdos64/work/astra63/linear_terminal_unbounded.md#1-statement), which gives
\[
                b_W/2\le p_{xz}\le C_0(k_{xz}+s_W+4).            \tag{2}
\]
Here \(k_{xz}\) is the proper menu count for the selected destination, not a menu to a folded terminal.

In particular, if \(b_W\) is above an absolute threshold and \(s_W<\eta b_W\) for a sufficiently small absolute \(\eta\), this one actual menu has at least \(c_0 b_W\) different prices and at least two. Since its maximum is at most \(2b_W\), the dense-menu hypothesis holds with an absolute density. Different records use disjoint open supports and distinct assigned sites. By Mabel §2, its ordinary dense-menu count charges this entire class at \(O(k)\) assigned records. The fixed endpoints and independently available variations are the ones just supplied in \(J\). No damage from another record has been folded or restored.

Thus once the large-nonbare-share class and the small-boundary-density class are charged, every remaining sufficiently large active record satisfies
\[
                               s_W\ge\eta b_W.                   \tag{3}
\]
This is a distinct-base requirement proportional to its actual long bare route, stronger than the mere diverging number of distinct labels in the asymptotic alternative.

## 3. Optimize the exposed neighborhood, not the volume

Take any integer \(T\) above an absolute constant. As in Mabel §3 the active records with \(b_W\le T\), after the fixed-ratio nonbare charge, cost \(O(Tk)\) feet: the prices are bounded by \(2T\), long hulls have a short change from an assigned foot, and short hulls admit the disjoint-hull selection. This includes bare chords. For the remaining uncharged \(b_W>T\) records, (3) implies there are at most \(s/(\eta T)\) of them. Their feet, including repeats between records, cost \(4\) times the number plus \(O(k)\) by the original private-tree assignment bound. It follows that the number of different active feet is at most
\[
                               C_1(Tk+s/T).                      \tag{4}
\]
Choose \(T=\max(T_0,\lceil\sqrt{s/k}\rceil)\). The resulting bound is \(O(k+\sqrt{s k})\), including \(s=0\) or \(s<k\).

Mabel's exact-case reassembly in §5 of the same note then finishes (1). Specifically if this bound on active feet, plus the \(O(k)\) marked sites of the traversed nonbare slots, is below the sufficiently small fixed damage rate times \(m\), keep the exact records and the original longest path with the stated marks. Every retained terminal path is exactly of length \(m\) by its broken-at-rail-visits triangle inequality and longestness. The missing unmarked bivalents have actual private incidences to \(y\) as in the exact-case proof. The upgraded linear omission/narrow-decoration theorem then gives \(q_y\ge c_1m\). Otherwise \(k+\sqrt{s k}\) already pays \(m\). This does not require that the entire deleted graph have exact menu, nor that there are few cycles elsewhere in the actual body.

A useful explicit corollary takes \(\Delta_R\) to be the maximum degree of the simple completed skeleton. Since \(|L|\le m+1\) and each \(q_y\) slot is an actual incidence of \(y\),
\[
 s\le (m+2)\Delta_R,\qquad q_y\le\Delta_R.
\]
Using \(k\ge1\), absorb \(\sqrt{m\Delta_R k}\) by the elementary quadratic inequality in (1). This gives
\[
                              m\le C_2(1+\Delta_R)k              \tag{5}
\]
for ALL the specified internal single-deletion tests, with linear dependence on local logical degree, not on the maximum degree or volume inside the physical private slot expansions. More precisely \(s\) can retain the actual exposed neighborhood budget. This is compatible with, and separate from, Mabel's new one-spare *parity* theorem through edges of the minimum; (5) counts ordinary deletion prices.

## 4. Quantitative hubs when the long private cycles are absent

Suppose \(k=o(m)\) and \(q_y=o(m)\) along a sequence in this scope. Otherwise one of the original positive supplies is already large. The original exact-case argument implies at least a fixed positive fraction of \(m\) active feet, since a sufficiently small fixed fraction of marks would give \(q_y\gtrsim m\). Take \(T=\lfloor\theta m/k\rfloor\) with a sufficiently small absolute \(\theta>0\), so eventually \(T\) exceeds the fixed threshold. The bounded-bare-price class costs \(O(Tk)\) feet, which is at most a small fraction of the active feet by choice of \(\theta\). The two fixed-density charges of §2 cost \(O(k)=o(m)\). Hence there are \(\Omega(m)\) remaining components with distinct assigned feet and
\[
                         s_W\ge\eta b_W>\eta T\gtrsim m/k.
\]
Write \(\mathcal W\) for such a selected list, with at most \(m+1\) members by distinct assigned sites. Their boundary bases are disjoint, and
\[
                             \sum_{\mathcal W}s_W
                                      \gtrsim m^2/k.             \tag{6}
\]
Unlike a bare-path order bound this is a demand specifically for many real incidences at the boundary of the selected large components. Each of these many separate components has its own proportional boundary demand.

Use the common set \(Z\subseteq V(L)\) of size \(O(k)\) produced by Mabel §5 via disjoint five-contact groups. At most four actual \(L\) labels of any component lie outside \(Z\), irrespective of their degree. Set
\[
        H_0=Z\cup\{y\},\quad
        D_{\rm free}=\max_{x\in V(L)\setminus Z}\deg_R(x)
\]
(with maximum zero when empty). If \(s_{H_0}\) denotes the number of distinct open bases in the selected components having at least one actual slot to \(H_0\), then
\[
      \sum_{\mathcal W}s_W\le
                       s_{H_0}+4|\mathcal W|D_{\rm free}.
\]
Indeed every counted base outside the first set must touch some one of the at most four free labels in its component, whose degree bounds how many different such bases it can supply. By (6), either
\[
  D_{\rm free}\gtrsim m/k,\qquad\text{or}\qquad
  s_{H_0}\gtrsim m^2/k.                                          \tag{7}
\]
In the latter case \(\sum_{v\in H_0}\deg_R(v)\ge s_{H_0}\), so one of these only \(O(k+1)\) common labels has degree at least \(\Omega(m^2/k^2)\). This is a more specific high-degree alternative than the divergence of the total rail-plus-receiver degree budget. It retains the physical distinction between bases (each counted once) and repeated labels. It does not say that all the selected components use the same individual receiver.

There is a further structural consequence in the last regime if the opening sits in the actual genuine minimum \(H\).

**Nonbare incidences.** If a positive fraction of \(s_{H_0}\) bases have an actual nonbare slot to \(H_0\), select one such slot per base. Different bases give distinct slots. We can get one actual cycle of length at least four in each selected slot, avoiding its chosen \(H_0\) anchor, so these cycles are mutually vertex-disjoint. To justify the avoidance, choose an actual ordinary raw child of that nonbare slot. If it does not contain the chosen anchor there is nothing to avoid. If it does, the anchor is one of its bivalent ports. The following elementary observation supplies the cycle.

> **One-port avoidance.** In a simple dyadic-free ordinary 2-connected raw body \(K\), each port \(a\) can be avoided by a cycle of length at least four. Denote the other bivalent port by \(b\). The connected graph \(K-a\) has all degrees at least two except possibly \(b\) (degree one if adjacent to \(a\)). If \(a,b\) are adjacent, at most one other site has degree two. A tree would have at least two leaves, and if all its nonbridge blocks were triangles, a leaf triangle block away from the sole possible leaf bridge would have two noncut degree-two sites, impossible. If \(a,b\) are not adjacent, \(K-a\) has minimum degree two and at most three degree-two sites. Two leaf triangle blocks would give at least four of them. The only single-block possibility without a cycle of length at least four is a single triangle; adding back \(a\) with two neighbors in that triangle produces a square. This too is impossible. The elementary block assertion used here is that a simple 2-connected graph on more than three sites contains a cycle of length at least four (take an ear from a triangle if necessary). Thus \(K-a\) contains the asserted cycle.

All selected slots have open interiors disjoint, their outside bases are distinct, and potential intersections at the chosen hub vertices have now been avoided; no other vertex of \(H_0\) is inside a selected slot. This gives \(\Omega(m^2/k)\) genuine disjoint cycles of length at least four in the nonbare-incidence regime. They need not be macroscopic or confined to the open y-slots counted by \(q_y\). We do not substitute the packing count for an upper bound.

**Bare incidences.** Otherwise a positive fraction of \(s_{H_0}\) bases have only bare incidences toward \(H_0\) and at least one such incidence. The hub–base edge is a physical edge of \(H\). Removing bases reached only from hubs of physical degree at most three costs \(O(k+1)\) sites. All the other bases are cubic physical vertices: two vertices of degree at least four of the genuine minimum cannot be adjacent by the elementary minimum edge deletion test, and all these interior sites have degree at least three. In particular their distinct logical degree is also cubic at nonports. There are \(\Omega(m^2/k)\) cubic bases reached by these bare edges if (7)'s hub-concentrated regime holds.

A base with two different bare neighbors in \(H_0\) uses an unordered pair of actual hub vertices; no second base can use that pair because it would make a physical square. So at most \(\binom{|H_0|}{2}=O(k^2)\) of the bare-only bases have two or more different hub neighbors. In the stronger sparse regime \(k^3=o(m^2)\), removing these and the low-degree-hub exceptions still leaves \(\Omega(m^2/k)\) cubic bases, each with exactly **one** actual hub incidence to \(H_0\), a physical bare edge. This is a regime for attacking repeated high-hub attachment without confusing logical adjacency through expanded slots with a physical square. For the more general \(k=o(m)\) no uniqueness of the bare incidence is asserted.

The alternatives are thus: many genuinely long private cycles in y slots, a free contact of high degree, or a much larger concentrated hub incidence budget, with a private nonbare-cycle or cubic-bare-base alternative in that budget. None supplies a universal bound on \(n\), \(m\), \(s\), or the number of physical vertices.

## 5. A chosen-parity upgrade for decorated record menus

The new parity counts of ordinary chains and [Pass 589's coverage lemma](Pass-589.md#1-interval-hull-coverage-without-simultaneous-routing) can be combined with the dense-menu proof without requiring the full ordinary count of the original observation to be small.

Let \(k_r\) count either prescribed parity in the original full pair menu. Take any family of different open records with **distinct assigned tips** on the actual reference path \(P\), each supplying one fixed proper skeletal route between its assigned tip and another. Assume that the full ordinary menu of this route contains at least two prices and has size at least a fixed fraction \(c_2\) of its own maximum, and that it contains a complete ordinary nonbare slot. Keep only \(P\) and these chosen route expansions, including their full private slots. Each selected ear meets \(P\) only at its two tips; different records' open supports are disjoint. Any path other than the reference path in this restricted graph traverses at least one such ear in full, and hence has a full ordinary nonbare body available for true substitution. Its entire covered length class is charged by Pass 589. Thus the unrestricted length count of the **restricted** graph is at most \(C k_r+1\). The longestness of the original \(P\) is inherited. Apply the [dense rails ear estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/af55a632d8099d7d7581456ae10e8a21c2477543/Research/Erdos64/work/astra63/dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) with weights one, disjoint-support price menus, and the unit pair available from the selected nonbare slot. It only requires these genuine path menus, not complete degrees of the restricted graph. Therefore the number of selected records is
\[
                               O_{c_2}(k_r+1).                  \tag{8}
\]

In particular for any fixed \(\eta>0\), records with \(a_W>0\) and \(a_W\ge\eta b_W\) cost only \(O_\eta(k_r+1)\) **distinct assigned representatives**: take the first-hit half route carrying at least \(a_W/2\) of nonbare maxima, as in Mabel §3, with its whole real route expansions and price set. It is dense in its maximum (bounded above by \(a_W+b_W\)) by ordinary linear counting or the new parity count on each traversed nonbare slot and independent addition. The entire route has an ordinary nonbare transit. Equation (8) applies.

This parity version charges records, not all their feet: the original \(4h+O(k)\) assignment bound on total feet uses the unrestricted ordinary count \(k\), which can be much larger than \(k_r\). Nor do we assert that a long proper route with only bare edges automatically has both parities. Thus the chosen-parity escape isolated in Passes 589–590 must rely either on the bare-price regime, genuinely many feet of a few records, or very nonbare-light return components; a collection of independent dense decorated return routes cannot create it.

For a simple further compatibility test, take pairwise disjoint closed substitution windows along an actual reference path, with whole price menus \(A_j\) for the windows. Require their open supports and those of any correction ears to be mutually disjoint off the reference path, with each indicated substitution genuinely independent. If there is any other genuine decorated ear with a unit pair and closed span disjoint from some of those windows, fix that ear as the parity correction. The independent translations for those windows then give \(\sum(|A_j|-1)\le2k_r-1\). With two such decorated correction ears having disjoint closed spans, every window failing to be disjoint from both must span the gap between them; pairwise disjoint windows contain at most one such window. All other windows can be charged using one correction or the other in two separate families. This leaves at most a single bridging window uncharged; it does not combine overlapping interventions on one path. It is an elementary route-specific test for the remaining long bare switches and does not require a full parity count for a multiply damaged block.

## 6. Controls and next obstacle

[Independent boundary controls](CheckBoundaryBases591.js) sampled 500 synthetic expanded skeletons, 1,823 components, 11,978 two-label restrictions, and checked 40,296 actual newly low physical sites against the distinct exposed-base ledger; the selected-slot support test used 6,368 picks. They also checked the common five-contact grouping and actual incidence inequality. [One-port cycle controls](CheckOnePortCycle591.js) exhaustively enumerated graphs on four to seven sites satisfying the two port degrees, remaining degree and connectivity hypotheses, 12,587 graphs before square exclusion. The only port removal without a four-or-longer cycle was the four-site diamond (two choices of removed port), which has a square. There were no square-free eligible graphs at these tiny orders; the general one-port assertion uses the block proof above, not that empty part of the census. The synthetic expanded graphs need not be dyadic-free. No new graph-theoretic asymptotic input is certified by these finite controls.

The most constrained open case of this pass is a sparse bare observation with order much larger than its path, whose large components require dense contact to the receiver or to a small common set of high-degree rail labels. It is now a quantitative requirement on *distinct bases*, not a free large-volume term. The cubic single-hub and private nonbare-cycle regimes suggest separate physical transfer tests. The bare budget from Pass 590 may still be macroscopic; the unconditional ceiling is open.
