# Pass 888 — Broken Chain: absolute zero/one articulation credit in a genuine three-side receiver

Pass 887 closes a private rail against an actual exterior path, at a price-credit cost depending on that path's length. This dependence is unnecessary when the outside consists of two independently real full sides. **Keep one of the two sides instead of discarding both.** Repair the formerly shared port vertices by suppression and recover each lost unit at an actual splittable internal articulation. The resulting decrease in order is precisely the omitted third side's private order, and every cycle price remains old. This yields an absolute zero/one bound on the *internal identified joints* in this branch, irrespective of the ordinary bank's length.

## 1. Three full physical sides

Work in the actual true vertex-minimal one-defect H (all degrees at least three, at most one bivalent, and no dyadic cycle). Suppose A,B,C are three connected physical sides meeting exactly at distinct s,t, with no edge between different private interiors, each side supplying a positive incidence at both s,t. Each of the three has at least one private interior vertex. Every private interior site has its entire actual original H star in its own side, except for the same possible original defect. Any further material of H can meet these sides only at s,t; the proof only retains two qualifying sides. The common ports themselves cannot be the original bivalent because the three sides each meet them.

A genuine splittable internal joint of a side is a separating articulation between s and t that can be split into its two actual side groups, with at least two incidences per group. No edge is moved between groups, and the two new vertices are connected by a real bridge. It is sufficient to use the literal identifiable nonbridge-block joints from Passes 883, 886 and 887. More generally any ordered compatible family of actual separating articulations with these two-group full-degree conditions is legal, including adjacent joints (assign their unique linking incidence to the corresponding side copy). Each adds one vertex, translates every s,t price in its side by +1, and preserves every internal cycle length. These are physical operations; an arbitrary logical articulation or a degree-one half is not credit.

Pick two of the sides, say A and B, and discard C and all other exterior vertices. Let w>0 be the number of discarded private vertices. Let b be the number of ports of actual degree two in A∪B; it is an integer from 0 to 2 because each selected side contributes at least one actual incidence to each port. Let h be 1 if the original bivalent is retained in the private interior of A∪B, and 0 otherwise. The selected union has precisely b+h bivalent sites. If b+h≤1, this union is already a smaller admissible graph, contradiction. Thus b+h≥2.

## 2. Simultaneous repair by retaining the other side

Set
$$r=b+h-1\in\{1,2\}.$$
This is the least number of bivalent ports to suppress so that at most one original/remaining bivalent survives. Pick r of the bivalent common ports. Each such port has *exactly one* neighbor in each selected side, by the positive incidence condition. Suppressing it gives an actual edge between those two private neighbors, preserving the individual neighbor degrees. Because the private interiors have no cross edges, suppressing one port is automatically simple. If suppressing both, the only possible parallel pair would arise if each side has the same single neighbor at both endpoints. For the exact-price comparison at least one joint will be split. **Split the chosen joints before suppressing the two ports.** If an old common neighbor were itself a chosen splittable separating joint, its two copies are now distinct terminal neighbors. If another joint were chosen in that side, the old length-two path would bypass it, impossible. Hence at least one selected genuine split suffices to make the two new joining edges distinct. No other parallel, loop or degree loss is possible.

Let f_A,f_B be the actual numbers of simultaneously available compatible splitting joints. If f_A+f_B≥r, split exactly r distinct joints in the two selected sides in any allocation allowed by their actual counts. Then suppress the chosen r bivalent port vertices. Every ordinary degree is now restored or retained; precisely the permitted bivalent allowance remains. The strict order change is
$$N'-N=-w+r-r=-w<0.$$

Every simple cycle avoiding the new joins belongs to one actual side; its price is an old internal cycle price, unchanged by splits. Every cycle using the cross-side joins traverses one actual s,t path in each real side. Its length is exactly the sum of these original path prices, plus r for the genuine bridge insertions and minus r for suppression. Unsuppressed ports still perform the same two-side transitions. The two-side sumset is exact, since the side interiors are disjoint and the ports occur at most once in a simple cycle. If a port was not suppressed and had multiple incidences on a side, an internal cycle through it is still an old internal cycle. All suppressed ports had only one incidence per side and hence lay on no such internal cycle. Thus every possible new cycle has an actual old simple counterpart of exactly the same price, with no artificial path witness.

True minimality implies
$$\boxed{f_A+f_B<b+h-1.}$$
This is an absolute physical joint bound, not an order-dependent inequality. It does not use a bounded-price ordinary bank, signed surplus, a dyadic alignment, nor a distance or cardinality assumption.

## 3. Consequences for the whole three-side branch

If no original defect occurs in the retained two sides, h=0 and b+h≥2 forces b=2. The displayed inequality gives f_A=f_B=0. In particular, if H is defect-free then all three sides have zero genuine splitting joints. If the original bivalent lies inside one of the sides, retain the other two and discard the defect side: both ordinary sides again have zero joints. If it lies outside all three, the same conclusion applies to any pair.

For the sole defect-containing side D, choose any ordinary side O and discard the third side. Here h=1 and b≥1. Therefore
$$ f_D+f_O<b\le2,$$
so at most **one** genuine splittable articulation can occur in D, and even it is excluded whenever one of the retained common ports has degree at least three (then b=1). No bank length, physical receiver order or maximum terminal price appears in these constants. This also eliminates any clean two-rail model with a large supply of ordinary identified articulation joints in either rail and an actual third ordinary exterior side, including the region not covered by the large split counts of Passes 886–887.

The previous f<p+c-1 private-side bound remains useful when no third independent full side is present. This pass removes its price dependence only in the actual three-side setting. Arbitrarily many real bridge joins can still exist in an individual side, since they are not splittable articulation credits.

## 4. Exact forced near-power sums without sufficient credit

The same operation gives extra simultaneous necessary witnesses even when f_A+f_B<r. Choose n suppressed degree-two ports with r≤n≤b and j genuine selected joints with 0≤j≤min(f_A+f_B,n), under the same simplicity guard (for n=2,j=0 explicitly require distinct resulting joining edges). The smaller graph has order N-w+j-n<N; it has at most one bivalent. Its internal cycle lengths stay old, and its crossing lengths are exactly
$$\mathcal L_A+\mathcal L_B-(n-j).$$
Hence for every such separately legal pair (n,j) there is an actual pair of terminal passages with
$$ x+y=2^a+n-j.$$
The original unshifted sumset contains no dyadic. There is no common-exponent assumption across the choices. In the defect-free pair case (b=2,h=0,f_A=f_B=0), suppression of one port forces an old sum one above a dyadic; suppression of both, when simple, forces another old sum two above a dyadic. In a retained-defect pair with b=2 and one available joint, the n=2 comparisons with j=0 and j=1 force both offsets two and one. If b=1 there is no available joint and the unit offset remains compulsory. These witnesses may also be obtained in other reassembly forms; the point here is that their actual legality and the exact zero/one joint ceiling follow together even for nonserial sides with compatible actual articulation joints.

## 5. Status and limits

One of the genuine Leviathan escapes has now been **absolutely** closed: the long parallel variant with three physical full sides cannot hide arbitrarily much price-credit mass in internal identified joints, even if all its actual terminal prices diverge. The proof is unconditional under the stated literal graph decomposition, with no Pass 804-disputed quantitative estimate. It does not force a generic receiver to have this decomposition; in particular a region with genuine cross-rail interconnections in the two-site layers of Pass 885 can still have no such private carrier. A bridge-rich side with zero identified joints remains possible under these tests. Neither BC-WEAK nor BC-STRONG nor Erdős #64 is proved, and we do not count this zero/one **joint** bound as a genuine series-class edge ceiling.

[Controls](check_pass888.js), [receipt](check_pass888.txt) enumerate literal attached nonbridge chains with all single/double-incidence port combinations and optional interior defect; they replay all applicable joint splits/suppressions and compare the entire simple-cycle price spectrum to the exact old internal menus and shifted cross sumset. The fixtures are surgery checks, not putative dyadic-free minima.
