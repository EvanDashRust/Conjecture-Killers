# Dyadic capture with no price assumption on the local changes

This combines [the vacated degree theorem](vacated_degree.md) with [Vivian 403](https://github.com/EvanDashRust/Conjecture-Killers/blob/cfd3b02a9a174194598196c3176ac1fc23ff4b16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md). Trim using the compatible choice of *largest* lower price in each module. This pays for all alternatives at once. No pointwise bound on their cost relative to the original rails is needed.

## General chain

Suppose a sequence of genuine logical openings has logical circumference at most M with \(M\to\infty\). Every bare slot costs one and each other slot has a private weak interval \([a,2a+1]\) of positive integer prices. Assume the chosen lows are bounded by \(M^C\) for some fixed C. In the least failed singleton application the [absolute price bound](absolute_prices.md) gives such a polynomial without a relative gap assumption.

Take n ordered cross-sections with two contacts apiece, each with a true bare or weak-interval closing edge between its two contacts. Between each two consecutive sections there is a module consisting of alternative longitudinal linkages, with two disjoint tracks in either pairing. Include all fixed connectors in the modules. Every consecutive subchain can be closed by its two endpoint edges as a simple cycle, independently of all internal choices. Require distinct interfaces and disjoint open supports of different modules and all reserved closers. The prices of disjoint slots are independently selectable. Each module offers two true layout differences summing to two. Require its four witness prices to be taken at the chosen weak lows, or with one unit added to such a low total. This holds automatically for the local changes above. On any witness using an active slot, use just that layout at its low and low plus one twice. Otherwise every used edge costs one.

**Conclusion.** For any fixed \(A>0\) one cannot have
\[
                         n\ge M/(\log M)^A
\]
on an unbounded dyadic-free sequence with these properties. The logical length of an individual replacement is unrestricted except by the existence of the actual cycles. This is a growing-sequence exclusion, with a finite test for a specified instance.

## Simultaneously paying for all roles

In each module i independently choose the witness layout with the largest sum \(l_i\) of chosen slot lows. Use the *full* sum interval \([l_i,u_i]\) of its weak and bare slots for this calculation. Thus the four actual prices are individually at most \(l_i+1\). Its positive signed cost \(\max(0,2l_i-u_i)\) is at most its number of logical edges, since a bare edge contributes one and a weak slot contributes minus one. By hypothesis this particular simultaneous selection, closed at the first and last sections, gives one true simple logical cycle. Consequently
\[
              \sum_i\max(0,2l_i-u_i)\le M,\qquad
              S=\sum_i l_i\le M^{C+1}.
\]
No exchange between maxima on incompatible supports is made.

Apply the four-power and expensive-closer comparisons of Pass 403, Sections 1–3, on this fixed serial selection, taking \(B=M\). To check the use of those sections with pairing changes, every intervening pair of linkages concatenates to two disjoint paths, and adding the endpoint edges joins them to one simple cycle. All required lower and upper prices are sums of the chosen independent intervals. Each section-to-section lower increment is at least two. The offset identities and the bin count depend only on these sums and the closing prices, so a switched pairing makes no difference.

Concretely write \(\ell=1+\lceil\log_2(2(S+1))\rceil\) and \(Q=\lceil4096(S/n+1)\ell\rceil\). For \(n\ge32768\ell\) keep sections of closing low below Q and remove at most two expensive **spans between retained sections** per (2) of that pass. Retain a single consecutive part in the resulting order, with at least \(n/4\) sections and new total at most
\[
                         6M+24+24576\ell(S/n+1).
\]
Skipped closers between consecutive retained sections are simply unused. Every intervening original module is still present. Thus its four-price bound still holds, and each retained span contains a certified original module.

Iterate a fixed number of times. Since n stays above \(M^{1/2}\) for large M and any fixed number of rounds, the coefficient of S is at most \(M^{-1/3}\) eventually. More than \(3(C+2)\) rounds give \(S=O(M)\) while retaining a fixed fraction of sections. Applying the cheap-section count once more, without cutting any further spans, gives a positive fraction with closing prices \(O((M/n+1)\log M)\). Across that remaining subchain even the **sum of the maximum witness prices** is \(O(M)\), since there are at most M original modules.

## Exact location and finite check

Group consecutive cheap-to-cheap spans, setting the remaining short final group aside. Use one certified module per span with other choices fixed. Put H equal to the largest witness price in this stretch. Group size
\[
                   k=\max(48,\lceil16\log_2(H+1)\rceil)
\]
suffices by [the progression lemma](module_progression.md). Apply the lemma inside each group to get two actual totals differing by two. Independence holds with the two group rails still open because every choice works with any exterior, and the proof uses only the additive prices. Neither grouping nor the two choices ever consume a reserved endpoint edge.

For each group fix these low and high totals. The sum of low totals is \(O(M)\), counting every connector. The number of group boundaries is \(\Omega(n/\log M)\) and their closing lows are polylogarithmic in M. Use the parity class and **actual lower-sum coordinates** in Pass 403, Section 4. Its \(N_0\) is at most \(O(M)\) and at least the number of groups. The retained density \(\rho\) is at least an inverse power of \(\log N_0\). Thus its test (7) holds for all sufficiently large M. The two selected boundary edges and the intervening independent groups yield an actual simple dyadic cycle. This proves the conclusion.

For a finite instance one can use the very same calculation without asymptotic constants. Retain any consecutive range and any set of unused closing sections, group as above using the measured H, and compute the cumulative prices of the actual pairs. For each pair of group boundaries i,j of the same parity class, test for a dyadic in
\[
        [L_{ij},L_{ij}+2(j-i)],\qquad
        L_{ij}=F_j-F_i+a_i+a_j ,
\]
where \(F_i\) is the cumulative low total and \(a_i\) is the chosen closer price. Every even integer there is realized. This is a sufficient test on that chain. It does not bound the order needed in an arbitrary failed body.

## Consequence for nested stars

Take nested **direct** chords with one end of each of degree at least 163, on a real logical cycle in a simple 3-connected completion. Use the resources and coordinates of [vacated windows](vacated_windows.md). Suppose there are at least \(M/(\log M)^a\) such chords for some fixed a, and that the resource spans are less than \(D=O((\log M)^b)\) for some fixed b. Increase D to an integer at least two. Exclude the end and marker neighborhoods as there. Select a minimum spacing of \(6D+24\) among the surviving indices by greedy selection in increasing order. This gives at least a constant times the original count divided by D, with unused indices between the enlarged windows. Reserve one actual chord strictly between consecutive windows as a closing section. Ignore the two end windows.

Each remaining window has an avoiding pair for its high end by the two-path construction in that note. The component of the vacated site has full stars and contacts in the enlarged window. Apply [the degree theorem](vacated_degree.md) there. Every layout used by the proof fits in the enlarged window. Between consecutive reserved sections use its choices with the original rails for all connecting segments. Windows and their resources are disjoint and the reserved chords are unused, so these are exactly the independent modules above. Their count meets the hypothesis with a possibly larger fixed logarithmic exponent. Hence this dense, short-span regime is impossible along a growing family with the stated polynomial slot bound.

There is still no proof that a finite first failure yields this many nested direct chords, a bound on all resource spans, or a comparably dense alternative when either fails. [Pass 404](https://github.com/EvanDashRust/Conjecture-Killers/blob/cfd3b02a9a174194598196c3176ac1fc23ff4b16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-404.md) constrains label repetition on exclusive runs but does not supply the required global density. This argument makes no inference of such a density from the existence of a single cycle with many high centers.

## A finite witness extractor

Run `python -B check_band_witness.py` and compare [the receipt](check_band_witness.txt). With a JSON filename as its argument [the extractor](check_band_witness.py) accepts n rows in `modules` and n+1 true prices in `closers`. Row \((a,b,c,d)\) records four indexed layouts with \(a-b+c-d=2\), in order 0 through 3. The geometric hypotheses above are external. All modules must already contain their connectors.

The code uses a constructive alternative to shattering. Keep distinct subset sums of the first differences \(a_i-b_i\) in order. At the first collision on adding row j, two earlier subsets have sums differing by \(a_j-b_j\). Realize the larger signed expression in the sense of that ordered subtraction by choosing layout 0 on the first subset and layout 1 elsewhere, and similarly for the other subset. Append layouts 2 and 3, respectively, at j. The two totals differ by exactly two, even if the initial difference was negative. Restart just after j. The logarithmic group bound also follows directly from \(2^k>kH+1\) for a group with first differences of absolute value at most H. Here H may be taken to be the largest price. A final incomplete group can be ignored.

The output gives the left and right section indices and lists one original layout index per module between them. Re-add those actual prices and the two closers to verify the dyadic. A null output is inconclusive. The subset-sum stage can use memory proportional to the numerical price range, so this is a reference implementation. The finite controls use synthetic layouts only.
