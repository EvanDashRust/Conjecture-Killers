# Repeated tips in an occupied system, III. The ordinary contacts

31 December 2026 UTC. We complete [part I](occupied_repeated_setup.md) using [the unit lemma](occupied_units.md). The reference lengths in a column may exceed any fixed cutoff. Ordinary columns supply the comparison ordering, and their spacing cost is measured by the total physical bill. A loss of order equal to the number of nonordinary contacts would not suffice.

## 1. The ordinary chains

Use part I through §5. Retain the notation \(B,M,A,J,H,m\) and the grid of cells. Each ordinary record in a cell is weakly ordered relative to every unit and ordinary record in that cell, in common axis directions there. One can reverse both directions or interchange the two rows.

Form the list of all ordinary records of a cell in this common order (break ties on one row according to the opposite sites). Cut between two successive ordinary records if either strict intervening interval contains a hole or a record of a different list label. Include sites of H in the holes. The number b of resulting chains is at most
\[
                            O(n B^{-10^{-9}}).                 \tag{1}
\]
Charged occurrences of another list label interrupt runs of the cell on the relevant row. Their gap between successive anchors contains a gap between consecutive runs. On either side the latter gaps have total count at most the original run count. With no interruption, holes used in this test are disjoint across gaps on that same row: within a cell the open ordinary intervals are disjoint, and across cells any overlap would put a different labelled tip inside one. Use [the run and hole counts](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity). Single-record chains count too.

The two closed spans of a chain contain no hole and no contact outside its cell. Besides assigned records there may be actual H arms, or two-step columns whose comparison directions have no restriction. For different chain spans on one row the open intervals are disjoint, as are the closed intervals except for possible common end sites of the same cell. We may ignore \(O(b)\) positions at chain ends when counting ordinary tips.


Inspect each side of each chain as a source X and call the other Y. Work on the open X span, dividing it into A-site blocks, omitting a remainder of length below A. All source blocks are disjoint. This discards \(O(bA)=o(m)\) sites. By [part I §4](occupied_repeated_setup.md#4-two-prices-of-the-occupancy-threshold) the blocks meeting any actual H arm base or two-step tip on X cost \(o(m)\) sites too. Thus every site of each inspected block has a unit or ordinary record to a site in its chain cell.

## 2. The sparse records in each block

We count sites with an ordinary record. Suppose a block has fewer than five ordinary records with independent tips. Then the endpoints of a maximal matching consist of at most four X sites and four Y sites. Except for those four X positions, every ordinary site here sees one of these four Y positions.

For one such Y site y use the interval of X from the first ordinary record to y to the last, including singletons. Every X site on the interval has a unit or ordinary record to this **same** y. Indeed at a strictly interior site any larger or smaller target would contradict the common direction at one end. Take an available power at each of the sites using such a record. On this single interval, different records are private off y. With threshold \(K'=\lceil\sqrt A\rceil\) and a power \(4K'<U\le8K'\), among the prices \(p_i\le K'\) the images
\[
                               i+p_i,\quad i-p_i+U
\]
are distinct by the actual cycles through y. Thus for a sites in this interval, \(2a\le a+U+2e\) where e counts discarded prices. This test takes place on X and therefore never includes y internally.

Over all these blocks there are \(O(m/A)\) intervals and the discarded count is \(O(n/K')=o(m)\). In fact the same column can be chosen from each tip at most once, as each X position occurs in just one block in its source role and each y is used only once in that block. Therefore all blocks of this kind account for \(o(m)\) ordinary positions.


## 3. Activating on the opposite side

For each other X block use its ordinary records, in their order, and the **open** span I of the Y tips of those records. The I are disjoint over all source blocks by the common ordering in the chains. We have five independent ordinary records, so at least three of them with their Y sites strictly inside I. Charge the following weight w to the block:

* A and the order of I;
* the maximum prices of all ordinary and unit records at sites of this block;
* the prices of arms to H at sites of I, including arms at the midpoints of two-step records with a tip in I.

The total charge is \(O(n)\), counting each physical bill only a bounded number of times. Discard blocks with \(w>A^{11/10}\), at cost \(O(nA^{-1/10})=o(m)\) X sites.

If I contains an arm to H or a tip of a two-step record, the block gives a station. Take the three independent interior ordinary records. A detour on X through two of them and the Y gap has a price menu of difference gcd dividing two, by varying just one ordinary column. Use also the straight X price. For separated caps approach an arm in I by any one of the three ordinary crossings, then along Y to its base. For a two-step record reach its middle directly from its Y tip and use the arm there. These two approaches from X ends, used in different tests, have total price minus the straight X price equal to twice the cost from their selected X departure to H, as required. The choices stay in the stated intervals and supports; in particular the other tip of the two-step record is never needed.

This meets [part I §5](occupied_repeated_setup.md#5-independent-placement-of-the-stations). The X blocks are disjoint and the intervening Y intervals have multiplicity one. A two-step midpoint used from Y could be a candidate on another interval too, as allowed in that selection. Thus we lose only \(o(m/A)\) blocks of this kind. The remaining blocks are quiet on X and in I, in the sense that all sites there have a unit or ordinary record, in the chosen cell.


## 4. Every gap in a quiet block

Take consecutive ordinary records in the block, with coordinates
\[
                        (x_1,y_1),\quad(x_2,y_2),\qquad
                           x_1\le x_2,\quad y_1\le y_2 .
\]
All sites strictly between \(x_1,x_2\) have at least one **unit** record to the closed interval \([y_1,y_2]\). Indeed the comparison with these ordinary records forces every unit or ordinary incidence there to stay in this Y interval. No ordinary can be strictly between the consecutive records. Conversely all sites strictly between \(y_1,y_2\) have unit contacts into \([x_1,x_2]\). This follows from the same comparison and the absence of other labels and holes throughout I. An ordinary reaching to an X endpoint still occurs between the two indicated records by their tie order. These facts also hold when one of the closed intervals has just one site.

Use [the local unit conclusion](occupied_units.md#4-a-local-consequence) on just the unit records within the closed rectangle. Its hypotheses hold on that sublist from [part I §§2–3](occupied_repeated_setup.md#2-bins-and-cleanup), with multiplicity thinning as in the unit lemma itself. Therefore the total number of sites on the two intervals is bounded uniformly over the rectangles under consideration. As \(G\to\infty\), any two unit records in a common such rectangle with distinct tips are thus eligible.

Call a gap inverted if two of its unit records with distinct contacts are in reversed orders. There are at most two inverted gaps along any one chain for the chosen source side, counting across all the quiet blocks under consideration. In fact an inverted gap advances both axes strictly. Given three such gaps, the two inverted pairs in the first and last have disjoint hulls on both axes because of the middle advance. Their hulls occur in corresponding orders, and in each pair the contacts are reversed. This contradicts the prohibited two swaps. Discarding entire blocks with these exceptions thus costs \(O(bA)=o(m)\) more sites.


On the span between the first and last ordinary records in any such remaining block take these ordinary records and the unit records within the successive closed rectangles. They form a single weakly ordered list: no strict inversion within any rectangle, and all rectangles occur in the common order. Every X and every Y site of the two closed spans now has a tip. The ordinary records are retained at the endpoints. A record is used only once.

Apply [the quiet block calculation](monotone_occupied_strips.md#5-a-quiet-block-cannot-be-light). To recall the count, the power costs at the columns give two images at the sum of the two tip coordinates. Dropping prices above \(\sqrt w\), the number of repeated tips beyond first uses is \(O(\sqrt w+1)\). Removing columns at repeated tips leaves \(O(1+\sqrt w)\) truly aligned runs because of the complete coverage by tips. On each such run the ordinary price menus give the [quadratic bound](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence). Thus the number of occupied X sites on this span is \(O(1+w^{3/4})=O(A^{33/40})\). This costs \(o(m)\) in total over the blocks. The parts before the first and after the last ordinary X record of their block do not count toward the ordinary-site bill.

## 5. The residual system

Both source roles together prove that only \(o(m)\) positions have ordinary records. From [part I §4](occupied_repeated_setup.md#4-two-prices-of-the-occupancy-threshold) only \(o(m)\) positions have H arms or two-step records either, by covering the bins with A-site blocks and discarding the short remainders. The remaining number of holes was already \(o(m)\). The unit records alone therefore cover all but \(o(m)\) sites of the rows, taking one row per bin. They inherit the cell, star, swap and cut conditions for [part II](occupied_units.md), and the number of bins is \(o(m)\). This is impossible and proves the claim of part I.

This proof is conditional on the actual weak column cover of part I, including the prescribed prices, separated spans and privacy. In particular it does not license replacing an arbitrary open component by a family of simultaneously independent crossings. [Finite tests](check_occupied_repeated.py) and [their receipt](check_occupied_repeated.txt) check the local order and price consequences only.
