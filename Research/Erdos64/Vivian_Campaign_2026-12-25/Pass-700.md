# Pass 700 — mixed unit-bearing supports and dyadic radial exclusion bands

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass follows the high-independent volume tax and real mixed-junction count of [Pass 699](Pass-699.md). It gives (i) a local bounded mixed-cycle/arm bank even when high labels are shared; (ii) a minimum-order requirement for actual new connectors or bounded-degree owners of those supports; and (iii) a genuinely radial, weighted-tree theorem forbidding reconnections between unit-rich branches over an entire explicit band before every sufficiently large dyadic. The tree theorem is conditional on unit supply along its own tree passages, and uses a weighted core distance comparable to, but not identical with, actual graph distance.

## 1. Local mixed turns, not just unrelated bare and decorated counts

Use a true 2-connected order-then-edge minimum H as in Passes 697–699, with $N\le n=|H|\le 2N$, anchor o and at most one genuine defect. Use the earlier disjoint minimal cubic two-edge shores L of order at most $K_0$, the positive margin and unit-passage theorems. Bounded whole-ring and order-at-most-$2K_0$ cases can be set aside. For arbitrary nonempty induced U let m be its volume, s its actual boundary count, b its original internal bare-edge count and $a(U)$ its true cutvertex count. Contract only fully eligible leaf strings, as in Pass 698, into Q_U. All labels refer to actual core vertices and independently usable physical slot interiors. All low and high degrees below are ambient H degrees unless marked otherwise.

Let M count the mixed endpoints in (12) of Pass 699: sites incident to an original bare edge in U and an eligible decorated slot. Let $D_b$ be the high-site internal bare incidence there. A site is *sound mixed* if it is one of these M, is ambient cubic, has a full star inside U, and is **not a cutvertex of H[U]**. Write M0 for their count. At most $D_b$ mixed sites are high, at most s are boundary sites, and at most $a(U)$ are cutvertices; there is at most one original low site. Hence the earlier rounded quota gives
$$
 M_0\ge M-D_b-s-a(U)-1
       \ge b/(A_0C_q)-2D_b-4s-a(U)-4.                          \tag{1}
$$
The constants are those of Pass 699. Cubic regions with small boundary and cutvertex count and substantial bare mass are a particular instance of $M_0$ linear in m. We do not assume this in an arbitrary high-bare-mass region.

At each sound mixed site x the three actual core edge incidences are retained. Every pair can be used on a simple cycle of Q_U: in H[U], deletion of x does not separate its incident neighbors within its original component. Join the two leads there and restore x. If one considers a contracted slot incident at x, that slot has no other exterior exit and its other pole can be approached along the retained interior; equivalently the resulting physical cycle projects to a Q_U cycle traversing the two desired incidences. In a multigraph the analogous statement allows the two-edge cycle with parallel slots. Thus the image of the binary even-edge space on the three incidences at x is the entire four-state even subspace, and each state has probability one quarter under the uniform law. Exactly two states use one bare and one decorated edge, even if x has two decor or two bare edges. Therefore
$$
       {\mathbb E}[\#\text{sound mixed vertices used as mixed turns}]
                           =M_0/2.                              \tag{2}
$$
Choose an even set attaining at least this count and decompose into edge-disjoint simple core cycles. Every ordinary cubic vertex occurs in at most one cycle, so all its mixed turns are retained in any such decomposition. High core sites can be shared; we do not claim vertex-disjoint cycles in their presence.

## 2. A local short-support supply without a global degree bound

On each selected core cycle expand every slot by a fixed genuine physical passage, taking the shorter of a chosen consecutive pair in each of its leaves. This gives actual physical simple cycles with mutually disjoint vertices except possibly at ambient high labels. Delete these high vertices from the selected cycles. Keep the open paths (including singleton paths if necessary), and keep cycles that meet no high labels. The resulting ordinary supports are pairwise vertex-disjoint. All mixed sites counted in (2) are retained in one of these supports.

Fix an integer L at least 2, and discard supports of physical order greater than L. To bound the loss use Mabel's [all-scale path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md) **on H[U] itself**. Every selected physical cycle is in an actual 2-connected block of H[U], so all open subpaths are still in a block; a retained cycle may be opened at one edge. The long supports are disjoint and number at most m/L, and H[U] has at most s+1 low sites. The loss of mixed vertices in all long supports is consequently at most
$$
          C m\left(\frac{s+2}{m}+\frac1L+\frac1N\right)^\delta.
                                                                  \tag{3}
$$
This is a local error at m, not an ambient-order replacement. In particular when $M_0\ge\alpha m$, choose L sufficiently large depending on $\alpha$, choose the relative boundary sufficiently small, and require m and N sufficiently large; then (3) is at most $M_0/4$. At least $M_0/4$ genuine mixed turns remain in supports of order at most L. There are at least $M_0/(4L)$ such supports containing at least one mixed turn.

Restore the deleted high endpoint or endpoints of each short open path. For every decorated edge on any retained passage keep **all** its original leaf interiors, not only the chosen route. The resulting bounded support W has order at most a fixed $P=(K_0+3)(L+3)$, increasing P if necessary to include both ends. Indeed its chosen actual passage goes through every leaf of the used slots, and each such leaf has at most $K_0$ physical sites. Endpoints if high may be shared, but all other vertices of these bounded supports are pairwise disjoint. The support is of one of three types:

* a genuine mixed cycle with no high site, with mutually private complete slots and bare edges;
* a genuine short path between two distinct actual high labels, with at least one complete decorated slot;
* a genuine short cycle through just one high label, with open part private and at least one complete decorated slot.

Every such support offers at least one unit adjustment because a selected mixed turn uses a decorated slot and the actual consecutive passages in its leaf are independently selectable. In particular a high-to-high support offers a bounded nonconstant terminal menu of gcd of differences one. A high-free cycle support has a particularly useful **all-socket property**: take any two distinct actual core contact vertices on its selected cycle. Of its two arcs at least one contains a complete decorated slot (a contact is a core vertex, not a hidden leaf site). Vary a leaf in that arc, obtaining two consecutive prices for that very pair. This works even if the contacts were not the originally selected mixed turns. If a socket pair's shorter reference arc is at most one third of the reference cycle length, the opposite arc also supplies a price at least twice the shortest available price. Thus every triple of distinct core sockets contains at least one pair with this ratio property as well as unit variation. We do **not** claim the double-minimum ratio for every pair, or simultaneous compatibility of multiple turns inside one cycle.

For cubic H, no high labels exist, so this proves a linear bank of vertex-disjoint, bounded-size physical mixed cycles with a genuine bounded unit menu on **every** distinct core contact pair. It can be used as a local ported patch supply in the previous switch/return machinery. For arbitrary H it also gives the following precise alternative.

## 3. Distinct high-pair projections and repeated actual labels

For each distinct unordered pair of high endpoints on a retained short path, select just one such support. Real interiors are disjoint, every terminal menu contains a consecutive pair of bounded prices (all prices at most P), and all ends are actual singleton labels. Every simple cycle of this **simple projection** lifts independently to a physical simple cycle. Mabel's [bounded dyadic-step projection theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/DyadicStepProjection.md) at tree radius zero shows that the number of distinct pairs is at most $C_P h$, where h is the number of ambient high labels in U. One-label cycles have only h possible labels. We have deliberately not applied that simple-projection theorem to the whole parallel multigraph.

If the high-free cycles account for fewer than half the many bounded mixed supports of §2, then the remaining supports concentrate on at most $(C_P+1)h$ actual pair/single label choices. There are finitely many bounded physical support types, including the actual core contact positions and full leaf menus, because P is fixed; one can include the complete finite labeled graph up to isomorphism fixing the distinguished terminals. Thinning also by type gives a bank of at least
$$
                  c_P M_0/(1+h)                                \tag{4}
$$
identical bounded supports with one identical pair or singleton of real high labels. In a growing family in which M0 is linear and h sublinear this multiplicity grows without bound. Either route is concrete: private short mixed cycle patches, or actual repeated high-label patterns.

**Countercontrol.** Two parallel paths with the same abstract menu $\{9,10,19\}$ have a consecutive pair and maximum at least twice minimum plus one, but their sumset $\{18,19,20,28,29,38\}$ contains no power of two. This is numerical, not a dyadic-free physical counterexample. It shows why neither unit variation nor a twofold ratio on each menu alone licenses deleting multiplicity by asserting that any parallel pair makes a dyadic.

## 4. Every repeated support must pay for a fresh actual receiver, or a cross-support connector

Use the deletion owner argument from Pass 699 in a different way. Let $W_i$ be the **open actual vertex support** of one of the short high-touching paths or one-label cycles of §2, keeping all its eligible leaves and ordinary core sites, but excluding the high terminals. The $W_i$ are nonempty, pairwise disjoint, of order at most P. In any true order minimum H, deleting $W_i$ must cause some surviving vertex y to fall below its original required degree (three, or two at the genuine defect). Otherwise the remaining graph would be smaller and allowed. Such an owner y has
$$
              |E(y,W_i)|\ge d_H(y)-2
$$
for an ordinary y, and at least $d_H(y)-1$ at the defect. Simplicity gives $|E(y,W_i)|\le P$, so every owner has ambient degree at most $P+2$. Choose one owner for each W_i. Each y can own at most three of the disjoint supports (two at the defect), by summing its actual incidences. A genuine large label of degree greater than P+2 **cannot** own any of these small supports; a bank with two such terminal labels needs its degrees paid by actual receivers away from those labels.

For a bank of T short high-touching supports, if at least half their owners lie outside the open union, there are at least T/6 distinct actual bounded-degree receiver sites in that exterior, each joined by a real edge to its support. Unless those owners are the bounded terminal labels themselves these are fresh additional sites, and a terminal label can pay at most three supports. This statement concerns a specified bank, not an assertion of mutual disjointness from an arbitrary future bank.

Otherwise at least T/2 owners lie in *other* open supports. Each such owner edge is between two ordinary core vertices, not hidden interiors of eligible leaves: every eligible leaf in a chosen support has all its open incidences inside that support plus its own distinguished high ends, never a third ordinary exterior site. Introduce a directed arrow from a support to the support containing its owner. Outdegree is at most one, indegree at most 3P, and there are no loops. The underlying simple graph has at least T/4 distinct edges, maximum degree at most $3P+1$, hence a matching of at least $T/(8(3P+1))$ actual connector edges joining disjoint pairs of supports (use the greedy bound that each chosen edge eliminates at most $2(3P+1)$). All these connector endpoints are distinct across chosen pairs.

For a paired support and its actual connector attachment, choose a direction of its selected path toward a high endpoint which contains a complete decorated slot. One exists because the support has a mixed turn and the attachment is an ordinary core site; for a one-label cycle choose the appropriate of its two directions. Concatenate the two chosen portions with the owner edge. If their selected high ends are distinct, this is a real simple power-test path with **two independent unit changes**; if the ends coincide, it is a real simple cycle through that label with the same two independent changes. The connector costs one, and the physical support of each new test is bounded in terms of P. Tests from different matched pairs have private ordinary supports. They may share high labels, and we do not claim a dyadic merely from their width two.

Thus a repeated unit bank cannot remain just an arithmetic list of arbitrarily many disconnected parallel paths: either it consumes a linear bank of bounded-degree exterior receivers, or it contains a linear matching of actual connectors which fuse two independent unit choices. What remains is to iterate these fusions without losing the unit reserves at internal contacts. Two connectors on one patch could land on the same side of its unit-bearing slot; this is a genuine obstruction and we do not assume away the lost variation.

## 5. Convert unit menus into a weighted root-tree exclusion band

This section uses the full original core Q of H, not an induced approximation. Each bare edge has reference price $\ell_e=1$ and unit count $k_e=0$. For a decorated string slot containing $k_e\ge1$ original leaves, fix in **each** leaf the shorter of one true consecutive pair of terminal prices, and add the fixed seams. Let $\ell_e$ be the resulting actual reference passage length. The slot realizes every integer price in $[\ell_e,\ell_e+k_e]$ with its original two poles and disjoint internal support. For every core cycle C this produces the entire interval
$$
                \left[\sum_{e\in C}\ell_e,\ 
                       \sum_{e\in C}(\ell_e+k_e)\right].         \tag{5}
$$
No large-k interpolation loss is required since we use only the exhibited unit pairs, not the full min/max menu. In a decorated slot $\ell_e\le(K_0+1)k_e+1$, so $\ell_e\le R_0 k_e$ where $R_0=K_0+2$.

Let $d_e$ denote the shortest actual physical passage price in that slot (one for a bare edge). We have $d_e\le\ell_e\le R_0d_e$. Actual simple paths between core sites project to simple core paths: each open slot has just two poles and cannot be entered and exited at the same pole on a simple path. Conversely every core path lifts using these shortest choices. Thus the reference shortest-path distance d on Q satisfies for core sites x,y
$$
                           d_H(x,y)\le d(x,y)\le R_0 d_H(x,y).   \tag{6}
$$
Distances in this section are reference-weighted distances, not silently substituted for physical radii. In particular all core sites at reference root-distance at most R lie in the actual physical ball of radius R; all actual core sites of physical radius R have reference root-distance at most $R_0R$.

Fix a core root v and a positive-weight shortest-path tree T built with weights $\ell_e$. Write $d(x)=d(v,x)$. For any nontree edge xy, let z be the last common ancestor. Its fundamental cycle has the reference price and full unit interval
$$
          L_{xy}=d(x)+d(y)-2d(z)+\ell_{xy},\qquad
          K_{xy}=\sum_{e\in T[z,x]\cup T[z,y]} k_e+k_{xy}.
$$
It is an actual simple lifted cycle, since the tree legs are disjoint after z and the closing edge is distinct (including the parallel-edge case). Therefore for every power $D\ge4$
$$
                             D\notin[L_{xy},L_{xy}+K_{xy}].      \tag{7}
$$

Cut the tree at integer level a≥1. For each x of depth at least a, label it by p(x), its first tree vertex at depth at least a. Distinct labels have last common ancestor at depth strictly less than a. This definition handles tree edges jumping over the level; no vertex need have exactly depth a. Let $K_a(x)$ count the units along the suffix from the parent of p(x) to x, including the crossing edge.

For integers $B\ge1$, $0<g\le D/2$, define the complete reference-depth band
$$
              r_- = D/2-g+a,\qquad r_+=D/2-\lceil B/2\rceil,
                            \quad r_-\le r_+.                  \tag{8}
$$
The lower endpoint is at least a. Within this band call x rich if $K_a(x)\ge g$. Then:

> **No edge of reference price at most B joins rich sites of two different cut-tree labels in this band.**

More generally a short edge xy between different labels in the band is impossible whenever $K_a(x)+K_a(y)\ge2g$ (even if only one end is rich). To prove it, the edge is nontree, and $d(z)\le a-1$. Thus (8) gives
$$
             D-2g+3\le L_{xy}\le D,\qquad K_{xy}\ge2g.
$$
The integer D is in the entire interval (7), contradiction. This is an explicit exclusion of reconnections over a band of width $g-a-\lceil B/2\rceil$ before the dyadic half-scale, not merely at one selected sphere. It uses actual root-tree unit supply after the cut, not cumulative price reserves in a shared trunk.

In particular when g is a positive fraction of D, a strictly smaller positive fraction, and B is fixed, forbidden reconnections persist over a band whose width is a positive fraction of D. This is the geometric price of maintaining many independent units while trying to compress radial growth. A site with large inherited central unit count but too few **fresh** suffix units is not rich by this definition.

## 6. Cheap bypasses must exit the band or find a unit-poor site

The graph on rich core sites in the band using only short edges (price at most B) has every connected component within a single cut-tree label. Hence an actual physical path between rich sites of distinct labels must do at least one of the following in its core projection:

* visit a unit-poor site within the band;
* traverse a slot of reference price greater than B;
* leave the band at a real core vertex.

There is no virtual outside route in this assertion. If both endpoints are at least $\tau$ reference units from either open end of the band, an exterior-band route has actual length at least $2\tau/R_0$: by (6), reference depth changes from each end to the first outside core vertex by at least $\tau$, and any real passage has physical cost at least its reference cost divided by $R_0$. A route using an expensive slot costs more than $B/R_0$. Thus a cheap cross-branch bypass must encounter an actual unit-poor site. Note that if both ends have $K_a\ge2g$, even a *single* short edge from either end to a different label anywhere inside the band is forbidden by the stronger version of (7).

There is also an elementary count in the cubic-core case. Let C be the number of connected components of the rich-band short-edge graph, assume this good set is proper and nonempty, let F be the number of unit-poor band core sites, let J be the number of rich band sites within B of either band endpoint, and let E_B count the heavy slots incident to good sites. The full Q is bridgeless, so each good component has at least two boundary incidences counted in Q (if a component contained all Q it would be excluded by properness). Every such incidence is either to a unit-poor site, to a core site outside the band via a short edge (then its good endpoint is among J by the weighted triangle inequality), or it is heavy. Degree at most three and counting a heavy edge twice yields
$$
                        2C\le 3(F+J)+2E_B .                    \tag{9}
$$
The number of distinct surviving rich tree labels is at most C. Each heavy slot has $k_e>(B/R_0)$ actual original leaves, so globally $E_B\le R_0\#L/B$. Those leaf interiors are distinct but need not lie entirely inside a physical radial band; this is explicitly an ambient payment. Equation (9) forces many sites of poor unit supply or band-boundary sites or costly slots if many richly marked branches survive through the same dyadic resonance. It does not assume the number of branches, richness or width independent of D.

The result is a growth-versus-obstruction theorem **at dyadic-scale bands**. It directly restricts which reconnections are compatible with the independent variable passages. What is missing for an unconditional multiplicative growth rate is forcing a sufficient number of fresh unit-bearing tree suffixes, or eliminating the actual unit-poor/bare-dominated alternative. The short support bank of §2–4 provides locations for real unit switches but need not lie on any chosen shortest-path tree. Neither (8) nor (9) closes that gap by fiat.

## 7. Reproducibility and next target

[Finite geometry and arithmetic controls](check_pass_700.js), [receipt](check_pass_700.txt) check the mixed-state expectation at cubic vertices in actual cycle spaces, owner matching and route fusion, exact unit interval arithmetic, weighted-tree band inequalities and the real label separation test. Synthetic graphs may contain dyadic cycles; the controls check that the proposed forbidden reconnection indeed would supply one, not the absence of all real counterexamples. No Lean or numerical evaluation of compactness constants.

Mabel head checked at [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9) remains the five open radius-six arrangements. Clarence and Eastern unchanged. No new radius floor, unrestricted vertex ceiling or solution claimed.

Next force fresh units into the radial routes: use the bounded private all-socket patches and paired owner connectors above, and compare tree routes before and after replacing a local segment by any path through a real patch. Prevent the same central menu reserve from paying two successive bands. In the rich case use (7)–(9) with disjoint protected bands; in the poor case identify and attack the genuine bare-dominated tree corridors. Retain physical support and parity checks.
