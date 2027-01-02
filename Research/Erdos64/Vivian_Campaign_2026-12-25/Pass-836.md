# Pass 836 — Broken Chain Phase II: eliminate a comparable triple and split the actual outside bank

**Status: a genuine further branch exclusion, conditional only on the named finite all-gap comparison and already established actual absorption hypotheses; a new family of exact physical comparisons.** No unrestricted series-class or vertex ceiling yet. The latest Mabel II linear gap estimate is strong enough to destroy our previous comparable three- and four-receiver numerical controls. It also gives a general obstruction to three isolated, similarly priced high clusters. Two comparable high receivers and one dominant receiver remain genuine targets.

## 1. Use the new all-gap linear theorem, not the old polynomial bound

[Mabel II at ee934da28954e63e0dcb1a5abc21ca608cb130d8](https://github.com/EvanDashRust/Conjecture-Killers/tree/ee934da28954e63e0dcb1a5abc21ca608cb130d8/Research/Erdos64/work/mabel_ii/expansion) strengthens the all-gap bound in radial_central.md to
\[
 P\le 2a+3W+2e,\qquad
 P\le 2a+(23/8)W+5+(5/2)e .
\]
Here a<b are any adjacent actual uncharged terminal prices, P the maximum, W=P-b and e≤1 the extra bivalent allowance. At W=0 the sharper P≤2a+e remains. The finite site-deficit and block detour comparisons are the inputs; no disputed uniform power exponent is used. The critical new structural argument retains all noncrossing components of a longest path. Adding individual ears, each saving at most W, decreases true shortest distance by at most W at a time. A first crossing of the forbidden gap is impossible when its depth exceeds W. This gives a *global* short-ear saving budget, rather than Pass 835's interval-cover budget. The sharper 23/8 coefficient uses paired opposite crossing ears and the lost active-run ledger; we use it as a named Mabel dependency, not an independent Lean verification of all inherited finite inputs.

The independent cardinality fallback in radial_cubic_menu.md improves near-cubic to
\[
 P\le 80 k^2\lceil\log_2(2k)\rceil\quad(k\ge1).
\]
This combines actual same-saving interval groups and a bisection of the longest path, not independently chosen overlapping ears. It again improves the finite bound in terms of maximum width in Pass 822, but does not provide an absolute width bound.

## 2. Three comparable isolated high clusters are impossible

Use the genuine absorbed ordinary interval [l,u] of Pass 816, width w=u-l. For each unabsorbed receiver take its last large gap, after which all consecutive gaps in its top cluster are at most w+1. In this section use **charged** prices A_i=a_i+1 (the attained predecessor), B_i=b_i+1 (first high price), C_i=P_i+1 and W_i=C_i-B_i. Thus each top cluster, added to the initial bank, gives exactly a consecutive interval; adding others with the same gap bound never decreases its width.

Select any three remaining physical receivers and order B_1≤B_2≤B_3. Fix one actual price in every other receiver, for example its minimum charged price. Let F=l+sum of fixed prices and U=u+sum of fixed prices. This is the actual background, not the nominal order or number of components. Consider the two attainable complete intervals
\[
 I_2=[F+A_1+B_2+B_3,\ U+A_1+C_2+C_3],
 \quad
 I_3=[F+B_1+B_2+B_3,\ U+C_1+C_2+C_3].
\]
Each is obtained using the full original physical ring. No identification or shortening is involved. In I_2 receiver 1 uses its attained predecessor; in I_3 it uses its top cluster. Every price in both intervals lifts, with independent choices in the original disjoint physical components.

Consequently the following two inequalities cannot hold simultaneously:
\[
 (U-F)+A_1+W_2+W_3+1\ge B_1,\qquad
 U+C_1+C_2+C_3\ge 2(F+A_1+B_2+B_3).
\tag{1}
\]
The first makes the intervals overlap or touch, since their lower endpoints are ordered. Their upper endpoints are also ordered. The second makes the union contain a power of two. This is a general two-window obstruction independent of which actual dyadic witnesses other smaller rings.

Here is a quantitative branch elimination from the new Mabel bound. Suppose
\[
 B_1\ge1000,\quad B_3\le(3/2)B_1,\quad
 A_i\le B_i/1000\ \ (i=1,2,3),\quad F\le B_1/100.
\tag{2}
\]
These are genuine extra scale hypotheses. In charged form Mabel's 23/8 bound and e≤1 imply
\[
 15W_i\ge8B_i-16A_i-52,\qquad W_i\ge(21/40)B_i.
\]
Indeed the error 52 is an upper bound for 8(5+2.5e-1); dividing by B_i≥1000 gives at least 7.932/15>21/40 after the A_i charge. Thus W_2+W_3≥1.05 B_1. The first test in (1) holds. Put S=B_2+B_3≤3B_1. Since U≥F, the second test has signed slack at least
\[
 (61/40)B_1-(19/40)S-F-2A_1
 \ge(1/10-1/100-2/1000)B_1>0 .
\]
This contradicts dyadic avoidance.

In particular there cannot be three receivers in a factor-1.5 price band, each with its last large gap preceded by an extremely small price, when the bank and all other fixed prices together are at most one percent of the smallest selected high price. The constants are deliberately slack. Formula (1) is the stronger exact test, and works without the numerical cutoffs in (2). It does not assert that background prices are automatically small, nor that every remaining receiver's last gap has a small predecessor. **Two receivers, wide scale hierarchies, and receivers with substantial lower prices remain open.**

## 3. Recheck the growing synthetic arithmetic controls

The previous 1/4-relative-width subset-scale models no longer satisfy the new bound: at a large isolated cluster [t,1.25t], a=o(t) and W≈.25t are incompatible with P≤2a+3W+2e. Do not carry those controls as surviving evidence. However for r=2 the full scale shares are halves. Increasing each cluster's width to approximately two thirds of its share preserves original power avoidance: a single half-share's upper endpoint is at most 5/6 of that scale, and both shares together end below the next power. Lower scale contributions and offsets are swallowed by the scale separation exactly as in Pass 834; the two-receiver grid has no three-quarter partial sum. W≈2P/5 pays the 23/8 bound. The all-windows-top one-receiver model also survives.

The modified exact BigInt replay checks both new Mabel bounds at every adjacent intercluster gap, including the stricter top case. Results: 60 families, 12,654 full interval combinations, 191,975 subring shift tests; 47 pass the stronger central-gap screens. All old three- and four-receiver wide subset-scale examples fail, while the broadened two-receiver example and every all-windows-top control pass. This is arithmetic consistency, **not realizability by a graph**, and not a classification of every possible 3+ receiver escape.

## 4. The three-matchings physical comparison (no exterior path is assumed common)

Here is a different way to attack the remaining dominant receiver. Work at the *true* vertex minimum H. Suppose a retained actual ring has a physical receiver R with two internally bivalent ports s,t and their four distinct socket neighbors a,b,c,d in R minus the ports. Other retained components are genuine disjoint two-terminal nonsingleton pieces with at least two internal incidences at each terminal. The unique possible defect may lie in any retained part. The excluded parts, if any, are removed entirely. Define G=R-{s,t}. At the four sockets the removal of their old port loses exactly one incidence per socket.

The four sockets have three perfect matchings pi. Partition the other physical components into two nonempty chains, reorder each, and attach the two chains as independent replacement arms between the two socket pairs of *any* chosen matching pi. Each arm starts and finishes with a joining edge to a socket. All internal joining edges may independently be replaced by usual lawful terminal identifications, with counts c_1,c_2. We require that the chains and the joins are simple; the stated nonsingleton, distinct-port setup suffices for sequential internal identifications. This keeps every original interior star, restores every socket's lost degree with a new edge, and internal joints have at least the required degree. It deletes the two old ports and does not add vertices. Thus all three reassemblies are strictly smaller admissible graphs, even with the unique original q retained. The possible disconnected case is fine: each nonempty component has at most the one allowed defect, so minimum order forces a dyadic in each. No claim about a simultaneous execution of comparisons is needed.

For a chain j with constituent charged menus X_i and c_j identifications, its exact socket-to-socket passage menu is
\[
 Y_j=1+\sum_{i\in chain_j} X_i-c_j .
\]
Let T_{xy} be all actual simple x,y path lengths inside G; let L_tau be all sums of two *vertex-disjoint* actual paths in G pairing the four sockets according to matching tau. Define the operator Pow(S) to mean S contains a power of two at least four. All sums here are exact finite integer sumsets.

For a chosen arm matching pi with pairs xy,zw, its new graph's non-internal cycle spectrum is exactly the union of
\[
 T_{xy}+Y_1,\quad T_{zw}+Y_2,\quad
 \bigcup_{\tau\ne\pi}(L_\tau+Y_1+Y_2).
\tag{3}
\]
A cycle avoiding the arms is internal to the original receiver. A cycle confined to one piece of an arm is an original internal cycle. A cycle entering an arm and leaving it must traverse an entire socket-to-socket path: the joints separate the chain, and the socket is the sole outside site at each end. With precisely one arm, its return is a real path of G. With both arms, the remainder consists of two vertex-disjoint actual paths on the retained sockets. Their matching must differ from pi; otherwise there are two separate cycles. Conversely every selected path or pair, combined with the indicated arm passages, gives a simple physical cycle. In particular the actual spectra in (3) are not sums of two paths that may share an open vertex.

This conclusion is also the split-bank extension of the exterior-free socket comparisons supplied by the independent review: the no-arm connector choice there is a special physical operation, with stricter conditions when actual sockets are fused. We do not use those fusions in (3).

## 5. New forced alternatives and a structural separator branch

All original internal cycles are dyadic-free. Hence Pow of (3) must hold for **each** matching and either assignment of the two chains to its two pairs, for every actual legal partition and each independent c_1,c_2.

The total Y_1+Y_2 equals 2+sum over all retained non-R charged menus minus c_1+c_2, independent of the partition. At fixed total shift call tau *viable* if Pow(L_tau+Y_1+Y_2). If for a chosen matching neither single-arm spectrum contains a dyadic, a viable *different* matching must exist. In particular:

* If all three arm matchings fail their single-arm tests, **at least two distinct internal perfect matchings must be viable**, at that same total shift. No common exponent or common path pair is assumed.
* If there is precisely one viable internal matching tau, choosing that very arm matching forces a single-arm dyadic for every actual partition with the selected total shift. If no matching is viable, this holds for every arm matching.
* For any fixed partition and arm matching, define S_1,S_2 as the sets of legal independent internal-join counts with no dyadic in their respective single-arm spectra. Put Z=2+sum of the original retained charged outside menus. Then
\[
 S_1+S_2 \subseteq
 \{c:\operatorname{Pow}(Z-c+\bigcup_{\tau\ne\pi}L_\tau)\}.
\tag{4}
\]
This is an exact aggregate arithmetic constraint on a physically disjoint-path sumset, with |S_1+S_2|≥|S_1|+|S_2|-1 whenever both are nonempty. It is not imposed by the scalar receiver menu.

There is a sharper specialization when G is disconnected. Since R is 2-connected, each component of G must touch both original ports; each port has exactly two sockets. Thus there are exactly two components, each carrying one left and one right socket. The four-socket distinctness excludes a shared neighbor of the two ports. Only the internal pairing within the two components is possible. Choose the arms with that matching. The reassembly has two nonempty separate connected components, each strictly below N and each with at most one possible defect, so **both** associated single-arm spectra must contain a power, separately for every allowed chain partition, not just their union. This isolates the separator case as its own forced-witness system. It gives no universal conclusion for a connected socket core.

The next target is to use the actual bounded ordinary bank to choose shifts making many single-arm tests fail, or else derive a new physical restriction from their simultaneous success. A long ring cannot evade a comparison by answering with an arbitrary abstract second terminal path: two-arm answers must be real disjoint paths, and at some total shifts require two different linkage matchings. This addresses the remaining two-receiver/dominance regimes; neither (3) nor (4) alone rules them out.

## 6. Verification

[Physical controls](check_pass836.js) compare all four category spectra in 7,920 actual finite reassembled graphs, including disconnected cores, with direct simple cycle enumeration. 31,680 category comparisons cover 88,704 internal, 246,650 one-arm and 148,992 two-arm cycle occurrences. A further 6,630 exact integer checks of the robust three-window bounds give positive minimum overlap and surplus; these check the arithmetic separately from the inherited finite detour theorems. [Receipt](check_pass836.txt). [Updated arithmetic controls](check_pass836_models.js), [receipt](check_pass836_models.txt). No synthetic graph is represented as the hypothetical true minimum, and no end-to-end Lean certificate or unrestricted proof is asserted.
