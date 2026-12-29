# A ruler of forced power prices in every tight full matching

29 December 2026 UTC. This strengthens [the bounded matching exclusion](power_matching_gap.md). The increasing scale concerns designated physical powers, not the prices of unused alternatives in the same supports.

## Statement

Use the same near-power cycles and matching of proper ears as there, covering all but \(o(m)\) sites on cycles of length m. Let \(a_v\) denote the designated power at a site v, putting zero at an unmatched site. No upper cutoff K is assumed. Then
\[
                             \frac1m\sum_v a_v\to\infty .       \tag{1}
\]
There is a stronger local conclusion under just **tightness** of the empirical prices, meaning the fractions above K tend uniformly to zero as K tends to infinity along the sequence. The stationary permutation limit of the earlier proof still exists on subsequences. After orientation, almost surely there are only the following two possibilities on the integer lines.

1. All rungs are aligned singletons and their prices form a dyadic ruler. Precisely, for every k, the sites of prices divisible by \(2^k\) form one residue class modulo \(2^k\).
2. Triples occur at spacing exactly eight, with even singleton prices at offsets \(3,4,6,7\) and a unit singleton at 5 relative to the triple start. On the progression of offsets 3 and 7, of spacing four, the prices divided by four form a dyadic ruler in the order of that progression.

The conclusion asserts necessary conditions, not an example in the original physical class. In particular (1) does not follow simply by taking the earlier fixed-price cutoff larger for each m.

## Tightness and the finite patterns

To repeat Section 1 of the [bounded argument](power_matching_gap.md#1-adjacent-images-are-tight), first fix a proposed exceptional positive fraction in the adjacent-image claim and use tightness to restrict to a sufficiently large fixed K, losing much less than this fraction. Now choose B as in that proof. For the bounded-span claim use the same initial cutoff: after it, bounded-span contact density is zero, and the omitted fraction can be arbitrarily small. Thus the displacement limit exists as there and the marks are finite powers almost surely.

The recurrence and choice of orientation in Sections 2–3 there use only fixed finite patterns. Choose the orientation by whether a decreasing pair with nonzero change exists anywhere. This event is shift-invariant so that stationarity on the first rail persists. All inversions now satisfy (2) there. To use the additional recurrence at an inversion in Section 4, no bound on the distances of all inversions is needed. Infinitely many repetitions of the same pattern have the same price at their first marked point. Two such points cannot be inverted since powers on an inversion differ. Therefore the second intervals of well-separated recurrences can be taken in the same order. The triple proof works, and the permutation after sorting all triples is again a translation.

We give the remaining counts on stationary integer sequences. All frequencies below mean the probability at a designated site, equivalently normalized expected counts on finite intervals of any length. There is no ergodicity requirement.

## A stationary spacing-two calculation

Let \((q_i)\) be a stationary positive finite power sequence with \(2(j-i)+q_i+q_j\) never dyadic for \(i<j\). Then \(q_i=1\) has frequency at most \(1/2\) by nonadjacency. On the even-price sites put \(b_i=q_i/2\). There is no power \(j-i+b_i+b_j\) on these sites. At each fixed cutoff on \(b_i\) the [two-image count](power_columns.md#counting-with-both-ends-of-a-distance-interval) bounds their frequency by \(1/2\), by taking expectations in arbitrarily long intervals. Let the cutoff tend to infinity. Hence both frequencies are \(1/2\). Almost surely every two consecutive sites have exactly one unit price, since they never have more than one and have expected count one.

Sample the even-price residue class at spacing two and divide the prices there by two. This is a new stationary spacing-two system, for instance by conditioning on the origin being in the even-price class and using two-step shifts. The other phase is its one-step translate in the original process. Iterating proves the ruler condition simultaneously at every finite depth.

In particular the unit frequency is \(1/2\), the frequency at \(2^k\) is \(2^{-k-1}\), and the expected price is infinite. In the case of no triples this calculation proves the first conclusion, conditioning on that invariant event.

## Triple gaps by count per period

On the invariant event of any triples, use their conditional law. Almost surely they occur infinitely often in both directions by stationarity, since there cannot be a first or last on the line. By the same cutoff proof, the frequency of even singletons is at most \(1/2\) by formula (3) of [the earlier count](power_matching_gap.md#6-the-equality-pattern-is-impossible). Every gap between triple starts, including the first triple, has at least half its positions in these singletons, with strict inequality except for the length-eight form of the statement.

To see the implication without a mean-gap assumption, sum over all possible lengths n of a gap starting at zero and all possible counts t of even singletons in it. Let \(p_{n,t}\) denote those probabilities. Then \(\sum n p_{n,t}=1\) by partitioning according to the gap containing zero and the position of zero within it. The even-singleton frequency is \(\sum t p_{n,t}\) by the same partition. Thus every gap has equality almost surely. They all have size eight and the prescribed four positions.

Use the law conditioned on a triple start at zero, invariant for shifts by eight. Repeat the residue calculation of the earlier count with prices \(c_i=a_i/2\) at offsets 3,4,6,7. For any K retain terms with \(c_i\le K\), and put \(i+c_i,i-c_i+S\) with a power \(S>2K+8\). At each residue modulo eight, the expected number of these two images **per period** is at most one. Indeed compute in N consecutive periods, extending only by \(O_K(1)\) end sites, then divide by N and let N grow. The residues do not depend on the choice of S. Let K grow without bound. Summing over the eight residues counts exactly eight images per period, so each residue bound is equality.

Only \(c_i=2\) at 3 and 7 can supply residue 1, and each such occurrence also supplies residue 5. Thus they already exhaust residue 5, forbidding \(c_i=1\) at 4 and 6. Then the combined two places at 3 and 7 must be supplied by half-prices at least four at those same positions. This needs at least one such site per period in expectation, while the other one in expectation was already needed by \(c_i=2\). No half-price one is possible at 3 or 7 either. These zero expectations give almost-sure exclusions over the whole line.

On the positions 3 and 7 the \(a_i/4\) therefore give a spacing-two system by dividing the pair test by four. The law with the origin chosen equally from offsets 3 and 7 is stationary under four-step shifts. This proves the second ruler assertion.

In either case the expected price of the limiting law is infinite. A sequence violating (1) would have a bounded-mean subsequence and hence tight prices. Every bounded truncation at the limit would have expectation bounded by that same mean bound, impossible.

## No second power at a ruler site

In the spacing-two calculation a second power **at a single index i** is impossible if it still passes the pair tests against every other index. Here is a direct proof independent of preservation of the stationary law after a change.

If the old power at i is \(2^a\) and a new one \(2^b<2^a\) is allowed, at distance \(2^b\) the ruler gives price \(2^b\), and the pair closes to \(2^{b+2}\). Otherwise restrict to the positions of prices divisible by \(2^a\), take their own integer coordinates and divide their prices by \(2^a\). This leaves the same spacing-two rule and a ruler. The old price at i is now one.

For a proposed new price \(2^b\) in these units with \(b\ge2\), take a positive odd distance \(d=2^b-2^{b-1}-1\). Of the two sites at that distance one has price two by the ruler modulo four. The resulting total \(2d+2^b+2\) is a power.

For a proposed new price two, one neighbor of i has some price \(2^h\) with \(h\ge2\). From that neighbor move either \(2^h\) or \(3\cdot2^h\) steps toward and past i. Both resulting sites have prices divisible by \(2^{h+1}\) and exactly one is priced \(2^{h+1}\), since their separation is \(2^{h+1}\). The distances from i are \(2^h-1\) and \(3\cdot2^h-1\). At the selected site adding its price and the new two to twice the distance gives a power in either case. This proves the assertion.

Thus in the first limiting pattern no second fixed power can be offered at a matched site with the same contacts and the same privacy against the other rungs. In the second pattern this applies to second powers divisible by four at the positions 3 and 7. Only a finite witness in the given limiting sequence is used for each exclusion. The proof does not test a second price escaping to infinity.
