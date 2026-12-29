# Private bounded-power returns cannot cover an entire reserved cycle

29 December 2026 UTC. This extends [the bounded-multiplicity argument](repeated_power_tips.md) by allowing arbitrary incidence multiplicities. The proof uses its order test and three-rung caps, plus a saturation argument at the high sites. All powers used as actual path lengths include one and two.

## Statement

Take the near-reserve cycles C of [the reservation theorem](cycle_reserve.md), with \(m=|E(C)|\to\infty\) comparable to the ambient circumference. Consider a family of proper C-ears of lengths powers of two at most K, where K is fixed. The ears may be chords. Assume their open interiors are pairwise disjoint and no edge is reused. **Their tips need not be distinct.** There is a fixed \(\delta_K>0\) such that at least \(\delta_K m\) sites on C are not tips.

We prove this by contradiction with \(o(m)\) uncovered sites. Use only one price per ear. A support permitting different prices is represented by one actual choice, and the degree hypothesis is that of the original reservation theorem, not an assumption about the resulting selected union.

## 1. A common exterior vertex in the limit

Choose an inclusion-minimal family still covering all the covered sites. Each ear then has a tip of incidence one in this family. On the sites of C the selected pairs form disjoint stars and single edges and there are at most m of them. Let the local size of a covered site be the largest incidence at either end of any of its selected pairs. Every site of a given star has the same local size, the incidence at the center. Pass to limiting frequencies of every finite local size. Choose a cutoff tending to infinity sufficiently slowly so that, among sites kept at or below the cutoff, the fraction of sites of size above R tends to zero as R tends to infinity, uniformly at growing m. For instance the proportion kept can be made to converge to the sum of the finite limiting frequencies.

Put all centers above the cutoff in a set Z. It has size \(o(m)\). Mark each of their leaves with the price of its arm to its center. Keep the other stars as low links. All but \(o(m)\) sites are now either marked or incident to low links. These two types are disjoint. Low-link incidences at a typical site are tight by the cutoff choice.

At a uniform origin on C, the first rail X in the limit is an oriented integer line. All fixed finite windows of X avoid Z and the uncovered sites in probability. Identify the arm ends in Z as one formal exterior site z. No fixed dyadic cycle on a bounded window with z can occur with positive limiting probability. Otherwise, in the finite graphs, take a linear number of disjoint copies of that window, using just the bounded arms and the indicated cycle edges. Each occurrence gives a genuine forbidden cycle if the two labels coincide, or a power path between actual Z sites otherwise. The open interiors of these paths are disjoint and miss Z. At a fixed power they project to at most \(2|Z|\) pairs by [fixed-price projection](two_direction.md#two-local-comparisons). Thus the limit on X with z has no dyadic. In particular X cannot consist entirely of marks, by the [two-image bound](power_columns.md#counting-with-both-ends-of-a-distance-interval) on a long finite interval with bounded arm costs.

To describe the second rail we give the tightness details. At any fixed positive offset j, the two partner positions of any two low links at sites \(i,i+j\) have tight separation, at a uniform site i, on occurrences with both sites having low links. Indeed one may restrict to a sufficiently large fixed local size bound to capture all but an arbitrarily small fraction of such sites and their j-translates. Apply the argument for [adjacent images](power_matching_gap.md#1-adjacent-images-are-tight), with the [bounded multiplicity adjustment](repeated_power_tips.md#the-local-relation) on that fixed list. The two centers can be j steps apart. Keep them in one bin after discarding boundary strips of width j, still at arbitrarily small cost for a large fixed bin width. The consecutive center windows have a connector of length j, and their opposite connector would again have diverging length. No assumption that the j intermediate sites are unmarked is needed. Nor does this argument require the low links to cover almost all sites.

Almost surely there are infinitely many low sites in both directions along X. The type law is stationary and has no all-marked realization by the preceding test, and an extreme occurrence in either direction has probability zero. The tightness statement therefore holds also for multiple choices at one low site by comparison with another low site at bounded displacement chosen with arbitrarily high probability.

Take as second origin the indicated partner of the nearest low site on X, using fixed tie-breaking in the finite cycles. If the nearest site is within R and its local size at most R, any given position can be selected as the second origin by at most \((2R+1)R\) first origins. These two conditions lose arbitrarily little probability by increasing R. Thus the same typical-window properties hold at the second origin, and, at any fixed offset from it, the positions of all low-link partners are tight about the first origin. The two origins have diverging separation by the bounded-span test for low links.

Pass to a joint diagonal limit as in [the matching argument](power_matching_gap.md#2-the-limiting-permutation). It consists of X and a second integer line Y, their low-link relation, and the marks carrying private arms to z. Every unmarked site on either line is incident to one or more low links to the opposite line, each position has finite degree and the incidences are consistent in both directions. This follows from the tightness just proved by taking successively larger fixed windows. The law is stationary under shifting the X origin and recentering Y by the indicated rule. For each finite shift the recentering depends only on finite data almost surely, so stationarity passes from the uniform root by first bounding those data. In particular we may use the pointwise ergodic theorem. Almost surely every realized finite pattern with an indicated offset from the X origin recurs with positive frequency, also when shifting by any fixed integer step. Indeed the event that its conditional frequency under the step is zero has zero intersection with that pattern event. There are only countably many fixed finite patterns and steps.

The resulting decorated graph has no dyadic, also on patterns using both lines and z. A positive-frequency finite witness gives linearly many finite occurrences with both the distance to the chosen low site and its local size bounded. Each site then belongs to boundedly many of the two-window supports by the projection count for the second origin, and all windows can be taken to miss Z. Thin to linearly many disjoint windows. The original open interiors are private. The power projection at z or a direct cycle then gives the contradiction as before. Similarly a nonconstant total change for the same through pairing of two finite rail intervals, using just rungs and the two rails, is impossible by the reservation theorem. We impose no price test on a repeated visit to z.

Fix a realization satisfying these conclusions. The [orientation argument](repeated_power_tips.md#inversion-triples-with-possible-extra-incidences) applies without change. The two copies for that argument can be chosen with bounded parameters, including the local degrees of their second origins, and disjoint in both coordinates. Orient Y so that every strict inversion \((i,y,a),(j,w,b)\) with \(i<j,\ y>w\) satisfies
\[
                            j-i+y-w=a+b .                      \tag{1}
\]
All strict inversions have coordinate spread at most \(2K\) on either axis. The orientation choice uses a shift-invariant condition, so recurrence in this orientation holds as before. If there are no marks on either line, the [repeated-tip proof](repeated_power_tips.md) on these complete lines gives the contradiction. In detail its two-image count has bounded errors at fixed K and hence only boundedly many excess incidences on any interval of either line. Recurrence rules out even one excess, and the [matching proof](power_matching_gap.md) applies. We may therefore assume there is an arm to z on at least one line.

## 2. The congruence of all rung turns

Use a change on X to mean a finite replacement of one X interval by a simple path of different length on the two rails and their rungs, missing the rest of X and **not** using z. Gains count new length minus old. Let h be the positive gcd of all such gains.
 For any two rungs with strictly increasing coordinates the turn through their Y interval has gain
\[
                          a+b+w-y-(j-i).
\]
Any given rung lies in the middle of an increasing triple by recurrence and (1), since distant copies at the same price cannot be inverted or indefinitely repeat a tip. The gains on the two adjacent pairs minus the gain on the outer pair equal twice the middle price. Thus nonzero gains exist, h divides twice every rung price, and h is a power of two. Comparing via a far common rung gives one constant s such that
\[
                 y-i+a\equiv s\pmod h\qquad
                      \text{for every rung }(i,y,a).            \tag{2}
\]

Every marked site has a coordinate t, its X position or its Y position **minus s**, and an actual arm price q. We claim the two residue sets
\[
                 \{t-q\bmod h\},\qquad \{t+q\bmod h\}           \tag{3}
\]
are disjoint, taking all marks on both lines in each set.

Here is the full recurrence test. For a left endpoint use the arm from z to a marked position. If on Y, follow Y to a rung strictly farther right and cross to X. Write f for the resulting X site. The price of this approach minus f is \(q-t\bmod h\) by (2). For a right endpoint on Y take a rung from X strictly to its left in Y coordinates, then travel to the mark and z. If f is its X site the cost plus f is \(q+t\bmod h\), since \(2a=0\bmod h\). Directly marked X sites give the same two formulas with no rung. Each construction is finite and remains available at every recurrence of its pattern. Under shifts of X by multiples of h, the same Y patterns move by multiples of h as well, by (2) at a fixed rung of the pattern. This also holds when using a pattern based at a Y mark, by including a nearby fixed rung.

Choose a finite list of changes witnessing the gcd. In an interval of X from \(P/4\) to \(P/2\) for large powers P, there are linearly many disjoint copies of each, with all choices independent. For detail, take the recurring patterns large enough to include the used portions of both rails, and specify the finite degree at an indicated Y coordinate of a rung used by the change. Distinct X translates of that occurrence can share this Y coordinate only up to that degree. Thus each site of either line belongs to boundedly many of the possible fixed-size pattern supports. Counts in any fixed fractional interval follow by subtracting prefix counts. Greedily choosing a sufficiently small positive density for each of the finitely many types therefore suffices. On these copies all changes in one direction of sizes \(h k\) for \(O(1)\le k\le \gamma P\) can be obtained with some \(\gamma>0\). For instance divide by h, fix a nonnegative representation of every residue modulo the absolute value of a chosen nonzero move, then pad with copies of that move. Nonnegative representatives exist since the residues generate a finite group. This also works for either choice of sign when both occur.

If (3) failed, use the colliding marks as left and right endpoint patterns, respectively. Choose copies of them at X positions within \(\delta P/8\) of zero and \((1-\sigma\delta)P\), respectively, where \(\sigma\) is the available gain sign, and \(\delta>0\) is sufficiently small and fixed. Use h-step recurrence at each pattern. The two end patterns and the middle copies are separated on Y as well. Indeed between their X coordinate ranges one may take linearly many further copies of a fixed rung pattern with a fixed finite degree at its Y end. They give linearly many distinct Y positions. By (1) such intermediate positions must lie between the two outer groups' rung positions, apart from fixed boundary widths. Thus even the finitely extended end patterns cannot meet the middle pieces or each other off z.

The initial cycle along X between the two endpoint approaches has cost zero modulo h and differs from \((1-\sigma\delta)P\) by at most \(\delta P/4+O(1)\). The middle changes reach P itself for \(\delta\) sufficiently small. This is a genuine finite dyadic in the decorated graph, a contradiction. This proves (3).

In particular \(h\nmid 2q\) for every mark. Write \(h=2H\), now using H for this **half modulus** only. Then \(H\ge2\), every mark price is at most \(H/2\), and every rung price is a multiple of H.

## 3. The scaled packets

On either rail a run without rungs has fewer than \(2H-1\) sites. Indeed such a run of that size would give \(n=2H-1\) consecutive marks. By [the two-image count](power_columns.md#counting-with-both-ends-of-a-distance-interval) at \(K=H/2\), if r of the prices equal this largest permitted price,
\[
                       2n-r\le n+H-2,\qquad r\ge H+1 .
\]
No two of the r sites can have separation H, since they close to \(2H\). This permits at most H sites in the run.

For an inversion (1), the X return via the Y segment has gain \(2(y-w)\), so the two coordinate differences are positive multiples of H. Every intermediate rung-bearing X site must go strictly above y or strictly below w by [the shared-tip test](repeated_power_tips.md#inversion-triples-with-possible-extra-incidences), including its exclusion of a decreasing triple. Thus its X separation from i is a multiple of H, by an inversion with one end. Every intermediate multiple is occupied, since otherwise a run of \(2H-1\) sites would lack rungs. As in the same proof there can be at most one intermediate rung-bearing site going above and one below, by the interior swap argument and a far recurrence. All these assertions hold on Y also.

Consequently in units H the adjacent-descent and separation proofs for [inversion triples](repeated_power_tips.md#inversion-triples-with-possible-extra-incidences) apply on the rung-bearing sites. More explicitly, any inversion between consecutive occupied X sites has X gap H and Y gap \(2H\) by (1) and the bound of three units on either gap. The middle Y position at spacing H is occupied, with its X partner at the preceding or following occupied X site, by the reflected adjacent rule. The same square calculations now use \(4H\)-cycles. Every contact strictly inverting with any member of a triple lies in the same H lattice on both axes and is subject to the same separation check. Contacts inverting with none lie southwest or northeast, because the extreme rung pairs invert. For any inversion one can follow successive occupied X sites between its tips and find an adjacent descent. This groups the rungs into the same ordered singletons or 231 and 312 triples, all triple spans and prices scaled by H.

Use the effective packet coordinate F and costs c of [the three-image calculation](repeated_power_tips.md#three-images-of-each-sign-per-triple), again scaled at triples. Thus a singleton has \(F=x+y,c=a\) and a triple starting at \(x,y\) has
\[
                         F=x+y+2H,\qquad c\in\{H,3H,5H\}.
\]
The three effective costs together count its three rungs. For any large power S, the images \(F+c,F-c+S\) are all distinct, with the same collision proof. Indeed the effective costs \(3H,5H\) complement each other to \(8H\). By (2) both images of a rung at X position x have residue
\[
                             2x+s\pmod{2H}.                     \tag{4}
\]
For a triple the three actual X positions have the same residue modulo H, and \(y-x+H\equiv s\pmod{2H}\) at the initial corner. This verifies (4) for all three effective costs.

## 4. Equality at every scale

On an interval of n X positions count its incident rungs with multiplicity, giving e, and let l be the length in sites of their Y hull. Use n large and constants depending on K. The [power placement bound](power_columns.md#counting-with-both-ends-of-a-distance-interval) on arms to z allows at most half plus \(O(1)\) marks on either interval. Every site not marked is incident with a rung. Every such Y site farther than \(3H\) from either hull end must have its incident X sites in the chosen X interval by the inversion bound. Thus
\[
          e\ge n/2-O(1),\qquad e\ge l/2-O(1).
\]
The two images per rung are contained in an integer interval of length \(n+l+O(1)\), with at most two partial triples excluded at the X boundaries. By (4) all images have **one parity**. Hence
\[
                    2e\le(n+l)/2+O(1).
\]
It follows that \(l=n+O(1)\) and \(e=n/2+O(1)\). The count on X shows that all intervals have only \(O(1)\) excess rung incidences at repeated sites. Interchanging X and Y gives the same conclusion on the other axis. A repeated tip would recur arbitrarily often and is therefore impossible. A finite Y-neighborhood property also recurs by including it in a finite X-rooted pattern with a low rung. The first-rail recurrences of that pattern give unboundedly many different Y copies by finite degrees. We have proved every site on either axis is either marked or the tip of exactly one rung, and each type occurs \(n/2+O(1)\) times in every interval of n consecutive sites.

For one fixed residue modulo H on X, the corresponding images have by (4) a single residue modulo \(2H\). Thus the number of rungs at that residue is at most \(n/(2H)+O(1)\). Summing the bounds shows equality up to \(O(1)\) for each residue. The same holds in reverse. In particular the number of marks at each residue modulo H is also \(n/(2H)+O(1)\).

## 5. The residue colors recover the actual marked sites

On each axis separately use the two integer placements \(t-q\) and \(t+q\) of a marked position t, using the Y offset from (3). Each list has distinct integers by the ordinary same-sign test, and (3) separates the lists even modulo \(2H\). With \(n/2+O(1)\) marks in every interval and bounded costs, only boundedly many integers can be missing from the union. Any missing integer would be seen by a finite neighborhood, hence would recur infinitely often. Thus they partition the integers. Their colors, called left and right, are periodic modulo \(2H\), with the **same coloring** on both axes by (3).

The prices and the marked positions are determined by these colors. Process the powers \(Q=H/2,H/4,\ldots,1\) in decreasing order. At each stage take every still unpaired left image u and right image \(u+2Q\) and pair them. Indeed the actual prices r and b of the two images are at most Q, by induction. The corresponding positions are \(u+r\le u+2Q-b\). Strict inequality gives a cycle through z of length \(2Q\), forbidden when \(Q\ge2\) and automatically impossible at one. Thus they are precisely the two images of a single mark at \(u+Q\) of price Q. Conversely all price-Q marks have such a pair. Remove these pairs and continue. This establishes exact recovery.

It follows that both mark patterns are periodic modulo \(2H\) and identical after the coordinate shift. Since each residue modulo H is half occupied by marks, exactly one of its two lifts modulo \(2H\) is marked. Hence, for a rung with tips \(x,y\), both x and \(y-s\) are unmarked and congruent modulo H by (2). They must be congruent also modulo \(2H\). Thus **every rung price is divisible by \(2H\)**. This rules out the triple packets, one price of which would be H.

All rungs are now monotone and use distinct tips. On any one unmarked residue modulo \(2H\) they give an increasing bijection between the corresponding equally spaced progressions on X and Y. Their costs divided by \(2H\) are bounded powers. Joining any two of these rungs by the rail gaps, dividing the resulting cycle length by \(2H\), gives precisely the impossible [spacing-two system](nonbare_path.md#an-elementary-spacing-bound-including-cost-two). This proves the theorem.

This result concerns a family with genuinely private open interiors. A large component with many feet on the cycle need not supply such a family, and a finite price bound on an arbitrary selection is not an assumption of the ambient degree test.

## Extension to unbounded prices with a mean bound

In fact any sequence of these families covering all but \(o(m)\) sites has **diverging total price divided by m**, even with arbitrary tip multiplicities. Here are the changes in the proof. Assume to the contrary that the ratio is bounded on a subsequence, and select the minimal cover as before. The price sum cannot increase. At a uniform first site the limiting expected sum of all incident selected prices is finite by bounded truncation and passage to the limit. In the initial adjacency argument keep only bounded prices and bounded low sizes before testing any proposed positive failure fraction. This loses arbitrarily little by taking the fixed bounds large. In particular the finite-price local limit exists as before. The all-marked case is impossible even without an initial global price cutoff: on any realization the two-image bound limits the frequency of marks below each fixed power to at most half. By the ergodic theorem applied to their indicators, the conditional frequencies increase to one on the invariant event of a fully marked rail. This event therefore has probability zero.

In the no-mark case, the same two-image count with the omitted high-price term as in [the repeated-tip proof](repeated_power_tips.md#three-images-of-each-sign-per-triple) excludes excess incidences. The [matching ruler proof](tight_power_matching.md) then contradicts finite mean. For completeness, the almost-sure estimate justifying this and the remaining case is that, writing \(u_n(K)\) for the number of incident rungs above K in the first n nonnegative X sites,
\[
                    \lim_{K\to\infty}\lim_{n\to\infty}
                               u_n(K)/n=0 .
\]
It follows by the ergodic theorem and conditional dominated convergence from integrability of the degree at the first site. We can take both orientations of X in this calculation. No estimate in expectation at the second origin is needed.

The recurrence calculations require no bound on the prices outside the finitely many patterns being used. In Section 2, an inversion among rungs in specified copies is ruled out at sufficiently large X separation by the **sum of their two fixed prices**. This also gives the Y separation of the selected end and interior patterns by using intermediate copies at one fixed price. The congruence therefore still holds, and now bounds the mark prices by \(H/2\). This H is finite in each realization. The ensuing scaled inversion bound of three H units requires no additional global price cap.

Use the image argument at fixed \(K\ge5H\) on complete packets, omitting singletons priced above K. The upper bound in Section 4 becomes \(2e\le(n+l)/2+2u_n(K)+O(K)\). First let n tend to infinity and then K to infinity; the lower estimates are unchanged. Thus \(l=n+o(n)\), \(e=n/2+o(n)\) and the excess counts on both axes are \(o(n)\) on these intervals. This forces zero excess everywhere by positive-frequency recurrence. For Y, any finite exceptional pattern can be repeated at positive density from X, within the corresponding Y hull apart from fixed end margins, by including a reference rung of specified price and finite Y-end degree. Thus different Y copies also number linearly many. The same reasoning eliminates any missing images in Section 5. Likewise for the residue estimate, first use the cutoff and then let it increase. The resulting densities are again exact in the limit, giving the same periodic recovery.

At the end, on any chosen unmarked residue the prices divided by \(2H\) form a stationary spacing-two system. To see this condition first on the invariant H value and on the X mark pattern with its phase, using shifts of X by \(2H\) sites. There are only finitely many phases and patterns at each H. At every conditioning event of positive probability the price at any fixed chosen X site still has finite mean. This contradicts [the stationary spacing-two calculation](tight_power_matching.md#a-stationary-spacing-two-calculation). Thus no bounded mean is possible.

[Finite controls](check_unbounded_power_tips.py) with [receipt](check_unbounded_power_tips.txt) test the triple separation rule at 3,438 extra incidences, the scaled packet residues and the reconstruction of saturated half-occupied patterns through modulus 16. These tests are separate from the recurrence and limit arguments.
