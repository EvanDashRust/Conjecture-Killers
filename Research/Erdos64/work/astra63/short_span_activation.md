# The complementary price range for an adjustable receiver on a short crossing

30 December 2026 UTC. This completes [the separated-price result](long_span_activation.md) for its fixed-price setting. The station can cost much **more** than the entire span of its crossing. The proof uses both the ordinary count from crossings internal to intervals and a residue correction inside just one of the endpoint intervals. A single monotone subsequence suffices for the latter.

## 1. Statement

Use the setting, constants m, \(\kappa\), U, F and H of [the separated-price result §1](long_span_activation.md#1-data-and-result). In particular \(U=m^{o(1)}\), \(\log\log m=o((\log U)^{.01})\), \(F=2^{(\log_2 U)^{.01}}\) and \(|H|\le m/U\). Use the fixed common crossing price p, a power of two, or more generally any fixed common p with menus qualifying for the light-pair projection as specified below.

Retain the same activation hypotheses on the arms from one specified tip, including genuine fixed H labels, privacy, the unit and full residues modulo \(2p\), relative density and margin on \([P,CP]\) in the sense of the **maximum**, and the arbitrary-path bill. Keep \(F^5\le P=O(m^{1-\kappa})\). Assume the crossing tips have logical separation at least U on A. There is **no required comparison between P and this separation**.

Then there are \(O(m/F)\) records. This is per price class. Up to an \(O(\log m)\) factor it holds for all the indicated arm maxima together when the hypotheses hold class by class.

For example it covers a fixed crossing price four with a bounded fixed approach from one tip to a genuine nonbare slot to H, or to a genuine paid three-contact piece at its specified real exit, under the hypotheses of [the example in the preceding result](long_span_activation.md#1-data-and-result). A constant approach is not required; length \(o(P)\) is permissible under those hypotheses. The same statement holds for any other fixed power of two.

## 2. Pieces and cells

The case with a protected break between the two tips or with physical separation at least PU at the unprotected true prices is already proved in the preceding result. Suppose among the other records there are at least \(m/F\). The [local count and exterior charge](long_span_activation.md#2-one-actual-price-for-counting-all-prices-for-variation) use no condition on the mate y. Apply them here. Apart from \(o(m/F)\) losses, every usable receiving label belongs to a set \(H_P\) of order
\[
                          O(U^{1/4}m^{1-\kappa}/P).             \tag{1}
\]
The label assigned to a record stays fixed for all prices.

Realize the rail at true maxima on its unprotected sections. Use the least power of two \(S\ge P U^2\), and \(W=S\lceil U^4\rceil\). Divide the unprotected parts into W-site pieces, losing at most a bounded number of incomplete ends. This cutting uses just the original bounded number of protected steps, not a separate cut at every nonbare step. A site of \(H_P\) on A spoils its whole piece. The losses so far are \(O(W(1+|H_P|))=o(m/F)\). No other receiving label will be used.

Subdivide each retained piece into cells of exactly S physical sites. Delete records straddling a boundary, paying \(O((1+m/S) P U)=o(m/F)\) since their two logical tips have physical separation less than PU and all tips are distinct. All remaining records used here therefore have both tips in a common cell.

Within each cell use consecutive B-site bins with
\[
          B=\lceil 2^{(\log_2 U)^{.25}}\rceil,\qquad
          Z=\lceil 2^{(\log_2 U)^{.08}}\rceil .
\]
Skip incomplete bins and those intersecting a nonbare step of the underlying rail. This costs at most \(O((1+m/S+m^{1-\kappa})B+m^{1-\kappa})=o(m/F)\) sites, since the entire nonbare rail price off protected steps has the indicated bound. We retain the original unaltered physical cells for horizontal tests. A cell end may be in a realized slot, in which case its initial or final partial segment has no internal crossing contact and is kept fixed when the cell is traversed in full. Every used crossing attaches only at its original logical sites. The two contacts of each record are in different B-bins since \(B<U\).

Drop pairs of B-bins of multiplicity at most \(B/Z\). Their record count is \(O(m Z^{-.001})=o(m/F)\) by [power-link projection](SignedTripodSaving.md#statement) at the price p. For a different fixed p the same proof works with [menu projection](menu_projection.md#1-a-projection-for-private-link-menus) here, if each crossing offers a private menu including p, of maximum at most B and with no common odd prime divisor through \(\lceil Z^{.014}\rceil\). This includes the case where the price gcd is a power of two. Only p is used in the rest of the proof.

There are \(\gtrsim m/(SF)\) cells left with at least \(S/F^2\) retained records each. Indeed sparser cells account for only \(O(m/F^2)\) records, and at most S records can lie in one cell.

## 3. The ordinary price count in one full cell

Within each dense cell use the union of the old path and the retained crossings, all at the price p. The set K of end-to-end savings contains zero and is contained in \([0,S]\). To see nonnegativity, each alternative route is simple in the cell and avoids the exterior of the cell. Together with the unchanged rail elsewhere it is a permitted terminal route retaining the protected steps. Inside physical slots a path between logical contacts uses a whole passage, so a price gain would also improve the maximizing score. Partial slot steps at two external boundaries, if present, are compulsory and the exterior continues the original slot.

We have
\[
                              |K|-1\ \ge\ S/F^3                  \tag{2}
\]
for large m. The [matching estimate for power ears](power_matching.md#1-statement) suffices at a power p. For an elementary reduction to the [two-rail count](power_rail_count.md#1-statement-and-the-only-pair-test) valid also for the other permitted p, bisect the cell recursively, assigning each crossing to the first node separating its tips. At least one depth receives \(\gtrsim S/(F^2\log(2m))\) crossings. At each node on that depth the count applies to its two halves at their exterior ends: the prices are equal and the contacts distinct. A node with only a bounded number of crossings has at least one nonzero saving if nonempty, since the separation is at least U and p is fixed. Thus each such node gives a count of different lengths minus one proportional to its crossing count. Concatenation on this depth adds their excess cardinalities, by ordinary one-dimensional sumset addition. Since \(\log m=o(F)\), this proves (2).

Write g for the gcd of K. Then \(1\le g\le F^3\) by (2). Keep cells with one common g, at least \(\gtrsim m/(S F^4)\) cells. At least \(\gtrsim m/(W F^4)\) pieces have at least \(W/(S F^5)\) such cells. Indeed all pieces below that threshold contribute only \(O(m/(S F^5))\) cells. The following argument will find one opening per qualifying piece.

For any k of these cells used in full along the rail, write \(L=\sum\max K\). Their independent savings cover all multiples of g in
\[
                      [\,12S F^3,\ L-12S F^3\,],
                   \qquad L\ge k S/F^3 .                       \tag{3}
\]
Normalize by dividing by g in [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test). Indeed each normalized maximum is at most \(S/g\), the sum of maxima is \(L/g\), and the total of the excess cardinalities is at least \(kS/F^3\), whereas \(L\le kS\). Multiplying back gives the asserted, slightly conservative, loss. We will have k much larger than \(F^6\).

## 4. Correcting the entire modulus at one end

Give each qualifying cell an indexed crossing as follows. Choose any one retained B-bin pair of multiplicity \(>B/Z\) there. Thin by direction of the wire start, and by the two coordinate residues modulo \(2p\). Denote as X the bin at the chosen arm starts, and Y the other bin. There is a subsequence of at least \(c_p\sqrt{B/Z}\) records in monotone order on the two bins, allowing reversal of either. This is the increasing or decreasing subsequence bound. Take its median record i. Thus there are more than \(10g\) records of the subsequence on either side. This follows from \(\sqrt{B/Z}\gg F^3\), uniformly in the cell.

From the label for i use its arm to the tip \(x_i\) on X. For either prescribed side of exit from the cell, we can reach that side at actual prices covering **every residue modulo g** and bounded by \(CP+O_p(S)\). Only the assigned arm of record i and other proper crossings from this same cell are needed. The path misses the wire's terminal label internally and visits no other site of \(H_P\).

First require exit on the right in the physical order of A. If X is the later bin, go right on X and then along A to the cell boundary. Use disjoint triples strictly after the median on X to make optional two-crossing detours onto Y and back. The Y intervals of different triples are disjoint by monotonicity and all are outside the straight portion of this passage.

If X is the earlier bin, let q be the index with **rightmost Y contact** in the subsequence. From \(x_i\) travel in X toward \(x_q\), even if that direction is to the left on A. Use q to cross to Y and proceed right from \(y_q\) to the cell boundary. For optional detours take disjoint triples strictly between i and q in X order. All their Y intervals are strictly earlier than \(y_q\), hence miss the final portion entirely. They are disjoint from one another. The median crossing is not used in either layout, so potential overlap with its arm is harmless. For left exit reflect the construction.

A triple offers the signed gains over the straight part of the moving X path
\[
                    0,\qquad 2p+|\Delta y|-|\Delta x|
\]
for its three pairs. These gains have gcd exactly \(2p\): they are all multiples of \(2p\) by the coordinate thinning, and the two adjacent gains less the outer one equal \(2p\). Thus the choices at g disjoint triples together attain the whole subgroup of multiples of \(\gcd(2p,g)\) modulo g. At each addition the set of residues increases until it fills the subgroup, because the added set contains zero and generates the subgroup. The station's own choices cover every residue modulo \(2p\), so their translations of this subgroup cover the entire group modulo g, as required.

No interpolation inside this monotone subsequence is needed. All the detours together use at most the two B-bin lengths plus \(2pg\) in short crossings. The possible final crossing q is used just once, and the fixed flanks cost at most S, proving the indicated upper bound. Distinct endpoint cells are necessarily disjoint from all full-cell choices of (3).

## 5. Choosing a distance much larger than all endpoint prices

Work in one qualifying piece, using **cell indices** as the integer axis rather than physical coordinates. There are \(\lceil U^4\rceil\) locations and at least \(\lceil U^4\rceil/F^5\) markers, one per retained cell from §3. As in [the longer-scale entropy calculation](long_span_activation.md#5-a-larger-horizontal-scale), there is a dyadic interval of cell indices of length \(2R\) between U and \(U^2\), containing at least \(R/(4F^5)\) markers and having total variation from uniform at most \(1/1024\) on its \(2^{\lceil20\log_2 F\rceil}\) equal children. Indeed one starts in a dyadic covering of at most twice the length of the axis. The total conditional relative entropy increase is \(O(\log F)\) by integrality and marker density. At any tested level at least half the marker mass is in cells at the stated density. If none of these has the stated regularity, the conditional increase on refining that level is bounded below by a fixed positive constant. There are \(\gtrsim\log U/\log F\gg\log F\) disjoint refinements in the indicated range.

Let e be the length of a child in cell units. Take a child in the first quarter and its translate by \(R+2e\) inside the same parent, both occupied, by the small empty fraction. Their respective markers at indices i,j satisfy
\[
                   e\le (j-i)-R\le3e,\qquad
        k=\#\{\text{retained cells strictly between them}\}
                                            \gtrsim R/F^5 .
\]
The last inequality counts the marker mass of the whole intervening children by the discrepancy bound. In particular \(e\asymp R/F^{20}\gg F^3\).

In cell i use §4 to exit toward the right. In cell j use the opposite layout in reverse, entering from the left and ending at the second label. The physical path between the right end of i and the left end of j has length \((j-i-1)S+1\) when straight, since each full cell has S sites. Choose the two terminal layouts so the combined baseline length is congruent to \(RS\) modulo g. The two layouts cost \(O_C(S)\) whatever these choices. The excess over \(RS\) is therefore between \(eS-O_C(S)\) and \(3eS+O_C(S)\). It is a multiple of g and lies inside (3), since \(L\gtrsim RS/F^8\) and \(e\asymp R/F^{20}\). Use the corresponding actual savings, keeping any omitted cells straight. The result has length \(RS\), a dyadic since S was chosen dyadic.

All parts have their stated simultaneous supports, and the two H labels are the original actual choices. Equality closes a forbidden cycle. Otherwise there is a path between different \(H_P\) sites avoiding \(H_P\) internally. The same construction on the other qualifying pieces gives private openings off \(H_P\), with \(O(\log m)\) possible powers. But
\[
                     m/(W F^4)\gg |H_P|\log(2m)
\]
by (1) and \(U,F=m^{o(1)}\). This contradicts the fixed-power projection and proves the result.

## 6. Scope

In particular, in this setting a genuinely nonbare final slot or one of the paid fixed exits cannot escape solely by having price much larger than the distance between the two crossing tips. The number of records is controlled at every scale of such a paid arm. This requires the fixed-label menu and the simultaneous path bill. It does not give those properties to a long bare initial approach by fiat. The light-pair input remains material if the crossing price is not a power and its available private menu has a common small odd divisor.
