# The repeated-tip occupation theorem at all spans

31 December 2026 UTC. This removes the separated-span assumption from [the repeated-tip theorem](occupied_repeated_setup.md). We use its [local unit lemma](occupied_units.md), including the nonquantitative uniform bound it gives when the number of holes is bounded. The new argument has to handle local chords which are sparse but for which a power saving in their number is unavailable. Removing them and treating their ends as generic holes would be insufficient.

## 1. Statement

Use the physical setting and assignment of [part I §1](occupied_repeated_setup.md#1-statement), with \(G\to\infty\) arbitrarily slowly as there, **without any lower bound on the contact spans along P**. A unit must be a genuine chord, and no column may use an edge of P. This last condition is automatic for the nontrivial proper passages. Require as there that each column's prices are all via paths in F with fixed tips and private support off P; even for two consecutive P sites one cannot count their own P edge as an independent alternative.

Then (1) of part I is impossible. In short, on the actual long bracketing path no choice of private unit, ordinary, or midpoint-armed two-step columns, even of arbitrary multiplicities and spans, together with actual powered arms to a power-sparse set of labels, can leave just power-sparse damage. No assertion is made that an arbitrary multi-contact component has already been converted into such columns.

Apply the minimal cover, first price deletion and high-degree rule of part I. Choose its \(\beta\) now below \(\min(10^{-8},\xi/10)\), defining \(B,M\) there. Use bins of B sites as usual. A **local** record has both sites in one bin; every other record is called external. This is a distinction about bins and not about the true lengths of the columns. The absolute physical cost of a remaining column, including its largest crossing choice, is at most B. Keep the real H-arm bills separately. As in part I the sum of all prices counted once per arm and at column maxima is \(O(n)\).


## 2. Two additional fixed-pairing tests

Use [the activation rule](unordered_occupied_matchings.md#2-activations-of-one-prescribed-sign) also in the following cases, with a loss \(O(G T g_*)\) on the number of disjoint supports. For a fixed-pairing list of diameter \(O(B)\), containing the old cost and of difference gcd at most G, choose a common gcd and profitable direction. This costs a factor at most \(2G\), since only a **single** nonzero change of that sign is needed in each list. As \(G\le\log(2n)\) and \(B\le 2n^{10^{-8}}\), the other slack requirements of that rule are uniform.

**Local congruence.** In each bin test the prices of the unaltered bin, each single local substitution and each simultaneous reversal by two local columns on strictly interlacing tips. For the latter the two omitted gaps are between the first two and the last two tips in bin order. Every price uses just one passage between the original bin ends. This collection has diameter \(O(B)\). Remove bins with a nonconstant collection whose difference gcd is at most G. All other bins have a modulus \(g>G\), allowed to vary by bin, such that all these prices agree modulo g. For a constant collection take \(g=G+1\). There are no local ordinary records left, since varying one alone gives gcd dividing two. For a local column on endpoints \(a<b\) and price \(p\in\{1,2\}\), therefore,
\[
                    b-a\equiv p\pmod g,\qquad b-a\ge g.
                                                                  \tag{2}
\]
The equality \(b-a=p\) was excluded for a unit and would close a square for price two. Whenever two such intervals strictly interlace, the length d of their overlap satisfies \(g\mid2d\) by subtracting the two single changes from the reversal change.


**An external transit inside a skipped local interval.** Take a local record on \(a<b\) in bin X. Use it to omit the whole X portion strictly between its tips. In a different bin Y take two external records with X tips \(x_i,x_j\) strictly in \((a,b)\), and distinct Y tips \(y_i,y_j\), also requiring \(x_i\ne x_j\). Replace the Y segment between those tips by the two crossings and the interval between the X tips. This gives the two independent paths in the **original pairing** of the X and Y ends, with no intersection. Their availability does not require any particular ordering between the bins on another tour.

If either crossing is ordinary, varying its price gives difference gcd dividing two. If there exist five records with mutually distinct tips on each side there is a triple in common order upon orienting the axes appropriately. With no ordinary among them, compare the above test on each pair of the triple to skipping the local interval alone. The changes
\[
                  u_{ij}=p_i+p_j+|x_i-x_j|-|y_i-y_j|
\]
satisfy \(u_{12}+u_{23}-u_{13}=2p_2\) with \(p_2=1\) or 2. Thus again the price list including the original and all these choices has positive diameter and difference gcd at most four.

After the local test take a maximal bin-disjoint collection of the latter two-bin activations and delete all records at their bins. In all bin deletions we drop each record touching the bin, not just those used for the test. The total new holes cost \(O(M B G T g_*)\), within the error of [part I §3](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity), since all controls have private supports off their tips. We conclude:

> For each surviving local interval and each other bin, the external records to that bin from its strict interior have matching number at most four. No ordinary among them can have another such record disjoint from its two tips.                                                        (3)

All these consequences are inherited upon deleting more columns.


## 3. Counting local endpoints

For a fixed price p in one bin, color the starting coordinates by their residues modulo \(q=g/\gcd(g,2)\), then by a proper three-coloring of the residue graph joining t to \(t+p\). This graph is a union of cycles or single edges since \(q>p\). Interlacing intervals of this price have differently colored starts: in order \(a<c<b<d\) their starts satisfy \(c-a\equiv p\bmod q\) by (2) and \(q\mid b-c\). Thus the intervals in each of the three colors are laminar in edges, allowing common ends. Treat the two prices separately.

In an interval of length l, the contained local intervals of a fixed color number \(O(l/g)\). In the containment forest leaves have disjoint edge sets and length at least g. The number of branching nodes is at most the leaf count. A unary node exceeds its child in length by a positive multiple of g, and the discarded portions at the unary nodes are disjoint in edges. This gives the bound. The minimal edge cover has at most one record on a pair. Summing over bins gives \(O(m/G)=o(m)\) positions incident with local records.

We also need a localized statement **inside an actual local interval** of length l. Its sites which are endpoints of any local record number
\[
                                    O(l/g).                      \tag{4}
\]
The contained intervals were just counted. A site strictly inside whose partner is strictly outside gives a crossing interval, and therefore is at distance a positive multiple of q from one of the boundary sites. Count these positions and include the two ends using \(l\ge g\). The argument would fail for an arbitrary subinterval of this length, which could contain many ends of nested intervals reaching beyond it.


## 4. Only the external records are used in the two occupancy tests

Now apply the remaining preprocessing of [part I §§2–3](occupied_repeated_setup.md#2-bins-and-cleanup) to the external records. Only these records enter the bin-pair grid tests. Their two ends lie in different bins, which is all that was required of the lower span bound for these arguments. Adjacent bins cause no problem, since the crossing itself is proper and the outside portions between bin intervals can consist of one edge. The activation supports always have disjoint **whole bins**, apart from the two disjoint target subintervals used within a single bin in one alternation test. In actual simultaneous uses only the tested external columns and real rail paths are needed. The local records are not used with them.

Let the label set H after these steps include the earlier high sites. Call positions that have lost all offers, including positions in H on the rail, holes. In this count **keep** sites with a local record as covered. Thus the costs of H and holes remain \(O(nB^{-10^{-9}})\). The number of list-label runs in any sublist of external records is \(O(nB^{-.8})\). No assertion of this kind is made for local records.

Use A as in [part I §4](occupied_repeated_setup.md#4-two-prices-of-the-occupancy-threshold). Both assertions below hold for any sequence of disjoint A-site intervals within the bins.

1. Apart from \(o(m/A)\) intervals there are at least five external records with tips distinct on both sides and with the same opposite bin.
2. The number of intervals with an H-arm origin or a two-step tip, **even a local two-step tip**, is \(o(m/A)\).

For the first, use the temporary labels of part I. At the underfilled test ignore all local-record positions, costing \(o(m)\) **individual origins** by §3. This does not drop a whole interval per such position. The two-image excess is unchanged in the limit. Movement selection then uses only the external records of multiplicity at most K after the popularity cutoff of that proof. Its localization is unaffected since different external list labels were already separated at a site. Thus the movement assertion follows.


For the second assertion use [part I §5](occupied_repeated_setup.md#5-independent-placement-of-the-stations). When the movement gcd divides two, the cap to a two-step arm at a local record uses just its first edge from the origin and then the arm itself. It is immaterial where its other P tip lies. When g is four the cap on the middle movement column suffices. The movement columns are entirely external. An extra local midpoint arm used by two candidates can conflict with at most one other candidate through the local column, and its paired conflict is already allowed in the selection. The total weights still sum to \(O(n+KDm)\). As in part I this proves the assertion.

Consequently the union of the local intervals of length at least A has size \(o(m)\). Otherwise greedily take a maximal disjoint list by decreasing length. Every discarded interval meets a retained one no shorter, so the retained length is \(\Omega(m)\). Cut their strict interiors into intervals of \(\lfloor A/4\rfloor\) sites. These satisfy the same growth assumptions as A, so many give the five records just proved. This contradicts (3). Hence the long local intervals have union consisting of \(o(m/A)\) connected intervals, of total size \(o(m)\).

## 5. Cutting the ordinary chains without losing the cost estimate

Form chains of ordinary external records as in [part III §1](occupied_anchors.md#1-the-ordinary-chains), using only external list labels. Interrupt them also at holes, **not** at local endpoints. Their number is \(O(nB^{-10^{-9}})\), and their spans have disjoint interiors, with the same contact label throughout when considering external columns. In addition to the preceding union of long local intervals, mark all A-site blocks of a fixed disjoint partition of the bins which see any H-arm origin or any two-step tip. Mark also each remainder shorter than A. These newly marked portions together with that union give \(o(m/A)\) marked intervals and total marked size \(o(m)\). We will omit the affected parts of ordinary chains on both rows, so must bound the loss on the other axis as well.


### The price cost of a compressed coordinate

Take \(b=o(m/A)\) disjoint consecutive sublists of the original ordinary chains. For each sublist call one axis X and the other Y, with its projection orders x,y. Count orders by sites. We show that
\[
                       \sum x=o(m)\quad\Longrightarrow\quad
                       \sum y=o(m).                             \tag{5}
\]
It suffices to use one designation of X in each chain at a time. Projections of different sublists on an axis are disjoint up to possible common end sites, whose total added cost is \(O(b)\). This applies also to sublists with a single coordinate value.

In the Y span all strict interior sites see the same external list label when they have an external record. Ignore those sites with an arm, a two-step tip, or a local incidence, and the holes. The total of these errors is \(o(m)\) by the previous sections, including the possible endpoint costs. Every remaining site has a unit or ordinary incidence going to the closed X span by comparison with the sublist ends. Choose one ordinary anchor at each Y position admitting one, keeping the extreme anchors also. Their X coordinates are nondecreasing in the common directions. If the two ends of the Y span coincide we may charge that site directly. Between neighboring anchor positions on Y with a common X position, the remaining nonexceptional sites can be included as unit contacts to that same X site, by the common ordering relative to all units.

For consecutive anchor positions with different X coordinates, write d for their X difference. The open Y gap, of l sites, has all but e sites sending units to at most \(d+1\) X sites, with e charged above. Therefore
\[
                              l=O(d+1+e).
\]
In fact the images \(i+1,i+7\) from its unit positions collide only by giving an eight-edge opening between distinct sites of this X interval. Disjoint such spans give \(O(d+1)\) by projection. Dropping positions within eight of a maximal disjoint family yields \(2(l-e-O(d+1))\le l+8\). The order check is local since the X interval lies in one bin. The total of the d's and the number of positive gaps are at most x in this sublist.


Consequently, apart from \(o(m)\) Y positions in total, the selected contacts occur in weakly increasing order along both axes, one per Y site. Take a power from each. With \(K'=\lceil\sqrt A\rceil\), discarding those exceeding \(K'\) costs \(O(n/K')+O(b)=o(m)\) in total. Indeed any bill at a strict interior Y site uses its own record only once, and the sublist end positions can be charged directly. Place two images at the sum of X and Y indices with shift a power between \(4K'\) and \(8K'\), as in [the quiet calculation](monotone_occupied_strips.md#5-a-quiet-block-cannot-be-light). Images in a single sublist are distinct by the two columns and their gaps, including possibly trivial X gaps. Capacity in all sublists is at most \(\sum(x+y)+O(K'b)\). Thus \(2\sum y\le\sum(x+y)+o(m)\), proving (5).

### Larger and smaller clean chains

Cut the initial chains on both axes at the marked intervals. More precisely remove the consecutive sublists with contacts inside a marked interval and also cut any gap of successive remaining records passing through a marked interval. There are \(o(m/A)\) resulting chains. For the count, the projections of the original chains have disjoint interiors on either row. A cut or deletion group can be charged to an original chain or a boundary of a marked interval, with ties at end sites charged once per chain. The affected sublists on the side of a mark have total projection size \(o(m)\). By (5) so do their projections on the other side. Thus deleting these records costs \(o(m)\) positions on both axes. Equivalently it costs \(o(m)\) ordinary records, since the tip graph is a disjoint union of stars.

The resulting **larger clean chains** have no marked positions in either span. In particular every site of these spans has external unit or ordinary service in its cell or is incident with a local unit. Every local record touching either span has length of its P interval less than A.


Finally keep only the consecutive sublist with **both** its tips more than A sites from both ends of the respective larger spans, which we call the inner chain. The omitted end portions have summed size \(o(m)\) on their clipped axis since there are \(o(m/A)\) chains. By (5) the loss in ordinary records is again \(o(m)\). Each local column with a tip in an inner span thus has its **entire** interval in that chain's corresponding larger span. There is no assumption of closure within the smaller span itself.

## 6. The charge for local holes inside one inner chain

Fix one nonempty inner chain, and use X,Y now for its two rows. Let w be one plus the orders of its two larger spans and the sum of the maximum crossing prices on the ordinary records of that larger chain. The sum of w over all the inner chains is \(O(n)\). Let u count positions in the inner spans incident with local records, and let e be the number of repetitions on the ordinary list of this inner chain, summing occurrences beyond the first at each site over both axes. We claim
\[
                             u\ll e/G+1+\sqrt w .               \tag{6}
\]

Consider any local interval of length l with a tip in the inner X span. In its strict interior all but \(O(l/g)\) sites have external contacts, by (4) and the larger span property. All are to the same other bin, in the chain cell, and are units or ordinary. There must be an ordinary among these contacts, eventually uniformly. If not, all but \(O(l/g)\) sites send a unit to one of at most four sites on Y, allowing four further exceptional source sites. This follows by taking a maximal matching in (3). The price-eight image argument of (5) gives \(l=O(l/g+1)\), impossible since \(l\ge g>G\to\infty\).

By (3), once an ordinary occurs at \(x_0,y_0\), every record from a different source in this interior must use \(y_0\). At least one such other source exists. Hence all but \(O(l/g+1)\) positions of the interior give power offers to this same site. At least a constant fraction of l of these positions have **ordinary** records: unit positions alone to \(y_0\) have at most \((l+8)/2\) by the direct two images.


All these ordinary records are in the larger chain, since their X sites are strictly between its extremes. Taking a power of price at most the column maximum at each indicated position, and omitting prices above \(\lceil\sqrt w\rceil\), loses \(O(\sqrt w)\) sites. Two images on the X portion for each remaining offer are distinct by the actual single-label cycle test. Thus \(l=O(1+\sqrt w)\). This last bound applies even to a local interval extending across the boundary of the inner span. The union of the parts of **all** such boundary-crossing intervals inside the inner span has length \(O(1+\sqrt w)\), by their common bound and their passage through one of the two end sites.

For the intervals fully contained in the inner X span, take a minimal subcover of their union, using closed real intervals between the integer sites. No point lies in three of the selected intervals, since the first and last of such three in left-end order would cover the middle. Each selected interval of length l gives \(\Omega(l)\) ordinary records of the **inner** chain with one common Y tip, by the preceding arguments and its strictly interior X sites. Thus its length is paid up to an absolute factor by repetitions on Y. More explicitly, a given record is used by at most two intervals by the covering property. At any common tip receiving these charges there are at least two ordinary records; the whole count at that tip is at most twice its repetition count. Therefore the sum of selected lengths is \(O(e)\). Applying (4) on the selected intervals bounds all local endpoint sites in their union by \(O(e/G)\). This proves (6), with the same argument also on the other axis. The larger spans in (6) are used precisely to bound the cost of boundary leakage even when the prices diverge.


## 7. Realignment and conclusion

Take each gap rectangle between successive records of the inner ordinary chain. On both rows, every site strictly inside the gap and not incident with a local record has a unit record to the opposite closed gap. This is the same comparison with consecutive anchors as in [part III §4](occupied_anchors.md#4-every-gap-in-a-quiet-block). Enumerate only those unit records inside this rectangle. The sum of the two gap orders is \(O(1+a)\), with a the number of local-record positions strictly inside either gap. Otherwise some sequence of rectangles has diverging order with just a vanishing fraction of sites not covered by these units, contradicting [the unit lemma](occupied_units.md#1-scope) on these two rows. Its order and cut hypotheses are inherited on the restricted list, including the constant crossing bound for any fixed multiplicity. Thus the constants can be taken uniform over this sequence of systems.

For the gaps with \(a>0\) drop their interior sites from the count of covered positions, charging \(O(u)\) over these gaps. For the gaps with \(a=0\), any strict inversion now compares eligible unit records since the two gap sizes are bounded while G tends to infinity. At most two such gaps have an inversion, since the first and last of three would give the prohibited two swaps, separated on both axes by the middle one. Ignore those two gaps as well, costing \(O(1)\) sites. In all preceding gap omissions, **keep both ordinary anchors**.

Take the resulting list of ordinary records and all unit records in the good rectangles, using each once. They are weakly ordered on the two spans and leave at most \(C(u+1)\) sites without any tip. Write \(e'\) for the total number of repeated tips beyond first occurrences. In particular \(e'\ge e\). In the [quiet placement argument](monotone_occupied_strips.md#5-a-quiet-block-cannot-be-light), take the power offered by each of these columns and cutoff \(\lceil\sqrt w\rceil\). There are \(O(\sqrt w)\) lost offers, since all ordinary maxima here are included in w. Writing v for the total order of the two inner projections, we have
\[
               v-C(u+1)+e' \ \le\ 2\#\{\text{columns}\}
                               \ \le\ v+O(\sqrt w).
\]


By (6) and \(G\to\infty\) absorb the term \(O(e'/G)\). We get
\[
                            e'+u=O(1+\sqrt w).
\]
After dropping every column with a repeated tip, cut wherever either coordinate advances by more than one. These cuts are paid by the holes and the dropped tips. We obtain \(O(1+\sqrt w)\) runs with both coordinates advancing by exactly one. The total bill, including the indicated aligned menus, is \(O(w)\) since the unit count is bounded by the two rail orders. [Quadratic alignment](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence) and Cauchy–Schwarz give \(v=O(1+w^{3/4})\).

There were \(b=o(m/A)\) chains and their w sum to \(O(n)\). Their v therefore sum to
\[
                         O(b+b^{1/4}n^{3/4})=o(m)
\]
by \(A\gg(n/m)^3\) with diverging ratio. Thus only \(o(m)\) positions are needed for the ordinary records, including all those removed in §5. By §4 the same is true for H arms and the two-step columns, and by §3 for all local tips. We were left with only \(o(m)\) genuine holes. Hence the surviving external unit records would cover all but \(o(m)\) rail sites, which contradicts [the unit lemma](occupied_units.md), this time on the whole set of bins. This proves §1.

The [control program](check_occupied_all_spans.py) and [receipt](check_occupied_all_spans.txt) test the residue coloring, two-bin skip, and local counting identities. They are not a formal verification of the theorem. We used the actual price and privacy data of part I throughout, in particular actual unit or two-step columns where these were specified. A common-prefix merger into a formal multi-terminal branch is not covered on this basis alone.
