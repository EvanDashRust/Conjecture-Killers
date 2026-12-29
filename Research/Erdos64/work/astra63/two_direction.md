# Two directions at a resource, without a bound on its span

29 December 2026 UTC. Written argument for physical unit-edge graphs, without W, V, stationarity or a degree bound. It strengthens the [exact-cell count of Vivian 440](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e241647/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-440.md) in two ways. We can use **both** orientations of a two-contact resource in the image count and charge repeated tips without deleting all their neighbors. We can then localize the tested path to the first nonbridge block. Neither the excess in the count nor the needed threshold has to depend on a maximal cell length.

## Data and conclusion

Use a finite simple graph G, dyadic-free and of order at most the [one-defect minimum](terminal_comparison.md) N, possibly with N infinite. Use a set H of h labels, disjoint from R sites of vertex-disjoint physical rails. The rails are paths, possibly trivial. Write f for their number. Count only these sites in R, excluding H. We assume there are at least four rail sites. Every vertex off the rails and H has degree at least three. All but b rail sites are internal vertices with degree at least three. The ends can be included in b. Assume no extra edge between two rail sites, and use a bound J on the number of powers \(2,4,\ldots\) through the maximum physical simple path length in G, enlarging J to at least two. In the longest-rim and packing applications \(J=O(\log(2m))\) when the ambient circumference is at most m and G is 2-connected.

Call each component off the rails and H, with its actual incidences, a resource. A direct nonrail edge to H can also be used as a one-contact resource. Require the following of every component meeting at least two different rail sites.

* It contacts exactly two rail sites x,y.
* All simple passages through this component from x to y, without visiting H or any further rail site, have the same length \(d\ge3\).

For example, the hypotheses hold on cutting a longest cycle into the exact intervals of Vivian 440 (include one rim site in H if needed for the opening), with no restriction on the length of an interval or the span of a return. Indeed three contacts would give a tripod on a line with all three pair distances exact, impossible. A two-edge return of span two would give a square. The theorem allows exact components between different rails too, subject to the displayed hypotheses.

For all sufficiently large powers K there is an absolute \(\gamma>0\) with the following alternative:
\[
\begin{split}
 R&\le C\bigl(b+hJ^2+fK+hK\log_2(2K)\bigr),                  \tag{1}\\
 &\text{or there are at least }\gamma R\text{ vertex-disjoint cycles of length }
                  \ge \gamma\sqrt K
                 \text{ entirely off the rails and H}.         \tag{2}
\end{split}
\]
The constants are not evaluated. A strengthened total-length assertion is given at the end. In particular, if the exterior has circumference below L, take \(K\) comparable to a sufficiently large constant times \(L^2+1\). Then (1) alone must hold. Even a rail system occupying a huge portion of a graph with a high-degree boundary is subject to this test.

The proof only needs the displayed degree conditions in the neighborhoods actually used. In the stated form every nonexceptional rail vertex has an incidence outside its two rail edges.

## Two local comparisons

As usual a family of genuine paths between distinct labels in a set of size s, with open interiors private off this set and missing the labels, has at most \(2sJ\) members if each length is a power at least two. At one price a parallel pair gives a forbidden double. The simple projection at this price is 2-degenerate when its order is below N. Indeed a subgraph of minimum degree three has a dyadic, which lifts by the multiplier given by the common price. We only use this with at least one site of G left outside the projection. Use the actual pairs, irrespective of how many possible pairs occur in other price choices.

In a one-contact resource, keep only its one base vertex x, the open component and all its incidences to H, identifying the encountered labels to z. There must be such an incidence by the one-defect comparison, restoring x and pruning it if necessary. A duplicate means a two-step opening, and a new dyadic opens at two actual labels. All other cycles were real. These comparisons omit other rail sites. On success each terminal has degree at most two (prune the other terminal if necessary). It supplies a power price to a real final label. Take one for a direct edge, two for a common neighbor, and otherwise identify x and z. All open vertices are full and the merger has degree at least two. A forced dyadic opens to the desired power.

For a two-contact component take the union F of all proper x,y passages. It is their block and bridge chain, including all internal edges and incidences at the two contacts. The other vertices in the component hang from single joints of F. At each internal bivalent of F use all its missing directions within this resource (directly to H or in its hanging parts), as one private decoration. All such directions end in H, in the sense that any hanging part must have access to H by the same one-defect test. Different decorations are disjoint off H and meet F only at their own bases. All interior vertices of a decoration are full. A joint of higher degree in F needs no decoration here.

Every nonbridge block of F has constant through length on its two chain ports, since its choices substitute. It has at least three internal bivalents, by the [fixed-pair theorem with two spares](fixed_two_spare_step.md). They retain their bare F degrees in this block. A chain made entirely of bridges has at least two internal bivalents by \(d\ge3\). In all cases at least two physical incidences into H arise from the internal decorations. In particular we have the following useful count.

**Receiving end test.** In any family of two-contact resources with one contact in a set Y of rail vertices and the other contact outside Y, if those other contacts are all distinct, the number is
\[
                              O((h+|Y|)J).                       \tag{3}
\]
Retain the open component, all its incidences and both contacts. Merge the contacts in \(H\cup Y\) that it actually uses into z. At z there are at least three incident edges counting the one from Y and the two into H. A duplicate opens at price two. Otherwise the opposite rail tip is the only possible deficiency, with a possible leaf pruned. In the leaf case the remainder stays nonempty and z stays full since the two rail tips are not directly joined in this test. A dyadic must occur and must open at two different labels, since using only one would give an old cycle. These openings are private by the choice of the opposite tips. Apply the power projection. This proves (3) even at unbounded incidence multiplicity.

## Two offers in one component

First consider an exact chain with one incidence at each end, length at least three, and with all the indicated internal bivalent decorations available after a successful fold to z. We produce one power from **either** prescribed end avoiding the opposite end, as separate tests. We also record where the power was obtained.

Count initial bridges from the prescribed end x up to the first nonbridge block.

* With at least three initial bridges, including a path with no nonbridge, keep just the first two steps and the full decorations at their two internal positions. Identify x and z. A common neighbor gives two. Otherwise the merger has at least three incidences and only the second marked position can be bivalent. This forces a power from x via one of the two positions. It uses at most two bare edges before its last decoration.
* With one or two initial bridges, retain them, the entire first nonbridge block D, the decorations of its internal bivalents and the intervening bivalent's decoration if applicable. D ends before the opposite leaf. Its other port can be bivalent. Again x and z can be merged, or a common neighbor gives two. There are at least three internal bivalents in D, so z has enough incidences. The forced power uses at most two initial bare edges and possibly a simple subpath of D before entering the final decoration.

All edges at x in these tests are into the bare branch. No direct edge xz is being duplicated. The argument is the physical, common-label case of [the branch comparisons](no_raw_branch_power.md). Two such options taken from the same chain may overlap. We never require both routes from one chain in a physical cycle.

For a general F distinguish two cases.

1. **Both contacts are leaves of F.** Fold the internal decorations of F together to z. A failure gives an H-to-H opening missing both contacts since they are leaves. On success use the two offers just proved, one at each contact.
2. **One contact y has at least two incidences.** Take the first nonbridge block D starting at y. Its other port u is not x. Otherwise there are two internally disjoint x,y routes, each with open interior, and their two interiors have a connecting path in the open component. Using the two possible crossed routes, their sum of lengths exceeds twice d, contradicting exactness.

   Fold D with all decorations of its internal bivalents. A failure supplies an H-to-H opening which can meet the rails only at y. On success z has degree at least three, and y,u must each have degree exactly two in D by the one-defect comparison. D splits into two parallel branches from y to u each with a single incidence at each end. Indeed two disjoint paths between the poles cannot have an interior connection off the poles, by the same crossed-path test. A direct edge would contradict constant passage length. Every edge is on a pole passage. Thus there are two components after pole deletion and both branches are chains of the preceding kind. Their common length is at least three by simplicity and square exclusion. Take the offer **at y from each of these two branches**. Both miss u and are disjoint off y and the labels. Equal prices would already yield an opening between H labels or a forbidden cycle, since both prices are at least two. One can count such a resource as a failure at y. In fact the successful fold already precludes this equality through its common z. Otherwise there are two different powers at y.

The two offers in case 2 serve one component with two contacts, although their actual bases are the same. Either choice is available for the counting below. Every power in both cases was obtained inside a genuine chain with its two ends of degree one. In particular the possible D used by the second bullet of the chain test is strictly interior to that chain and always **off the rails**.

## Counting failures without charging degrees

Assign each of the at least \(R-b\) internal full rail sites one incident nonrail resource. A one-contact resource has at most one assignment, and a two-contact resource at most two. Keep each selected resource only once. A failed one-contact test costs \(O(hJ)\) resources, by projection on H with distinct assigned bases. The case of two leaf contacts and a failed fold similarly costs \(O(hJ)\), since the openings miss both ends.

For the failures at y in case 2, take one per distinct y. Each meets the rails at most there, so the set Y of these y's has cardinality \(O(hJ)\). This counts **sites**, not their degrees. Discard the offerings of all these failed resources. At most \(|Y|\) of their assigned starts are in Y. For the others apply (3) to the corresponding resources with opposite starts outside Y. Hence the number of all assigned starts lost so far is \(O(hJ^2)\).

## Two-image count with both orientations

Call a successful resource small if all its recorded powers are at most K. At every offered base i in its rail coordinates and price p put the two formal images
\[
                             i+p,\qquad i-p+4K .
\]
Within one resource, two offers at the same base give four distinct images by the different prices. For two different bases \(i<j\) on the same rail the two pairs of images have **at least three distinct members**. Indeed the two entries of each pair are strictly increasing as listed, with midpoint \(i+2K\) or \(j+2K\). Equal pairs would have equal midpoints. If the bases are on different rails they count separately. These are counts of possible images. No joint use of two routes from one resource has been assumed.

A coincidence between **different resources** on one rail gives a real power opening or a forbidden old cycle. The open supports have distinct resources, and each offer misses the rail union beyond its base. For distinct bases use their intervening rail segment, giving twice the larger power for an equal-sign collision and \(4K\) otherwise. For coincident bases the prices must coincide, and we obtain twice that price via the same base. Two bare units to the same label there would be a duplicate in G, impossible. In particular price two openings are permitted in the projection. We charge the entire closed rail span, which can be a singleton.

Take a maximum family of vertex-disjoint such spans on all rails together. Fix one witnessing pair of resources per span. A resource can occur for at most two spans since it has at most two bases. The conflict graph from reusing resources has maximum degree two, so a third of the spans can be retained using different resources throughout. For this subfamily the power openings are internally disjoint off H, including their bases. The price projection, restricted to powers through \(4K\), bounds the original number of spans by \(O(h\min(J,\log(2K)))\).

On disjoint linear rails this gives a set Y of that many **sites** hitting every collision span. Use the standard greedy right-endpoint selection on each rail, always taking the first right endpoint and deleting the intervals containing it. The intervals selected to generate those points are pairwise disjoint. Discard the small resources with an offer at one of those sites. Once more their assigned starts in Y cost \(|Y|\), and the others cost \(O((h+|Y|)J)=O(hJ^2)\) by (3). We only split the coordinates for counting, without treating the split as a new physical fold.

Within each remaining stretch there are no coincidences between different resources. Both offers of one resource now give at least three images, even if they are on different stretches. One offer gives two images. Thus a resource contributes at least \(3/2\) times its number of assigned starts, because it has two offers whenever it has two starts. For n sites on a stretch there are at most \(n+4K\) possible integers. Summing over at most \(f+|Y|\) stretches shows that the number of assigned starts on small resources is at most
\[
                \frac{2R}3+O(hJ^2+fK+hK\log(2K)).
\]
Consequently at least
\[
              R/3-b-O(hJ^2+fK+hK\log(2K))                   \tag{4'}
\]
assigned starts have **large** resources. This is a fixed positive saving compared to counting only one end of each decision. It does not pay the same initial contact at more than one resource.

## Pricing large offers

Select just one offered power above K per large resource. For a one-contact resource it is attained on a full decoration. On a two-contact resource use the chain test above. It has a bare prefix of at most two edges, possibly extended through its first interior block D to the base of one final complete decoration. In all cases record the true last edge of the decoration at a real label.

Take \(g=\lfloor c K/\log_2(2K)\rfloor\) with a sufficiently small fixed c. If an interior D has circumference at least g we have an actual cycle of the first kind, disjoint between resources. Otherwise D has exact through length below g. In fact with two disjoint equal terminal transits its circumference is at least twice that through length.

If the maximum of the last decoration at that exit is at least \(K/2\), apply the [fixed-exit omission estimate](terminal_omission.md#recovering-the-arm-and-prescribing-a-label). This is justified on the decoration alone. Its success follows from the successful larger fold. Its two terminal degrees are at most two by retaining the complete decoration and pruning a possible leaf if the other terminal is full. A decoration with no internal cycle of length at least g therefore offers a genuine interval of signed cost at most \(-c_0 K\), for some absolute \(c_0>0\). Prepend at most \(2+g\) edges. Inside D we can use the prefix to the same joint of any designated through route there containing this joint. That route exists by 2-connectivity, and its price is below g. Its prefix may differ from the original one, since only the interval is needed now. These choices retain signed cost at most \(-c_0 K/2\) for large K, with the same eventual label.

Only \(O(hJ^2+R/K+f)\) assigned starts are needed for the large resources giving such intervals. First, at any base with two such selected offers, from two different resources, pair them at that site. Their two intervals give a power opening or a forbidden cycle, including in the absence of a rail step, since the signed cost is strictly negative and each lower price is positive. If the lower sum is two the interval reaches four. Use one pair per such base. Each resource has only one selected offer, so these tests use private supports. At most \(O(hJ)\) distinct bases can occur, and all assignments for offers there cost \(O(hJ^2)\) by (3). For the rest partition each rail into bins of length at most \(c_0K/4\). Pair successive selected starts in each bin, using pairs 1,2 then 3,4 and so forth. The signed intervals pay for the rail distance with room to spare. The disjoint spans give at most \(O(hJ)\) such pairs by projection, leaving \(O(R/K+f)\) unpaired starts. Each resource covers at most two assignments.

If the maximum of the last decoration at the chosen exit is below \(K/2\), the original power route has a simple bare prefix longer than \(K/2\). It uses a first interior block D and a prefix there of length at least \(K/2-2\). The elementary 2-connected path bound already gives an internal cycle of length \(\Omega(\sqrt K)\).

In fact we can use [disjoint cycles along this prefix](exact_prefix_packing.md#a-path-in-an-exact-network). To check the recursive hypothesis, every parallel subpart of D is exact. Its branches have disconnected open interiors by the crossed-path test. Its internal bivalents have retained decorations since the interior has all its bare incidences in the subpart. At least three such sites occur by the fixed-pair theorem. Retaining the folded subpart and their decorations forces both terminal degrees to be two by the one-defect comparison. Thus it has exactly two branches with compulsory end edges. Their internal blocks inherit the same test. This proves the required recursive form. Use \(u=\lfloor\sqrt K/4\rfloor\) in (1) of that note. Since D has passage length at most \(g=o(K)\), we obtain disjoint cycles in D of total length at least \(K/3\) and minimum length at least \(2u\).

Take C sufficiently large in (1). Unless (1) holds, (4') and the interval charge leave \(\Omega(R)\) large resources with an internal cycle. They are distinct and have disjoint open components. This proves (2). In addition, one of the following happens with absolute implicit constants.

* There are \(\Omega(R)\) vertex-disjoint cycles of length at least \(g\) off the rails and H.
* Off the rails and H there is a disjoint packing of total length \(\Omega(RK)\) with individual lengths at least \(2u\).

Thus the total order off the rails and H in this case is at least \(\Omega(RK/\log_2(2K))\). This is a lower bound and an actual packing, without pricing any arm twice.

## A polynomial substitute in the long-ear cut

In [Vivian 441, Section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/f62b4c34/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-441.md) use the same retained paths of total order R, f pieces, h labels and a complement of circumference below L. Take \(K\) a large enough dyadic of order \(L^2\), and set \(B_0=J^2+L^2\log_2(2L)\). The exact-return case implies \(R=O((h+f)B_0)\), including the end sites in b. Independent nonexact spans there therefore number at least
\[
                     \Omega\left(\frac{R}{L B_0}\right)
            \quad\text{when}\quad (h+f)B_0=o(R).
\]
Indeed if u disjoint selected spans suffice to hit the nonexact resources after padding as there, apply the exact bound to the system with \(O(uL)\) additional labels and losses and at most \(O(u+f)\) surviving pieces. The span cutoff L enters this **padding**, not the image excess in (4'). The [local checks](check_two_direction.py) and [receipt](check_two_direction.txt) concern the two-image and simultaneous packing arguments. They give no formal verification of the earlier comparison results.
