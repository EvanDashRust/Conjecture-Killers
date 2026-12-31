# Weakly ordered columns with arbitrary occupation by exterior arms

31 December 2026 UTC. A physical strip theorem allowing repeated column tips, unbounded physical prices and many unrelated exterior labels. This combines [two-image placements on quiet strings](quiet_series_panels.md#4-the-price-cutoff-uses-total-order), [the aligned price test](mixed_aligned.md) and [ordered price windows §§3–4](ordered_price_windows.md#3-grouping-amid-sparse-smooth-travel). The current estimate assumes actual ordered columns. It does not infer their order merely from a dense projection to two intervals.

## 1. Data and estimate

Use a finite simple dyadic-free physical graph and a set H of h actual labels. A strip consists of two disjoint nonempty unit paths X,Y, indexed in specified directions. All rails of all strips are disjoint from one another and from H. Each column joins a specified X site to a specified Y site of the same strip. Use one column per indicated pair. The list of pairs on each strip is weakly increasing in both coordinates, with arbitrary ties. Use the following columns.

* **Unit.** There is a direct edge.
* **Ordinary.** The available positive crossing prices have difference gcd one or two. They include a menu U, E or B of [the aligned test](mixed_aligned.md#counting-lemma): a unit, or a power at least four, or both two and \(q+1\) with q a power at least four.
* **Two steps.** There is an actual path of length two whose middle vertex has an arm of power length to H.

For instance a finite ordinary two-pole piece of order below the one-defect minimum N, with both terminals of positive degree and full interior, supplies a unit or an ordinary column. The alignment menu is by [the terminal identification there](mixed_aligned.md#ordinary-columns-in-arbitrary-degree). Without a direct edge there is a nonbridge block on the chain between the two poles, by fullness of the interior and exclusion of a smaller one-defect graph behind one joint. Apply [the unit change](spare_unit.md) in that block.

Some sites on either rail also have power arms to H starting at those sites. A power may be one or two. Count as holes all rail sites having neither such an arm nor a column tip. Let z count those holes in total. Overlap of the two forms of coverage is allowed. A single designated arm at a site is enough.

Column supports are private off their tips, meet the rails only at their own tips and miss H. Every arm meets the rail and column systems just at its base and H just at its last site. Arms are private off H and their bases, except that a matching of pairs of arms may have overlapping interiors. Two choices within a column never need to be used simultaneously; the extra arm at a two-step column is available at its physical middle vertex. Let W bound the sum of the rail orders, the maximum chosen crossing price in each column and the prices of all the designated arms, including those at the two-step columns. Write m for the sum of the rail orders and j for the number of strips.

For power projection only, assume that projected graphs encountered below have bounded edge-to-vertex ratio. It suffices that \(W=O(N)\), since only \(o(W)\) labels are used in a projection, and every dyadic-free simple graph on fewer than N sites is 2-degenerate. Alternatively the [absolute edge bound](absolute_chord_quota.md#2-setup-of-the-contradiction) gives this hypothesis independently of N.

**Claim.** For some fixed \(\delta>0\),
\[
                       m\ll W^{1-\delta}(1+h+z+j)^\delta .     \tag{1}
\]
All claims below are written deductions; the [finite checks](check_monotone_occupied_strips.py) test some local steps. In an actual disjoint system the order pays for W up to an absolute factor: there are at most m columns by weak order, and the open paths are paid by their private sites with at most double use on the indicated conflicts.

## 2. Consequence of a dense set of adjustable stations

We state the needed consequence separately. On an A-site block of one rail let the unaltered through price be \(u=A-1\). Allow alternative paths between its two ends, and two cap paths from its left and right end respectively to exterior labels in H. These cap paths need not be disjoint from one another or from the through alternatives in the same block. Denote their lengths by l and r, and suppose the following bounds hold with fixed G and a scale H' tending to infinity.
\[
 \begin{gathered}
     \text{All prices, including }u,l,r,\text{ are at most }H',
       \qquad \gcd(V-V)=g\in[1,G],\quad u\in V,\\
              l+r-u\bmod g\quad\text{recurs at arbitrarily
                          large dyadics}.
 \end{gathered}                                                   \tag{2}
\]
Here V is the through menu. Such blocks will be called stations. In a common axis interval of J sites, require disjoint blocks and supports private off H, and no other contacts with the axis. These requirements ensure real paths from one actual label to another by the right cap of a first block, the intervening axis with any chosen through alternatives, and the left cap of a later block. At coincident labels this gives a cycle in every test of length at least four.

For a fixed \(\rho>0\), take \(H'=\lceil J^\epsilon\rceil\) with \(\epsilon>0\) sufficiently small in terms of G and \(\rho\). Suppose there are at least \(\rho J/A\) stations on disjoint A-site blocks of this interval, with \(2\le A\le H'\). Then two caps and some intervening choices give a power price between labels, of size at most \(4J\), for all large J.

Here is the use of the [spacing proof](ordered_price_windows.md#3-grouping-amid-sparse-smooth-travel). The origins are measured on the original unit axis, not using any increase available through a station. In full cells of length \(U=(H')^6\), dropping one final remainder, at least \(c_\rho J/U\) cells contain at least \(\rho U/(4A)\) whole stations apiece. This follows by the disjoint A-site blocks, losing at most one straddling block per cell boundary. Keep one index modulo three of these cells, and in each select a common g and common residue \(l+r-u\bmod g\) at \(2B+1\) stations, with \(B=H'+1\). This is possible since \(U/A\gg B\) with diverging ratio. Thin cells to one choice of these two data, keeping \(\gtrsim_{\rho,G}J/U\).

Use the first station for caps and the next \(2B\) there for a two-value switch of step g by [the packet calculation](polynomial_three_paths.md#6-placing-stations-by-the-weight-w). The switch involves a total displacement of \(O(B^2)\) per cell. With all switches at their lower values, the new cap origins \(s_i'\) have spacing at least U, and their total range is at most \(2J\). Thin the cap origins to a common residue \(s_i'+l_i\bmod g\), retaining a fixed fraction. With the thinned points renumbered in order, the prices
\[
                  s_j'-s_i'+r_i-u_i+l_j+g[0,j-i]_{\mathbb Z}
\]
are available for every \(i<j\), using one switch per retained cell from i up to but excluding j. Each has the chosen recurring residue. The costs stay within \(4J\). On the points \(s_i'+ig/2\) these progressions have centers within \(3B\) of the corresponding differences. The points have spacing at least U and their count is at least a fixed positive multiple of \(J/U\). Thus [the fixed number of spacing rounds](ordered_price_windows.md#4-fixed-number-of-spacing-rounds) applies in a dyadic interval of length between \(4J\) and \(8J\). Its small-exponent condition uses only that fixed count ratio and G. It gives the claimed dyadic. This proof needs no cap parity restriction beyond the recurring residue in (2).


## 3. Choosing the rail blocks

If (1) fails along a sequence in the strongest sense that no fixed power saving holds, then by choosing ratios tending to infinity at exponents tending to zero we may assume
\[
                  R=\frac W{1+h+z+j}\longrightarrow\infty,
                  \qquad m=W R^{-o(1)} .                       \tag{3}
\]
Call the longer rail X in each strip, reflecting the roles if necessary. Thus at least \(m/2\) sites are on X rails. Use
\[
             J=\lfloor\sqrt R\rfloor,\quad
             H'=\lceil J^\epsilon\rceil,\quad
             A=\lfloor J^{\epsilon/2}\rfloor ,
\]
with \(\epsilon<1/100\) sufficiently small in §2 for \(G=4,\ \rho=1/8\).

Partition each X into disjoint A-site blocks dropping a short end, costing at most \(jA=o(m)\) positions. In each block take all columns with X tips there. If nonempty, call the extreme Y coordinates p and q. The open intervals \((p,q)\) for different blocks on a strip are disjoint. Only columns of this block can meet any Y site inside its open interval. End coordinates can repeat between blocks, even on a large set of blocks. We will never need a cap or a moving choice using either end coordinate.

Charge each block a weight w consisting of A, the size of its **closed** Y span (zero if absent), its column prices and midpoint arm prices, all arm prices on X in this block and all arm prices in its open Y span. Summing gives \(O(W)\). Indeed the closed Y span costs its open part plus at most two extra units. Drop blocks with \(w>A^{11/10}\), costing \(O(W A^{-1/10})=o(m)\) positions, and blocks containing an X hole or any Y hole in the open span, costing at most \(z A=o(m)\) positions.

## 4. Blocks with fewer than five independent columns

Suppose the columns of a remaining block have matching number below five in their two tip sets, meaning no five have pairwise distinct X tips and pairwise distinct Y tips. Keep the endpoints of any maximal matching, at most four on each rail. Every X site other than the at most four in this matching has either a power arm to H or a column to one of the four Y endpoints. In the latter case use its power price, including price two at a two-step column.

We show that the number of such blocks times A is \(o(m)\). Suppose it is \(\Omega(m)\). Initiate the above offers at all but four X positions per block, adjoining the specified Y endpoints to H as labels for this calculation. Their union has
\[
                          h'\le h+O(W/A)
\]
sites, all off the X rails. The offers are private outside the labels, apart from the permitted conflicts of paired arms. Put \(K=\lceil A^{1/4}\rceil\) and choose a power \(4K<U\le8K\). Ignore offers above K at \(O(W/K)=o(m)\) positions.

At position i of the block with power price \(p_i\le K\) place two images \(i+p_i,\ i-p_i+U\). As in [the quiet placement](quiet_series_panels.md#4-the-price-cutoff-uses-total-order), a collision of two offers from different permitted groups within a block gives a simple power path between labels using the axis interval between them, of length at most U. Equal signs give twice the larger price, opposite signs give U. If the two labels agree there is already a forbidden cycle. Otherwise take a maximal collection of disjoint closed collision intervals over these blocks. Thin by a factor three for paired conflicts: each selected interval conflicts with at most two others through the two used arms. At a fixed price these label paths project to a simple dyadic-free graph since a repeated pair doubles to a dyadic and all projected cycles lift with that multiplier. Therefore \(O(h'\log(2K))\) intervals suffice before thinning.

Remove all origins within U of these selected intervals. Their number is \(O(Kh'\log(2K))=o(m)\). All remaining coincidences must be within conflict pairs. At most one of four images can then be lost since the sum of the two images at a site is \(2i+U\). If there were b blocks of this kind, the number of positions counted with the two images, after collisions, would thus be at least \((3/2)(bA-o(m))\) with capacity only \(b(A+U)\). This contradicts \(bA=\Omega(m)\).

## 5. A quiet block cannot be light

In each remaining block there are five columns with pairwise disjoint tips, increasing strictly along both rails. A block is quiet here if it has no X arm, no Y arm at a site strictly between p and q, and no two-step column at a Y coordinate strictly between p and q. Such a block cannot have \(w\le A^{11/10}\) for large A.

Indeed in this case every X site and every Y site strictly between p and q is occupied by a column. The two extreme Y sites are occupied by definition. Write b for the number of columns, \(m_0=A+q-p+1\), e for the total number of repeated tips counting each occurrence beyond the first at its site. Thus
\[
                              2b=m_0+e.
\]
Each column offers a power. Place it at the sum of its two tip coordinates, strictly increasing down the list. For two different columns the coordinate difference is exactly the sum of the two rail gaps, and there is a real cycle made of the two columns and those gaps, even when one gap is zero. With \(K=\lceil\sqrt w\rceil\), the same two images as in §4 are distinct for the offers not exceeding K. At most \(w/K\) were omitted. The coordinate range is at most \(m_0\), so \(2b\le m_0+O(\sqrt w)\) and \(e=O(\sqrt w)\).

Drop every column touching a repeated tip and both extreme Y levels, costing \(O(1+e)\). In each consecutive remaining run, both coordinates rise by one: any intervening skipped position was required to have a tip, and the original order was weakly increasing on both rails. These are genuine aligned runs of unit and ordinary columns. For a run having t columns and bill v (the sum of their price bounds) the [quadratic aligned consequence](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence) gives \(t\ll1+\sqrt v\). There are \(O(1+\sqrt w)\) runs. Hence \(A\le b\ll1+w^{3/4}\) by Cauchy–Schwarz, impossible at the weight cutoff. Ties were counted by e, and no movement across a repeated tip was used.

## 6. Activation of a nonquiet block

Use the middle three of the five disjoint columns. Call them \(i,j,k\), and write \(x_i,y_i\) etc. for their coordinates. Their Y tips are all strictly between p and q. Use the original X portion as through reference. Allow also replacing the X gap between any two of these columns by going through both along the corresponding Y gap. With prices \(v_i,v_j,v_k\) the changes are
\[
     T_{ij}=v_i+v_j+y_j-y_i-(x_j-x_i),\qquad
                        T_{ij}+T_{jk}-T_{ik}=2v_j .
\]
Include the zero change. The difference gcd g is positive and divides \(2v_j\). For a unit middle this divides two, and at an ordinary middle varying its price alone likewise gives \(g\mid2\).

A cap in each direction can now be taken from one actual arm to H, by walking along X to its approach site. Use an X arm if available. For a Y arm in the open span use any of the three columns, then the Y interval to that base. For a two-step column in the open span reach its midpoint from its own X site and use the arm there. Each of these approaches misses X except at its own start. They give \(l+r-u\) twice the approach price including the arm, so a recurring dyadic residue when \(g\mid2\).

It remains that the middle j may itself be a two-step column, with midpoint arm of power price c. Now \(g\mid4\). If c is odd it is one. Go to that middle site from its X tip and use the arm, giving \(l+r-u=2(1+c)=4\). If c is even, for the two caps use the two portions of the **detoured** X passage through columns i and j up to the middle site of column j and its arm, one cap from either end. The reference for the axis is still straight. In this case
\[
                            l+r-u=T_{ij}+2c\equiv0\pmod g .
\]
This checks the residue even at \(g=4\), without assuming an even price from the X tip to the exterior label. In all cases only one cap of this station is used at any time.

All prices, including both caps, are \(O(w)\le O(A^{11/10})<H'\) eventually. The available alternatives stay in this block's X segment, its open Y span and the private supports, touching H only at a selected terminal label. We have thus produced a station satisfying (2). The only possible intersections across them off H come from a conflict pair of arms. Each station uses only one of the designated arms, so retaining at least half the stations removes all these conflicts.

## 7. Projection at actual height prices

Partition each X rail into intervals of J sites, dropping a last remainder. The count of station blocks meeting a boundary is \(O(m/J+j)\); the remainders cost \(O(jJ)\) sites. Both losses measured in covered positions are \(o(m)\) by (3). At least \((1/4-o(1))m/A\) whole stations survive. Thus \(\Omega(m/J)\) different J-site intervals have at least \(J/(8A)\) stations each, by the upper bound \(J/A\) on that count in any one interval. The spacing test of §2 produces a power path between actual H labels in each, of price at most \(4J\), or already a forbidden cycle.

These paths are disjoint off H, since only the X intervals, the retained stations' private supports and open Y spans were used. By fixed-power projection their number is \(O(h\log(2J))=o(m/J)\), the final equality using \(J\le\sqrt R\) and (3). This is the contradiction proving (1).

A hole at a vertex of arbitrary degree is charged once. No global identification at an exterior label is required. The placements in §4 and the openings in §7 are separate uses of the physical data.
