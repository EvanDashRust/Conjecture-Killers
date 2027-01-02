# A physical price tree with a real parallel alternative at every level

2 January 2027 UTC. **Unconditional construction with an explicit finite table, Level 4.** This strengthens [PhaseTree](PhaseTree.md) on the intervening levels. Every step between successive retained forks can now have exactly two unit leads and a parallel alternative. That alternative itself has a broad menu with a power witness. The construction still has many sites below degree three inside its private alternatives.

## 1. Result

For unbounded Q there is a finite simple 2-connected dyadic-free graph of maximum degree three and girth five. It contains the following rooted tree of actual two-pole networks.

* Each continuing move uses a single two-pole child on two unit leads. At a unary position its other branch is a true private two-pole network on two unit leads. At a binary position both branches continue. Every intermediate position is served. These are physical parallel decisions. They do not assert that the children are ordinary full-star bodies.
* The height is \(\Theta(Q)\) and the binary levels have positive density, with constants independent of Q. All main, child and opposing network maxima are in \([Q-O(\sqrt Q),1.01Q]\). Each has a price \(P\) which is a power of two with \(P-1,P-2\) also present. At each binary position the two alternatives have exactly **14** differing prices and contain different powers. All their prices pass every actual opposite-branch cycle test.
* These networks have minimum and maximum gap \(O(\sqrt Q)\), including the initial gap. For every fixed run width and every fixed positive prefix fraction they have a positive linear number of run starts in that prefix. They have order at most \(\exp(O(Q))\) and the top graph has order \(\exp(\Theta(Q))\).
* Every connected component induced by degree-two sites has order at most two. The number of bivalents remains very large. The fixed-length pieces inside the price generators cannot be treated as ordinary full-star slots.

This separates the evidence supplied by all the origins of the rungs from the additional requirement that their internal stars be full, even on fine scales of the actual derivation. Unlike the ordinary binary count in CutBalls, a positive proportion of continuing positions here are unary with genuinely expensive opposite prices.

## 2. A checked finite table

Use two colors \(c=0,1\) on a circle of 256 grid points. For each c take disjoint sets \(U_c,V_c\) with the following rules.

1. The union of the U sets misses the union of the V sets. All V sites belong to \([4,120]\).
2. Each \(U_c+V_c\) is the entire circle modulo 256.
3. Coloring grid points symmetrically under negation, all sites of \(U_c\cup V_c\) have color c. Points at circular distance at most three from zero are unassigned and may be given either color.

Here is the entire word, indexed from one through 128.

~~~text
...BbbBbabaBaAbabAbbaBabBaaAbBbBBAbbaAabAAABbAbbbaBabaaaAaaaaBaaAbAaAababAbBBAAAAbaBaBBBbaaaabBABaAabbBaaaBAbbbAABbaAaABAABBAABB
~~~

A or a means zero, B or b means one. A letter at i puts \(-i\) in the corresponding U set and i in U for uppercase or V for lowercase. Dots make no assignments. [check_full_phase.py](check_full_phase.py) checks all sums and exclusions directly. The two size triples \((|U|,|V|,|U+V|)\) are \((95,37,256)\) and \((85,32,256)\). This is a finite certificate, with no hypothesis about a pseudorandom choice of phases.

## 3. Assign the prices at each level

Let w be a power of two at least 1024, \(b=256w,\ h=b^2,\ Q=2^{16}h\). Number levels upward from zero through h. A positive level i is binary if and only if
\[
                 i\equiv0\pmod5,\qquad 2i\bmod b\in[0,w/64].
\]
Use the largest binary level as the root. In each full period \(5b\) these conditions hold at least \(w/128\) times, by coprimality of five and b. Consecutive binary levels are at least five apart. Only the binary positions replicate the continuing subtree. A level j immediately below a binary level is called special.

Every nonbinary level j, including zero, has a high menu
\[
        H_j=P_j+[-a_j,2]_{\mathbb Z},\qquad
        P_j=Q/2^{2(j\bmod5)+c_j},\qquad
        a_j=\begin{cases}4&\text{special},\\2&\text{otherwise}.\end{cases}
\]
Choose \(c_j\) to be the color of the nearest grid point to \(2j/w\) modulo 256, with any fixed tie rule and default zero at an unassigned point. At a special level choose opposite colors for the two different copies just below its binary parent. This is allowed since \(2j\bmod b\) is within \(w/64+2\) of zero. The two descendant trees otherwise have identical price data. All P's are multiples of b, at least \(128h\).

At every nonbinary j prepare a low menu \(A_j\) as follows. In each full price block \([lb,(l+1)b)\), \(2\le l<Q/b\), we will offer one interval of width \(w/16\). If any number
\[
             D-P,\qquad P\text{ one of the ten high powers},
                   \quad D>P\text{ dyadic}
\]
is within \(8h\) of this block, give the block the color **opposite** that of P. Use either fixed color if there is no such number. The assignment is unique when forced. Indeed \(D-P\) has the 2-adic valuation of P and different numbers are separated by at least \(128h\). Here the color of P is the parity of its exponent drop from Q.

For the block's chosen color c let k be the nearest integer to \(4j/w\). Use any \(u\in U_c,v\in V_c\) with \(u+v=k\bmod256\). Take the interval starting at
\[
                       lb+((u-k/2)w\bmod b).
\]
Its start is on the half-grid, so it fits in the block and is integral. For every p in it, working modulo b,
\[
      2j+p\text{ is within }5w/16\text{ of }uw,\qquad
      2j-p\text{ is within }5w/16\text{ of }vw.                 \tag{1}
\]
This follows by rounding, with error \(w/4\) before using the interval. The choice can be fixed lexicographically at each j, independently of which copy of a special j is considered.

## 4. Actual graphs and all possible cycle tests

At zero take parallel branches with prices \(A_0,H_0\). At a unary level j use two alternatives. The first is the preceding level on two unit leads. The second is a cap on two unit leads, with cap menu \((A_j-2)\cup(H_j-2)\) formed by a parallel split. At a binary level i use two copies of the previous level on two unit leads each, with the special high colors just specified. The implementation of the low and high branches is in §6.

In particular a transit at any level i has price \(p+2(i-j)\) for a source \(p\in A_j\cup H_j\) at some \(j\le i\). The displayed alternatives concatenate genuinely because the new interiors are disjoint. At a unary split each new cross cycle has price
\[
                          p_i+p_j+2(i-j),\quad j<i.              \tag{2}
\]
At a binary split it has price
\[
                          p_j+p_k+4i-2j-2k,\quad j,k<i.         \tag{3}
\]
The cap's internal parallel test is one low and one high at j with a shift of minus four, or zero at the base. The remaining internal tests are those within a price generator. These exhaust the cycles because a series cut cannot be crossed twice and a simple cycle through two branches of a parallel split uses one transit of each.

### Low with low

All candidate sums are larger than b. A dyadic would therefore be zero modulo b. In (2) the residue is \((2i+p_i)-(2j-p_j)\). The two centers in (1) are distinct, at distance at least w. Their errors total through \(10w/16\). In (3) the residue is \(4i-(2j-p_j)-(2k-p_k)\). The last two grid indices sum between eight and 240, while \(4i\) is within \(w/32\) of zero modulo b. Again equality is impossible.

### High with low

If a total equals a power D then \(D>P\) for the high power P, by the low price being at least \(2b\). The low price is within \(4h+8\) of \(D-P\). Thus its chosen grid color is opposite the high color.

At a unary decision with the high price above the low, (2) would put the V projection of the low within four units of the high position \(2i\) modulo b. With the high price below the low, it puts the U projection of the low within four of the high position \(2j\). The same argument applies with eight units at the internal cap test. At a binary decision with j the high position, (3) puts the V projection of the low within \(4+w/32\) of \(-2j\). By symmetric coloring the nearest grid site to either sign of twice a high position, using the chosen tie convention reflected as needed, is separated by at least one grid unit from the low center. This also holds at the uncolored points. But the combined allowed errors are at most \(w/2+5w/16+8+w/32<w\). This is impossible.

### High with high

All corrections to the sum of the two high powers have absolute value through \(4h+8\). Distinct powers cannot hit a dyadic even after correction, since both adjacent dyadics are at distance at least \(128h\). For equal powers the correction must be zero and the two source levels agree modulo five. In (2) the temporal difference is at least five, so the correction is positive even allowing minus four at each source. In (3) if at least one source is three or more steps below i and the other is just one below, equal powers require the more distant one to be at least six below i. Distances one and two disagree modulo five. If both are two or more steps below, they have positive correction as well. Indeed at distance two the offset is at least minus two, and at larger distances even minus four suffices. The remaining case has both sources one step below i. Their colors in these particular copies differ. Thus the powers are different. The formulas do not require two simultaneous prices from the same cap.

## 5. The price conclusions

At a binary decision the two alternative menus have identical contributions from the child low sources and all deeper sources. The two special high intervals, after their leads, are \([P-2,P+4]\) at different powers. Neither can meet the common part. In fact the low contribution at the last unary source j would require its V projection \(2j-p\) to be near \(2i\), impossible at a binary position. This same calculation covers every earlier low source. Earlier high sources of the same price scale differ in level from \(i-1\) by at least five, so their corrections in the parent are at least eight. Different high scales are far apart. Thus the difference count is exactly 14. No deeper high source gives a power there. For an earlier special source the distance below i is at least six, and every source at distance two is nonspecial.

At each unary node the high source gives a power with both preceding prices. Its cap behind the leads has that property too, since the high interval extends through \(P+2\). The low blocks supply the asserted linear count, short runs and gap bounds up to Q, both on the original scale and after subtracting two. For an upper tail above Q we give the following check. If a highest-scale source Q occurs far below in that subtree, its translation may exceed Q by a growing amount. The same scale recurs with gaps \(O(b)\) down the tree. Indeed every binary position has special copies with both colors, but the level modulo five there is four, so those copies alone do not supply Q. Instead choose any fixed assigned interior grid point of color zero, away from zero, and take levels divisible by five with \(2j\) within \(w/8\) of this point modulo b. Every \(5b\) consecutive levels contain such a nonspecial unary position and it supplies Q. Thus the shifted Q prices have gaps \(O(b)\) from the bottom of this upper tail to its top. No other high scale can exceed Q. This proves the mesh bound even on a subtree of an arbitrarily chosen earlier level. The same reasoning covers an arm shifted by a fixed number of units.

## 6. Simple subcubic realization

Implement a high interval by the chain of five-cycles and exact fixed lengths of [PhaseTree §2](PhaseTree.md#2-the-pieces), with its indicated shift. For a low menu use a balanced binary tree of parallel choices for its price blocks, with a pair of leads into each of the two children at a split and an initial pair of outer leads. Thus the logical depth through the choice of a block is \(O(\log Q)\). At a leaf realize its requested interval with \(w/16\) unit changes by the same five-cycle chain, subtracting all actual paid leads from the required minimum, also subtracting the two cap leads when applicable. The price is at least \(2b\) before these costs. There is ample room for the leads, all changes and the initial padding of length at least five. Use fresh networks for every occurrence.

To check the additional cycles inside a low generator, any choice of two distinct leaf intervals at their first differing split gives a sum of two offered low prices at the **same j**, reduced by the shared outer costs and cap shifts. These subtractions are at most \(4\lceil\log_2(Q/b)\rceil+12\). They are less than \(3w/8\) for \(w\ge1024\), by the specified formulas. The two-low calculation of (2) with equal indices leaves at least \(3w/8\) clearance modulo b. The reduced cycle is still longer than b. The elementary networks have only five-cycles and hexagons internally. Every branch in a decision supplies one incident edge at either terminal. Intermediate contacts have degree three after the leads, and all other bivalent strings have at most two sites by the fixed-length implementation. The root is 2-connected by the parallel argument of PhaseTree §3.

All generators per level use polynomially many sites in Q. The exponential order follows from the binary level count. There are very many ordinary bivalents in each fixed-length realization. In particular replacing each long fixed-length component by a full two-contact chain preserving its unique price would violate the ordinary unit theorem. The construction tests the price and fork geometry without making such a replacement.

[Receipt](check_full_phase.txt). The table calculation is exhaustive on its stated finite domain. The scale extension and graph construction are analytical. An entire graph at these parameters has not been materialized. The much smaller, different construction in PhaseTree has its separate literal edge-only verification.
