# Finite comparison for the physical circumference power

1 January 2027 UTC. A restricted-domain repair of [physical circumference](../../astra63/physical_circumference_power.md) for [Vivian 804 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md#3-uniformity-of-the-five-immediate-terminal-forest-engines). We use the cited written graph-theoretic, additive and finite inputs. In particular [the local ordinary slope](shared_margin.md), [the metric ledger](radial_uniform_metric.md), [the fixed reserve](radial_uniform_reserve.md), and the finite-test formulation of [no lines](../../astra63/no_lines.md) are separate dependencies. This proof makes no claim to formally certify that dependency chain.

## 1. Uniform conclusion

A one-defect witness is a nonempty finite simple dyadic-free graph of minimum degree at least two with at most one bivalent. Fix \(0<\epsilon\le1,\ C_0>0\). There are \(\delta>0,\ C<\infty\) depending only on these and the fixed constants of the indicated inputs, with the following property. Let G be finite simple dyadic-free, of order w, with at most \(C_0 w^{1-\epsilon}\) vertices below degree three. Assume the finite comparisons through order \(w^2\) exclude one-defect witnesses. Then
\[
                       \operatorname{circ}(G)\le C w^{1-\delta}.       \tag{1}
\]
Here circumference is zero when there is no cycle. In particular \(w^2<N\) suffices, where N is the **one-defect** cutoff, possibly infinite. The square is a convenient sufficient comparison order, with no attempt at optimization. This result does not license applying (1) directly at the first witness or at twice that order. It is designed for strictly smaller tests.

To specify exactly where uniformity comes from we prove a result on a different class first. It has no unknown comparison minimum, no hypothesis that every smaller abstract graph has passed a universal test, and no numerical input bounding w. The sequence arguments below belong to this class only. Section 6 returns to (1).

## 2. Local inputs and the class with a supplied interval

Fix the constants in the following finite conditions on G. They are part of the input to the intermediate result.

1. Use the metric conclusions (1) and (3) of [the metric ledger](radial_uniform_metric.md) on every actual subgraph, with the low vertices counted *before* the indicated covered deletion. Write \(\zeta>0\) for the diameter exponent, reducing it to at most \(1/3\).
2. Require the following local tests. On subgraphs of G and on the graphs obtained by folding any set of boundary labels to one vertex as in [the metric data, §2](radial_uniform_metric.md#2-finite-data), when simple and dyadic-free, require no one-defect subgraph. Also require this for their local terminal identifications and single-bivalent comparisons, whenever simple and dyadic-free. A fold retains just the chosen incidence edges into the open graph. One may retain additional **distinct** contacts with all their own chosen incidence edges. A duplicate hit by the fold is handled before these tests. Require the local unit, two-spare, ordinary column, large-gcd maximizing service, and constant-price [two proper offers](../../astra63/apex_positive_ladders.md#two-offers-in-the-exact-case) tests on the indicated pieces with their actual hypotheses. For the three-contact constant-price classification use [the low-port comparison, §2](../../astra63/three_small_ports.md#2-classification-of-one-turn). No variable-price three-contact trichotomy is imposed.
3. Require a linear edge bound \(2|Y|\) for projections of private paths at one common power price on any actual label set Y. Here the open parts are disjoint off Y and avoid Y, endpoints different, and a physical edge can be used only once. Include the bound on G itself. The test may use labels on earlier paths, but these cannot remain internal sites of a projected path.
4. For the fixed \(\theta>0\) below take \(T=\lceil w^\theta\rceil\). Require a set of \(O(w^{1-\theta/2000})\) vertices whose removal leaves components of order at most T, with a fixed coefficient. This is a deletion test made once on G.

Every condition refers only to finite data. In item 2 the single-terminal operations are needed only in the local service and degree tests. They include retaining just one unused body, all its internal incidences, one folded label and its remaining individual contacts, then pruning a leaf, identifying designated contacts, or adding a temporary bivalent for the second power. All projections in item 3 concern actual G, with each last edge of a folded power restored to its chosen preimage. Conditions 1–4 exclude no object by its mere order.

For the constants set
\[
  \lambda=\epsilon\zeta,\quad
  \beta=\min(\epsilon,\lambda,1/4)/20,\quad
  \xi=\beta/5000,\quad U=\lceil w^{1-\beta/30}\rceil.
\]
Use \(0<\nu<\min(10^{-8},\beta/1000)\) and \(0<\theta\le\nu/10^9\). On any actual cycle the original block containing it has at most \(C_0w^{1-\epsilon}\) bivalents. A new low site in this block has a hanging component touching only that site, and this component contains an original low site by condition 2, including the possibility of pruning its leaf contact. These assignments are distinct. Thus the original distances on that block are \(O(w^{1-\lambda})\).

Consider any simple cycle of length m, carrying a private supplied region of order at most U. The cycle meets the region in one closed arc with distinct ends and the region contains that arc. Suppose its actual terminal prices contain an interval of width r. The precise intermediate claim is that there exist a **fixed** \(r_*,\delta_*>0\) and \(w_*\) such that
\[
        w\ge w_*,\qquad r\ge r_*
           \quad\Longrightarrow\quad m<w^{1-\delta_*}.                 \tag{2}
\]
The integers \(r_*,w_*\) and the real \(\delta_*\) depend only on the indicated coefficients and the fixed parameters. If this fails, choose for each \(j\ge2\) data meeting 1–4 and
\[
                w\ge j,\qquad r\ge j,\qquad m\ge w^{1-1/j}.
\]
Hence \(m=w^{1-o(1)}\), \(r\to\infty\). We rule out precisely this sequence, using no comparisons extraneous to 1–4. In particular we do not assume anything about fixed gauge graphs at the order w or the presence of this sequence in the domain of (1).

## 3. From the actual interval to a common restriction

The proof of [simultaneous changes](../../astra63/simultaneous_changes.md#2-physical-setup) applies with F equal to G. Here is its order and scale ledger.

* In [one-step shortening](../../astra63/polynomial_switches.md#2-a-single-edit-at-two-distinct-scales) and [rank displacements](../../astra63/rank_displacements.md) use condition 1 for the sum of physical distances in opposite channels. The disjoint component test is after deletion of vertices and arbitrarily many edges with a small vertex cover. In particular an existing high-degree seal or contact costs one vertex. The original distance between sites of an unaltered real portion is measured in G. When the proof uses a new cycle sharing an edge with the old one it lies in the same original block. A formal link joining cut ends occurs only in the record of the pairing.
* Protect the supplied arc before [reserving progressions](../../astra63/reserved_progressions.md#2-iteration-parameters). This costs at most U deleted sites or cover sites and two protected ends. The construction with \(q=\lfloor w^{\beta/100}\rfloor\) disjoint regions uses the same metric and actual saving groups. It yields step \(1\le d_i\le4\lceil w^{1-\beta}\rceil\) and \(K_i\ge w^{\beta/8}\) with \(K_i d_i\ge w^{1-3\beta}\) in each. For the maximum step d put K equal to its number of steps. The independent paths in all these regions have their specified boundary pairing. The exterior bound of [reserved arcs](../../astra63/reserved_arcs.md#1-holding-private-regions) has
\[
      g_* = O(w^{1-\lambda/2+8\xi})=o(Kd).
\]
Indeed it uses \(m\sqrt{(D+\lceil\sqrt w\rceil)/(c w(m/w)^{18})}\) up to a fixed factor and rounding, where \(D\ll w^{1-\lambda}\). Throughout, \(\beta\) may be this smaller fixed value by [the exact matching setup](../../astra63/exact_bad_matching.md#1-statement).
* With \(V=\lceil\max(w^{1-4\beta},d w^{\beta/20})\rceil\), reserve at most \(J=\lfloor w^{\beta/40}\rfloor\) more changes. Each retains a common pairing between its two states. The total protected volume is \(O(w^{1-\beta/50})=o(w(m/w)^{18})\), arc count \(O(w^{\beta/8})\), \(JV=o(Kd)\), and total discarded original edges \(O(w^{1-\beta/50})\). Thus the final cycle has length \(m'=w^{1-o(1)}\). In the iterative greedy test, restoration of all residues modulo d would give a genuine interval of width \(Kd-o(Kd)\) in the protected choices, impossible by the exterior bound. The initial reserve is preserved by the original-end convention even if the rest of the cycle reverses.

The finite circular estimate in [§1 there](../../astra63/simultaneous_changes.md#1-a-finite-fact-about-a-circle-of-residues) gives one of the following on this final cycle. Here A includes both signs of every compared difference of magnitude at most V in any single admissible region, reduced modulo d. Such a region has order at most \(w^{1-\beta/20}\), meets the cycle in at most \(w^{\beta/10}\) disjoint arcs of positive length, and avoids the protected regions. Both states on one region have the same pairing, compatible with a single circuit outside. Only the two states **of that test** are compared.

* The sparse case has \(|jA|\le 3jd/\lfloor w^{\beta/50}/8\rfloor\) for every positive integer j.
* The exact case has one common divisor \(e\mid d\), \(e>r+1\), dividing every compared difference.

This is the sole use of the supplied width. We now follow the two branches on the same local input class, allowing a subsequence for either branch. For both enlarge the set in condition 4 by adding protected and low sites and all sites of degree above T. Condition 3 bounds the last count by \(4w/T\). Denote the resulting actual set by H. Thus
\[
        |H|\ll w^{1-\theta/2000},\qquad
        |W|\le T\quad (W\text{ a component off H and the final cycle}).
\]
Every such W is full at its sites counting its real exterior incidences. There are at most \(T^2\) different exterior sites per W. There is no bound imposed on the number of components incident at one H site.

## 4. Sparse branch

The argument here needs the actual sparse estimate, irrespective of the size of the supplied interval. We give the dependencies in their order of use to isolate all one-defect comparisons.

**Large bins and small components.** Use the original bins \(B=\lceil w^\nu\rceil\) and H above. Apply [many fresh bins, §§1–4](../../astra63/many_fresh_bins.md) and [two-bin services, §§1–3](../../astra63/paid_bin_services.md). The microscopic variable tests use disjoint original bins and private open resources, at most \(O(w^{1-\beta/50})\) tests by [microscopic transfer](../../astra63/microscopic_transfer.md). A full bin meeting a protected interval is omitted with its charged positions. The overheads in charging B sites, their T incident resources apiece, and the at most \(T^2\) contacts of each still leave a fixed power saving. The first consequence is that every surviving same-bin proper passage is exact at its old gap, hence at most two contacts lie in that bin. For three different ordered contacts a spanning-tree tripod would have a strictly positive middle leg.

In the branch test for at least three bins the last compulsory joint isolates a true component, with all its degrees counted after restoring just that joint, the designated foot and its H incidences. In the two-bin test we may retain all four fresh contacts. The local degree, power and unit comparisons thus use at most \(T+4+T^2\) original vertices before any merger. These are precisely condition 2. The [two thin pairs](../../astra63/TwoThinPairs.md), [close tripod](../../astra63/CloseTripodProjection.md) and [menu projection](../../astra63/menu_projection.md) charges in the many-bin argument concern actual alternatives with unused tips avoided, or distinct-contact private menus. Their hypotheses are price, log and multiplicity inequalities. They use no one-defect cutoff on a weighted quotient. The multiplicity ratio is at least \(B^{.05}\), so any fixed logarithmic constraint there holds eventually. The true power projections between labels use condition 3. These give the service or movement assignments up to \(O(w^{1-c})\) positions for some fixed \(c>0\).

**Only a vanishing fraction of blocks has labels.** In [services, §§4–6](../../astra63/paid_bin_services.md#4-two-thresholds-on-an-a-site-block) take, for example,
\[
 \log A=\sqrt{\log w\,\log((2+w/m')\log(2w))},\qquad
 K=\lceil A^{.01}\rceil,\qquad Q=\lceil A^{.0001}\rceil ,
\]
rounding A upwards. Then \(A=w^{o(1)}\), \((2+w/m')\log(2w)=A^{o(1)}\). This choice depends on the displayed data only. The [spacing argument](../../astra63/paid_bin_spacing.md) uses a single movement option per record and a true arm to H at a tagged site. Its last projected family at a common power has at most \(2|H|\) members. This gives \(o(m'/A)\) busy blocks with tags.

For the other blocks the temporary labels are actual H labels and sites within Q of a popular site, with the two rounds of selected failed folds. The final set Z has size
\[
          O((1+|H|+wQ/K)\log^2(2w)).
\]
Failure of a single-label merger is charged by an actual power opening only after disjointness of *retained* fresh label sets. A successful merger needs just the constant-price two-offer comparison and the merging test of condition 2. Positions visited as opposite tips in a star are each visited at most once, since only the center pays multiple arms. Thus the collision selection of §6 there costs \(O(Q^2(Q+\log^3(2w)) |Z|\log(2w))=o(m')\) by condition 3. A paired conflict offers at least three images on two uses, and a star with \(a\ge2\) distinct powers offers \(2a\ge4(a+1)/3\) images. Deficient blocks of total size M would require \(4M/3-o(m')\) images at capacity \(M+o(m')\). Consequently \(M=o(m')\) and the total count of A-blocks carrying a tag is \(o(m'/A)\).

**Unarmed remainder.** Apply [the unarmed proof](../../astra63/sparse_unarmed.md). Its three-contact constant-price step and its four-contact two-spare step use exactly condition 2 on these W with actual contacts. The order and two-swap prohibitions follow from true two-state changes on the original bins. The remaining unit-contact calculations use [occupied units](../../astra63/occupied_units.md) twice, first on individual gap rectangles, then globally. Its projection hypothesis holds on every requested subset of sites by condition 3, with coefficient two even before restricting the size of the subset. The cut multiplicity hypothesis is supplied for each *fixed* tip degree by [services, §3](../../astra63/paid_bin_services.md#3-controlling-the-partner-lists). Hence the local O(1) bound on gap order follows also along the present sequence by selecting a diverging sequence of rectangles if it failed. The value need not be known. Charges along each remaining aligned chain, of order bill v including its open components, are \(O(1+v^{3/4})\) by [the clean chain count](../../astra63/sparse_unarmed.md#6-the-bills-in-a-clean-chain). Its column offers concern literal low-order pieces. The sums over \(b=o(m'/A)\) chains cost \(O(b+b^{1/4}w^{3/4})=o(m')\). The surviving direct units would therefore cover all but \(o(m')\) occupied sites with \(O(wB^{-.8})=o(m')\) runs. The global unit statement rules this out.

Throughout this branch a projected opening is formed only after choosing disjoint supports. The unsigned bills and sums in the transfer argument count signed numerical differences of genuine states. They do not require the pair of states on one resource to coexist with each other.

## 5. Exact branch

Write \(g=e/\gcd(e,4)\). Thus \(g\to\infty\) on this subsequence, with no prescribed rate. Every fixed power loss \(O(w^{1-c})\) is \(o(m')\).

### Whole bins

Use consecutive unprotected bins of at most
\[
    B'=\left\lfloor w^{1-4\beta}/(100T^2)\right\rfloor
\]
sites. Put singleton bins in H. Their number, and the number k of bins, are \(O(w^{4\beta+2\theta})\) by the bound on protected arc count. A site of H still on a bin is never a fresh contact. As in [the whole-bin setup](../../astra63/small_star_circumference.md#2-getting-the-reserve-and-exact-setting), take [bad matching](../../astra63/exact_bad_matching.md), [moving endpoints](../../astra63/moving_hulls.md#4-combining-with-matching-estimates) and [flexible rungs](../../astra63/exact_flexible_rungs.md). Their aggregate distance comparisons on damaged physical components are condition 1. Their changes use at most six bins and six short paths, with order and price differences at most \(20\lfloor w^{1-4\beta}/100\rfloor\). In particular
\[
 k^3w^{1-20\beta}\ll w^{1-8\beta+6\theta},\qquad
 k^3\lceil w^{\beta/4}\rceil^3=O(w^{12.75\beta+6\theta}).
\]
Thus at a cost of \(O(T^3(w^{1-\beta/150}+k^2))\) fresh positions we have every proper fresh-to-fresh price in a retained mixed W divisible by g. Direct fresh chords between bins are bad and cost a further fixed power error by matching and degree at most T. The discarded positions are charges in service, without removing edges needed for any later physical test.

For each bin X form [the actual maximum passage](../../astra63/pure_bin_maximum.md#2-forming-the-maximum-routes) in its full pure system, including only the indicated incident edges and chords. Three bins and all such attachments plus four extra W cost at most \(3B'(1+T^2)+4T\) sites, within both the volume and price-difference tests. Substitution on the whole bin gives the true ordinary congruence. The new paths \(P_X\) have total length \(m'-o(m')\le t\le w\). In particular \(t=w^{1-o(1)}\). When charging an unused alternative we need every open site full after restoring H. For this use [§3 there](../../astra63/pure_bin_maximum.md#3-paying-the-rigid-decisions-and-changed-branches), including the choice of a maximizing child that preserves the old child in ties. The visited rigid and short-link counts of [the selected-tree calculation](../../astra63/maximal_damaged_gcd.md#4-rigid-and-short-alternative-counts) use only the actual maxima and the common congruence. A different choice at a parallel node traversed also by the old bin gains at least g and these changes are on disjoint subintervals. They cost \(O(t/g)=o(t)\) sites in total. Every remaining unused body U avoids the old bin in its interior. It retains its actual hanging components and all H incidences. Such open bodies are mutually private off H and the \(P_X\). The laminar sumset charge for a power between the poles, or two complementary through prices, costs a further \(O(t/g)\).

### Necessary near-perfect matching

Use [the local fold with repeated poles](../../astra63/pure_bin_maximum.md#5-folding-locally-only-with-repeated-poles) followed by [the replacement for the two-offer hypothesis](../../astra63/tight_two_pole_ladders.md#2-paying-one-power-in-place-of-two). A failed H identification opens at two distinct actual labels and is charged using condition 3 with the indicated thinning at repeated poles. At a success retain the actual open alternative U with two poles a,b and a single restored y. The proper a,b prices all agree modulo g. A constant price uses the true constant-price test of condition 2. When no proper a,b power is available, merge a,b,y together. A duplicate or forced dyadic gives at least one proper power at a or b to y. If only one power at one pole exists, and both sites were assigned to this U, count only that single offer. These deficient pairs have **distinct endpoints** because each demand was assigned just once. They are laminar on each \(P_X\), and their proper through prices vary by at least g. This is the reason no unproved two-power assertion for variable through prices is needed.

For other demands use [mixed service](../../astra63/mixed_maximum_service.md) at the thresholds of [tightness, §3](../../astra63/tight_two_pole_ladders.md#3-tightness-and-bounded-test-lengths). The same-bin mixed losses are \(O(m'/g)\) by [neutral hulls](../../astra63/neutral_endpoint_hulls.md). The actual last-joint comparison uses just the chosen private branch with all its contact incidences. The two-contact star tests allow a visit to the one opposing tip. Again only one use per opposing tip is allowed. Every failed test, repeated-power or shifted-image charge projects to actual labels after the thinning in those proofs.

To see the quantitative independence, choose fixed \(\alpha>0\) sufficiently small that \(|H|+k=O(w^{1-\alpha})\) and the indicated preliminary enlarged labels cost \(O(w^{1-\alpha/20})\) at pole threshold \(\lceil w^{\alpha/20}\rceil\). These are the fixed **power** losses only. Choose \(s\to\infty\) sufficiently slowly that
\[
             Q_0=\lceil w^{\alpha/(1000s)}\rceil,\qquad
             (w/t)\log^{10}(2w)=o(Q_0).
\]
This uses just \(\log(w/t)=o(\log w)\). Among \(j=1,\ldots,s\), for adjacent thresholds \(K_1=w^{j\alpha/(100s)}\), \(K_2=w^{(j+1)\alpha/(100s)}\), choose an intermediate range losing \(O(t/s)\) positions. Then \(K_2/K_1\asymp Q_0^{10}\) and the final label pool has size \(O(w/K_2)\). The lost-image bound
\[
    O\!\left(w/Q_0+
    Q_0^2(1+K_1+\log(2w))(w/K_2)\log^2(2w)\right)=o(t)
\]
requires no fixed polynomial speed in g or s. A deficient pair uses two positions and earns two images. All other demands earn at least \(4/3\) each in total, before the \(o(t)\) losses. With R deficient pairs this gives
\[
                    2R+\tfrac43(t-2R)\le t+o(t).
\]
Consequently all but \(o(t)\) sites are covered by distinct laminar matched pairs.

### Small spans and physical savings

In each retained U the y vertex has at least three incidences. Indeed a nonbridge block in the through core without y exists by variability. At most two internal bivalents there would give a one- or two-step difference by condition 2. Thus at least three distinct internal bivalents require private restorations, each reaching y. No hanging part avoiding y can supply its own joint without violating the sole-contact comparison. The poles a,b have degree one or two in U with y retained. A higher degree gives a one-defect subgraph after pruning a possible leaf at the other pole. Pruning any degree-one pole and merging the other pole with y gives a proper power at the other pole. Thus the unique powered pole a has degree two and the other b has degree one or two. This is just the first part of [tightness, §4](../../astra63/tight_two_pole_ladders.md#4-the-pole-degrees-and-alignment).

Merge b with y, retaining a. This gives a power from b to y necessarily passing through a. There is no need for a simultaneous fold of distinct U's. These extra arms have cost sum \(O(w)\). Choose \(Q=w^{o(1)}\) with \(w/Q=o(t)\) and \(Q\ge Q_0\). Cut off arms and open bodies above Q, losing \(o(t)\) sites. For a row \([x,z]\) let \(S=z-x\), and let \(\ell\) be its maximum actual proper through price. On all but \(o(t)\) rows,
\[
                        S\le Q,\qquad \ell\le S/1000.
\]
For the first assertion take both images at each powered pole and one additional image at b when its extra arm price p satisfies \(p\le S\), with the sign pointing towards a. A coincidence never traverses the other pole already visited by that arm, by the strict inner inequality for equal signs and the outward order for opposite signs in [the station restriction](../../astra63/ladder_station_modulus.md#1-two-preliminary-restrictions). Taking a common dyadic shift in \((4Q,8Q]\), condition 3 removes all such collisions at cost \(O(Q^2|H|\log(2w))=o(t)\). The primary images already occupy \(t-o(t)\) positions at capacity \(t+o(t)\). Hence \(p>S\) except on \(o(t)\) rows.

For the second assertion take maximal offending intervals. These are disjoint. A positive fraction of offending endpoints gives total selected span \(\Omega(t)\). Substitute their true U maxima simultaneously. Total length is at least \(t/1000\), with \(\Omega(t)\) new travel. Every earlier matched pair outside those intervals retains both endpoints by laminarity and their distinctness. On each newly used U apply the maximizing large-gcd service test in its successful single fold. Its actual route offers \(3/2\) images per internal site up to \(O(1+\ell/g)\) losses, while every retained matched pair elsewhere still earns two. The number of switches is \(O(t/g)\). These new offers have private open parts except for the stated matching of conflicts, miss H to the last edge, and avoid all retained old bodies. The same price cutoff and collision projection cost \(o(t)\). This exceeds the total available capacity by \(\Omega(t)\), impossible. This use of switching needs no preservation statement for a route shortened to \(o(t)\) length.

### Closing on actual sites

Use [the station step and common modulus](../../astra63/ladder_station_modulus.md#2-the-station-step). Cut \(P_X\) into disjoint dyadic parents at scale at most \(w^{\alpha/8}\) and descendants down to \(w^{\alpha/32}\) up to rounding, omitting end fragments and parents meeting H. At an interval I call a saving frequent if offered on at least \(\lceil Q^7\rceil\) rows wholly inside. The gcd of the frequent values divides the gcd in each child when the latter is positive. At most \(O(Q^8)\) rows of I have a nonfrequent value. Once positive along a chain towards the root, the gcd can change at most \(\log_2 Q=o(\log w)\) times. Averaging over the levels gives a scale \(1024L\) where a positive fraction of the total t is in good disjoint parents. Every depth-ten cell in such a parent has the same positive gcd \(d\le Q\), and all but \(o(L)\) sites in each cell belong to retained rows with
\[
             d\le\ell\le S/1000,\qquad d\mid S-u
           \quad\text{for every actual proper through price }u .
\]
Indeed variability gives the lower bound. Frequency, cut losses and coverage are uniform on these cells by charging a bad child at factor at most 1024.

The independent savings from disjoint actual rows fill the d-multiples from \(Q^2\) through \(L/3\). First take \(O(Q^2)\) copies per frequent value with disjoint closed spans. This is possible since each short row meets \(O(Q)\) other short rows, at most \(O(Q^4)\) exclusions in all. The genuine choices cover the generated residues modulo one retained value by paths of fewer than Q steps in that group, then copies of the chosen value give the interval up to \(2Q^2\). After dropping all intersecting and infrequent rows, the remaining maximal spans are disjoint and cover \(L-o(L)\) sites. Their number is \(o(L)\) by the lower bound g. Their individual savings are d-multiples, at most Q and at least half the span, extending the interval as required.

Finally take the actual approaches of [physical circumference, §§3–5](../../astra63/physical_circumference_power.md#3-numerical-and-physical-data-in-one-cell). In the middle eighth of length M of a cell at most \(M/(1000d)\) leaves and as many branching rows occur. The at most \(2M/(1000d)\) unary chains have disjoint open unmatched gaps. Group into triples without breaking a chain at an irregular gap. At least \(M/8\) triples have both last gaps equal to one, so one chain has at least \(d+1\) such triples. On its first d triples approach from one side, take a real crossing on the first row and cross back on either the second or third. The price change is \(-2\bmod d\) on switching from second to third, from either direction, since both last gaps grow by one. These choices use separate portions in nesting order. Only the last triple supplies the arm, at its one actual pole. The other approach can reach that same pole by one extra outer crossing. The two approaches are separate tests. Their endpoint-adjusted prices cover the same entire parity class modulo d, or the whole group for odd d, with costs in \([L/4,3L/4]\) since \(dQ=o(L)\).

Use cells 2, 11, 20. Two share a class. At separation nine target \(8L\), at separation eighteen target \(16L\). Take the earlier right approach and later left approach with endpoint-adjusted difference congruent to the target. The straight excess lies between \(L/2+1\) and \(3L/2+1\), or between \(3L/2+1\) and \(5L/2+1\), respectively. The eight or seventeen **intermediate** whole cells pay that multiple of d exactly. This gives one genuine power path per parent between H labels, or a forbidden cycle at a common label. The interiors are disjoint off H, the only two prices are \(8L,16L\), and the projection costs at most \(4|H|\) parents by condition 3. But their count is \(\Omega(t/(1024L))\) and \(1024L|H|=o(t)\). This contradiction proves (2).

## 6. Licensing the finite rows and the initial width

Return to the finite test in §1. For \(w\ge100\), condition 1 follows from [the metric ledger](radial_uniform_metric.md#5-order-ledger-and-dependency-boundary). Its constants are chosen before imposing any order guard. Condition 2 uses subgraphs of G, and identification, leaf and spare tests as listed there. The many-bin and two-bin pieces have at most \(T+4+T^2\) sites counting all their actual labels. A maximum-bin alternative U and its hanging parts lie in one bin and its own pure attachments. Its restored contacts are actual G sites or a single new y. The restricted auxiliary tests therefore use at most \(w+O(1)\) sites, bounded by \(w+10\) for the listed leaf and single-vertex operations, below \(w^2\). For condition 3, lifting any projected simple cycle multiplies its length by its common power. A duplicate price between two sites gives a dyadic by doubling, with price one covered by simplicity. Thus the projection is simple dyadic-free, and strict comparison on its at most w sites makes it 2-degenerate. Condition 4 is [polynomial fragmentation](../../astra63/polynomial_fragmentation.md#1-result) with original low sites marked and \(R=\lceil w^{\theta/2000}\rceil\). Every local witness there has order at most R. The conclusion costs \(O(w/R+C_0w^{1-\epsilon})\), with remaining order \(O(R^{1000})\le T\) for w beyond a fixed threshold.

The single order budget here is on the initial w. Smaller subgraphs reuse that budget. No invocation asks for exclusion through a further square of its upper endpoint.

Fix the width \(r_*\) furnished by (2). Now use [the bounded reserve, §4](radial_uniform_reserve.md#4-the-fixed-width-start-for-the-circumference-proof) once at this fixed width. Its capped constants \(M(J)\) and its no-lines test parameters are fixed before choosing the lower order threshold. A longest cycle of length \(m_0\ge w^{1-\epsilon/2}\) produces an actual cycle of length \(m\ge m_0/2\) with the required supplied interval of order at most U, for all w above that threshold. If its fixed no-lines test order is \(T_{r_*}\), include \(w\ge T_{r_*}\) in the threshold. Nothing requires assigning a growth speed to the interval width along the original graphs. All remaining bounded orders are absorbed using these **fixed** thresholds and \(w_*\) alone.

Consequently (1) follows with \(\delta=\min(\epsilon/2,\delta_*)\) and for example \(C=2+w_0^\delta\) with \(w_0\) the maximum of those thresholds. No factor in C uses an unknown N. The result is an existence assertion with unevaluated numerical parameters. It remains conditional on the cited written inputs in exactly the same sense as their other mathematical applications. In particular neither the marked-slot termination proof behind the fixed capped constants nor the underlying finite-chart proofs are reverified here.

## 7. Downstream guard

On a folded-star application with \(2\le V\le N\) take \(V'=\lfloor V/4\rfloor\) for \(V\ge8\) and use the [folded cover](../../astra63/folded_star_cover.md) at \(V'\) with its square-root test cutoff. Then \(w\le\sqrt{V'}\) gives \(w^2<N\) even at equality with the cover cutoff. All smaller physical subgraphs and sampled regions in [cycle packing](../../astra63/polynomial_cycle_packing.md), [block paths](../../astra63/block_path_power.md) and [block path packing](../../astra63/block_path_packing.md) inherit the same strict comparison. Their uses of (1) concern the original designated test graph or its actual subgraphs. If a packing induction changes the low-site power, use (1) at its new **fixed** exponent and coefficient. The factor four only changes constants in powers of \(1/V\). For bounded V the trivial total-order estimate already pays any fixed power of \(1/V\).

The cover still transfers only the unmarked pieces of **original** paths cut at the separator. No test path through a renamed boundary point is lifted through the fold. The terminal forest's elementary order checks and the signed Steiner estimates are separate. This note repairs the circumference input on the indicated smaller scale. It gives no unrestricted finite vertex ceiling.

## Controls

Run `python -B radial_uniform_check.py` in this directory. [The script](radial_uniform_check.py) and [recorded output](radial_uniform_check.txt) check exponent arithmetic, the strict folded cutoff, sample finite occurrence sums and target endpoints, cross-references and the earlier private-crossing replay. They do not supply the unknown constants, check all finite graph instances, or certify the analytic implications.
