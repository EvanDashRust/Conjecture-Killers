# Intrinsic contact prices for many regions with the same exterior labels

2 January 2027 UTC. On the outside-label side of [the fixed-pair tests](shared_cell_diameter.md), we can charge the number of **different** true labels just once in an aggregate. We first join labels using actual small prices anywhere in the list, then [repair the whole support](radial_forest_damage.md) in the disjoint open interiors. Every final route stays in its own original region.

## 1. Settings and joint bound

Use X simple, dyadic-free and 2-connected, \(n\le 2N\), under strict numerical one-defect comparison and the inputs of [the simultaneous additive bound](radial_forest_damage.md#1-result). Suppose its binary cycle space is generated through price s. Let \(U_i\) be l disjoint connected induced nonempty open regions with no edges between them. Their true exterior labels all lie in one set Y disjoint from every \(U_i\), of size h. Write
\[
       z_i=\#\{v\in U_i:\deg_{X[U_i]}v<3\},\qquad Z=\sum_i z_i .
\]
These are actual ordinary losses when **all** the labels are removed. Use \(R\ge s\), also absorbing the error per label or endpoint in (1) of the forest bound. At bounded original damage R can be taken \(n^{o(1)}\) using the quantitative inputs, or as small a fixed power as needed using the hierarchy. All comparisons below with \(n^{o(1)}\) hold for each fixed positive power loss at sufficiently large n.

For each component D of \(X-U_i\) let \(A_{i,D}\) consist of the sites of \(U_i\) with an incidence to D. Put
\[
       L_i=\max_D \operatorname{diam}_{U_i} A_{i,D}
\]
using zero at the empty set. Then
\[
            \boxed{\displaystyle
                       \sum_i L_i\ll Z+(h+l)R .}                 \tag{1}
\]
Distances are intrinsic to the **open** region, with no marker. In particular at fixed different labels x and y in one such D every prescribed choice of one foot at either label admits a proper path of cost at most \(2+L_i\) using those two incidences. Coincident feet give the actual price two.

## 2. The common label graph

Form a graph on Y, joining labels if they have a proper path through any one of the open regions at price at most s. Call the components of this graph classes. For each region and class count modulo two the incidences from the region into the class. This parity is zero on all cycles in X. Indeed on any short generator each individual visit through a region joins equal labels or gives an edge of the graph on Y, so the parity vanishes. Use the full short-span premise.

All labels of one region in a common exterior component D lie in the same class. A true proper passage through that region and a path within D close to a simple cycle, so the two cut incidences must count the same way for every class. This is the [cheap label argument](shared_cell_diameter.md#2-what-a-large-value-of-l-requires) applied before summing any lengths.

In fact the bipartite graph of regions and classes, with one edge per incidence of a region to a class, is a forest. Otherwise lift an alternating simple circuit. At each region join one label from the entering class to one from the leaving class by any proper passage. Within each class join the two used labels there by a walk along short representatives. This latter walk may use the same regions again. We need only the even parity on a **closed walk**, which follows from the cycle-space statement. Each short class step contributes even parity at every region and class. But at any region of the original circuit exactly one new incidence went to its entering class. This is impossible. No simple-cycle conclusion or length comparison was drawn from the repeated walk.

Now retain one short representative per edge of a spanning forest on Y in the cheap label graph. The union costs at most \(sh\) actual edges. In the host consisting of the \(U_i\), Y and all their true incidence edges, ask for any t inward-site requests, grouped for connection inside a common region and incident to a common class within each group. Adjoin one incidence to Y for each requested site per group. To avoid counting multiplicity, specify t as the number of **site-group pairs**, allowing larger t when a site occurs at multiple classes. This supplies all connections at old cost at most \(sh+t\).

Delete Y by [the additive forest estimate](radial_forest_damage.md#1-result). This leaves one actual support of total cost
\[
                            O\big(Z+(h+t)R\big)                 \tag{2}
\]
entirely within the disjoint open parts, connecting every group. Using a farthest pair of (1) in each region proves (1). More generally (1) holds for any chosen one class per region with the maximum over its **whole** inward set. Different choices of a class in the same region cannot simply add their distances, since those repaired supports may overlap.

## 3. Covering all the inward sites

For \(D\ge C R\), with C sufficiently large, every inward site in every region is covered in its own intrinsic metric by
\[
                            O(h+l+Z/D)
\]
balls of radius D in total. To see this, in each region retain a maximal set of sites seeing Y at mutual distances greater than D, assigning each to one class that it sees. The number of sites alone in their class in their region is at most \(h+l\) by the forest assertion. For all remaining t sites apply (2) to the groups at the common region and class. Each site needs a connection of at least D steps, whose first \(\lfloor D/3\rfloor\) steps are private between **all** chosen sites, by the separation within each region and disjointness across regions. Thus \(tD\ll Z+(h+t)R\), proving the assertion by absorption. This step permits arbitrarily large incidence multiplicities with no bounded-degree input.

## 4. Circuit application with arbitrary label multiplicity

Suppose each \(|U_i|+2\le N\), using the additional price and unit tests of [the ordinary cell argument](cell_turns.md#2-the-hypotheses-on-the-physical-cells). On a simple incidence circuit alternating distinct labels of Y with distinct regions, let the pair of labels at i have maximum proper price \(p_i\). Its minimum is at most \(2+L_i\): fixing one proper passage in each other region gives a real exterior connection by disjointness of the ordinary parts and the distinct labels. The resulting choices can always lift simultaneously on that circuit.

Take any family of b such circuits, not necessarily disjoint in Y, using each **region** at most once across the family. Use \(0<a<1,\ 0<\sigma<1/3\) fixed. One can set aside at most J turns of price at least \(n^a\) per circuit with \(J=J(a,\sigma)\) constant, so that the remaining large turns satisfy
\[
       \boxed{\displaystyle
                   \sum_{\rm remaining}p_i^\sigma
                               \ll_{a,\sigma} Z+(h+l)R .}       \tag{3}
\]
One may restrict all data in (3) to the visited regions and their distinct exterior labels. At every retained turn with \(z_i\le p_i^\sigma\), count the **full** \(p_i\) instead of the power in this inequality. Thus another equivalent useful count is
\[
       \#\{i:p_i\ge n^a\}
           \ \le\ bJ+O_{a,\sigma}\big(Z n^{-a\sigma}
                                          +(h+l)R n^{-a}\big).
\]
In particular if all actual internal low counts are \(O(n^\zeta)\), \(0\le\zeta<a/3\), all but a bounded number on each circuit can be counted at their full maximum, independently of the number of repeated exterior contacts. No direct edge between Y labels is used in this application.

To verify this, exceptional-cost turns with \(z_i>p_i^\sigma\) already pay \(p_i^\sigma\) directly. On each other large turn use \(U_i\) with just the two specified exterior labels and incidences into \(U_i\). It is a connected graph of order at most N with low count at most \(z_i+2\). It has the **whole** proper price list as its list at this one pair. By [the ordinary count and unit argument](cell_turns.md#2-the-hypotheses-on-the-physical-cells) each such menu has cardinality at least a fixed positive multiple of \(p_i\) and contains a unit pair. Every block has its own low count \(O(1+z_i)\) by strict comparison at a lost joint and the disjoint hanging parts. Thus the connected metric test there bounds the ambient bisection error by \(p_i^{\sigma+o(1)}\), using sufficiently small fixed powers at \(p_i\ge n^a\). The [sparse gap estimate](metric_sparse_power.md#1-which-pairs-need-to-be-retained) gives gap at most \(p_i^\lambda\) for a fixed \(\lambda<1\), choosing \(\lambda>(5+6\sigma)/7\).

Use [the bounded price-class argument](cell_turns.md#3-a-constant-number-of-exceptions-with-no-shared-price-band) on each circuit, at \(\xi=1/8\). Apart from at most J large turns in this last list, the sum of the retained full maxima is bounded by a constant times one plus the summed actual minima over the entire circuit. Indeed use those minima at every other visit. A larger sum of retained maxima would force the lifted true length interval across a dyadic. Add these separate inequalities, using (1) just once and \(b\le l\). Restoring the initial exceptional-cost charge proves (3). In particular the shared support used for distances was never required to be a simple path simultaneously realizing the price tests.

## 5. Keeping full weights at the cost of logarithmically many exceptions

With [the additive relative mesh](expander_mesh.md#1-claim-and-inputs) on its separate physical inputs, one may instead omit \(O(\ln(2n))\) turns per circuit and pay
\[
             \sum_{\rm remaining,\ p_i\ge n^a}p_i
                                   \ll_a Z+(h+l)R .
\]
Indeed for each fixed-pair test with \(z_i\le c_0 p_i\) take \(c_0\) sufficiently small for the linear count and unit argument and for the following gap control. The additive mesh applies in each nonbridge block at original loss \(O(1+z_i)\), as above. Every consecutive gap in the whole terminal menu is at most the largest block gap. One can go from all minima to all maxima increasing one block at a time through its actual ordered list, with each step bounded by that gap. Thus all gaps are at most \(p_i/4\) at sufficiently small \(c_0\), by choosing the relative tolerance \(1/10\), a fixed exponent smaller than a for the error, and then \(c_0\). Bridges contribute only a single fixed choice. Group these turns by dyadic maximum scale. Within one class the largest gap is below the smallest maximum. The same price overlap proof and dyadic comparison now work after discarding a bounded number per dyadic scale, with the other visits paid at minima. The remaining turns with \(z_i>c_0p_i\) pay their full maxima from Z directly.

For a bounded number of original X losses one can also omit l in the aggregate right sides whenever Y is nonempty. Indeed \(l=O(h+z_X+1)\). If \(h\ge N/4\) this follows by \(n\le2N\). Otherwise discard the bounded number of regions of order at least \(N/4\), then divide the rest into boundedly many batches with total open order at most \(N/2\) each. In a batch with Y restored the order is strictly below N. Use a 2-degeneracy ordering. The earliest ordinary site of a region with no X-low site there must have an earlier Y neighbor. Each Y vertex has at most two later neighbors. All other regions are paid by original losses.

[The parity and contact checks](radial_shared_prices_check.py) and [receipt](radial_shared_prices_check.txt) use 648 synthetic configurations, including several label classes, and test the exterior connectivity and the fixed interior routes separately.

## 6. Stronger alternative with the damage-sensitive gap test

On the separate hypotheses of [the damage-sensitive price estimate §7](expander_damage_gap.md#7-consequence-for-sparse-boundary-cells), the **entire** conclusion of §4 holds for every fixed \(0<\sigma<1\). In particular the number J per circuit remains a constant. Use the same full fixed-pair test, with internal degree losses at most \(z_i+2\). Whenever \(z_i\le p_i^\sigma\), the linear price count and unit pair still apply as \(z_i=o(p_i)\), and every nonbridge block has at most \(O(1+p_i^\sigma)\) lows as before. The new estimate bounds each constituent gap by
\[
           O_c\big(p_i^{2/3}n^c+
                        p_i^{(1+\sigma)/2} n^c\big)
\]
at arbitrarily small fixed \(c>0\), allowing for the logarithm. Bounded-price constituents also meet this bound. Use \(\max(2/3,(1+\sigma)/2)<\lambda<1\) and then choose c sufficiently small relative to this slack and a. A series sum has maximum gap at most the largest constituent gap, so all the same price classes and physical comparisons apply. Thus the \(O(n^\zeta)\) condition in the special case there can use every \(0\le\zeta<a\), choosing \(\zeta/a<\sigma<1\). Section 4 remains a distinct route at its smaller range.
