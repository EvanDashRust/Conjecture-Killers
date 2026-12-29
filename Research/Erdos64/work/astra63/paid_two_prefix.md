# Keeping a genuine access at a two-step tripod

This refinement of [the short crossing reduction](short_crossing_reduction.md) inserts one earlier rank test. It retains all the support, degree, menu and price conventions there. Every merged comparison is tested at complete physical slot prices.

Let \(w=\log_2 f\) and assume
\[
                        w^{10^8}=o(\log_2 a).
\]
Then the short-crossing alternatives hold with \(\log_2 F\le w^{10^8}\). Alternatives 3 and 4 still enjoy the [larger label separation](short_crossing_reduction.md#a-larger-separation-for-the-paid-alternatives), including \(\log_2 F\le w^{180}\). For a type 2 tripod at distance **two** we can in addition require
\[
       \log_2 F\le w^{30000},\qquad
            |H|\le M/2^{(\log_2 F)^{500}}.
\]
At its first internal site x on the arm \(t,x,y\), with y the center, there is a unit or weak-interval arm to H. Its only meeting with the tripod is x. Its open support avoids C and the other records, and different records have disjoint access supports outside H. The actual endpoint can vary with the price. Each contact thus has an access to H of signed cost at most \(2F^{10}\) and low at most \(4F^{20}\). In particular t has either the price two or the interval \([l+1,2l+2]\) for some positive integer l. No other route in that record is used alongside the access. No such label is required for tripods of arm length one.

## An earlier first cut

Use the [position rank test](short_crossing_reduction.md#rank-test-at-a-specified-position-on-the-original-ears) at position one with
\[
             r_1=\lceil M/2^{w^{50000000}}\rceil .
\]
On packing, the first-arm-one tripod case or its nonbare extraction works with \(F=\lceil2^{w^{60000000}}\rceil\). On the cut outcome \(H_1\) including the two marker ends and every hit original ear has size at most \(M/2^{w^{40000000}}\).

Apply the [private prefix analysis](short_crossing_reduction.md#private-sides-of-a-surviving-ear) immediately at \(H_1\). Any fixed fraction of the original count \(k=\lceil M/f\rceil\) in the nonbare, no-portal rigid or bare adjustable cases gives the corresponding alternatives 1, 3 or 4 at \(F=f^2\) after the same final thinning. Failed folds cost only \(O(|H_1|L)=o(k)\). Otherwise the surviving unresolved indices have rigid prefixes to a branching point, with an opportunity there. Position one has already been excluded, so the prefix has length two or three. In both cases the first site x after t has the unit or weak arm asserted above. Indeed it is a bivalent of the bare through core in the successful comparison.

For clarity about this arm's location, in the three-step case it is a direct unit. In the two-step case use a direct incidence to \(H_1\) if present. Otherwise the arm comes through a component attached at x in the prefix side after deletion of \(H_1\). Its interior meets no site outside that component except through \(x,H_1\). All of its sites have full stars counting these incidences since there is no interior portal in the prefix side. This is a statement about the graph before taking the next position test. In particular the arm cannot enter another original ear.

## Second and third tests

Apply the rank test at position two on these unresolved indices with
\[
                   r_2=\lceil M/2^{w^{25000}}\rceil .
\]
They all have at least three steps in their original ears since the branching point is internal. On packing use \(F=\lceil2^{w^{27000}}\rceil\). In the test producing the packing, x is removed in **every selected red prefix**, and \(H_1\) is removed globally. Hence the outward paths cannot enter any selected hanging component, since it is separated from their starts and targets. The later restorations use only the original ears. The access therefore remains private off \(H_1\) and meets its own tripod just at x. Other records use neither x nor these hanging parts. This holds even if the original prefix from the first comparison had length three and this new tripod uses only two of its steps.

Keep either many nonbare through routes as in alternative 1 or genuine bare tripods. The [length and access thinning](short_crossing_reduction.md#final-thinning) bounds the bare prices by \(F^{10}\). The displayed label bound follows since \(27000\cdot500<40000000\). Appending the actual arm at x to the appropriate tripod part gives signed cost at most \(F^{10}+1\) from any contact. Apply the same four-position test separately at each of the three contact classes, cutting the rim at \(H_1\) and at its price exceptions. Only \(o(M/F)\) records fail the stated low bound. At t the exact additional step gives two or the indicated interval.

On a cut, enlarge the labels as in the original reduction to \(H_2\) of size at most \(M/2^{w^{24000}}\). At the surviving unresolved indices neither of the first two opportunities is available. Recompute the private sides from scratch, with all untouched original ears as background. Use exactly the [larger-separation third test](short_crossing_reduction.md#a-larger-separation-for-the-paid-alternatives), including its cut and last recomputation. At every intermediate classification the alternatives of size \(\Omega(k)\) can be taken as soon as some subtype has at least \(k/100\) representatives. Otherwise, with only three classifications and \(o(k)\) failed-fold and cut losses at each, a fixed positive fraction of the original count remains for the final alternatives. This proves the refinement.
