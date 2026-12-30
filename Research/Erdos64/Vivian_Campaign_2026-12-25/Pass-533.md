# Pass 533 — The weak three-port service debt and actual unequal-power ears

30 December 2026 UTC. Written deduction from [Pass 532](Pass-532.md), [Pass 531](Pass-531.md), Mabel's new [linear power-ear count](https://github.com/EvanDashRust/Conjecture-Killers/blob/22c7440ce1489d91478aae886bc71c6b513ee0db/Research/Erdos64/work/astra63/power_ear_count.md) at 22c7440, [power rail count](https://github.com/EvanDashRust/Conjecture-Killers/blob/19719e045dbeb29900fc388af6a1c9e6d3903483/Research/Erdos64/work/astra63/power_rail_count.md), [fixed-price signed signatures](https://github.com/EvanDashRust/Conjecture-Killers/blob/19719e045dbeb29900fc388af6a1c9e6d3903483/Research/Erdos64/work/astra63/linear_ear_signatures.md), and [terminal omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/19719e045dbeb29900fc388af6a1c9e6d3903483/Research/Erdos64/work/astra63/terminal_omission.md). This pass does not assume the three-port groups offer both exact power spokes. It bills each missing service to a real two-defect witness, and bills the completely unserved groups either to an actual long route or to genuine terminal-menu variation. No absolute ceiling follows without an unrestricted extraction.

## 1. Setup and the two bounds

Use G, H, r bare paths, t bare sites, s covered stations and g private one- or two-foot branch groups of Pass 532 §5. Write n=|G| and h=|H|. G is finite simple dyadic-free of order at most the one-defect minimum N. H contains the deficiencies. All nonempty branch interiors are disjoint from each other, the bare paths, and H, and have all their specified internal degrees at least three using the stated incidences. We extend the permitted two-foot groups: each foot still has just one incidence to the open part W, but now the group may have only **one** edge from W to a real H label, instead of two or more. Call these weak groups. Each such group is an actual three-leaf terminal graph, with feet a,b on the bare paths and one label y. We do not require its entire original host star beyond the supplied edges.

Let N_2 be the least dyadic-free order with minimum degree two and at most two bivalent vertices. Mabel's [paid circumference screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/19719e045dbeb29900fc388af6a1c9e6d3903483/Research/Erdos64/work/astra63/paid_extended.md) excludes circumference through 40, in particular N_2>=41. Use an actual maximum-cardinality packing in G-X at cutoff ell>=4, fixed X subset H containing the deficiencies. Let R=R(ell) and B=B(ell) be the fixed short cutoff and error allowance. T is an integer >=C_0B. For different tests below take the union of the components of G-H actually touched by their selected high-price routes; u counts short members of the **same one optimum** wholly in that union. Each separate short count is at most u; their sum may count a member a bounded number of times, absorbed in constants. We never reroute different tests simultaneously.

Put Delta=s+g-t. There is an absolute C such that
\[
 \boxed{\displaystyle
 \Delta\le \frac{3(n-t-h)}{N_2-1}
       +C\{T(r+h\log(2T))+B u/T\}.}                         \tag{1}
\]
Thus in a growing sequence with near-total coverage s=t-o(t), r+h=o(t) and t=Omega(n), choose T diverging slowly at fixed ell. Since u<=n/ell, g>=s/2, (1) implies
\[
                  \limsup\, t/n\ \le\ 6/(N_2+5)\ \le\ 6/46
\]
in the sense of the uniform last inequality if N_2 varies. This is a bound on the bare fraction of a **fully or nearly fully covered bank of the specified private groups**, not on all counterexamples.

There is a stronger estimate if the terminal menus of the rails are small. Require each bare path to be longest for its two ends in the graph consisting of that path and its actual assigned same-rail weak two-foot pieces, retaining their entire open interiors and both foot incidences but omitting the label edge. (It suffices for it to be locally longest under all private ear substitutions and all such simple rethreadings; no artificial dummy edges.) Let K_i be the full ordinary nonnegative saving menu in this restricted graph, including zero, and put k_i=|K_i|-1 and q_i=|3K_i-K_i|-1. Let w_cross count the ear-only short weak groups whose power ears join different rails, as defined below. Then
\[
 \boxed{\displaystyle
 \Delta\le \frac{n-t-h}{N_2-1}
 +C\left\{T(r+h\log(2T))+B u/T+
                 \sum_i k_i+w_{\rm cross}\right\}.}  \tag{2}
\]
In particular if also sum k_i=o(t) and the total number of cross-rail ear-only groups is o(t), the new linear count requires no further logarithmic loss. The same near-total-coverage test now gives t/n<=2/(N_2+1)+o(1), at most 2/42+o(1). Equations (1) and (2) are separate numerical restrictions on a proposed extraction, with no uniform assumption that such t exists.

## 2. A missing spoke is an actual two-defect witness

For a weak group let A,B,Y be the inward neighbors in W of the three leaves a,b,y. These may coincide. Assume that there is **no** simple a-to-y path of power length using W. In particular A differs from Y, since otherwise the two-edge path would already give a power.

Delete the three leaf ends. In W add a fresh vertex v and the two edges Av,vY. This graph is simple and has order |W|+1. At all non-neighbors of the original leaves degrees are unchanged and at least three. At A,Y their lost incidences are restored by the new edges. If B is distinct from A,Y, only B may now be bivalent among W-sites. If B coincides with A or Y, only that site may be bivalent (it lost two incidences and regained one). This also covers original interior degree greater than three. In all cases the fresh v is bivalent and there are at most two bivalents in total, with minimum degree two. Any dyadic cycle would have to use v because W was dyadic-free. On deleting v it would give an A-to-Y path of price D-2, hence on restoring the two physical exterior edges an actual a-to-y path of price D, contrary to the missing-spoke assumption. Thus the constructed graph is a genuine two-defect witness and
\[
                            |W|\ge N_2-1.                     \tag{3}
\]
The same statement holds for a missing b-to-y power. It uses only a real supplied three-leaf group, not a new common-apex comparison. We do not add the connector to the original host, and pay the bound once even if both spokes are missing.

Classify the weak groups as w_2 (both feet have exact power service), w_1 (only one), w_0 (neither). In particular (3) applies to every member of w_1+w_0. Their open interiors are all disjoint, so
\[
                         w_1+w_0\le (n-t-h)/(N_2-1).          \tag{4}
\]

The ear assertion for w_0 is also exact. Merge a,b,y all to one site. If two of their edges meet at a single interior vertex, there is a two-edge power opening between their real preimages. If no such duplicate, the merged site has degree three and all W-sites are full. This comparison has strictly fewer sites than N (already at most N before merging), so a dyadic must use that merged site. Its two incidences came from different leaves, each of which originally had degree one. Unfold along the two original edges to an actual power path between different leaves. Since neither a-to-y nor b-to-y can be a power in w_0, the result is a power ear a-to-b with nonempty private interior. There is no assumption that this ear also supplies a spoke to y.

## 3. Service deficit and the large-ear bank

For each singleton or strong two-foot group (at least two label incidences), use the individual folds and one-defect service extraction of Pass 532 §5. At most
\[
              O\{h\log(2T)+B u_f/T\}
\]
groups fail a fold; this combines fixed-price projection on openings of length <=T with the unit-weight bank price estimate for longer actual different-label openings. Each failed group costs at most two stations and one group. No weak group needs to be folded: its sole label is already actual. At a w_2 group keep both offered power spokes in one conflict group, and at a w_1 keep the one real spoke as a singleton conflict group. At w_0 keep no spokes in this particular test. The resulting family has at least
\[
                        (s+g)-w_1-3w_0-3f
\]
as its station-plus-group count, where f is the failed-fold count. Its conflicts are at most pairs, since different branch interiors are private. Apply the shared-label image inequality of Pass 532 with k=2 and rho=0. If u_s is its high-route count of short members, we have
\[
          \Delta\le w_1+3w_0+
                C\{T(r+h\log(2T))+B(u_f+u_s)/T\}.             \tag{5}
\]
This is not a claim that every weak group loses two stations. A w_1 group loses precisely one from the station-plus-group count. Use w_1+3w_0<=3(w_1+w_0) and (4) to obtain (1).

For each ear-only w_0 group choose a true power ear of price p as in §2. If p>4T we can export one genuinely long **nonpower** spoke from that group. Take a simple approach from Y to the interior of the a-to-b ear, inside W, stopping at the first hit. If Y is already on the ear use the zero approach. The longer segment of the ear from that hit towards a or b has length at least p/2 (measured on the whole actual a-to-b ear); prefix with the label edge yY and the approach. The resulting simple path from y to the chosen true foot has price >2T, and its interior avoids the other foot, all bare paths and H. Every such group gives one choice and distinct groups are private. No exact dyadic price for this new spoke is claimed.

On each bare path pair successive retained starts of these large-ear spokes, leaving at most one per path. If w_large counts their groups, this gives at least (w_large-r)/2 privately supported actual distinct-label routes or loops of price greater than 4T. Apply the same unit-weight actual-route ledger (splitting loops) as in Pass 531. If u_a counts the short members in the components touched by this bank,
\[
                          w_{\rm large}\le C(r+h+B u_a/T).     \tag{6}
\]
The high-ear transfer does not use the rejected exact-power service from those groups. The remaining w_0 ears have price p<=4T. There are at most 1+floor(log_2(4T)) possible power prices, independently of their ordinal position or the ambient circumference.

There is also a private cycle lower bound for large missing spokes. W itself has at most three sites of degree below three after its leaves are deleted (possibly coincidences). If it has circumference below L>=4, apply the auxiliary version (2) of terminal omission to W with the appropriate distinct inward terminals, and then restore the two outer fixed edges. A missing power a-to-y menu cannot contain a true interval extending to twice its positive lower endpoint (minimum at least three when A differs from Y). If its terminal maximum is p_ay, this implies
\[
                            p_{ay}\le C L\log(2L).
\]
Indeed the signed cost in W is at most C(L log(2L)+3)-c(p_ay-2), and adding two edges increases this cost by two. A sufficiently large p_ay would make it nonpositive. For an ear-only group the approach argument gave one missing spoke of maximum at least p/2, so an ear of large price p forces a cycle entirely inside W of length Omega(p/log(2p)), with absolute unevaluated constants. This is independent of any safe fold, includes both missing labels with inward coincidences where appropriate, and locates large internal cycles even when the power opening itself returned to the old rail.

## 4. Short weak ears and their actual terminal menus

Every same-rail weak ear of price p is strictly shorter than its bare span: p<=span by the longest-path hypothesis, and equality would give a simple physical cycle of length 2p, a power (the ear contains interior sites so p>=2). Both tips are distinct from the tips of other groups. For each fixed power price, apply Mabel's fixed-price three-summand theorem directly to the ears of that price along a given rail. Its saving set is a subset of K_i, and the bound costs at most 4096 q_i edges for that price because 0 is in K_i. Summing over the short powers gives
\[
                   w_{\rm short,same}\le
                           C\log(2T)\sum_i q_i .              \tag{7}
\]
In particular neither the ambient length of a rail nor the large raw interior orders enters the price-scale count.

**New linear improvement at 22c7440.** Mabel's [power-ear theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/22c7440ce1489d91478aae886bc71c6b513ee0db/Research/Erdos64/work/astra63/power_ear_count.md#1-two-kinds-of-private-ears) removes even the log(2T) for our true weak groups. Use the entire weak group W with its two feet a,b, omitting the single label edge and its leaf y. Every interior site is full except at most its inward neighbor Y, which lost one incidence. Count both feet and that site among at most three deficiencies. The selected power ear is still an actual proper path in this graph U. It has true maximum b_U at most the old span by longestness. Exactly as in the physical application of that theorem, the connected degree-deficit inequality with a=1 gives minimum <=3b_U/4 when b_U>=4(1+2), and the physical unit test gives a unit step when b_U exceeds an absolute constant times 3, using its through core with at least b_U+1 sites. Consequently **all** large-menu weak same-rail ears, of unequal power prices, qualify together for case 2 of the linear theorem. The remaining b_U are bounded by an absolute constant, so their chosen power prices range over only an absolute number of values; case 1 applies at each such price. Even if their interior supports have enormous order, the constants depend only on this single omitted label incidence. All these menus are taken in their original private open supports, so for any rail
\[
               e_{i,\rm weak}\le C (|K_i|-1),
 \qquad w_{\rm short,same}\le C\sum_i k_i .                  \tag{7'}
\]
Here K_i can use the entire weak two-foot pieces (with the label edge omitted) in its own rail. We use the whole specified two-foot menu, not just the one chosen power path, in defining K_i for this sharper bound. These local menus remain independent when their supports are disjoint. This supersedes (7) for genuine weak groups. The additional interval results below remain applicable even to isolated arbitrary power-priced ears without their degree-complete supporting pieces.

There is a useful second bound independent even of T, following from the new unequal-price rail theorem. On rail i suppose e_i actual ear-only power ears have both tips there, without any upper price cap. Bisect successively by the median of their distinct physical endpoint positions. Assign each ear to the smallest node containing both its tips. At that cut its endpoints belong to two disjoint rail portions, and Mabel's power rail count gives at least rho_0 times the number of assigned ears distinct actual path lengths between the node's ends, rho_0=10^-14. This is a true terminal saving count after translation by the original length. A nonempty assigned family also gives positive saving by the strict span test, so the excess cardinality |K_node|-1 is at least rho_0/2 times that count, even for a small node. On one depth the intervals have disjoint interiors, the assigned ear supports are private, and paths can concatenate along the unchanged intervening pieces. Their saving menus add inside K_i. Hence at each depth the sum of the excess cardinalities is at most |K_i|-1. The bisection depth is at most 1+ceil(log_2(2e_i)): it splits only the list of ear endpoints, not the physical length of the rail. Thus
\[
             e_i\le C (|K_i|-1)\log(2e_i)
                 \le C'(|K_i|-1)\log(2+|K_i|).                \tag{8}
\]
The last inequality follows by monotonicity of x/log(2x) for x>=2, increasing the absolute constant for small x.

In the special case of nonnested spans there is no logarithmic factor in (8). Order the intervals by left tip. Noncontainment and distinct tips imply their right tips strictly increase. Greedily take the earliest remaining right endpoint y, and group all remaining intervals whose starts precede y. Every one crosses the cut immediately before y. Their closed support runs from the first start to the last end of the group. In the next group its first right endpoint is strictly beyond the previous group's last right endpoint. The group after that starts beyond this new first right endpoint. Consequently alternate groups have disjoint closed supports. One parity retains at least half the ears. Apply the power rail count to each retained group at its cut, and add its actual saving menu on the disjoint supports along the original rail. This proves e_i<=C(|K_i|-1) on a nonnested family, without a common price or bounded size. More generally if intervals have containment depth at most D, rank each interval by its depth in the containment partial order and retain the largest nonnested layer. This gives e_i<=CD(|K_i|-1). These two refinements of (8) are not needed for (7), but may matter for long cross-scale ears.

For short ear-only groups joining different rails i,j, the same new power rail theorem gives at least rho_0 times their number in the actual path menu from one specified end of rail i to one specified end of rail j, using their two rails and rungs. Thus w_cross may be charged to the sum of such actual pair-of-rail menu cardinalities if bounded. We do not declare that separately measured menus on different pairs all add on one ordinary path; a uniform cross-rail aggregation is still needed.

## 5. Completing the structural bound

Combine (6), (7'), and the remaining short cross-rail count:
\[
           w_0\le C\{r+h+B u_a/T+\sum_i k_i\}
                            +w_{\rm cross}.
\]
Substitute w_1+3w_0=(w_1+w_0)+2w_0 into (5), use (4), and enlarge the short-cycle count from the different tests to their union (each used the **same** original optimum). This gives (2). If only one isolated power path per support is available, (7) and the nonnested/endpoint-depth alternatives of §4 still give corresponding weaker bounds; the sharp (2) uses the full supplied weak two-foot pieces.

The numerical bare fractions following (1) and (2) use no evaluated tail rate: on any sequence with positive t/n and sparse r+h, at fixed ell choose T slowly tending to infinity such that the displayed terms involving r+h (and the stated small signed counts in (2)) are o(t). Since u<=n/ell and T tends to infinity, the short-bank term is o(t) too. With s=t-o(t) and g>=s/2 we have Delta>=t/2-o(t). The fractions are obtained by rearranging (1) or (2) with N_2>=41. This is an exclusion of a candidate *coverage regime*, not an assertion about the density or size of every putative minimal graph.

The remaining obstruction is more specific: a sparse-label extraction with small bare fraction, many one-spoke weak groups or many cross-rail returns/large signed menus, or failure to isolate private groups in the first place. The genuine block-ring case still has to supply the extraction. Nothing claims an evaluated unrestricted finite search, a new Lean closure, or a proof of the open conjecture.

The controls check the two-defect comparison degree ledger including coincident inward sites, the longest-ear half approach, fixed-end bisection and alternating nonnested intervals, and the exact fraction accounting. They are synthetic checks of the stated reductions, not a numerical evaluation of N or N_2.
