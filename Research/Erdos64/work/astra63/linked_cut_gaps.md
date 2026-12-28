# A common interval budget across all the double nonbare cuts

Assume the finite no-hit setting of [cut compensation](cut_compensation.md). Consider **all** three-edge cuts containing the marker e and two nonbare slots. The compensation theorem says that all joins on these slots are ordinary. We now make a simultaneous test even when no rearrangement of the joins is available. Use actual costs, not their quotients.

For each of these cuts i let \(w_i\) be the smaller of the two widths of chosen intervals \([a,2a+c]\), \(c\ge1\), on its real slots. Write \(W=\sum_i w_i>0\). The following assertions hold.

* There is a sublist of the cuts, retaining at least \(W/4\) of the weight, and a choice of one crossing at each selected cut, which has a **single terminal route** with independent real choices. Denote its total selected interval width by U, so \(U\ge W/4\).
* In one of the physical regions **between** the selected cuts or **beyond** an extreme selected cut, an actual passage between two of the prescribed contacts has consecutive prices \(b<b'\) satisfying
\[
                  b'-b\ge U+2,\qquad b<2d,\qquad
                  b'-b\le4\Delta+3.                              \tag{1}
\]
Here d is the distance of the two contacts inside this region and \(\Delta\) is its physical diameter. All internal incidences are retained other than at the **three or four** listed contacts. The gap on the chosen passage is not assumed to occur in an ordinary two-port.
* More exactly, if R is any positive real, either a gap in (1) exceeds \(Rb\), or the actual two contacts have \(d>(U+2)/(2R)\). The test gives a direct finite hit whenever all the tested early passage gaps on the sublist are small enough. No large ratio is assumed.

The gap estimate uses the finite detour estimates in [site deficit](site_deficit.md) and the computer-assisted dependencies of [four bivalent equality](four_bivalent_equality.md). It is aggregate in the widths, so many bounded active slots can pay for one large omission.

## A fact about four bivalents

In a connected graph of order below N with exactly four bivalent contacts and all other degrees full, call a contact pair bad when its longest price is less than twice its distance minus one. The bad pairs form a matching.

Indeed by [site deficit](site_deficit.md) any such pair x,y has equality \(b=2d-2\). The final section there shows that its block chain is a **single nonbridge** Z with two internal bivalents. Since x,y are bivalent they retain degree two in Z. Every internal low site of Z uses one of the two other contacts, either directly or in an off-block branch. The two charges are distinct, so each contact z outside Z belongs to the unique branch off one of those low sites \(z'\), with no other contact in the branch. If z is in Z put \(z'=z\).

Inside Z the pair \(x,z'\) is not bad. In the chorded hexagon of [four bivalent equality](four_bivalent_equality.md) this follows directly from the edges. In its other case \(z'\) is the spare inside one of the two pieces, say Y, reached from x by a turn of minimum one and maximum one, or minimum two and maximum three. Let these two costs be \(p,2p-1\). From the arrival site inside Y to \(z'\) the one-spare theorem gives maximum at least twice the distance h. Concatenate just in this piece. The x to \(z'\) minimum is at most \(p+h\), and its maximum is at least \(2p-1+2h\). This argument also works starting at y.

For z off Z attach its branch. Its turn from \(z'\) to z has site deficit at most one, since at the joint at least one edge enters the branch. Thus its maximum is at least twice its minimum. The lengths add independently at \(z'\). This proves the assertion for x,z and y,z, hence the matching property.

For a middle region with four distinct contacts of degrees **at least** two and all other degrees full we use the following additional observation. If a turn leaves a high contact (degree at least three in the region) **unused as an endpoint**, its site deficit is at most one. Hence its maximum is at least twice its minimum. Internal visits to the unused contact are allowed.

## Choosing a common route

Orient all cut shores from s towards t. They are nested. For two crossing s-sides A and B, the sum of the boundary sizes of \(A-B\) and \(B-A\) is at most four, by subtracting twice the number of edges from \(A\cap B\) to the complement of \(A\cup B\), which includes e. Each difference alone would need three. Distinct cuts cannot share an edge besides e, since their symmetric difference would have size at most two.

Number the cuts in this nested order. Take one of the four classes given by index parity and a bit indicating whether some real contact on the s-side is high **within that side**, after expanding all its internal slots. Use bit zero for a singleton s-side. Choose a class of maximum total \(w_i\).

The selected cuts yield two outer shores and a middle region for each consecutive pair. Between two selected cuts, all four middle contacts are distinct. On either one cut the only possible failure of distinctness would be a singleton shore, impossible on the middle side because there was another cut. For the two different cuts take an intermediate cut of the original list. Its s-side contains both middle contacts of the earlier cut and misses both of the later one, since no nonmarker cut edge repeats. Each middle is connected since its total boundary is four and distinct components would each need three edges. No edge skips across a region. The internal slot expansions preserve connectivity. Each middle contact retains degree at least two and its high status on the appropriate original side. Every other site in the middle is full.

Each nontrivial outer shore has at most three deficiencies, namely its two crossing contacts and one old terminal, with all three distinct and of degree at least two. Any terminal turn to a crossing contact has maximum at least twice its minimum by [site deficit](site_deficit.md). On a singleton shore take the zero turn.

If the class bit is one, start at the left. In each middle, no matter which crossing entered, choose an exit leaving a high contact on its right unused as an endpoint. All these turns have maximum at least twice the minimum. If the bit is zero, start at the right. The right contacts of every middle are then both bivalent. For each prescribed right contact, if there is a high contact on the left, choose the other left contact. If both are bivalent, the matching property guarantees a left choice whose pair is not bad. In all cases the selected middle turns have maximum at least twice minimum minus one. A list with one cut needs no middle choices.

This gives one terminal routing, with independent choices on the selected slots and all stated turns. Pieces have disjoint interiors, and there is only one transit in each region. Passing through an unused contact in a region is harmless. In particular the width U is available without using any cost property of a different simultaneous routing.

## Early gaps

Let k be the number of selected cuts. Initially use the sum of the k chosen slot intervals, with excess at least k and width U. At an outer turn with minimum d we need a price at least \(2d\). At a middle turn we need a price at least \(2d-1\). Stop each turn menu at the first actual price reaching its threshold, and ignore zero turns. Each stopped menu exists by the preceding proof.

If in all these truncated menus the largest consecutive difference is at most \(U+1\), add them one at a time. The translates of the growing interval overlap or abut, so each addition contributes its final price minus twice its initial price to the excess. The result has excess at least \(k-(k-1)=1\). Paying the two closing units still leaves excess at least minus one, forcing a dyadic. Thus some truncated menu has the asserted gap. Its lower price b is strictly less than its threshold.

For the upper bound apply the elementary bounded-first-passage lemma in [metric exterior](metric_exterior.md) at threshold \(b+1\). It gives \(b'\le2(b+1)+2\Delta+1\), hence (1), since \(b<2d\le2\Delta\). This is a bound for **an early** gap, not a general bound on every consecutive gap by diameter.

One can use a stronger adaptive form. Add any turn that can be absorbed at the current width, allowing its entire stopped span to increase the width. Until the last obstruction this procedure only improves the width. In a no-hit instance at least one turn remains with an early gap of size at least the final width plus two. The distance-or-gap conclusion follows by \(b<2d\).

## Scope

The extracted early gap is in a genuine three- or four-contact physical region, whose other contacts can still be low. Equivalence to the ordinary two-pole problem has not been proved. In particular it would be invalid to apply a bound on ordinary-body gap ratios there without additional reasoning. The result also does not force a large collection of the initiating cuts.
