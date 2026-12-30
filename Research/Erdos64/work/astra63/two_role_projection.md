# Adjustable projection and the price tail with a signed identity

30 December 2026 UTC. This is a written strengthening of [adjustable projection](adjustable_projection.md) and [the stopping-rail price tail](adjustable_bare_tail.md). The new input may have no two individual prices differing by one or two. Its small change comes from **several different records**, each used at most once.

## 1. Projection

Use a simple graph on disjoint physical path bins of length at most \(B\ge2\). For each edge e there are actual simple passages between the same two specified tips, open interiors off all bins and lengths in \([1,B]\). Different edges have disjoint supports including their tips. Suppose four options with repetition satisfy
\[
                     p_{e,1}-p_{e,2}+p_{e,3}-p_{e,4}=2.       \tag{1}
\]
Then, in the absence of a physical dyadic cycle, the average degree is
\[
                         O(B^{7/9}\log^{14/3}(2B)).            \tag{2}
\]

Two options differing by one give (1) by repetition. Two differing by two give (1) using a zero second difference. We prove the extension by giving the changes in the [original projection proof](adjustable_projection.md#cleaning-the-logical-graph). We use its extraction and geometric arguments with their stated hypotheses. All logarithms are to base two.

### Fixed paths with prices in the interior of a progression

Restrict first to a larger of the following two edge classes. In the first, all four prices of each individual edge agree in parity. In the second, every edge has two options of different parities. In the first case use the bin-bit thinning of the original proof after splitting high tip counts, with any one of the four prices on each edge. Thus every cycle using whole passages and bin turns has even price. In the second case no parity thinning is needed. Both preparations retain a constant fraction of the average degree after splitting. The choices actually used remain a subset of the four.

Take an ordered list of distinct edges of a simple physical cycle or a simple logical path as used in that proof. Partition the list into packets of
\[
                          k=\lceil64\log(2B)\rceil
\]
successive edges and a shorter remainder. A cyclic list can be cut anywhere for this preparation. In each full packet, by (1) and [the two-role lemma](module_progression.md#a-full-progression), the sums offer a progression of step two with at least \(1+\lceil k/4\rceil\) terms. This is just the finite integer assertion applied to menus with diameter at most B. Each realization chooses one actual price on each edge. Keep the same bin turns, which are independent of those choices. Fix a realization of a middle term in each packet and arbitrary choices in the remainder. Thus we have a positive actual price on **each edge**, individually bounded by B, and each full packet can vary by every even increment of absolute value at most \(k/5\) around this actual sum. The floor loss is absorbed by \(k\ge128\).

Every contiguous arc of h edges, allowing wrap on the cycle, occupies at least \(h-3k\) edges in complete packets. In the second parity case set aside one more complete packet and change the parity of a single edge there if necessary, at cost at most B in either direction. The fixed baseline on the smaller partial packets is never varied. Consequently, whenever such an arc is closed by a genuine return private against its edges and turns, using the original parity thinning in the first case, the following holds for \(h\ge10k\). With **all extra turns and return passages fixed**, every even target differing from the original total by at most
\[
                                     h/10-B                     \tag{3}
\]
is attainable. Indeed the remaining complete packets give all even increments through at least \((h-4k)/5\) in both directions. In the first case the original total already has the correct parity. In the second case correct it using the reserved packet. The price of any fixed omitted or newly supplied turn is included before applying (3).

### The two size regimes

Let d be the retained average degree before the connected extraction, and put \(L=\log(2n)\) in the extracted graph Z on n bins. Use the split bins, the expansion bound and the short connections of [the original proof](adjustable_projection.md). Their hypotheses are unchanged. The degree variable in (2) and d differ by at most a fixed factor.

If \(L\le K\log^2(2B)\), use the same small connected reserve, thinning and [physical projection](projection_cycles.md). This gives a cycle using \(q\ge c d^{9/7}\) whole work edges with disjoint turns, even if some bins repeat. Prepare the packets just described before choosing a cyclic shift. Use as the positive price of a step its individual baseline price plus the outgoing turn. These prices are at most \(2B\). The cyclic shift and first-crossing argument supplies a power \(P\) greater than a quarter of the total, and an arc of \(h\ge q/4\) steps crossing P with overshoot at most \(2B\). When \(q\gg B\) there is at least one unused step. Close by the two stubs and the reserve path there. The two omitted turns are disjoint. The reserve avoids the work bins, and its two edges of entry are distinct from every work edge. This is a genuine closing as required for (3). Its cost error is \(O(B L^3)\), including the discarded final turn. Thus (3) gives P whenever \(d^{9/7}\) exceeds a sufficiently large constant times \(B\log^6(2B)\).

If \(L>K\log^2(2B)\), take the depth-first path Q of \(q=\lfloor\sqrt n\rfloor\) edges with \(\Omega(q/L^2)\) accessible sites as in [the large case](adjustable_projection.md#when-l-exceeds-k-log²2b). The short returns of length \(O(L^3)\) in the logical graph use no internal Q bin. Use the same prefix positions \(x_i\), now based on the per-edge actual baselines from the packets on Q. Consecutive positions differ positively by at most \(2B\). For two accessible sites at index difference h at least two, the physical closure of their Q portion differs from their position difference by at most \(H=C B L^3\), where we take \(H\ge B\). All of the material used to close is private against the retained Q subpath other than the prescribed end turns. In particular the return edges are distinct from the h edges whose variations are used.

For every power \(P\ge1024 B H\) two such positions cannot differ from P by at most \(P/(1024B)\). Otherwise \(h\ge P/(4B)\ge10k\) for large parameters and the error is at most \(P/(512B)\), less than \(h/10-B\). As before the claimed proximity itself rules out index differences below two. The last dyadic subdivision proof there now uses the first dyadic number of children at least \(2048B\), compared with \(128B\) before. The number of levels is still \(\Omega(L/\log(2B))\), and a sufficiently large absolute K gives the identical contradiction. This proves (2).

## 2. Transferring the adjustable price tail

Use the hypotheses of [the adjustable bare tail](adjustable_bare_tail.md#1-conclusion). In addition to a designated proper return of price p at true whole-slot maxima, require four actual proper alternatives of prices at most p satisfying (1) on the same tips. All five routes of a record may overlap each other. Keep the stated mutual privacy between records including tips and the same protected-site conditions. Then the very same bound holds for \(2\le T\le C_0 n\):
\[
                       F(T)=O(nT^{-\xi}\log^{10}(2n)),
                    \qquad \xi=\kappa/10^6 .                   \tag{4}
\]
Here F counts the largest disjoint family of these new records with designated price at least T.

For precision, the following are all the uses of the earlier adjustable hypothesis.

1. In the two projection charges in [§§2–3 there](adjustable_bare_tail.md#2-two-charges-at-the-appropriate-scale), retain the four alternatives at each selected record of the simple projection. They are bounded by \(2D\) at a designated price in \([D,2D)\). Use (2) directly with that bound and the same split physical bins. This gives the same \(D^{7/9}\log^{14/3}(2D)\) average-degree factor. For the longer exceptional edges of the original cuts the protected-site exclusions have not changed.
2. At each section using single substitutions at those tips, put all the indicated alternatives into its actual cost menu. Its difference gcd divides two, by (1) on any one used record. Single substitutions still use just one actual route. Thus the normalization, the exterior unit, and inequality (3) of [the price-tail proof](adjustable_bare_tail.md#2-two-charges-at-the-appropriate-scale) apply. The nonbare contribution and the high-multiplicity bound there use the same designated prices, so need no additional comparison.
3. Discard an entire record on hitting any of the latter isolation cuts in any of its five routes. This costs at most one record per cut site by privacy. Each alternative then belongs to its original pair of rails and is outside every other retained component whose fresh contact hulls are disjoint from that pair of tips. In the price upgrade keep all four of these alternatives at the original tips, using the new maximizing proper realization for the new designated price. The retained alternatives are below that new price. Thus the same recursion holds for F as defined here.
4. For each two-rung substitution in [§4 there](adjustable_bare_tail.md#4-the-parity-check-with-actual-endpoint-arms), fixing the second rung leaves (1) as a relation on the actual detour costs. The menu including the zero change has gcd one or two. This is precisely the gcd condition in [the integer lemma for batches](batch_gains.md#1-an-integer-lemma). Its designated gain and its diameter bound are unchanged. All subsequent label openings, the repeated-gain test and the summation of the recursive estimate therefore apply without further changes.

In particular the tail charges genuinely adjustable and signed alternatives by the **maximum** compatible price even when a much shorter path with the same endpoints is present. The proof does not replace an individual edge by an artificial step of two.

[Finite checks](check_two_step_return.py) and [receipt](check_two_step_return.txt) exercise the arithmetic and the associated [local reduction](two_step_return.md). The asymptotic inputs and their transfer are written proofs.
