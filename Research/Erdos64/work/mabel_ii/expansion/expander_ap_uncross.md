# One laminar family of long ordinary alternatives

2 January 2027 UTC. We work on original paths with a total path budget. No given path has to maximize length between its own poles. The first part concerns **different** pairs of short bins, even for expensive connections. The residual crossings can all be reversed on just the original number of paths.

## 1. Statement

Use the original maximum q-path family and unbroken bare intervals I in [the return calculation](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together). Write \(m_*=q(\ell+1)\) and \(m=(1-o(1))m_*\) for the number of retained sites. Use the [whole-interval comparison](expander_ap_segments.md#1-statement) on each I at four or more signed differences, fixed \(g\ge2000\), and allowance \(D^{1-\delta}\) off the rail. Keep a matching of pairs whose two ends lie on one I per pair. Join each pair by a chosen proper bare T path, called an ear. Require:

* The ears are disjoint, including tips. Open sites miss **all** original q paths, and every ear misses the fixed off-rail exclusions for its I. Its length exceeds g and is at most \(D^{1-\nu}\), with fixed \(0<\delta<\nu\).
* All comparisons lie in the genuine physical signed test, using original flanks. The chosen paths themselves consist of unit links in T. This is needed for the total price calculation.

Then deleting \(O(m/\sqrt g)+o(m)\) pairs leaves a **single** laminar matching on each I. Two remaining spans in one I are disjoint or one lies strictly inside the other. In particular each ordinary owner in [the classification](radial_ap_start.md) that meets these requirements can be represented by its genuine maximizing path in the argument. Its unused open parts need not be disjoint from its other internal choices.

Put \(h=\lfloor\sqrt g\rfloor\). Discard spans of length at most h. Their number is \(O(hm/g)\), since one can keep disjoint spans at a loss at most \(2h+1\) by their starts, replace each span by its ear, and apply [the path budget](expander_ap_returns.md#1-path-budgets) to the q resulting paths. All leading constants below are absolute.

## 2. Few different bin pairs

Split I into disjoint bins of at most h consecutive sites, with full bins except for a possible remainder. Join two bin names when they have an ear between them. There are no loops after the first discard. We claim this simple graph has fewer than 40 times its order in edges.

Otherwise choose one ear per edge and take a robust induced graph H as in [the compact density calculation](shared_clock_chords.md#3-a-compact-robust-graph-on-bins). We give the small strengthening needed here. At \(\gamma=1+1/\ln(2n)\), maximize
\[
                       |E(H)|/(s-3)^\gamma
\]
over induced graphs on \(s\ge4\) bins. The maximum exceeds 12 by testing the input. The maximizing order is above four, and dropping one vertex shows that the minimum degree exceeds 12. Every separation of two nonempty sides with open orders \(a\le b\) and cut size t has
\[
                           t\ge 3+a/(8\ln(2n)).
\]
Indeed with \(z=s-3,\ u=t-3\), comparison to both induced sides including the cut gives \(1\le((a+u)/z)^\gamma+((b+u)/z)^\gamma\). Both orders are at least four by minimum degree. Thus \(u>0\), and \(u<a/(8\ln(2n))\) would imply \((a+u)/z\le9/16\). Bound its \(\gamma\) power by the linear value times \(1-7/(16\ln(2n))\) as in the cited proof, and bound the other power by its linear value. This contradicts the inequality. Hence H remains connected with diameter \(O(\ln^2(2n))\) after up to three vertex losses by successive ball growth.

Take the first and last represented rail tips of H. If **one ear** supplies both, delete that H edge and choose the new first and last tips. The two extreme bins have not changed, by minimum degree. Simplicity of H excludes another edge between that pair. Thus the two extreme contacts now belong to different ears. After this possible deletion the degree is still above ten. The graph is still 3-connected with diameter \(O(\ln^2(2n))\) after two vertex losses. Indeed H after those vertex losses is 2-connected, and removing one edge from a breadth-first tree there leaves at most two parts of diameter at most twice the old bound, which can be joined by a surviving edge.

Split each represented bin back into the rail path between its extreme contacts. Suppress bivalent sites, absorbing the two extreme sites of each bin into their respective incident ear links. Since all contacts are different, this is a simple 3-connected graph K of diameter \(O_g(\ln^2(2n))\) **in links** after any two mixed losses by [the split proof](shared_clock_chords.md#4-splitting-back-into-actual-contacts). Every represented link has physical cost \(O(h+D^{1-\nu})\). An internal rail link between consecutive retained junctions in a bin costs at most h.

Use the new first and last contacts as marker ends, subdividing their two different ear links and adding a marker. The [two-subdivision comparison](radial_signed_labels.md#3-an-extra-marker-on-two-different-arms) applies. Protect one internal rail link by [the compact bypass construction](radial_signed_labels.md#4-a-small-witness-retaining-one-nonseam-edge). That internal link is disjoint from the new marker, and has two bypasses off it since K itself is 3-edge-connected. The construction gives two signed differences of true end-to-end prices summing to twice its cost, positive and through \(2h\le g\). Its four paths each cost \(O_g((1+D^{1-\nu})\ln^{12}(2n))\) before extension.

All represented sites on the old rail lie between the marker tips, since the tips were extremal in the **whole** support. Thus these are four true central paths at that subinterval with the same outer flanks. Their charge outside I is \(o(D^{1-\delta})\), contradicting the signed test. This proves the claim. Summing over I gives \(O(m/h)+o(m)\) different bin pairs.

## 3. Removing crossings with another bin pair

Use the [crossing subtraction](radial_ap_laminar.md#2-laminarity-up-to-a-small-charge). For \(a<b<c<d\) and two ears on \([a,c],[b,d]\), let \(u,v\) be their separate savings, w the saving of the reversal, and r the price of the first ear. Directly
\[
                           w-v+u=2(b-a-r).
\]
The left side belongs to two signed differences from using the first, second, both in reversal, and the unchanged rail. Fixing the first ear, two crossings from the right whose left tips are in the same bin are impossible. Subtracting the two displays uses four differences, with positive absolute value through \(2h\). By reflection, fixing the second ear excludes two crossings from the left whose right tips are in the same bin. This argument is independent of the sign of any saving. All the comparisons fit the same I and expense.

Group the ears by their unordered pair of bins. Discard in each group the record with earliest and latest tip in **each** of its two bins, at most four records per group. There is then no crossing between records from different groups. To check this, fix an ear from outside the group. If it shares neither bin, it crosses either all group members or none. The former is possible only for a singleton group. If it shares one bin, crossing depends only on which side of its tip the group tip in that bin lies. The tips in the other bin have fixed order relative to both ends of the outside ear. Thus the crossing set is a prefix or suffix in the shared bin. These are crossings from one side of the outside ear, at most one by the preceding paragraph. Any such member was discarded.

## 4. All remaining crossings can be reversed together

Within one bin pair, crossing is exactly agreement of the two tip orders. Each ear has at most one crossing on each side. It cannot have both, since then three ears are strictly increasing in both orders and the first crosses two from the right. Consequently the crossing graph now has maximum degree one.

For each crossing pair \(a<b<c<d\) as in §3 consider the union span \([a,d]\). No other surviving ear crosses either member. Relative to this pair, any other ear lies outside the union, contains the whole union, or has both tips in one of the three gaps. Indeed any intermediate choice between gaps interlaces at least one of the two members. The first and last gaps have length through h and support no surviving span. Thus a further crossing pair meeting the interior is either a larger enclosing pair or lies wholly within \((b,c)\). This can also be seen by applying the same alternatives to each of its two members. In particular the union spans form a laminar family, with every descendant in the central gap.

Now replace the section \(a,\ldots,d\) by the first ear, the reversed middle \(c,\ldots,b\), then the second ear. Start with the smallest union spans. The reversed middle includes **all** earlier changes nested there and can still be reversed as a whole. Its sites miss the two new open ears, and every tip is used once. These operations give q disjoint actual T paths on the original q carriers. The net increase at each operation exceeds
\[
                               2g-2h ,
\]
since only the two outer gaps are lost. The old middle may have changed its price in either direction, but is preserved with its actual new length. No endpoint of another selected pair was lost. By the maximum packing budget, there are \(O(m/g)\) crossing pairs. Delete one ear from each. The total number of deletions in all the steps is \(O(m/\sqrt g)+o(m)\), and every remaining interval belongs to the claimed laminar family.

[Checks](expander_ap_uncross_check.py) and [receipt](expander_ap_uncross_check.txt) exercise contact order, first and last deletions and preservation of inner reversals. The compact support and power tests use the written inputs.
