# A polynomial count on a reference path that need not be longest

2 January 2027 UTC. We charge sites adjacent to fully retained components even on an **arbitrary** terminal path Q. Use the two-rail theorems of [power rungs](../../astra63/power_rail_count.md#1-statement-and-the-only-pair-test), [one powered pair on the opposite side](../../astra63/repeated_power_tripods.md#1-results) and [mixed tripods](../../astra63/mixed_power_tripods.md#1-statement). The exponent below is enough to exceed the square-root scale of [the short hull calculation](expander_foot_bank.md).

## 1. Result

Let X be a simple dyadic-free graph of strict order below the numerical one-defect threshold N. Let Q be a simple path of length d between two different terminals. Write K for the number of different actual terminal prices **minus one**. Call an off-Q component full if all its sites have degree at least three in X. Let f be the number of Q sites touching at least one full component or incident with a chord. Then
\[
                         \boxed{ f\ll K^4\log(2+d).}             \tag{1}
\]
The ordinary maximum may be much larger than d. We can restrict X to the connected component containing Q.

Assign each counted site to one witnessing full component or chord. For a chord treat that edge as a private record with two tips. Different chosen chords count as different records. Write \(\mathcal D=\{a-d\}\) for the set of signed deviations of all actual terminal prices a from d, including zero, of size \(K+1\). A path of length p through a given component between two contacts at coordinates x and y, touching no other Q sites, gives
\[
                                 p-|x-y|\in\mathcal D .
\]

## 2. A single component

One full component has at most \(2+2(K+1)^3\) assigned sites. Take a spanning tree of that component and append the assigned Q positions as leaves using one contact edge each. For at least three such positions let a,b be the extreme two and R their tree path of length l. For every other assigned position x let r be its branch length to R and j the coordinate of the first hit on R from a. Then \(r\ge1\) and
\[
                 j+r-(x-a)\in\mathcal D,\qquad
                   l-j+r-(b-x)\in\mathcal D .
\]
There are at most \((K+1)^2\) ordered pairs of values. Within each class of identical values r and \(j-x\) are constant. Its roots are different and appear along R in exactly the increasing order of the corresponding x. Pair successive class members disjointly in that order. The routes between each pair by the tree give independent increments \(2r>0\): their branches have different roots and their R portions are disjoint, as are their closed Q intervals. Every number of pairs yields a different price, so the class has at most \(2K+1\) sites. This proves the bound without requiring simultaneous use in different classes.

## 3. Counting different components

For each component with an assignment choose one assigned site x. It has a passage of power price p between two different actual contacts, allowing two. Indeed one contact is impossible by restoring that sole joint and possibly pruning it. Fold the contacts into one label. A duplicate gives price two. Otherwise the folded graph has all open sites full and at most one low site of degree at least two, so strict comparison forces a dyadic through the new label. Its two incidences must open to different contacts. For a chord take its tips and its price one. The powered price differs from the span between its tips. Equality would give a doubled power or a duplicate edge at price one.

If x is not a powered tip, connect x to the first interior hit on that power passage through the same component. The resulting tripod has three different leaves, the specified price between two, and ordinary open support wholly off Q. Use as a record the powered passage or this tripod, with its assigned site. Different records have different assigned sites and disjoint open supports. Each record has a nonzero attainable deviation on its own hull by the powered pair.

Subdivide Q recursively into consecutive site intervals by cutting between the two middle sites, allowing sizes differing by one. Charge each record at the first split separating its chosen tips, including x. At a node I let \(K_I\) be the excess number of simple prices between the ends of I on its path segment with all records contained in I. A singleton has \(K_I=0\). The number charged **at this cut** is \(O(K_I)\). Indeed for two tips use [power rungs](../../astra63/power_rail_count.md#1-statement-and-the-only-pair-test), and for three use [the two powered tripod tests](../../astra63/mixed_power_tripods.md#1-statement) according as the powered pair straddles or lies on one side. Split also by which side has the assigned site x. Each cited calculation uses the two disjoint rails left by the cut with the ends of I prescribed, and the indicated record type. It gives a bound by a constant times \(K_I+1\). For a nonempty charged class we have \(K_I\ge1\) by restoring the cut edge and using the nonzero single deviation.

At a fixed depth the intervals I are vertex-disjoint and the records have disjoint interiors off Q across the intervals. Their price sets add independently with the remaining Q edges fixed. By ordinary integer addition \(\sum_I K_I\le K\). The tree has \(O(\log(2+d))\) depths, proving that \(O(K\log(2+d))\) different records occur. If any site is counted then \(K\ge1\). Combining with §2 proves (1).

## 4. Beyond the square-root scale on actual lower passages

Use the station list and scales of [the lower-band theorem](expander_arm_scales.md#1-statement). For T in its selected run take any indicated path Q in \(E_i\) of cost \(d\in[T/200,T]\). At every fixed \(0<\zeta<4/7\), only \(o(T)\) positions can be incident to full off-Q components of hull span at most \(t=m^{4/7-\zeta}\). This counts actual contacts. The earlier square-root statement concerns **all** positions covered by the closed hulls, including those without incidences.

Indeed, with M the source maximum, it suffices that \(t\ge1\) and
\[
                    (M/d)^2 t^{7/4}\ln^{1/4}(2+t)=o(d).
\]
Suppose at least cd sites have such contacts for fixed \(c>0\). Partition Q into groups of \(4\lceil t\rceil+4\) consecutive sites with a random shift, dropping the short end groups. Each indicated site away from \(O(t+1)\) end positions keeps a witnessing whole hull in its group with probability at least \(3/4\). At some shift \(\Omega_c(d/t)\) groups each retain \(\Omega_c(t)\) such contacts.

Make a tile from each such group with its full retained components. Its width is \(\Omega_c(t)\) by [the hull packing](expander_foot_width.md#4-a-positional-cost-for-many-components), and its difference gcd is one or two since it contains the whole menu of any such hull up to translation. Its excess cardinality is \(\Omega_c((t/\ln(2+t))^{1/4})\) by (1). Their maxima sum to at most M. Retain tiles of maximum at most \(H=C_c Mt/d\) for sufficiently large fixed \(C_c\), then a most numerous gcd class. Still \(\Omega_c(d/t)\) tiles remain. Stop at a sufficiently small fixed fraction of d in total width, keeping the sum between two positive multiples of d and at most d since \(H=o(d)\).

Translate minima and divide by the common step. On any such sublist the ratio of summed width to summed excess cardinality is \(O_c(H(\ln(2+t)/t)^{1/4})\). By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) the endpoint losses are \(O_c(H^2(\ln(2+t)/t)^{1/4})=o(d)\). Restoring the remaining Q portions gives a progression of step one or two of diameter \(\Omega_c(d)\) at price at most \(2d\), contradicting the [common narrow interval](expander_arm_scales.md#3-progression-holes-at-every-fixed-step) after restoring the prefix. At the stated exponent the displayed test holds since \(M\le m,\ d=m^{1-o(1)}\).
