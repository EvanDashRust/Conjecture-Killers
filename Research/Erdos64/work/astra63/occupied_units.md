# Repeated tips in an occupied system, II. Unit contacts

31 December 2026 UTC. We give one argument for both the global residual unit contacts and the sections between ordinary records. A strong constraint here is that the two witnesses at the center of a star can have the **same** target. The proof uses no claimed symmetry or mixing of adjacent stubs.

## 1. Scope

Assume physical disjoint rows (unit paths) of total order \(m\to\infty\) in a dyadic-free graph. Between sites on different rows take a simple system of unit edges, covering all but \(o(m)\) row sites. We call those edges records. Assume that the projected graphs in §2 on \(o(m)\) sites, and on at most \(\eta m\) sites for a sufficiently small fixed \(\eta>0\), have a uniform linear edge bound. This applies with bound twice the order when \(m\le2N\), since any smaller graph avoiding dyadics and of order below N is 2-degenerate. Alternatively use the absolute edge bound as in [the strip theorem](monotone_occupied_strips.md#1-data-and-estimate).

The records are assigned to cells, each for a specified pair of rows, and all records at any one site belong to the same cell. Call two records of one cell eligible if they have distinct tips in each row and the sum of the two row gaps is at most \(G/4\), where \(G\to\infty\). Assume:

* No record can be the center of two eligible pairs of opposite signs, meaning one pair in corresponding order and one in reversed order. There is no disjointness requirement on the two other records here.
* There are no two eligible pairs of one cell with disjoint closed hulls on each row, whose hulls occur in corresponding order but whose two individual pairs both have opposite orders after orienting the rows to this end. Either orientation of either row is allowed in this prohibition.


Assume the number of rows is \(o(m)\). For each fixed K, in any sublist with tip degrees at most K, require the following two bounds. Order the occurrences by tip coordinates in a row, with arbitrary tie breaking.

* The sum of the numbers of maximal single-cell runs over these row lists is \(o_K(m)\), meaning the ratio tends to zero for fixed K.
* In the occurrences from one chosen cell on one row, the number of consecutive pairs straddling a specified cut between sites of the other row in their opposite coordinates is bounded by a constant depending only on K.

These bounds hold on [the preprocessed lists](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity), since the unit lists have an absolute D there. They also apply to the restriction to a single cell on two intervals of a single row pair whenever its own order tends to infinity. Here one counts the two subintervals as rows, with no need for a comparison with the scale of the original graph.

**Claim.** Such a sequence is impossible.

Reduce to an inclusion-minimal edge cover of the same occupied sites. Each edge has a tip of degree one in the resulting system, so the tip graph is a disjoint union of stars with at most m edges. All the assumptions are inherited. Write d for these tip degrees.

## 2. A positive fraction of incidences at diverging degrees is impossible

Suppose on a subsequence a set T of sites of degrees above a threshold tending to infinity carries at least \(\alpha m\) incidences for some fixed \(\alpha>0\). Then \(|T|=o(m)\) and there are at least \(\alpha m\) different leaf sites joined by one edge to T. These edges supply actual unit arms to the label set T.

Choose a sufficiently large **fixed** K first, in terms of \(\alpha\), and then a sufficiently large fixed A in terms of both. This threshold need not grow with m. Use the records whose two tips both have degree at most K for movement. Divide each row into disjoint A-site blocks, dropping the ends of total length \(o(m)\). We check that fewer than \(\alpha m/4\) sites can be in blocks with fewer than \(12K\) movement occurrences.


Use as **temporary** labels every site of degree above K, numbering at most \(2m/K\). In the indicated blocks all sites except for original holes, sites near a temporary label and at most \(12K\) sites per block can send a unit to a temporary label. Omit origins within distance eight along their row of any temporary label. At every position i with such an offer place the two images \(i+1,i+7\) in its block. A collision gives a length-eight path between labels (the gap is six), or a forbidden cycle when the labels coincide. Take maximal disjoint collision spans across the blocks. Their price-eight projection on the temporary labels is simple by doubling with private interiors, and would lift any dyadic by a factor eight. There are \(O(m/K)\) such spans, so removing all origins within eight of them costs \(O(m/K)\). Now there are no collisions. Thus for b blocks under consideration,
\[
                      2(bA-12Kb-O(m/K)-o(m))\le b(A+8).
\]
This proves the check by first increasing K and then A. In particular \(\Omega(m)\) blocks have both a unit arm to T and at least \(12K\) movement occurrences, with constants allowed to depend on A.

As in [the localization in part I §3](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity), drop blocks meeting several movement cells, and those with contacts of a different movement cell in their opposite hull. There are \(o(m)\) such blocks by the two assumptions for fixed K. Opposite hulls have bounded multiplicity and total length \(O_K(m)\), by applying the cut count on either side of a site, or the degree bound for a singleton. We may thus keep \(\Omega(m)\) blocks with opposite hulls of bounded length, say at most \(C_{\alpha,K,A}\). Drop those meeting T on either axis at cost \(o(m)\). There are five records with distinct tips on both sides in each block by greedy selection losing at most \(2K\) occurrences per record chosen. Three of them are monotone.


Use the [three-column station](monotone_occupied_strips.md#6-activation-of-a-nonquiet-block) with these unit records. Its through difference gcd divides two. Its caps can take the two straight portions to the specified leaf and its unit arm, so \(l+r-u=2\). Color whole rows and retain a quarter with sources red and opposite hulls blue. The retained hulls have bounded lengths and bounded overlap. Greedy selection leaves \(\Omega(m)\) stations on pairwise disjoint hulls. The arms to T are private off T, since each starts at its own leaf. All prices here are bounded by a constant chosen before the next step.

Take a sufficiently large **fixed** J and use disjoint J-site intervals on red rows. Omit last partial intervals, any J interval meeting T, and any straddling stations. This costs \(o(m)+O(m/J)\) stations, retaining \(\Omega(m)\) of them with a lower density independent of large J. Hence \(\Omega(m/J)\) intervals have at least \(\rho J/A\) stations for some fixed \(\rho>0\). The [spacing test](monotone_occupied_strips.md#2-consequence-of-a-dense-set-of-adjustable-stations) applies for a sufficiently large such J and yields in each a power path of length at most \(4J\) between actual sites of T unless already a dyadic. These paths are private off T. The bound \(O(|T|\log(2J))=o(m)\) from projection contradicts this. Only here did we use the labels of diverging degree, rather than the temporary labels of bounded threshold.

## 3. A uniformly tight incidence distribution

It follows that
\[
              \lim_{K\to\infty}\limsup_{m\to\infty}
                   \frac1m\sum_{d(x)>K}d(x)=0 .
\]
Indeed otherwise choose the preceding subsequence with diverging thresholds. Fix K now large enough that removal of every edge with a tip of degree above K leaves at most \(m/20\) sites uncovered, for all sufficiently large m. The discarded sites need not be spaced regularly. We show a contradiction with the two order tests.


### Almost all records have short comparisons on both sides

Designate the two rows of each cell as first and second in either way, with fixed coordinate directions in each whole row. In each row list of the retained records put a break at every change of cell. Within a cell put a break between consecutive occurrences on the first row if their two images on the second row lie in different runs of the cell. These extra breaks cost \(o_K(m)\) too. In the second-row list of this cell the gap between two successive runs gives one cut to test, and an adjacent first-row pair of the indicated kind straddles at least one such cut. This uses the bounded cut count and the \(o_K(m)\) total run count.

On unbroken adjacent pairs of the first row, the sum of absolute changes of the second coordinates is \(O_K(m)\). Indeed for pairs with both images within one run sum the cut count over the cuts in that run. These runs occupy disjoint position ranges over the lists, since different cells use different sites. The changes in the first coordinates themselves sum to at most m. Add breaks where either change exceeds
\[
                          R_*=\left\lfloor G/(100K)\right\rfloor.
\]
Only \(o_K(m)\) new breaks are needed.

Call a record good if on its own cell's first row it has \(10K\) unbroken neighbors in list order on **each** side (a consecutive stretch, with no intervening break). The total number of other records is \(o_K(m)\). Each good record has a predecessor and a successor within \(2K+1\) positions which can be compared at distinct tips, since at most K occurrences have either particular tip. Each comparison is eligible. In fact every strict comparison out to \(6K\) positions from such a record is eligible by \(12K R_*<G/4\). By the absence of a star these comparisons all have one sign for that record.

### Global order at each sign

In each cell all good positive records are weakly increasing in the two coordinates. For otherwise let a,b be such records at \(x_a<x_b,\ y_a>y_b\). They must be more than \(6K\) positions apart in their first-row list or their own comparison was eligible. Take a strict successor of a and a strict predecessor of b within the indicated \(2K+1\) positions of each.


Their two short pair hulls are disjoint on the first row even with ties, since the central separation in the list is greater than \(6K-2(2K+1)\) and each tip is used at most K times. On the other axis the first pair extends above \(y_a\) and the second below \(y_b\), so the hulls are disjoint in the reverse order. This is precisely the prohibited pair of swaps. Reflecting the second row shows the good negative records are weakly decreasing.

Discard the nongood records. Within each sign list use the tie order consistent with these weak comparisons: on sorting in the sign's own directions order any tied records by their other coordinates. Thus the two sorted lists have the same order even at ties.

In either row order of a cell there are only \(O_K(1)\) changes of sign. Indeed from disjoint such transitions where the positive member has **smaller** opposite coordinate than the negative one, the gaps between these opposite coordinates are nested as the transitions proceed. The positive subsequence increases while the negative one decreases. The analogous gaps with the positive member **larger** are nested in reverse order. Either family has a common coordinate cut and therefore bounded size. For ties use that in a disjoint list of tied transitions the tie coordinate is constant by the same two monotonicities, so there are at most K such occurrences. Taking alternating transitions if necessary proves the bound for all transitions, with no requirement that the signs alternate in the full list.

It follows that both lists of each sign can be split into chains consecutive among **all retained occurrences** in both rows, with \(o_K(m)\) chains in total. Cut its common sorted list wherever some other cell or sign intervenes on either side. Every such cut charges a distinct transition between runs on that side up to a factor two: use the end of the interrupted sign-and-cell run. Their total is \(o_K(m)\) since the number of cells and the earlier number of runs were so bounded.

### Unit cost on the chains

Each chain is weakly increasing on its two oriented axes. A step where one coordinate increases by at least two can be charged to an uncovered position strictly between successive occurrences on that row. Each such hole is charged at most once, since these are successive contacts in the whole row list. Two coordinates cannot both increase by exactly one, by square exclusion. Two consecutive steps each increasing just one coordinate by one are also impossible: the first and third edges then give a square, whether they share one endpoint or their tips are adjacent in both rows.


Thus at most two records per chain plus two per charged hole can survive. There are at most \(m/20+o_K(m)\) uncovered positions even after the nongood deletions. Since each record covers at most two sites, this would give \(m\le5m/20+o_K(m)\), a contradiction. This proves the claim. The use of weak order is important: merging repeated tips into equal-price formal copies would not justify the physical square tests.

## 4. A local consequence

For any sequence of pairs of intervals of one cell with all their **strict interior** sites on both sides covered by unit records running to the closed opposite interval, the sum of the two interval orders is bounded along the sequence. Otherwise take a subsequence on which that sum diverges. Use the two intervals as the two rows, with at most four holes, and just the unit records between them. Both prohibitions are inherited. The fixed-K cut bound holds on every sublist from the unit-only alternations, and there are only two initial runs. The claim gives a contradiction.

In particular the bound is uniform over those rectangles in a given sequence of systems with \(G\to\infty\), including when a side has just one site. All projection tests there are physical: none uses an auxiliary infinite row. The argument does not supply a numerical estimate of the constant.
