# Pass 625 — pay damaged adjacent-price deficits by actual short packing members, without volume

31 December 2026 UTC. **Unrestricted problem OPEN.** This is a strengthening of Mabel's new [degree-free adjacent-price bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/adjacent_volume.md) and [damaged descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/damaged_adjacent.md), with their written dependencies. Replace the physical volume in the difficult high-degree contribution by the number of actual *short members of one global maximum packing*. In particular a huge region with few such members cannot pay merely by being large.

## 1. Statement and comparison scope

In a finite simple dyadic-free graph strictly below the one-defect minimum N, prescribe distinct connected sites s,t. Take its actual through core G (the chain of blocks and bridges carrying simple s-t paths), let p be the true maximum s-t price, j the number of starts of consecutive integer pairs in its full terminal menu, and z the number of originally deficient sites (degree below three). As in the first reduction of damaged_adjacent.md, the through core has at most z deficient sites. Protect those sites in G and both terminals. For a fixed integer L>=4 take **any** maximum-cardinality packing \mathcal P of vertex-disjoint actual cycles of length at least L outside this protected set, with no upper cutoff on the optimization. Let U_L count its members of length at most R(L), where R(L) is a sufficiently large fixed band cutoff depending only on L, as in [shared boundary §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/shared_boundary.md). Then
\[
     p\ \le C_L\big(J+\sqrt{J\, U_L}\big),\qquad J=1+j+z.        \tag{1}
\]
The constants depend on L, not on order, maximum degree, or the chosen packing. This uses Mabel's preceding through-decomposition, exact record, narrow-service and paid/zero-step theorems; no new independent proof of those inputs is asserted.

Combining with her p^2<= C n J, one can use the smaller of the two estimates. The new one carries a different structural conclusion: in a sequence with J=o(p), every maximum packing in that fixed protected graph must contain
\[
                             U_L\ \gtrsim_L p^2/J.               \tag{2}
\]
These are genuinely different cycles of bounded physical lengths [L,R(L)], not additional weight inside one huge cycle or arbitrary off-path sites. The bound holds for either parity count k in the full terminal menu by j<=2k. A sparse prefix is NOT the full menu of an arbitrary longer path; apply (1) to a real region only after its true maximum fits the desired price threshold.

## 2. The band payment with a fixed packing deficit

We first record a local version that also applies to restrictions of the one global packing. Write G' for a finite simple dyadic-free graph below N, X' for a set containing all its low sites, and \mathcal Q for a packing in G'-X' of cycles of length at least L that is within a fixed nonnegative integer d of maximum cardinality. It can have prescribed tie breaks. Let H contain X', with h=|H|>=1, and U be any union of actual components of G'-H. Write k,u for large and short members of \mathcal Q wholly in U. Then
\[
                         \nu_L(U)\le k+u+h+d                    \tag{3}
\]
because an arbitrary packing in U can replace those members and at most h members meeting H. The lost count is paid once per actual crossing member.

Use the band constants K(L),D(L) from shared_boundary §1, increasing D to include the total length payment by its resulting cut and [local path cut §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/local_path_cut.md). Pack [L,K] cycles maximally in U and include their vertices in H, at cost at most K(k+u+h+d). All remaining such components miss the band. The same band-cut length payment as in shared_boundary §2 gives
\[
          kR\le D\{h+K(k+u+h+d)\},\qquad R=4D(K+1).
\]
Thus k<=(h+u+d)/3. Add the band transversal from shared_boundary §1 in this selected region. The enlarged cut H* has size O_L(h+u+d) and every component off H* contained in U has circumference below L. This works even when the original selected cycles meet the enlargement. In particular:
* Any vertex-disjoint family of cycles each of length at least L wholly in U has total physical length O_L(h+u+d). Indeed these cycles meet H* and local_path_cut §3 with excess zero and no short-cycle or path count gives the length bound.
* For q actual paths with different ends within each path in H and mutually disjoint nonempty open interiors in U, retain their cut contacts and edges as in shared_boundary §2. There are simultaneous true intervals of signed cost (2l_i-u_i) on the original paths, with \sum (2l_i-u_i+\eta p_i)_+ <= B_L(h+u+d+q). Reserve the original q paths when cutting; the number of new pieces is O(|H*|+q), and the outside turns at H are not part of the priced interiors. The constants \eta>0 and B_L are as in that theorem, enlarged if needed.

These are precisely the changes required by a deficit d; no subsequent exchange is asserted against an optimum in a different graph. The choice of R(L) is the same throughout this pass.

## 3. A long record bound even with arbitrarily repeated receiving feet

Take an actual path P of t edges in G'. Use X' as above. Consider q paths of length at least T, each with two distinct feet on P, open interiors outside P and mutually disjoint. Assume in a designated orientation that the first feet are all distinct; the other feet may repeat without any bound. Let u_0 be the number of short members of \mathcal Q in the whole G'-X'. For integer T>=C_L,
\[
                  q\le C_L\left(1+|X'|+d+
                                    \frac{t+u_0+|X'|+d+1}{T}\right).
                                                                    \tag{4}
\]
Here all selected paths have genuine lengths, no formal edge. First discard the at most |X'| whose open interiors meet a protected site; if this is at least half the records, (4) already holds. In what follows let q denote the surviving count, restoring those discarded at the end.

We give the repeated-foot detail that is not implicit in a disjoint-tip statement. Fix a sufficiently large absolute multiplicity threshold D_0 (or a larger constant depending L if necessary). Split the records according to whether their second foot has multiplicity at least D_0. If at least half are of this kind, mark every such second foot, forming Y of size at most q/D_0. Discard the at most |Y| records whose first foot is in Y, leaving at least q/2-|Y|. The surviving ordinary tips occur once and all reused targets belong to Y. In the other case greedily take a matching of the light records on P, losing at most 2D_0 records per chosen record: indegree is below D_0 and outdegree at most one. Then a fixed fraction of the records has all tips distinct; use Y empty. Protected tips at X' are allowed as marks.

For either retained list use H=V(P)\cup X'\cup Y and U the union of the actual components meeting the open interiors. The last bound of §2 prices every retained path simultaneously with summed error B_L(h+u_0+d+q). Discard those with error at least \eta T/2. The count lost is O_L((t+|X'|+|Y|+u_0+d+q+1)/T). Divide the remaining P into parts of at most \lfloor\eta T/4\rfloor consecutive sites, separating all X' or Y sites as singletons. The number of parts is O(t/T+|X'|+|Y|+1). Project each surviving record between its parts. This multigraph must be a forest: a circuit, including a loop or digon, lifts to a simple actual cycle by the private interiors and one turn along P in each part. Every record retains negative signed cost at least \eta T/2 in magnitude, its turn costs at most \eta T/4, and the resulting full integer interval has upper endpoint at least twice its lower endpoint and contains a dyadic of length at least four. In all cases these are paths with distinct ends inside each record. Thus the number of good records is bounded by the part count.

In the heavy case choose D_0 to absorb the resulting O(|Y|) term against q, then increase T's fixed lower threshold to absorb O_L(q/T). In the light case multiply by the fixed thinning loss and do the same absorption. Restore the discarded records meeting X'. This proves (4). In particular one cannot charge a linear bank of long records merely by the possible large multiplicity of the second feet.

## 4. Improve the common-end damaged movement bound

Use the common-end rigid test of adjacent_volume §2 with marker e and chosen real slot g meeting at u, true outside movement F obtained by removing u and its incident slots, with the two other contacts as its terminals. Let t be the true maximum of its terminal menu V, f=|V|-1, h the internal marks of the parent outside the whole open continuing child, plus any intermediate damaged joints being charged on this step. The following bound uses a physical shell G' containing F and all the omitted u slots other than g that are available for the narrow-service test. Concretely use the parent without the open continuing child, retaining the actual outside incidences there and excluding all edges of that child. Protect all old low sites in the shell and the parent/child poles, adding the other ends of e and g if necessary. Thus |X'|<=h+O(1). Every unprotected internal vertex of the shell retains its original full star. In the final-body tests use parent minus the open tested slot instead of a continuing child. Suppose \mathcal Q is a packing in G'-X' within O(1) of maximum, with short count u_0. We prove
\[
                      t\le C_L(k_0+\sqrt{k_0 u_0}),
                       \qquad k_0=1+f+h.                       \tag{5}
\]

Take any longest physical terminal path P in F. Every off-P edge is in a proper return (a chord or an actual component off the path with its P incidences), by the 2-connected physical test in adjacent_volume. Each such record has private open support; call it active when some return changes its span, necessarily shortening. By [one-deletion fan §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/one_deletion_fan.md), the tree estimate for distinct assigned feet costs at most four times the number of assigned records plus O(f); this estimate uses only the real longest path and its actual external trees. Assign each active foot once, and retain one distinct assigned foot per nonempty record.

**Small-return records.** If a record's greatest physical return is at most 2T, its full P hull of span above 4T gives a shortening from the assigned foot to the more distant extreme with price at most 2T. Split left and right orientations of the assigned foot and apply [short path changes](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions). There are at most 2T possible positive integer prices. The assigned count is O(Tf). In the remaining hulls of span at most 4T, a maximal disjoint list of closed hulls has at most f members, by simultaneous positive savings. Every other such assigned foot is within 4T of a selected hull, costing O(Tf) total. These arguments use max return price, **not the number of interior sites**; a very large record with only short passages is already covered.

**Large-return records.** If a record has some proper return of length above 2T, connect the assigned foot to the first internal hit of that return and follow the longer half up to its corresponding foot. If the assigned foot is an end of the return, use it whole. The first-hit connector exists inside the connected open record; it avoids other feet and is followed without repeats. The result is a genuine path of length at least T, and these chosen open paths are private across distinct records. Equation (4) applies despite repeated other ends. It counts O_L(h+1+(t+h+u_0+1)/T) such records since d=O(1). Combining all classes, the number a of active feet satisfies
\[
          a\le C_L\{T(f+1)+h+1+(t+h+u_0+1)/T\},\quad T\ge C_L.
                                                                    \tag{6}
\]
This is the replacement of physical volume b/T in Mabel's bound.

Optimize at T=max(C_L,ceil sqrt((t+h+u_0+1)/(f+1))). Then
\[
             a+h+1\le C_L\{k_0+\sqrt{k_0(t+u_0+1)}\}.            \tag{7}
\]
If t is at most a sufficiently large fixed multiple of a+h+1, this already gives (5): use \sqrt{k_0t}<=\epsilon t+C_\epsilon k_0 to absorb the t term.

Otherwise retain P and all exact records. Every terminal price on this through graph is t: every intervening return has exactly the length of its coordinate displacement on P, giving lower bound t by the triangle inequality and upper bound by longestness. As in adjacent_volume §2, besides the terminals mark the active feet, the original low sites and bases of omitted u slots that contain a mark. At most O(a+h+1) sites are marked, and each other interior bivalent has a genuine private u arm. This is exactly the narrow-service situation of [linear omission §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/linear_omission.md#3-across-an-opening-and-inside-a-narrow-through-graph) strengthening [narrow decorations](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/narrow_decorations.md): there are \Omega(t) different such u slots with pairwise vertex-disjoint cycles of length \Omega(t) lying strictly in their open interiors. Only clean slots are counted. This is the same hypothesis and conclusion as Mabel's exact branch, using the stronger internal-cycle version.

For t large relative to fixed L these constitute a family of cycles of length at least L inside G'-X'. The first length payment in §2, now with H=X' alone (pad if needed), bounds their total length by C_L(h+u_0+1). It follows that t^2<=C_L(h+u_0+1). If t is bounded enlarge the constant. This establishes (5) also in the exact branch, **without using shell order**. The actual cycles are not charged as if they were members of the chosen maximum packing: the band payment relates them to that packing.

## 5. One global optimum through the nested shells

Explain why (5) can be summed without taking a fresh unconstrained optimum at every depth. Use the maximizing descent in damaged_adjacent §4–6, with the true nested child bodies. For each parent-to-child step use the actual shell G_i consisting of that parent outside the child's open interior, keeping all its vertices other than those open child sites and all parent edges except the child's. Marks X_i are the shell's original protected sites and the current parent, child and tested slot contacts (at most a fixed number of additional sites). The shell has full stars at every other nondeficient vertex; this is precisely the inherited-star property of that decomposition. The number of old low sites to be charged in it is h_i apart from its bounded list of contacts. The interior of the shell away from X_i has no access to any edge omitted from the shell except through its protected contacts.

Let \mathcal Q_i consist of the cycles of the root's single fixed packing \mathcal P wholly in G_i-X_i, and let u_i be their short count. Any packing competitor in G_i-X_i can meet no other member of \mathcal P except those passing through the bounded exceptional contacts: it cannot hit a root-protected site, and leaving the shell requires such a contact. Replacing \mathcal Q_i and dropping these at most O(1) crossing members would contradict global maximality unless \mathcal Q_i is within O(1) of local maximum. So d=O(1) in §2. Moreover the G_i-X_i at different steps are mutually disjoint: the next parent is inside the previous continuing child, and shared contact sites are protected. Hence every short cycle of \mathcal P is charged to at most one shell. The same holds for the final body G_*, away from its external ports. For final-body tests, each tested common-end slot has its own shell inside G_*; only the **maximum** outside movement is used over those tests, so its short count is bounded by u_*, not summed over tests. Thus
\[
                             \sum_i u_i+u_*\le U_L.             \tag{8}
\]

Use f_i,h_i from damaged_adjacent §5, satisfying \sum_i f_i+1<=j and \sum_i h_i<=z. On each paid common-end step with f_i+h_i>0, the true advance is bounded by its outside movement plus its flank bill. The common-end f,h in (5) are bounded by f_i,h_i (up to fixed constants at the contacts). The remaining flank and disjoint-mark costs are O(J) by that same written descent. Since only paid steps are considered, there are O(J) of them and \sum k_i=O(J). Summing (5) and using (8) gives
\[
                 \sum_{\rm paid} t_i
          \le C_L\left(\sum_i k_i+
                    \sqrt{(\sum_i k_i)(\sum_i u_i)}\right)
          \le C_L(J+\sqrt{JU_L}).                               \tag{9}
\]
This is also valid for any sublist of the paid shells with its own two sums.

For the last body take the proof of adjacent_volume §3, with its actual held maximizing route. In each tested common-end slot the outside movement count is at most j (the unit pair in that slot translates into the root menu), and its shell has at most h_*+O(1) old marks, so the maximum outside movement is O_L(1+j+h_*+\sqrt{(1+j+h_*)u_*}) by (5). The unchanged last-body marking pays all held bare logical positions by this maximum plus O(1+j+h_*) and the held nonbare bill by O(h_*). Disjoint tests and the held-slot and parallel alternatives are just as there. This uses no sum over all unit slots, including arbitrarily many at a high terminal.

The zero-cost-in-count steps f_i=h_i=0 have constant movement. They are already paid O(j+1) by adjacent_volume §4: disjoint rigid marks are impossible, a shared-end exact body admits a sufficiently long clean spare, the interval selection pays its positive advance, and the direct-only parallel runs have bounded length between paid steps. The initial serial step costs O(J). Combine with the final-body estimate and (9) to obtain (1). The no-unit case and bounded terminal lengths use the trivial through-core test, just as in the upstream argument. These are actual nested physical shells, not simultaneous independent choices of multiple incompatible routes at a common hub.

## 6. Consequence and active limitation

This improves the *type* of the denominator in the degree-free adjacent deficit bound. If the relevant damaged prescribed path has small full parity/adjacent count and a small true low-vertex set relative to its maximum, the cost must appear as a quadratic-over-count bank of **bounded-length** cycles of one global optimum. Even an enormous order caused by disjoint long slots alone does not suffice. This assertion also localizes the bank to disjoint paid shells. The cutoff and constant are unevaluated and depend on L. It does not force a dyadic cycle, an absolute ceiling on M, or an upper bound for the maximum packing size. In the new [large proportional raw failures](https://github.com/EvanDashRust/Conjecture-Killers/blob/6022024a1e9d2d98890997693157040bd473c11c/Research/Erdos64/work/astra63/large_proportional_failures.md) Mabel has very sparse *prefix* parity on large raws; (1) cannot be fed that count without an actual bounded-maximum through region and its low-site count. Her [minimum frontier](https://github.com/EvanDashRust/Conjecture-Killers/blob/6022024a1e9d2d98890997693157040bd473c11c/Research/Erdos64/work/astra63/minimum_frontier_pressure.md) supplies new large opposition or large bare rigid traversal cases, rather than that missing price localization. This distinction is the next target.

## 7. Apply the short-packing payment to Mabel's new compulsory raw failures

The approximate-packing lemma gives a second, independent application **not requiring the full adjacent-price count**. A genuine two-contact physical body or full branch Y, embedded in a larger actual ordinary root, has no outside incidences except at its two contacts. Protect the contacts and restrict the root's arbitrary maximum L-packing to members wholly in the open Y. As in §5 this restriction is within two of maximum in Y minus the contacts. Denote its short count by u_Y and its terminal maximum by q. Write E for a true upper bound on b-2a over every full integer interval [a,b] in its terminal menu. Use §2 with H the contacts and all components of their complement. The resulting cut of size O_L(1+u_Y) leaves each component below circumference L. Apply [local path cut §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/dc5077452802c1fe1ed51ce76d81c5a7ccdd13c3/Research/Erdos64/work/astra63/local_path_cut.md) to a longest true terminal path, with that actual excess E and one path. It yields
\[
                    (\eta q-E)_+\le C_L(1+u_Y).                \tag{10}
\]
In particular if q tends to infinity and E=o(q) or E<=0, then u_Y>=c_L q uniformly for large q. This is a count of bounded-length cycles from the SAME root optimum, not a new optimum chosen independently in each Y. Open-disjoint bodies cannot charge the same member.

At the new Mabel head 6022024a, [large proportional failures §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/6022024a1e9d2d98890997693157040bd473c11c/Research/Erdos64/work/astra63/large_proportional_failures.md) in a denial R/K→infinity selects actual vertex-disjoint raws at Ω(R) original caps, each with q_j>=h_i/16, h_i/\sqrt R→infinity uniformly, e_j→infinity, and
\[
                 b-(2-\eta')a<1-\eta'(e_j+1)
                      \quad\text{for all their intervals}.
\]
Thus their ordinary E_j<=0 eventually, indeed b-2a<1-\eta'(e_j+1)-\eta'a. In the actual root ordinary derivation the only exit from an open selected raw is via its poles. Apply (10) to each and sum over the disjoint selected supports. For every fixed L>=4 and every maximum root packing outside the root ports (or with those ports and all original low sites protected), its short count obeys
\[
                           U_L=\omega_L(R^{3/2}).                \tag{11}
\]
This upgrades the just-proved physical volume assertion to a bank of genuine disjoint cycles with lengths in the fixed interval [L,R(L)]. The symbol \omega_L here means a diverging ratio to R^{3/2} for each fixed L. It is not a simultaneous estimate for a freely growing L.

There is an even stronger upgrade in the **first minimum-frontier outcome** of [minimum frontier pressure](https://github.com/EvanDashRust/Conjecture-Killers/blob/6022024a1e9d2d98890997693157040bd473c11c/Research/Erdos64/work/astra63/minimum_frontier_pressure.md). If this outcome occurs on Ω(R) caps, there are Ω(d_i) physical plain-step opposite branches in cap i, each of maximum q>=h_i/32. Use the *whole* opposite branch including its real leads, rather than only the one identified large constituent. At its fork the actual continuing passage on the cap minimum has length c<=d_i and is internally disjoint from the opposite branch. Every terminal interval of that opposite branch closes by this same c. A dyadic-free cycle interval must have signed excess b+c-2(a+c)<0, so the whole branch's E<=c-1<=d_i. Since d_i=o(h_i) uniformly, E=o(q). Its internal stars are full, and it attaches outside only at the two fork sites. The open oppositions are disjoint even across nested minimum steps: later steps are visited only in the selected branch of the earlier fork. They also miss the other cap interiors. Equation (10) now pays at least c_L q bounded-length global members per branch. Summing and using d_i h_i\gtrsim R from Mabel yields
\[
                           U_L=\Omega_L(R^2)                     \tag{12}
\]
in that first case. In the other frontier outcome (large bare rigid traversals), (11) still applies, and (12) is not asserted. The two collections in (11) and (12) need not be disjoint from each other, so take the stronger applicable bound, never add them.

Neither conclusion supplies an upper bound on the root packing number. It establishes that any unbounded price-ratio denial must house an enormous actual bank of bounded-length short parents in a *single maximum packing*, with local allocations certified on the original raw/branch supports. The next step is to turn this bank and the bare-traversal alternative into an incompatible routing or interval statement. We cannot infer a dyadic merely from the existence of many such parents.

Independent [controls](ShortPackingAdjacent625.js) exhaust directed banks with one distinct source per site through six possible sites; verify heavy/light target thinning, first-hit long returns in seeded connected components, localization of one maximum cycle packing under protected disjoint shells, and the Cauchy summation. [Receipt](ShortPackingAdjacent625Results.json) separate. These finite checks do not verify the upstream structural theorems or assert a new Lean result.
