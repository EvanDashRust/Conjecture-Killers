# Linear spans and linear-size crossing families on a maximal rim

30 December 2026 UTC. Written application of [linear minimum pricing](cardinality_prices.md), [bounded exceptions](clipped_routes.md) and [unrestricted tiles](unrestricted_tiles.md). At the largest opening one can use a fixed positive **fraction of the whole rim** as the distance threshold. The losses at shorter logical cycles depend only on their ratio to that scale, not on the price ratio inside a restored slot.

## 1. Statement

Use the ordinary physical derivation strictly below N with maximum opened logical circumference M. Take a simple logical circuit C in one opening, of length r. Use the connected logical pieces of [the tile inequality](circuit_tile_cut.md#the-cut-inequality), with each rim arc of positive length at most B, uncovered length v and \(z_i\) sites per piece counting the two ends, marker sites and sites of that piece with an omitted incidence. Each piece meets C in just its arc, and different pieces are disjoint except for common consecutive endpoints. Then for an absolute constant,
\[
                 \boxed{\displaystyle
        r\le C_0\left(v+\sum_i z_i+
                                B\log_2(2M/r)\right).}         \tag{1}
\]
No bound on the maximum degree, physical order per site, internal slot gap ratios or number of children is assumed. A dipole is immediate, so suppose the opening is rigid.

## 2. Pay all prices above the circuit scale in one comparison

Let K denote the maximum sum of true circuit minima, raised to three. Thus \(M\le K\le C M\) and every actual individual gap is at most K. Use [the block separation](unrestricted_tiles.md#2-splitting-into-logical-blocks-before-pricing) on the given pieces. It gives nonbridge pieces carrying disjoint rim arcs of sizes \(s_j\le B\), with total charges of order \(\sum_i z_i\), and uncovered length \(v+O(\sum_i z_i)\). Work with their whole physical restorations. They are 2-connected. Their true through maxima \(p_j\) are at least \(s_j\).

Fix the bounded-order donor of [donor trimming](donor_trim.md#setup) with order v' and ratio \(R_0>2\). As in [the large block test](unrestricted_tiles.md#3-large-blocks), discard all pieces whose maximum does not exceed a sufficiently large constant times the charge in that piece. The new uncovered length W is still \(v+O(\sum_i z_i)\). By that test and [the ordinary count](linear_terminal_unbounded.md), the retained pieces have a unit step, excess cardinality at least \(\delta p_j\) and minimum \(d_j\) satisfying
\[
                       p_j-R_0d_j\ge p_j/2 .                  \tag{2}
\]
Here \(\delta>0\) is absolute. All these menus have gaps at most K by switching on the actual internal logical circuits, just as in [the enclosed path test](clipped_routes.md#3-terminal-length-without-a-logarithm).

Expose the raw terms and actual units on all the uncovered edges. Their units minus twice their term count are at most W, even at bare slots. The full price list is simultaneous on one simple physical cycle. Apply [the independent list test](clipped_routes.md#2-simultaneous-independent-pieces) with charge zero on every retained piece and two on each raw term. Thus only constantly many \(p_j\) exceed K, **even when those prices have no given upper bound**, and below K their sum is at most \(C_1 K\).

## 3. The remaining ranges

For any subfamily S of the retained pieces with maxima at most H use the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test). It gives total endpoint loss \(O(H)\), since the sum of the cardinalities minus one is at least \(\delta\sum_S p_j\). As in [the physical donor inequality](unrestricted_tiles.md#4-a-true-cost-inequality-for-any-subset), keep every other edge of the rim at its **original** slot. Then
\[
             \sum_S p_j\le C_2\left(r-\sum_S s_j+H\right).
                                                                  \tag{3}
\]
Indeed (2) bounds the left side by twice the donor surplus before endpoint loss. The remaining actual unit excess beyond the number of outside bodies is at most the number of unselected slots. The order license is unchanged, as the selected maxima can be taken together with every unselected raw interior in the actual rim support.

For \(T\ge1\), sum (3) on doubling ranges \((U,2U]\) from T up to K. Each has at most \(O(1+r/U)\) members. The constant-count loss above K was proved separately in §2, so
\[
                   \#\{j:p_j>T\}
                       \le C_3\{r/T+\log_2(2M/r)\}.            \tag{4}
\]
Indeed below r the count of scales is absorbed in \(O(r/T)\), and above r it is at most \(1+\log_2(2K/r)\). At \(T>K\) the same bound is immediate.

Set \(T=C_4 B\) and let Y be the total rim length of the pieces above T. By (4),
\[
                       Y\le C_3\{r/C_4+B\log_2(2M/r)\}.
\]
Use (3) on all the others with \(H=T\), obtaining \(r-W-Y\le C_2(W+Y+T)\). Choose \(C_4\) sufficiently large to absorb the term proportional to r. This proves (1).

## 4. A fixed pair of arcs at the top

At \(r=M\) take \(B=\lfloor c M\rfloor\) with c sufficiently small and positive. The [two original routing arguments](circuit_tile_cut.md#forced-long-spans-at-many-distinct-sites) give the following at every sufficiently large such rim.

* Even after deleting an off-rim set with \(o(M)\) distinct exterior neighbors, \(\Omega(M)\) rim sites start an ear of shorter cyclic span at least \(c'M\). The far ends may coincide.
* If vertex degrees are bounded by a fixed \(\Delta\), one pair of disjoint rim arcs supports \(\Omega_\Delta(M)\) **vertex-disjoint** ears of shorter cyclic span \(\Omega_\Delta(M)\).

* With unrestricted degree, partition the rim sites into \(p=\lceil M/B\rceil\) consecutive classes as evenly as possible. A single pair supports \(\Omega(M)\) **edge-disjoint** crossings. These can have common tips or intersecting interiors, including a common hub. Adjacent classes need not give long individual spans.

For the first assertion take \(a=\lfloor c'M\rfloor\) in (6) there, replacing its length loss by B from (1) here. The cost besides the starting sites is \(O(|\partial S|+(a+1)p+B)\), smaller than \(M/2\) after multiplying by the fixed constants, choosing c first and then \(c'\) sufficiently small relative to c. For the second use (7) there after putting the end strips of length a into the cut. A maximum family of b vertex-disjoint crossings supplies a further hitting set of size at most \(2b\) by the same nonzero-path theorem. We get \(M\le O((1+\Delta)((a+1)p+b)+B)\), and can now choose \(c'\) also small relative to \(1/\Delta\). Trim the strips when naming the two disjoint arcs. For the last use (8) there, charging at most four sites per packed crossing and a constant per class. The two averaging steps cost only \(\binom p2=O(1)\).

All paths here are in the actual logical opening. Full slots on vertex-disjoint ears can certainly be restored at once, but there is no assurance that a chosen list of ears occurs together on one simple circuit. The argument also gives no fixed upper bound on their individual physical lengths.

## 5. Physical version

In the [physical longest-cycle argument](physical_tile_cut.md#longest-physical-cycle) each selected tile has maximum **exactly** its physical arc length, at most B. Use linear cardinality and the uneven sumset estimate directly in its proof. They replace the endpoint loss by \(O(B)\), proving \(m\le C(v+\sum z_i+B)\) for a longest physical cycle of length m in a dyadic-free graph of order at most N. The same routing conclusions hold at this physical scale when the number of deficient sites is \(o(m)\). The unit-step comparison is strict on each proper tile omitting a rim vertex, so require \(B\le m-2\) as there.

[Arithmetic checks](check_clipped_routes.py) and [receipt](check_clipped_routes.txt) supplement the earlier [assembly](check_circuit_tile_cut.py) and [donor](check_unrestricted_tiles.py) controls. These are finite tests only.
