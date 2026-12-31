# Simultaneous interpolation at many dyadic height scales

31 December 2026 UTC. This is the allocation step for [the near-quadratic distance bound](distance_nearly_quadratic.md). It uses actual positive choices from different private records. A price tagged at one label need not be available at another. Two occurrences of one common label can make one shortcut through it, with **one** visit to that label. Signed additions count price diversity inside a single menu and are never used as physical traversals.

## 1. Statement

Take a path P with d logical steps, with actual positive physical prices fixed along it. Heights f at its vertices are their logical coordinates. Elsewhere a label needs just a real height coordinate, fixed for every use of that label. There is a set S of labels, possibly on P, of size at most \(d^{1-\xi}\), for fixed \(0<\xi<1\). The following are the data in an assertion of impossibility.

1. There are \(d^{1-o(1)}\) records with different starts x on P outside S. They lie on one portion X of P of physical cost polynomial in d. Each record permits various actual transits to S, each meeting P only at its start and possibly its last label, with no further S visit. Supports of different records are private outside their starts and labels. Choices within one record may intersect. The price set testing all simple terminal paths so obtained, also allowing the reserve in item 4, has consecutive interval width \(O(d)\).
2. Fix an interval J of f-coordinates at distance at least \(c d\) from X, lying on one side of X, with \(|J|\le C d\). Use a common family of \(O(\log d)\) scales
\[
                  d^{1-\xi/4}\le T\le d^{1-\eta},              \tag{1}
\]
where \(\eta>0\) is fixed. They are dyadic with a common multiplier, so their ratios are integral powers of two. At a scale, partition J into disjoint half-open intervals of length T, omitting a possible remainder. Each record designates, on at least \(c\log d\) scales, at least \(cd/T\) of those intervals. The constants in the assumptions can be decreased to a common \(c>0\).
3. In each designation the record offers at least \(cT\) distinct prices in some interval of length \(CT\), each tagged with **one** attainable label whose height lies in that designated interval. Either all these prices are polynomially bounded in d (one fixed degree), or all their tags agree. Translations can differ between records, scales and intervals.
4. Each record also has a reserve passage, with an interval of consecutive prices of width tending uniformly to infinity. Its far end can be any S label or another P site. In the latter case that site may be a private second P tip of this record. Require the same privacy as above, with only the two tips on P allowed, and that no other record starts at that private tip. A reserve can use its own record instead of that record's other choices.

Then these data cannot hold along any growing sequence of d. A fixed translation on the entire tested price set does not matter. Only the actual used portions of P need be available together. The hypotheses do not require the records to have the same selected scales or the same target intervals.

## 2. Keeping one reserve while freeing the labels

Weight a designation by T. Every record has at least \(c'd\log d\) weight, at most \(O(d)\) per scale. In each designation retain the more numerous type of tags, on P or off P. Keep one type giving at least half the weight in each record and take a common type on half the records. Also fix whether the reserve leads to P or off P by sublisting. Constants may decrease. We will keep weight at least a fixed multiple of \(d\log d\) per working record. All retained working labels will be **off the edited path**.

For a reserve off P choose two records in the first quarter of the list in x order with the same reserve endpoint, possible by the power loss in \(|S|\). Use the two reserves together as one jump with one fixed. Keep the last three quarters for the working system, deleting the single spent label by dropping its bin at each scale at a cost \(O(d^{1-\eta})\) per record. For working labels off P this suffices. For a reserve to P with exterior working labels simply take a median reserve and keep the half of the starts on the unskipped side.

For working labels on P orient the path so J is later than X. Reversing the path merely reverses the order on J. Before making any reserve choice, cut J in two places common to a positive fraction of records so the three successive subintervals \(J_1,J_2,J_3\) each carry a fixed positive fraction of the required weight on each of these records. Indeed on a sufficiently fine fixed grid the weight meeting any one grid cell is bounded at each scale by its length plus two boundary bins. Divide into three groups separately, keep only whole bins and fix the two cuts by pigeonholing.

A later start with an option in \(J_3\) supplies a guard jump. After an off-P reserve and its anchor, use such a guard from the last start to skip \(J_1,J_2\), keeping the middle portion of the list. For a reserve to P take it at a median start r, ending at z.

* For \(z<r\) use the reserve, keep working starts after r, and take the guard from a still later start into \(J_3\).
* For \(z>r\) at or after the first cut of J, the reserve itself skips \(J_1\). Keep the earlier starts and drop any bin touching z.
* Otherwise \(r<z\) before the first cut. Keep earlier starts. Take a later guard start g with \(g\ne z\). For \(z<g\) the jumps are disjoint. For \(g<z\) take the reserve to z, go backwards along P to g, then take the guard. In either order \(J_2\) is skipped.

Thus there are still \(d^{1-o(1)}\) working records on one unaltered portion, with the stated weight and free labels. The reserve is independent of all subsequent edits there.

## 3. Two types of price lists

If for some fixed \(\lambda>0\) the designations with at least \(\lambda T\) prices at **one** tag have total weight at least a fixed multiple of \(m d\log d\), where m is the working record count, use just these. Fix a qualifying tag in each. Call this the individual case. Otherwise, by taking \(\lambda\to0\) sufficiently slowly, keep only designations with each tag carrying at most \(\lambda T\) prices. The resulting total weight is still \(\Omega(md\log d)\). In this diffuse case all kept prices are polynomially bounded by item 3. The cases can be separated by passing to a subsequence. In either case we can keep a constant fraction of the records, each with \(\Omega(\log d)\) scales having \(\Omega(d/T)\) designations. This follows twice by averaging, using the upper bounds on the weight per record and per scale.

Let \(b=1\) in the individual case. Otherwise take an integer \(b\to\infty\) so slowly that \(b\lambda=o(1)\) and \(b\le\log d\). Partition the working records in their P order into \(N=\lceil d^{\xi/2}\rceil\) cells of nearly equal size, using their disjoint closed P spans.

For each cell and scale discard as middle records the first and last occurrences of each tag among all retained price choices of that scale in the cell. Keep them as possible anchors. This costs at most \(2|S|\) records per cell per scale, negligible since each cell has \(d^{1-\xi/2-o(1)}\) records. Every remaining tag at a middle record has a genuine earlier and later anchor in that same cell at that scale. In the individual case use the chosen single tag throughout this discard.

On at least \(c_1\log d\) scales there are at least \(c_1 d/T\) bins with a middle record in at least \(c_1N\) cells, for a fixed \(c_1>0\). Indeed the surviving total weight is \(\Omega(md\log d)\), and a bin occurring in fewer than \(c_1N\) cells contributes at most \(2c_1 m T\). Averaging over scales and bins gives the assertion with \(c_1\) sufficiently small.

Thin these scales so successive ratios are at least \(C_1 b\) for a large fixed \(C_1\). At least a fixed multiple of \(\log d/\log(2b)\) scales remain, by grouping dyadic exponents modulo \(\lceil\log_2(C_1 b)\rceil\). Process them from largest to smallest. At each scale take \(\lfloor c_1 d/(2T)\rfloor\) of the indicated bins avoiding all previously used labels. We will use b cells for each selected bin, each spending at most 32 labels. Thus the number of labels already used is at most
\[
                \sum_{T'>T}32 b\lfloor c_1d/(2T')\rfloor
                        \le \frac{16bc_1}{C_1b-1}\,\frac dT.
\]
Each spoils at most one bin. No chosen cell is used again, even at another scale. This is possible greedily since the number required over the whole procedure is \(O(bd^{\xi/4}\log d)=o(N)\). The cells need not be used in their order of selection along P. The final paths concatenate in their actual spatial order.

## 4. A cell menu

In the individual case use the chosen middle record and one of its earlier anchors. Take a passage out via the earlier start to the tag and back to the middle start, or equivalently read the resulting route in reverse. Fix the anchor's price. The choices give a translate of at least \(\lambda T\) prices in an interval of length \(CT\). Consequently its actual differences in \([1,\lceil CT\rceil]\) have cardinality \(\Omega(T)\). Apply [the local difference theorem, §§2–3](small_signed_intervals.md#2-a-scale-and-its-small-divisors) separately at each retained scale. The number of cells is \(\Omega(d/T)\), much greater than the logarithm of T. This gives a progression of fixed bounded step and width \(\Omega(d)\) on that scale. No bound on the translation is needed.

In the diffuse case, within one selected bin use the b cells successively. Disallow labels already spent at this bin. At most \(32b\lambda T=o(T)\) prices are lost at a middle record. Every remaining price p at that record i has earlier and later anchors j,k at its tag. The cell has the unchanged traversal and three possible edits, each using just one pair among \(j,i,k\), with that pair joined via the tag at their given prices. The two anchor prices need only be fixed **for this representation**. Let \(v_{ab}\) be the change from the unchanged cost for each edit. Cancellation of the held P gaps and anchor costs gives
\[
                       v_{ji}+v_{ik}-v_{jk}=2p .
\]
Thus the set A of available **ordinary** cell costs has \(2(A-A)\) containing all these doubled prices: use the unchanged traversal as the fourth entry. They number \(\Omega(T)\) in a translated interval of length \(2CT\). The cell costs are polynomially bounded in d. The repeated occurrences in this signed identity are neither separate installed paths nor separate contributions to the positive sum.

Use [adaptive Fourier selection](high_frequency_reserve.md#4-adaptive-menus-and-two-concentrated-end-sets) in batches of \(\lceil b^{1/3}\log(2d)\rceil\) cells at this scale, processing the selected bins and cells in any order. This proof keeps at most \(4\cdot2\) ordinary entries at a cell, each spending at most one tag. The allowance of 32 includes even all tags used in a retained representation. Conditional on any prior choices the same supply estimate holds, including for entries chosen in earlier batches. There is no dependence of earlier realizations on later selections. Each complete batch has size divided by the logarithm of the total price range tending to infinity, so supplies an actual progression of width at least \(c_2 T\) and bounded step, uniformly. This weaker consequence of the Fourier bound suffices. A last incomplete batch can be held unchanged.

There are \(\Omega(bd/T)\) cells at this scale and hence at least a fixed multiple of \(b^{2/3}d/(T\log d)\) complete batches. The summed widths over all scales are at least
\[
             c_3\frac{b^{2/3}d}{\log(2b)}=\omega(d).
\]
In the individual case the corresponding sum is \(\Omega(d\log d)\). In either case take a common step carrying a fixed fraction of the width, fixing the other choices. The progressions add to a full progression of that step with width \(\omega(d)\). Actual paths use one traversal per cell and disjoint allocated labels. Add the independent reserve, whose consecutive run fills that step eventually. This contradicts item 1 and proves the assertion.

The purpose of using more than one height scale is that an individual assignment of only \(O(d/T)\) menus of width T could pay just \(O(d)\). Counting the same labels afresh at each scale would invalidate the argument; the descending selection and the adaptive spending bound prevent that reuse.
