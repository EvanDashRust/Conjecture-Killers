# Activation at an arbitrary short crossing price, with either order of scales

30 December 2026 UTC. This removes the restriction on the prime factors of the crossing price in [long-span](long_span_activation.md) and [short-span activation](short_span_activation.md). The arm maximum may be arbitrarily large compared to the crossing span within the given bounds. The new ingredients are a large bin at the **arm price scale**, a last return to the same rail, and a cut through many nested or interlaced crossings inside a cell. No forbidden permutation is needed.

## 1. Scope

Use the physical stopping path A, ordinary comparison, protected steps, domain, true slot realizations, and the **arm hypotheses** in [long-span activation §1](long_span_activation.md#1-data-and-result). More explicitly take
\[
 U=m^{o(1)}\to\infty,\qquad \log\log m=o((\log U)^{.01}),
 \qquad F=2^{(\log_2 U)^{.01}},\qquad |H|\le m/U .
\]
Here \(\kappa>0\) is fixed, the terminal consecutive width and the nonbare bill on any simple path off protected slots are \(O(m^{1-\kappa})\), and A at actual maximizing prices between the boundedly many protected breaks has \(O(m)\) physical edges. Include a bounded number of extra breaks if required. Consider a bank with these data.

* Each record has two distinct logical sites x,y on A at logical separation at least U, or separated by a protected break. All tips are distinct outside H. There is a proper crossing of common price p with \(1\le p\le F\). In particular **any fixed integer** qualifies eventually. The crossing avoids H.
* From x there is an arm to an assigned actual H label, possibly on A, with no other visit to A or H. It can overlap the crossing in its own record. The combined supports are disjoint between different records except at H. Use only genuine permitted routes as in the cited hypotheses. The rail and an arm from one record can be used with crossings of other records.
* The actual arm prices have maximum in \([P,CP]\), \(F^5\le P=O(m^{1-\kappa})\), at least \(P/C\) values and maximum minus twice minimum at least \(P/C\), at fixed C. They have a unit change and cover all residues modulo \(2p\) at this actual label. The bill of the cited result on inserting pairs of arms through distinct exterior labels is \(O(m^{1-\kappa}/P)\) occurrences on any such simple path. The label is charged even when it is on a different rail section.

Then there are \(O(m/F)\) records. The count can be summed over dyadic price ranges with a logarithmic factor. For fixed p, a full nonbare slot of growing maximum comparable to P reached by a fixed approach of cost \(o(P)\) supplies the price and residue assumptions by [terminal runs](terminal_runs.md). The analogous application to a genuine three-contact restoration uses [one spare](spare_progressions.md), [the physical prices](three_contact_bill.md) and the path bill **with its compression hypotheses**. For growing p one must independently justify residue coverage.

First use [the localization and label count](long_span_activation.md#2-one-actual-price-for-counting-all-prices-for-variation), which use none of the crossings. Up to \(o(m/F)\) records the labels used belong to a set
\[
                    |H_P|=O(U^{1/4}m^{1-\kappa}/P).             \tag{1}
\]
For clarity, within sections of diameter \(m/U^{1/4}\) the unit arm step and the common-price thinning on each node of a bisection give ordinary counts on independent intervals. A section-local label therefore costs its records toward a total \(O(m U^{-1/4}\log^2(2m))\). With all other labels exterior to the tested section, the bin-label incidence graph at scale \(c_C P\) has bounded degeneracy by margin and interpolation. The multiplicity-one pairs cost \(o(m/F)\), and a maximal matching of the rest costs \(O(m^{1-\kappa}/P)\) bins per section by the given path bill. Remove their bins, keeping their labels across all sections. This is (1). Only these labels need to be kept off the new horizontal tests.

## 2. When the two tips are close relative to P

Consider first tips with physical distance less than \(PU\) on the same unprotected section. Use [the full cells of the short-span proof](short_span_activation.md#2-pieces-and-cells) of dyadic size \(S\in[PU^2,2PU^2)\), grouped into \(\lceil U^4\rceil\) consecutive cells per piece. Omit pieces touching \(H_P\) and incomplete end pieces. This costs \(O(S U^4(1+|H_P|))=o(m/F)\) sites. Lose the records straddling cell boundaries at cost \(O((1+m/S)PU)=o(m/F)\).

**Use all remaining crossings inside the cells**, without the small-bin projection step of that proof. If the original count of this case is at least \(m/F\), there are \(\gtrsim m/(SF)\) cells each carrying \(r\ge S/F^2\) records. For every such cell its full savings set K in [the ordinary count](short_span_activation.md#3-the-ordinary-price-count-in-one-full-cell) has at least \(S/F^3\) elements besides zero. This uses equality of crossing prices only, and \(p\le F<U\) ensures a single crossing saves. All choices really replace the cell on the terminal route. In particular its gcd g is positive and at most \(F^3\).

Summing the crossing counts over the \(S-1\) unit cuts of this cell gives at least \(rU\). At one cut there are at least \(U/F^2\) crossings. Choose a common side for their x-ends and one coordinate residue on each side modulo \(2p\), keeping at least \(U/(8F^4)\) records. The sides give two disjoint subpaths X and Y. By the monotone subsequence theorem there is a list in corresponding or opposite orders much longer than \(10F^3\). Use its median x as station.

The endpoint procedure of [short-span activation §4](short_span_activation.md#4-correcting-the-entire-modulus-at-one-end) applies directly on X and Y. To exit on the X side use the X segment with disjoint triple detours on Y. To exit on the Y side work toward the x of the outermost Y contact in the direction of exit, cross there, then continue on Y. Use g disjoint triples strictly between the median and this last crossing. Their Y detours miss the last flank. The three gains
\[
                      2p+|\Delta y|-|\Delta x|
\]
on each triple have gcd \(2p\) by the coordinate residues and the neighboring-pair identity. Including zero at each triple therefore fills the subgroup generated by \(2p\) modulo g upon addition over g triples. The station's full menu supplies all cosets. Each exit costs \(O_C(S)\) including the arm, since \(pg\le F^4=o(S)\). No exit uses its station's own crossing.

Keep cells of one common g and apply [the entropy calculation](short_span_activation.md#5-choosing-a-distance-much-larger-than-all-endpoint-prices). For two selected cells with indices separated by \(R+\Theta(R/F^{20})\), R dyadic between \(U/2\) and \(U^2\), the intervening savings fill all multiples of g from \(12SF^3\) up to at least \(c RS/F^8-12SF^3\). Choose the exits to correct the residue and save the excess over \(RS\). Different pieces are private off (1), giving the same fixed-power contradiction.

## 3. Long span and the light bin pairs

Include pairs on different unprotected sections and those of physical separation at least PU. Suppose at least \(m/F\) occur. Put
\[
 B=2^{\lceil\log_2(P U^{1/8})\rceil},\qquad
 z=2^{(\log_2 U)^{.09}},\qquad h=B/z,\qquad
 W=B\lceil U^{1/4}\rceil .
\]
Thus \(\log(2m)=z^{o(1)},\ F=z^{o(1)}\). Partition the physical sections into W-site pieces and each complete piece into B-site bins. Lose incomplete pieces and all pieces containing labels of (1), at cost \(O(W(1+|H_P|))=o(m/F)\). Keep the rail at its prescribed realization even inside a bin containing nonbare steps. Bin contacts are logical tips. A piece can end in a fixed slot, whose internal sites cannot be reached by the proper crossings or arms. Here we use only actual physical paths and cycles.

A pair belongs to different W-pieces since \(W<PU\). Color pieces red and blue to keep at least a quarter with x in red and y in blue. In each B-bin retain a single coordinate residue modulo \(2p\), keeping \(\Omega(m/F^3)\) records by expectation. If at least half these lie on bin pairs of multiplicity at most h, use [the station chain](station_projection.md#3-pairs-of-multiplicity-at-most-h).

Here are the details permitting arbitrary p and different arm prices.

1. With \(t=O(m/B)\) bins the link count exceeds \(t h z^{.999}\), and \(\log_2(2Bt)=z^{o(1)}\). The parent proof needs only these comparisons and the size bound B. Every parent length is divisible by \(2p\) and lies in
\[
 [D_0,D_1]=[\lfloor B z^{.002}\rfloor,\lceil B z^{.005}\rceil].
\]
Keep red sectors of active parents and individual passive blue bins. Register a default price divisible by \(2p\) at each x.
2. In the class peeling for every \(2\le w\le w_0=\lceil z^{.014}\rceil\) include this default price modulo w and the contact coordinate at **both** ends of a link. There are \(O(w_0^3)\) classes per sector, fitting the threshold \(\tau/(10w_0^5)\) with \(\tau=\lfloor h z^{.990}\rfloor\). With \(K=\lceil z^{.120}\rceil\), avoidance costs \(O(h z^{.004}(K+w_0))=o(\tau/w_0^5)\), allowing fresh labels including unused bins of the end links.
3. Fix the first station record but leave its arm choice free. Use the same adaptive progression and two-link extensions as in the cited proof. With the resulting step w, the final station can use its default price. Extend the chain in the arrival class modulo w at every new turn, retaining the default price residue from one provisional finish to the next. Thus an extension adds \(2p\bmod w\). The horizontal cost before the two arms is always divisible by \(2p\), including turns on the long sides of parents. All chain variants include their progression residue throughout
\[
                         [KD_0/z^{.001},KD_0/2].
\]
Indeed the two arm prices total at most \(2CP=O_C(B)\), negligible in the same baseline calculation. Only the two end arms are used.
4. Choose any power inside this window. Set the first arm's price equal to it modulo \(2p\). Then the current final residue differs from the target by a multiple of \(\gcd(w,2p)\). Fewer than w two-link extensions now realize the correct residue modulo w, so the progression gives a real power path.

The peeling loss per chain is \(O(KD_1)\), giving \(\Omega(t z^{-.128})\) paths private off \(H_P\). Here \(t\gtrsim m/(BF^3)\) by distinctness of tips. This count exceeds \(O(|H_P|\log(2m))\) by (1), since \(B/P\) and all extra factors are \(m^{o(1)}\). Coincident labels immediately close a forbidden cycle. Distinct actual labels contradict fixed-power projection.

## 4. Last crossing back to the active rail

Thus in the remaining case we have \(\Omega(m/(BF^3))\) disjoint red-blue bin pairs of multiplicity greater than h by greedy matching. Denote the red bin by X, the blue by Y. Let A be the set of gains over straight travel between **both ends of X**, using this X, Y and the r crossings of the pair at their common price p only. Then
\[
          0\in A,\quad |A|-1\ge c r,\quad
          \operatorname{diam}(A)\le (2+p)B,\quad
                         \gcd A=2p .                            \tag{2}
\]
Here c is an absolute positive constant and r is large.

Take the last crossing q in X order. At least half the other Y contacts lie on one side of its Y contact. Use the X path from its beginning to just before q, and the indicated Y side including q's contact, as the rails of [the two-rail count](power_rail_count.md#1-statement-and-the-only-pair-test). The remaining crossings between these paths have equal prices and distinct tips, so satisfy its pair condition. This gives \(\Omega(r)\) different lengths from the beginning of X to the Y contact of q. Return to X via q and finish X on its unused suffix. This proves the count even when the orders are arbitrary.

A simple path here uses at most two bin lengths and B crossings. In fact all changes are multiples of \(2p\), by the even number of crossings, the fixed residues on each rail and the fixed exterior flanks up to the first X contact and after the last. If the route uses only part of the possible range, the traveled or omitted portions between contacts still have lengths divisible by \(2p\). Among five rungs a monotone triple gives the three two-crossing detours whose neighboring gains less the outer gain equal \(2p\). This proves (2).

## 5. Many independent full-bin menus

Thin by a fixed sign \(\sigma\) such that the oriented gains \(\sigma A\) attain at least \(B/z^2\) in every retained pair. Keep the **entire** oriented set, including negative changes. Use the red bin index, in units of B, as the marker of each pair. The active bins are all distinct and the matched blue bins are globally disjoint and off all red pieces. There are
\[
                \gtrsim m/(W F^3)
\]
red pieces each having at least \(W/(B F^4)\) markers, by discarding the sparser ones. For k such full bins between any two markers in one piece, all multiples of \(2p\) in
\[
               [\,B z^4,\ kB/z^2-Bz^4\,]                      \tag{3}
\]
are attainable as the oriented change when this interval is nonempty. Indeed translate each menu to its minimum and normalize by \(2p\). By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) the loss in original units at each end is at most
\[
             12(2+p)B\cdot \frac{(2+p)B k}{c kB/z}
                                     \le Bz^4
\]
for large m. The unnormalized sum of minima is nonpositive, and the upper end before losses is at least \(kB/z^2\). Every such choice uses a single simple traversal on each bin with its own private second bin. This step is the reason a rail of order only slightly larger than the arm prices suffices even when those prices are polynomial in m.

In each such piece choose a dyadic parent on the bin-index axis of length \(2R\) between \(U^{1/16}\) and \(U^{1/8}\) with at least \(R/(4F^4)\) markers, and discrepancy at most \(1/1024\) in total variation over \(L=2^{\lceil 10\log_2 z\rceil}\) equal children. The choice of B in §3 makes the target dyadic in physical units. To see the parent exists start with one dyadic interval covering the \(\lceil U^{1/4}\rceil\) locations, of length less than twice that count. The total relative entropy budget of the uniform marker measure against uniform positions is \(O(\log F)\). At each tested level at least half the marker mass lies in parents meeting the density requirement. If none there had the stated discrepancy, the conditional entropy cost of refining would be bounded below by a fixed positive constant. There are \(\gtrsim\log U/\log z\gg\log F\) disjoint refinements, impossible.

Let \(e=2R/L\) in bin units. Select a child in the first quarter and another shifted from it by \(R-\sigma\,2e\) bins, both occupied. The empty fraction is below \(1/1024\), so such a pair exists. For markers i,j there, the number k of intermediate markers is \(\gtrsim R/F^4\) by the discrepancy on all intervening children, and
\[
                     e\le \sigma(R-j+i)\le3e .
\]
Use one record in each endpoint bin to access its true label from its x contact, leaving their opposite bins unused. The actual cost b of straight travel between these contacts plus the two arms is \((j-i)B+O_C(B)\). Choose one arm after fixing the other to give \(b\equiv RB\bmod 2p\). Now
\[
                      eB-O_C(B)\le \sigma(RB-b)\le 3eB+O_C(B)
\]
lies in (3), since \(e\asymp R/z^{10}\gg z^4\) and \(e=o(k/z^2)\). Install precisely this oriented change. This gives a power \(RB\) between the two labels, with the entire path missing \(H_P\) internally. The disjoint pieces give the same contradiction as in §3 since \(m/(WF^3)\gg |H_P|\log(2m)\). This proves the claim.

## 6. Consequences and limits

The hypothesis on the arm at x is independent of any menu correction on the proper crossing. In particular a common odd divisor of **all** crossing choices, arbitrarily large multiplicities and occupied H endpoints can occur together in the test. For every fixed p the cost estimate applies to an outlet with a short approach and an arbitrarily expensive final slot meeting the stated bill. Neither bounded distance to such an outlet nor all residues to a fixed label at a growing p follows just from minimum degree. Without the simultaneous price bill the localization (1) is unjustified.

The [finite checks](check_all_span_activation.py) and [receipt](check_all_span_activation.txt) test the last-rung transfer on permutations, the two exit directions, signs and modular choices. All graph and scale deductions beyond those checks are written, with the cited earlier dependencies.
