# A quadratic-scale price requirement in a weighted expander

31 December 2026 UTC. This combines the bare central block of [weighted pruning](bare_expander_core.md), the [stable path theorem](stable_expander.md), its [prescribed-anchor construction](prescribed_anchors.md), actual [large-modulus service](large_gcd_service.md) and the [multi-label counting principle of Vivian 598](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b32f18/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-598.md). The point is to charge **the number of frequently used labels**, rather than the whole deleted set, on the long power scale. The conclusion allows unbounded prices in the omitted slots.

## 1. Data and conclusion

Use [the genuine weighted expander setting](weighted_modulus_three.md#1-setting). Thus the logical order is n, expansion at least \(1/t\) where \(\log_2^4(2n)\le t\le n^{1/1000}\), and all but at most \(n^{.98}\) logical sites have full physical degree. The genuine ordinary slots have private interiors. The physical graph is simple, dyadic-free and of order strictly below the one-defect minimum N. Write \(P_*\) for the largest slot maximum, and assume
\[
                 B=\lceil\log_2(2+P_*)\rceil\le 2t^4.
\]
Require the occupied-range premise of [weighted pruning](weighted_core_cut.md) as well. For polynomial maxima all these logarithmic bounds are automatic. Use only sequences with \(n\to\infty\).

Put \(R=\lceil3\sqrt t\rceil\), and use J, its order \(n_0\), the stable induced graph E, the central simple skeleton T, the modulus H, its potential \(\phi\) and the deleted set K from Section 1 of the genuine setting. In particular
\[
   n_0\sim n,\quad n_0\ge R^{1000},\quad |K|\le 2R^{325},
   \quad H\le40R^2,\qquad 2\phi=0\bmod H.
\]
The stable statement gives a path of any price in
\[
          [R^{40},L],\qquad L=n_0/R^{14},                         \tag{1}
\]
of the required residue \(\phi(x)+\phi(y)\) between different T anchors x,y, subject to its stated avoidance test. All anchor-to-anchor simple paths in E are genuinely bare by the large block argument. H has odd part above one. This proof uses no further small-divisor exclusion.

**Theorem.** There are \(\Omega(n/R^2)\) different logical slots with
\[
       p_e\ \gtrsim\ n/R^{16},\qquad
       \frac{e(A_e)^+}{p_e}=o(1),\qquad
       e(A)=\max_{[l,u]\subseteq A}(u-2l).                        \tag{2}
\]
Here \(p_e\) is the true maximum, \(A_e\) the whole price menu and intervals are consecutive. The little-oh bound is uniform on the selected list. Moreover:

* These slots are on simple logical arms from different interior positions of central links to just \(O(B+\log n)\) sites of K in total. Each arm has \(O(R^2)\) logical edges. Arms miss all other K sites. They are private off K, including all their traversed physical slots. On one arm the slot in (2) can be chosen with maximum at least a fixed positive fraction of the sum of all maxima there.
* At one scale of that last sum there is one actual K site receiving \(\Omega(n/(R^2(B+\log n)))\) of the arms. The same label need not work across scales. The huge slot can be earlier in the arm, inside a one-joint side, and need not have that K site as a pole.
* In particular the sum of these slot maxima and the physical order are \(\Omega(n^2/R^{18})=\Omega(n^2/t^9)\). Each of the selected slots supports a private rigid descendant of opening circumference \(\gtrsim n/(R^{16}\log^b(2+n))\), for the absolute b in [private rigid descent](private_rigid.md). For this lower bound use monotonicity of \(p/\log^b(2+p)\) above a fixed threshold. No concentration on one circuit of the original graph follows just from these claims.

We give details since the open sites of many selected slots could all be hidden behind single joints after the pruning.

## 2. Power routes to actual labels

Use a central link with its full logical interior and its interior hanging components in E, of total order at most \(20R^2\) including the poles. Exclude any link with an originally low interior site. The hanging components at the anchors themselves do not enter these pieces. Ignore exterior edges from the poles. The through graph between the poles is bare. Restore all actual incidences of the interiors to K, with their true slots, and identify their K ends just in this test.

On any matching of links, a duplicate or a dyadic in this fold gives a power path between distinct K sites of length at least two. Indeed the path opens at the merger, may use the two poles, and otherwise stays on that individual support. If it returned to the same label it would already contradict simplicity or dyadic avoidance. Its projection has at most \(20R^2+2\) edges. Every visited slot is a whole traversal because both ends of the opened path are actual logical sites. Thus the number of possible powers is \(O(B+\log n)\), irrespective of physical order. The supports in this list are disjoint off K. At a fixed power they project to a simple dyadic-free graph on K, by lifting one circuit at a time. It is 2-degenerate by strict comparison. Consequently failed tests number \(O(|K|(B+\log n))\). This bound also works along a simple path of links by using alternate links. The full physical order inside one test may be large, but the individual fold is strictly below N. We can drop \(O(1)\) further links to guarantee any fixed multiple of that order is below N, by disjointness of open interiors and the bounded number of poles and merged sites in each test.

A bivalent internal site of the bare through graph has a private full decoration to the merged label. It is a direct slot or obtained by retaining a whole hanging component at that site, including its actual incidences to K. A hanging part missing K would give a one-defect contradiction at its joint after possible leaf pruning. Each power arm obtained below misses the chosen through passage except at its start, even when using part of an unused alternative. Restore the actual last K edge. Its open portion is now in the physical expansion of the individual link with its attachments and its K incidences. It projects to a simple logical path of at most \(20R^2+2\) edges, which may include expensive slots. On fixing this **one** route, all of its slot menus add independently at the same actual end.

A service record means the through path in a link, the station, a selected power arm at that station and its true K label. Its power price is denoted by Q. Either side of the through path can be used as approach from its corresponding anchor. Separate records can have conflicting arms in designated disjoint pairs only, and otherwise the arms are disjoint off K and miss all through paths except at their own stations. No disjointness is claimed for whole link interiors when several records are in one link. The simultaneous connector tests in Sections 3 and 5 use at most one record per link and pairwise disjoint closed links.

## 3. A cap on frequently used labels for small powers

In this section the service records are on one genuine bare simple path P of whole central links, with coordinates measured from its first anchor. Write
\[
                             L_0=n_0/(10^6 R^{16}).
\]
For each power \(Q\le L_0\), call a K label frequent at Q if at least \(R^{40}\) stations on P have that label and that power. We claim there are **fewer than H** frequent labels at any one such Q.

Suppose otherwise. For each of H labels retain stations of one common coordinate residue modulo H within that label. There are at least \(R^{40}/H\) stations per label. They can pay for either direction of departure. If the coordinate of a station is i, and \(\psi\) is the potential of the first anchor, then
\[
 \begin{array}{ll}
  \text{distance to its left anchor plus that anchor's potential}
     &\equiv i-\psi,\\
  \text{distance to its right anchor plus that anchor's potential}
     &\equiv \psi-i\pmod H .
 \end{array}                                                       \tag{3}
\]
Indeed for any anchor at coordinate j one has \(j\equiv\psi+\phi\) there, and twice a potential vanishes. Thus using two different occurrences at this label, one exiting left and one right, contributes \(2Q\) modulo H when each approach is counted together with its exit potential.

Choose a dyadic D in \([L/4,L/2]\). There is \(1\le l\le H\) with \(2lQ\equiv D\bmod H\), since \(\gcd(2Q,H)\) is a power of two at most H. Use l of the frequent labels in cyclic order. At each we need two separate arms, the arrival using a left approach, the departure a right approach. Between successive labels we use a short connection except for the last pair, where the long return will be prescribed. For \(l=1\) the arrival and departure are at the same label.

### Realizing each of the short connections

The two records on the two sides of a connection can be chosen at that step, independently of earlier visits at the same label. Let Z consist of the already used closed logical links with their full attached sets in E and every site of each earlier connecting path in E. The K sites are not in E. Throughout \(|Z|=O(R^6)\), as every short connector below costs \(O(R^4)\) sites and \(l\le40R^2\). Prune E after deleting Z to an induced expander missing \(O(R^8)\) sites of E with expansion \(\Omega(R^{-2})\), using [stable pruning](stable_expander.md#pruning).

Choose a departure and an arrival record in the requested classes, with their whole closed links present in this pruned graph. Also retain the next \(R^{16}\) edges of P going outward from the required exit anchor in its indicated direction (use ceilings). Both portions must be present and avoid the other's closed link. To check availability, a missing site lies in at most two closed links of P, each containing \(O(R^2)\) stations. It also spoils at most \(O(R^{16}+R^2)\) station coordinates by the required directional segment. This is because each station is within \(20R^2\) of its own exit. Initial and final end losses are bounded in the same way. After choosing one station exclude also those within \(3R^{16}\) coordinates of it. In all only \(O(R^{24})\) positions need to be removed, whereas each class had \(\gtrsim R^{38}\). In particular the two actual links are disjoint with no shared anchor.

Delete the two closed links except for the two chosen exit anchors, and prune this **already pruned** graph once more. This last deletion and pruning lose only \(O(R^4)\) more vertices. Each directional segment therefore reaches the new large connected graph in \(O(R^4)\) steps. The initial segment up to the first hit may use sites lost to this second pruning, but misses the two deleted link sets by construction and misses Z. Connecting within the second graph and erasing repetitions gives a simple path in E between the two specified anchors of length \(O(R^4)\). It does not meet either closed link except at the specified ends. It is bare because both ends are anchors.

### Completing the cycle

At the final connection select the two records with the same spacing and surviving segments. This time delete Z and the two closed links except for the chosen exit anchors from E, without the second pruning. The deletion size is at most \(R^{10}\). Even after one additional deletion one of the two disjoint outward P segments stays intact from its chosen anchor. It has too many sites to lie off the giant by expansion of E. This is the endpoint test for (1).

The chosen short connections, the 2l arms and their approaches form a simple path between the two last exit anchors. At every K visit two arms meet and the label is used just once. Its length w satisfies
\[
             w\le 2l Q+O(R^6)<L/1000,\qquad
             w+\phi_{\rm last,1}+\phi_{\rm last,2}
                                \equiv 2lQ\equiv D\pmod H .
\]
The bound on w uses H at most 40 times the square of R and the constant in the definition of the cutoff. The equality of residues uses (3) and the actual residues on each short connector. Therefore \(D-w\) is in (1) in the required class. Its realization avoids the entire earlier material except at the prescribed ends, giving a true dyadic. This proves the label cap.

## 4. Many separated expensive arms

We prove there are \(\Omega(n/R^2)\) service records with \(Q>L_0\). The positions are distinct and have either the privacy of a matching of links or that of a single path as in Section 3. Discarding at most one per conflicting pair makes the arms disjoint off K.

**Large H.** Use \(H\ge1000\). Delete the anchor endpoints of links meeting the original low sites internally. Also delete each originally low anchor. This costs \(O(n^{.98})=o(n/R^2)\) sites. In E after these deletions there is a simple path of length at least \(c n/R^2\) for an absolute c. Indeed in a depth-first search stopped with a quarter of E finished, the outside neighbors of the finished sites are among the deletions and the current stack. Expansion of E gives the claim. Trim the ends to the first and last anchors. Each end loss is \(O(R^2)\) by the central decomposition. Each whole link between successive anchors on this path is clean, and these are distinct links.

Take a maximum through passage of length l on each visited link. This yields a single bare path P of length \(m\gtrsim n/R^2\). In each successfully folded link use [large-gcd service](large_gcd_service.md#data-and-conclusion) on that passage at modulus H, permissible since through differences are divisible by H. This supplies at least \(l-1-100l/H\) served sites there. Every l is at least \(H/2\). Thus at least \(.89m\) sites are served for large n, since the failed tests of Section 2 cost at most \(O(R^2|K|(B+\log n))=o(m)\) positions. Each link choice is independent of the others, and seam poles are not counted as stations.

For powers through \(L_0\), all label classes not frequent at their own power account for at most \(O(R^{40}|K|\log n)=o(m)\) stations. By Section 3 the remaining small-price stations use \(h=O(H\log n)\) actual labels altogether. Their number is at most \(2m/3+o(m)\) by [Vivian 598 Section 2](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b32f18/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-598.md#2-a-paid-multi-label-image-lemma). For clarity, with A the first power above \(L_0\) use images \(i+Q_i,i-Q_i+4A\). In a conflict pair at most one image is lost because the sums of the two images at the respective sites differ. Pair remaining entries in each bucket, no entry twice. A paired collision gives an actual power path of length at most \(4A\) between the two labels or an impossible cycle. A greedy selection with disjoint rail intervals and avoiding matching conflicts loses only \(O(A)\) per chosen pair, since each interval has length at most \(4A\) and each station supplies at most two entries. The fixed-price projection therefore bounds the collision pairs by \(O(A h\log n)\). For u such stations,
\[
                 3u/2\le m+4A+1+O(Ah\log n)=m+o(m).
\]
This proves the large-price claim at large H.

**Bounded H.** For \(H<1000\) instead take the clean matching of Section 2. One can take \(\Omega(n/R^2)\) members: delete its endpoints and all bad link endpoints as in that proof. If the matching has fewer than \(\epsilon n/R^2\) members for sufficiently small absolute \(\epsilon\), each component has at most one surviving anchor. Remove also the possible sole anchor of a component of order above half. All remaining components are small or already of size at most half the old order and a union with size between one quarter and half contradicts expansion. Here a component without an anchor has order \(O(R^2)\), and at most one component exceeded half. The \(O(n^{.98})\) contaminated endpoints are negligible. Discard failed folds and the constantly many supports exceeding the local order allowance.

Each remaining record admits [a power spoke in the full piece](nested_power_spokes.md#local-statement) with \(2Q\) divisible by the two-part of H, based at a strictly internal site on a through path. The small-order tests there use at most 100 times the complete support order plus 100. This is why the exceptional large supports were omitted. The through core is bare, but the theorem uses the fully expanded material hanging at its internal sites as well. Expand the K incidences before merging K. In particular any one nonbare edge leading to K is retained with its whole interior. The physical full-degree condition and the individual fold assumption follow from Section 2.

If more than \(o(n/R^2)\) of the matching positions supplied \(Q\le L_0\), then one class with the same label, Q, link price, station coordinate and potential at the first anchor would have more than \(R^{10}\) entries. Here there are \(O(|K|R^4\log n)\) classes. Choose the separated two links from [the two-link avoidance rule](outside_residues.md#two-slots-and-an-actual-shared-label). Their opposite subpaths and spokes use the station cost twice and the through length p once. An admissible closing dyadic D needs \(D\equiv2Q\bmod H\) and \(R^{40}\le D-p-2Q\le L\). Such D exists: \(2Q\) is recurrent modulo H, and \(L/(R^{40}+p+2Q)\to\infty\) uniformly while H is bounded. This contradicts avoidance. Hence the small-price records are negligible and the claim holds also here.

## 5. Concentration at the expensive end

For each retained service record maximize **its one logical arm route** by independent whole-slot choices and write b for the resulting maximum. Its physical menu U has
\[
        b>L_0,\qquad b-2\min U\gtrsim b,\qquad |U|-1\gtrsim b,
                        \qquad 1\in U-U .                         \tag{4}
\]
Indeed the uncharged number of bare edges is \(O(R^2)\), negligible against b. Use the genuine nonbare constants in [weighted pruning](weighted_core_cut.md#1-theorem) and sumset addition. The terms in any one arm add independently. Its open support meets no through passage on the selected links after its own station and before its K end. Distinct arms kept after resolving matching conflicts still have disjoint open supports: two fixed projections sharing a slot would share a logical endpoint outside K, and physical expansion of different logical edges is private.

Divide b into dyadic ranges \(D\le b<2D\). In any range there are at most \(k_0-1\) labels occurring at least \(R^{40}\) times, for an absolute \(k_0\). To prove this, choose \(k_0\) such labels and use them cyclically, taking \(k_0\) large as below. Join each neighboring pair in turn by two new records. At each join avoid the previous closed links, full hanging sets in E and connecting paths. As in Section 3, after \(O_{k_0}(R^3)\) deletions the pruned expander misses only \(O_{k_0}(R^5)\) sites of E. Each absent site spoils at most \(O(R^2)\) candidate positions by incidence with at most two links in the selected path or one in the matching. Thus take two intact disjoint closed links, one serving each label of the current pair.

Use a shortest path between their two closed vertex sets inside that pruned graph, stopping at first contacts. Both endpoints are anchors since only the poles can have a neighbor outside a full link in E. The path therefore is bare and costs \(O(R^3)\). From the two hits take the indicated sections of their through passages to the stations. There is no orientation restriction in this count. Continue by the two whole logical arms to their labels. The consecutive joins meet only at their intended K labels, which are used once each. This is one true cycle with independent choices on the \(2k_0\) arms and fixed connection cost \(O_{k_0}(R^3)\).

By (4) the sum of maxima minus twice the sum of minima, including connectors, is at least \(2c k_0 D-O_{k_0}(R^3)\) for some absolute c. [Uneven interpolation](uneven_sumsets.md) on the arm menus gives every integer between those two extremes of the sum with losses \(O(D)\) at the two ends, with an absolute constant independent of \(k_0\), since each arm has width at most \(2D\), gcd one and excess cardinality at least a constant times D. Choose \(k_0\) sufficiently large first. The interval then reaches more than twice its bottom, a contradiction.

There are \(O(B+\log n)\) ranges, and discarding all infrequent label classes costs \(O((B+\log n)|K| R^{40})=o(n/R^2)\) positions. We have the claimed label count and a largest label-range class of the stated size.

## 6. A large weak slot and a private descendant

Discard also records with \(e(U)\ge R^5\). At any given label at most \(R^{40}\) such records are possible. Otherwise take two at that one label and repeat the previous short joining argument between their disjoint links. The two high-excess intervals together already pay the \(O(R^3)\) connecting cost and force a dyadic. These extra discards are again negligible.

In the selected logical arm the sum of its nonbare maxima is \(b-O(R^2)\). Let p be the largest such maximum. Uneven interpolation, this time **within the arm**, gives all costs between its extremes with losses \(O(p)\), exactly as in (4) and the preceding paragraph. In particular if \(p/b\to0\) the interval would have excess \(\Omega(b)\), impossible. Thus \(p\gtrsim b\) uniformly. Choose an attaining slot e. Its individual excess satisfies
\[
                  e(A_e)\le R^5+\epsilon b+O_\epsilon(R^2)
\]
for every fixed \(\epsilon>0\). Indeed [the individual slot estimate](short_route_agreement.md#1-the-cost-of-a-circuit-union) gives excess at least \(-\epsilon p_f-C_\epsilon\) for every other slot f. The proof there is individual to the raw terms of a slot and needs no short route assumption for this estimate. Add their attaining intervals to the interval of e. This proves (2) since \(b>L_0\gg R^5\). Every chosen logical slot has at least \(p-1\) physical interior sites. The claimed volume follows. Apply [the private descent](private_rigid.md#1-menus-and-conclusion) separately to each e to get the claimed open rigid descendants. Incomparable branches have disjoint open interiors, though their exterior sites need not be distinct.

These estimates measure the prices and volume demanded by the large surviving class. They do not bound all logical circumferences. Even a single high-priced attachment per station, always ending at the **same** excluded site, is compatible with the label count. The support and scale implications use written earlier results, not a proof assistant.


The [finite controls](check_weighted_receiver_mass.py) and [receipt](check_weighted_receiver_mass.txt) check the cyclic-label residue computation, directional segment losses, image collisions and exponent margins. They do not verify the graph-theoretic or asymptotic dependencies.
