# Pass 458 — The hub deficit forces deep cubic arms with private spare branches

29 December 2026 UTC. **Written strengthening of Pass 457's local hub cut.** A linear deficit cannot be paid by the crowded rail itself, nor even by cubic hub neighbors one step off it. We force cubic sites deeper off the rail and prove actual linear linkage to them, with a private extra edge at the end of each arm. In the high-spectrum range below, Mabel's bounded-target interval makes the needed cut available with only a small boundary-strip loss. We also spell out why her shortening argument can retain the exact last edges at these cubic sites.

Credit: the independent follow-up audit suggested the direct-spoke distance-two count and the first off-rail cubic deficit. We use Mabel's [fixed-power projection and two-image counting](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/two_direction.md) to include the shallow cubic neighbors in the same image budget, then use the deficit a second time after a separating cut. This is not a proof that every gap is impossible.

## 1. Setup, and the fixed-power projection used here

Use G, P, p, m, g, \(\sigma=p-m\), N, original bivalent count z as in [Pass 457](Pass-457.md). Fix a proper literal rail interval I of length \(\ell<g\) and L=\(\ell+1\) vertices (L≥2). Let R be a connected induced proper subgraph containing I, with no other P vertices. Suppose all sites of R outside a marked set Q can have lost incidences only to a set Y of omitted exterior P vertices. Write q=|Q| and h=|Y|. In particular the restored-separator hull of Pass 457 §4 has this property. It is permitted to have arbitrary degrees, arbitrary repeated incidences at Y, and marked sites within I. The local actual deficit satisfies
\[
                         k_R\ge \tfrac23(L-\sigma).                 \tag{1}
\]
This is Pass 457's one-region bound: its minimum through I is the actual literal length and its maximum can exceed it by at most \(\sigma\).

For clarity, the projection used below is as follows. A private family of actual paths between distinct labels of a set of size h, with internal vertices off the label set and all mutually disjoint, all of one power-of-two price \(d\ge2\), has at most \(2h\) members. Project to its label graph. Parallel pairs lift to a cycle of length \(2d\), so the projection is simple. A minimum-degree-three subgraph would have order below N, because at least one internal path vertex is omitted, and so has a dyadic cycle by the strict one-defect minimum comparison. This lifts to an actual dyadic cycle by multiplication by d. Thus the projection is 2-degenerate and has at most \(2h\) edges. The same count works with any enlarged actual label set of proper order. At a shared label a simple closed physical route of the tested dyadic price is already forbidden; no projected loop is allowed.

In particular at most \(2h\) physical vertices of G outside Y have two or more different neighbors in Y: choose one length-two opening through each. We charge all such multiple-incidence sites at cost at most two per site in \(k_R\), since R is connected and has at least two sites. All original bivalents together cost at most \(2z\), even after a lost incidence. Marks cost at most \(3q\). An unmarked original degree at least four site seeing exactly one omitted hub has no new positive deficit. An unmarked original cubic site seeing exactly one omitted hub can contribute at most one.

Let C be the unmarked original cubic sites in R with exactly one Y neighbor and **neither of the other two neighbors on I**, also themselves outside I. Call these deep sites. Their other two neighbors are actual sites of R outside I, by the full-star premise. The following estimate forces them in quantity.

## 2. Direct and shallow offers share one half-density budget

Consider one direct offer of price 1 at each I position seeing Y. For each unmarked original cubic site outside I with exactly one neighbor in Y and with at least one neighbor in I, choose one of those I neighbors and give an offer of price 2 to its actual hub through the cubic site. These latter offers have distinct private interior vertices and no other rail visits. We count offers, not the number of possible incidences at a rail site.

If a chosen rail base has at least two price-2 offers, select two. Their union gives a real length-four opening between two different hubs, since a common hub would give a square. The choices at different bases are disjoint off Y, because the cubic site assigned each offer to only one base. Hence at most \(2h\) rail sites are multiply assigned. All price-2 offers at those sites then give private length-two paths with labels in Y and the set of multiply assigned bases, so there are at most \(2(h+2h)=6h\) of them. Discard them. At each remaining base there is at most one offer of each price, hence at most two in total.

For an offer at coordinate i and price \(e\in\{1,2\}\), count the two distinct images
\[
                              i+e,\quad i-e+8 .
\]
Any coincidence of images of two different offers yields a true power opening. For a same-sign coincidence use the two offers joined along the rail; its length is \(2\max(e,e')\) (2 or 4). For opposite signs its length is 8. At a common hub a forbidden real cycle results, except that a putative length-two closed route of two identical direct edges is excluded by the distinct-offer rule. In every other case the hubs are distinct. The private price-2 interiors miss the whole rail, so there is no false path concatenation.

For each collision mark its closed rail span. Choose a maximum vertex-disjoint family of such spans. The offers used by two disjoint spans are distinct because each offer has just one assigned base, and their private interiors are disjoint. There can be at most \(2h\) spans at each price 2, 4 or 8, hence at most \(6h\) in the family. Intervals on one line have a hitting set of sites of cardinality equal to their packing number (greedy right endpoints). Delete the offers based on such a hitting set, at most \(12h\) offers. No collision remains within one residual contiguous rail segment. In a segment of t sites the two images range over at most \(t+8\) integers, so there are at most \((t+8)/2\) offers there. There are at most \(6h+1\) segments, with total sites ≤L. Restoring the discarded offers gives
\[
 \#\{\text{direct offers}\}+\#\{\text{shallow cubic offers}\}
                          \le L/2+42h+4 .                    \tag{2}
\]
This subsumes the isolated direct-spoke distance-two count (a direct-only family cannot asymptotically exceed one half of a rail), and prevents shallow cubic triangles from being counted as an entirely independent new source of deficit. No bound on their original hub degrees was used.

Combining (1), (2) and the multiple-incidence/marked/original-bivalent charges of Section 1 gives
\[
 k_R\le L/2+|C|+2z+3q+46h+4,\qquad
 |C|\ge L/6-2\sigma/3-2z-3q-46h-4 .                          \tag{3}
\]
In particular at a gap directly below the maximum path length, a sparse actual hub cut must have linearly many original cubic neighbors with **neither nonhub neighbor on the rail**. The statement still applies when \(\sigma<L/4\) by a linear margin, after accounting for q,h,z.

## 3. A private spare neighbor at each deep site

Among simple length-two paths in \(G-Y\) with distinct ends in C and with all three vertices in R, choose a maximal vertex-disjoint family. Such a wedge, plus the two ends' unique hub edges, is a true length-four opening or a forbidden square at a common hub. By projection there are at most \(2h\) wedges, so their union T has at most \(6h\) vertices and hits every wedge of this kind.

Clean C by dropping all its sites in T and every site adjacent to \(T\cup Q\). (There were no C sites in Q.) For the latter charge choose one such nonhub neighbor per site not in \(T\cup Q\), giving private length-two openings between Y and \(T\cup Q\); all open vertices are distinct outside the enlarged label set. The count is at most \(2(h+6h+q)\). Thus the clean set \(C^*\) loses at most \(20h+2q\) sites. Every site in \(C^*\) has exactly two nonhub neighbors, off the rail, outside \(T\cup Q\), within R. Across the entire clean set these neighbor slots are injective: a vertex adjacent to two of its distinct sites gives a wedge disjoint from T, contradiction. In particular \(C^*\) itself spans at most a matching, and each member has a distinct nonhub neighbor outside \(C^*\). We do not require a fixed choice of that neighbor yet.

This projection removes high-degree second-layer bottlenecks rather than charging their degrees. Many sites cannot be discarded merely for adjacency to a small set of bad centers: the length-two paths to those centers certify the bound.

## 4. Apply the deficit again, now to a connectivity cut

Let X be any vertex set in R separating I from \(C^*\), with cuts allowed at either end. Retain the union of components of \(R-X\) meeting \(I-X\), restore X, Q and all of I, and take the connected induced component \(R'\) containing I. Since \(C^*\) avoids Q, no \(C^*\) site survives outside X in \(R'\). Every vertex of \(R'\) outside \(Q\cup X\) still loses original incidences only to Y: within R all of its neighbors are either in its retained component or were restored from X. Any restored Q or X site may be charged as a mark. The physical rail and gap are unchanged, and \(R'\) has no P vertices outside I.

Apply (3) to \(R'\) with q replaced by at most \(q+|X|\). Its new deep sites outside the marks are a subset of the old set C minus \(C^*\): original degrees, Y neighbors, and actual adjacency to I are unchanged. There are at most \(20h+2q\) of those. It follows that
\[
 3|X|\ \ge\ L/6-2\sigma/3-2z-5q-66h-4.                      \tag{4}
\]
Thus Menger provides at least the positive part of the right side divided by three (rounded up) mutually vertex-disjoint actual I-to-\(C^*\) paths. Trim at their last I visit and first \(C^*\) visit. They stay in R and miss every exterior P site. Append the respective fixed edge from each cubic endpoint to its actual hub y in Y. This is a bank of proper P-ears, disjoint except at their possibly repeated last sites.

For any such family minimize total length for the same starts and cubic ends. At each end c, the predecessor uses one of its two nonhub neighbors. The other, v, is distinct from all other endpoints' spare neighbors by the wedge test; v is off P and not in Q or T. If it lay earlier on its own arm, use the edge vc to shorten that arm without disturbing any other arm, contrary to minimality. A spare may lie on another arm. Form the directed conflict graph with one arrow from each record to the other record whose arm contains its spare, if any. Outdegree ≤1, so the undirected graph is 2-degenerate and a largest of three independent color classes has at least one third of the records. In that subfamily the spare tips are all distinct and outside **every** selected arm, including its own. The physical resources are now an actual arm to a hub and a private extra branch at its cubic end. No disjointness is asserted from unselected arms.

The second use of the deficit is essential. A mere lower count of off-rail neighbors does not imply any linkage to I, and even a large matching among their incident edges would not establish it. Equation (4) establishes disjoint linkage without such an inference.

## 5. Actual cuts exist in Mabel's high-spectrum gap interval

Use Mabel's [four-jump interval](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/four_jump_interval.md), for a macrogap \(g\ge\delta p\), with \(z=o(p)\). There is an interval J of coordinate length \(\Theta_\delta(p)\) and a bounded set of actual P labels H outside it containing all short shortcut arrivals from J. Choose a nontrivial I inside J of length \(\Theta_\delta(p)\) and less than g. We cover the high-spectrum subcase \(\sigma<L/4-\gamma p\) for a fixed \(\gamma>0\), in particular \(\sigma=o(p)\).

Trim strips of \(\epsilon p\) sites at the two ends of I, rounding to integers, to obtain a central interval A; denote the two strips by \(B_0=I\setminus A\). Use [Mabel's distinct-target rank bound, section 2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/gap_rank.md#2-bounded-rank-when-the-targets-are-distinct). For this fixed margin the rank of proper P-ears from A to \(V(P)\setminus I\) with distinct ends and completely disjoint supports is bounded by a constant depending on the fixed parameters. Do not use this as a separator statement in the unmodified graph: an arbitrary path from A may leave P at a strip site.

Instead work in \(G-B_0\) and apply Menger between A and \(T_0=V(P)\setminus I\). A disjoint family trims at last A contact and first \(T_0\) contact to just the proper P-ears of the bounded-rank assertion. Thus there is a separating set Z of bounded size in this graph. Take the union of components of \(G-B_0-Z\) meeting \(A-Z\), restore I and \(Z\setminus T_0\), then retain the connected induced component R of I. There are no \(T_0\) vertices in it. All sites outside \(Q=B_0\cup(Z\setminus T_0)\) lose incidences only to \(Y=Z\cap T_0\): all strip vertices were restored, as were all nonexterior separator vertices. Here h=O(1), q≤\(2\epsilon p+O(1)\). Since the margin \(L/6-2\sigma/3\) is at least \(2\gamma p/3\), choose the fixed trim \(\epsilon\) small enough that (4) retains a positive linear bound. This makes the physical cut required in Sections 1–4 available; we have not mistaken the bounded shortcut-target set H for a pre-existing separator.

Consequently this high-spectrum macrogap regime supplies \(\Omega(p)\) private genuine hub arms whose endpoint is original cubic and deep off the rail, with a further private tip. The hubs to which they lead are in a bounded actual set Y.

## 6. Retaining the cubic endpoint in the short-arm reduction

In the setting of Section 5 one can in addition take the arms to have length \(o(p)\) uniformly, without losing the deep endpoints. Here are the details of using [Mabel's shortening argument, section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/gap_rank.md#3-simultaneously-shortening-the-arms) with prescribed last **edges** instead of merely prescribed last hubs.

Discard starts within a smaller fixed positive fraction of p of the ends of I, leaving a linear family. Its distinct-target rank to the exterior of I remains bounded by the same argument. In the component of \(G-(P-I)\) containing I, use the private arms ending in cubic sites c, retaining the exact last edges cy and the same starts. Minimize total length among families with these fixed starts and edges. The prefix-geodesicity input of the marked-prefix cut is unchanged: shortening a prefix under avoidance of the other arms and other I sites, then concatenating its old suffix and erasing loops, still ends at c and uses cy. The first foreign rail pairing and third-path test in the marked-prefix proof only use these private old rails and their suffixes to their old exterior labels. They do not require an exchange of the end-edge assignments.

Take the bounded transversal of the depth marks just as in that proof. After dropping the finitely many hit arms and the o(p) hanging components carrying original bivalents, each surviving long suffix lies in its private hanging component, with the prescribed last edge still on that suffix. The matching bound on its component-to-exterior-label incidence is also unchanged: this bound uses *hypothetical* paths to arbitrary labels to count their distinct possible ends, not replacements being installed on the fixed arm family. Fold the bounded exterior label set for each remaining component. The same projection discards only O(log p) unsuccessful folds. At a successful fold the merger has at most two incidences, by the same one-defect comparison. Retain specifically the original edge cy to the merger and discard its other possible incidence. Connectivity from the joint to c is preserved inside the component. There are still at most three deficient sites (joint, merged label, and at most one endpoint of the discarded edge). Every passage to the merger extends the old short prefix to a genuine P-ear, so its price is at most p.

Therefore the signed connected estimate and the last same-target interval comparison in Mabel's proof apply with no change to their prices or losses. For every fixed \(\alpha>0\), all but o(p) of the arms can simultaneously be made shorter than \(\alpha p\) using their old cy edges: a remaining long minimum supplies a linearly positive interval excess, and two such private intervals with the same actual last hub and sufficiently close starts close with the rail segment to a dyadic. Only boundedly many such long arms per hub survive. Diagonalize \(\alpha\) down slowly. The exact end-edge restriction only strengthens prefix optimality's allowed avoidance condition; it does not enter the marked path or signed comparisons.

Finally shorten an individual arm if its spare neighbor lies earlier on it, and apply the conflict thinning of Section 4 to this new family. This preserves sublinear length. The original clean sites still have their original two distinct nonhub neighbors, both off all of P, regardless of the changed approach paths. After thinning we have \(\Omega(p)\) physical short arms to boundedly many hubs, with exact deep cubic ends and pairwise distinct spare tips outside all selected arms. Because starts are in J, these short arms necessarily land at Mabel's bounded shortcut targets H as well. We have not shown that the spare tips can be reconnected into cycles with independently variable lengths; that is the next required routing step.

## Scope and controls

The high-spectrum restriction is real: the bound in (3) becomes vacuous at \(\sigma\ge L/4\) even with negligible marks. No quantitative lower gap density for the general case or absolute vertex ceiling is proved here. The finite argument and the extension of the pinned shortening proof are written, not Lean-checked.

[Controls](Pass-458-controls.js) construct the literal image-collision power openings, interval stabbing and duplicate-base budgets; test private wedge cleanup, restored connectivity cuts, physical arms and the spare-tip conflict thinning. [Receipt](Pass-458-controls.txt). These synthetic tests do not certify the one-defect comparison hypotheses or asymptotic inputs.
