# Signed costs of an ordered family on two maximum rails

29 December 2026 UTC. Written finite argument. A rung here means an actual path with no further rail contact. The first conclusion accommodates an arbitrary fixed crossing anchor. The subsequent ordering assertion requires a variation at each inversion, automatic at one common power price. The signs are used only in counting sets.

## 1. Data and assertions

In a simple dyadic-free graph let P,Q be vertex-disjoint paths from the corresponding sources to two distinct sinks, oriented from sources to sinks, of maximum combined length t over all linkages in **either** pairing. Count actual physical edges. Let V be the set of all these linkage totals. Write \(q=|2V-V|-1\) and \(L=\lceil\log_2(2t+2)\rceil\). Use positions x on P and y on Q measured from the respective sources.

Take records \((x_i,y_i,p_i)\), each with a rung joining the two indicated sites at a power price \(p_i\) including one and two. Different rungs have disjoint interiors, all off P and Q. The \(x_i\) are distinct. The \(y_i\) may repeat. Two records invert if \(x_i<x_j,\ y_i>y_j\), or after exchanging i,j. We have:

1. If **one additional rung**, the anchor, inverts every record and has private interior disjoint from all their interiors, then there are \(O(L^3(q+1))\) records. Its price is arbitrary. The result holds also with the roles of the rails reversed.
2. If every inversion permits two different total prices on its two-track subrectangle, then deleting \(O(L^4 q)\) records leaves the \(y_i\) nondecreasing in order of \(x_i\). This hypothesis holds at a single fixed power price, or if every inversion between unequal powers can vary the price of at least one of its rungs in the same footprint. A footprint includes its endpoints and any extra sites needed for such a choice. These are required private across records away from their rail contacts.

For the second assertion, the two-track subrectangle is the pair of rail intervals between the tips, together with those two rungs. Switching the suffixes on two inverted rungs gives a source-sink linkage and permits independent choices between the prices on that pair. At equal powers p, a zero saving on the switch would make a simple cycle of length \(4p\) on the two gaps and the two rungs, impossible. Thus the stated cases give the variation. At unequal powers the zero-saving calculation alone is insufficient.

## 2. An anchored rectangle and a guard

For the first assertion assume all x's are greater than the anchor x and all y's smaller than its y, by reflection of both paths if necessary. Use the anchor as one connection, keeping the initial P tail and the final Q tail. In the rectangle strictly to its right on P and before it on Q the other path may run from the Q source to the P sink. For one record i this path has cost
\[
                   |P|+D_i,\qquad D_i=y_i+p_i-x_i .
\]
Write \(\delta\) for the fixed cost of the first connection plus \(|P|\), so a single transition gives \(\delta+D_i\) in V.

For a subset in a rectangle let \(\mathcal V\) denote the linkage totals so obtained using for the free path **only** the two rails in their indicated parts and the designated rungs of that subset. We allow all simple traversals with these data. Put \(Q_*=|2\mathcal V-\mathcal V|-1\). If the subset has an upper right guard, that is, one further record m with \(x_m>x_i,\ y_m>y_i\) for every record to count, include m in \(\mathcal V\). We show
\[
                     \#\{\text{records before m}\}
                                    =O(L(Q_*+1)).              \tag{1}
\]

Divide the records before m by median x. In the left half choose i at a largest y. For every j in the right half with \(y_j<y_i\), the detour on Q between \(y_j\) and \(y_i\) using both rungs and the P interval has cost change
\[
                  S_{ij}=p_i+p_j+(x_j-x_i)-(y_i-y_j).
\]
It can precede the final crossing at the guard. Combining this change with **separate** single transitions gives
\[
                      S_{ij}+D_i-D_j=2p_i+2(x_j-x_i),           \tag{2}
\]
strictly increasing positive values. For \(y_j=y_i\) use \(D_j-D_i\). These are distinct and nonzero, since equal single-transition lengths at a common y would give \(x_j-x_i=p_j-p_i>0\), yielding a simple cycle of length \(2p_j\) through that common site. Here \(p_j\ge2\). Pay the strict and equal cases separately. Discard all these j's and recurse on the left half and on the remaining right half. These two lists have strictly disjoint, increasing ranges on both rails.

At each depth the lists therefore have strictly ordered, disjoint footprints on both rails. In every other nonempty list of that depth we may add the changes (2) independently as follows.

* In the first witness use each chosen Q detour, or none in a list, and exit through the fixed guard. These detours are disjoint.
* For each of the two other witnesses use a Q-to-P single transition in each selected list and a P-to-Q transition in an intervening list to reset the side. The latter transitions are fixed identically in both witnesses. The order on both rails makes all passages simple. After the last selected list continue on P. Thus the signed difference of these two full costs gives the sum of the selected \(D_i-D_j\). For an unused list take the same transition in both witnesses.

Together these allow the sum of all the independent local choices, up to a fixed translation, inside \(2\mathcal V-\mathcal V\). In the tie case use just the two transition witnesses and a fixed first witness. The option of zero in each list gives a bound by \(Q_*\) on the total number paid in this parity of lists, using \(|A+B|\ge|A|+|B|-1\) for nonempty finite integer sets. Repeat with the other parity. There are \(O(L)\) levels.

The singleton lists left at termination have strictly increasing x and y. Group these in successive triples. In a triple one of the three possible Q detours has nonzero change. Indeed for the ordered triple i,j,k their changes satisfy \(S_{ik}=S_{ij}+S_{jk}-2p_j\), now computing the Q gaps in increasing order. Use one such change per triple, or zero, and finish at the guard. This pays all but at most two further singletons by \(3Q_*\). This proves (1).

## 3. Without a guard

Bisect the whole anchored family by median x. Choose m at a maximum y in the right half. In the left half pay all records of y smaller than \(y_m\) by (1), and all ties by the single transitions at a common y. Recurse on the other left records and the whole right half. The y ranges of these two lists are strictly separated **in reverse order**. Each nonempty list K of a given depth costs
\[
                     O\big(L\,|2\mathcal V(K)-\mathcal V(K)|\big)
\]
for the assignments made there. This includes the single assignment in a terminal list of size one. Here the original external anchor is fixed in \(\mathcal V(K)\). One cannot simply compose all these linkages from the different reverse-ordered lists. Instead we control the locations of their costs.

At any one depth number the lists by increasing x. Put
\[
          \mu_i=\min_{K_i}y-\max_{K_i}x,\qquad
          \nu_i=\max_{K_i}y-\min_{K_i}x .
\]
These ranges are disjoint and decreasing. For \(i\ge2\) we claim
\[
                        \mathcal V(K_i)\subseteq
                               \delta+[\mu_i,\nu_{i-1}] .       \tag{3}
\]
The lower bound holds because the second path has to reach a y in the list and finish from one of its x sites. For the upper bound replace **the anchor** in the first path by any rung in \(K_{i-1}\). This other test still works with the same free path through \(K_i\). Indeed the new initial P and final Q portions miss the free path by strict reverse ordering. The price of that free path less \(|P|\) is now at most \(y-x-p\le\nu_{i-1}\) by maximality of the two original rails. The upper bound is applied back to the same path with the original anchor. This proves (3).

The intervals in (3), before translation, have positive lengths at most \(2t\), and even or odd index intervals separately are disjoint. Each corresponding signed set lies in the common translation of the triple enlargement of its interval about its center. At each dyadic floor of interval length the enlargements have bounded multiplicity by elementary spacing. Since every signed set belongs to \(2V-V\), their cardinalities sum to \(O(L(q+1))\) per depth, including the first list by direct comparison. Summing the previous charge over the \(O(L)\) depths proves the first assertion.

## 4. Ordering after deletion

For the second assertion bisect the original record family by median x. In the left half pay every record strictly above the least y of the right half using the latter as an anchor. In the right half pay every record strictly below the greatest y of the left half using that maximum as an anchor. Reversing both rails as necessary is legitimate. Delete the paid records and continue on both remainder lists separately. The resulting list has nondecreasing y, allowing ties.

We check the sum of the local charges. In any list needing a deletion take its two rail intervals and allow all two-rail traversals from their initial to their final ends, in either pairing, using the family's rungs there. The y interval has positive length because an inversion is present. Write U for the local menu and \(q_U=|2U-U|-1\). Every such traversal extends by the unchanged rails to a genuine linkage. In particular the original portions are maximum locally. The assumed variation gives \(q_U\ge1\). The first assertion therefore pays \(O(L^3q_U)\) here. The local use of L is valid with the original larger price parameter. A rectangle with one rail interval ending at a boundary contact of the next list causes no issue: among the positive-y-span lists at any depth use every other one. Their closed intervals are disjoint on both rails, so all local menus can be added simultaneously with fixed intervening rails. A swap of outgoing tracks changes only the names of the two continuations. The allowed order is that of the intervals, which is increasing on both rails. Thus \(\sum q_U\le q\) separately for either parity of lists. Multiplying by the \(O(L)\) outer depths proves the asserted \(O(L^4 q)\) deletion bound.

## Scope

The first assertion uses a single additional anchor whose price need not be a power. A subfamily of records sharing a second tip is admitted, since the individual free transitions at that tip on different tests are distinct. The second assertion alone does not pay for repeated second tips in the nondecreasing list or guarantee a large number of distinct first tips on every actual pair of tracks. Those are separate geometric questions.

[Finite controls](check_monotone_track_bands.py) check the free-rectangle identity as well as the [strict matching arithmetic](monotone_track_bands.md). The [receipt](check_monotone_track_bands.txt) is separate from the combinatorial argument.
