# Flexible four-port sites inside arbitrary permutations

29 December 2026 UTC. Finite local constructions and a conditional asymptotic dichotomy. This concerns two disjoint rails in a dyadic-free opening, with **direct** bare or weak rungs. It makes no assertion about arbitrary singleton lengths. The rail order need not agree between the two sides.

## Statement

Let \(L\) tend to infinity. Put
\[
 h=\left\lceil 2^{(\log_2 L)^{1000}}\right\rceil,\qquad
 b=\left\lceil 2^{(\log_2 L)^{3000}}\right\rceil .
\]
Use vertex-disjoint rail paths of chosen physical lower lengths at most \(b\), with a matching of at least \(b/L^a\) direct rungs between them, \(a\ge1\) fixed. All actual simple circuits avoid powers of two of size at least four under independent allowed choices. A weak rung of low \(l\) admits at least \([l,2l+1]\). A bare rung has price one. Shorten both rails only if needed, preserving the contacts. For all large \(L\), with \(c\) depending only on \(a\), at least one of the following holds.

* Inside this pair there are at least \(b/(hL^c)\) mutually disjoint pairs of rail intervals of physical lower length at most \(h\) each, every pair carrying at least \(h/L^c\) of the rungs in monotone order after orienting the intervals.
* Regard the four ends of the two rails as ports. Each of the six single port pairs and each of the three perfect matchings of all four ports has a **fixed pairing** with four available layouts of prices \(A,B,C,D\) satisfying
\[
                         B-A+D-C=2 .                         \tag{1}
\]
Here the fixed pairing is precisely the requested one. A layout is one path for a single pair or two vertex-disjoint paths for a perfect matching, with no extra circuit. Layouts have positive total price at most \(10b\). They may coincide across roles. The baseline choices of prices \(A,C\) have the same parity, equal to the sum of colors on the used ports for one common binary coloring of the four ports. The colors work for all nine states. The simultaneous alternative with prices \(B,D\) on two distinct identically priced sites has that same combined parity.

The two scales may be replaced by exponents \(u,v>0\) in place of \(1000,3000\), respectively, provided \(u>1\) and \(v>2u\). The role of this inequality is \((\log h)^2=o(\log b)\). The monotone alternative has the same scale \(h\) in both orientations, allowing it to be counted over many disjoint parent windows wherever a corresponding exclusion is available.

## Cheap monochromatic rungs

We can keep at least \(b/L^{a+1}\) rungs with chosen prices at most \(Q=L^{C_0}\), for a sufficiently large fixed \(C_0\), all of one type (bare or weak) and one parity class
\[
                           x+y+r\bmod 2,
\]
where \(x,y\) are the physical coordinates on the two rails and \(r\) is the chosen price of a rung. Indeed split the two rails into disjoint bins of physical lower length at most \(H=\lceil L^{12(a+2)}\rceil\) by skipping a step that would overflow. The sum of their counts is \(O(b/H)\). The [parallel-ear argument](rim_ears.md#parallel-ears-at-two-bins) for different bins gives \(O(b/H^{1/3})\) rungs of lower price at least \(32H\), using logical length one. That argument uses only the two sets of disjoint bins and actual rungs here. Use the remaining lows, partitioning into the four indicated classes. Color the first rail by coordinate parity and the second by coordinate parity plus the common class bit. Every rail and chosen rung then obeys the endpoint parity rule by telescoping. All layouts below at those prices inherit it.

Use any subfamily of \(m\ge b/L^{a+4}\) retained rungs. Number their positions by ranks on each rail. The next arguments apply equally after either rail reversal. Constants in the logarithmic losses may be enlarged once and for all. A monotone subfamily on such a restricted input gives the first alternative for the original rails.

## A pivot over three rungs

Orient the two rails from left to right. A useful pattern consists of a rung \(e\) and three rungs \(i,j,k\) in increasing order on both rails. On the first rail \(e\) precedes the triple, and on the second it follows it. The reversed placement of \(e\) works also. We show that a missing pattern forces the first alternative.

In its absence, at **any** common rank cut \(q\), the set of rungs of first rank \(\le q\) and second rank \(>q\) is the union of at most two decreasing subsequences. Indeed, the set crossing oppositely has the same cardinality. Any one of those opposite rungs serves as pivot for any increasing triple in the first set. A sequence with no increasing triple is the union of two decreasing subsequences by partitioning according to the length of the longest increasing subsequence ending at the entry. The same holds for the oppositely crossing set.

Here is a useful subdivision count. For \(O(b/h)\) families of monotone sequences with disjoint underlying first intervals across families, and disjoint second intervals across families, suppose their total size is \(N\ge b/L^d\) for a fixed \(d\), one sequence per family. Divide the relevant intervals on each side into bins of physical lower length at most \(h\) as before. There are \(O(b/h)\) bins. Each sequence visits at most the sum of its two bin counts many bin pairs because it is monotone. Discard pairs of multiplicity below \(h/L^{d+1}\), losing \(o(N)\). A greedy matching of the remaining bin pairs retains \(\Omega(N/h)\) pairs because each bin has at most \(h+1\) tips. This gives the first alternative. A bounded number of sequence types in a family is harmless by keeping one type with a fixed fraction of the total.

Partition the common rank interval, padded to a power of two, by repeated halving, stopping at cells of size \(s=2^{\lceil\log_2 h\rceil}\). Assign each rung whose two ranks lie in different final cells to the first split separating them. At one level the parents of the splits have disjoint rank intervals on both rails. Each split has at most four decreasing subsequences among the assigned rungs by the **global** cut test at its midpoint. This does not presume that opposite crossing counts agree inside a smaller parent. The physical hulls of the parent rank intervals are disjoint on each side. There are \(O(m/h)\) parents at each level and \(O(\log b)<L\) levels for large \(L\). Thus if at least \(m/4\) rungs were assigned, one level and the subdivision count already give the first alternative.

## Near alignment gives serial variation

There remain at least \(3m/4\) rungs with both ranks in the same final cell. All but the last cell are full in rank length before this thinning. At least \(\Omega(m/h)\) cells contain \(s/4\) or more remaining rungs. If at least half those cells contain no decreasing triple, their rungs in each such cell are the union of at most two increasing subsequences. Apply the subdivision count again. Otherwise retain \(\Omega(m/h)\) ordered cells with a decreasing triple each.

In alternating retained cells choose the triple for variation and reserve an unused rung in each intervening cell for closure. Drop a bounded number of end cells if necessary. Across different cells both rail orders agree. In one varying cell let \(T\) be the straight two-track price and \(T_{ij}\) the price of the layout switching via the two rungs \(i,j\) of a decreasing triple \(i,j,k\). In this orientation the switch has two disjoint through tracks, in the other pairing. If \(s_{ij}\) is the sum of the rail gaps then
\[
       T_{ij}=T-s_{ij}+r_i+r_j,\qquad
       T_{ij}+T_{jk}-T_{ik}-T=2r_j .
\]
A bare triple gives (1). With a weak rung, take one actual switch using it and the same switch with its price increased by one, twice as a role identity. At this stage it is legitimate to change the track pairing. Every simultaneous choice on any consecutive range closes to one simple cycle by the two unused rungs at its ends. The two rails, the local rungs and the end choices have precisely the required disjoint supports.

Group \(O(\log b)\) consecutive varying cells at a time and apply the [two-role progression](module_progression.md#a-full-progression) for a genuine step of two per group. The grouping applies to sums of choices, and any fixed connectors are unchanged. The individual option spans are \(O(b)\). The sum of all chosen baseline prices along the two tracks is \(O(b)\), since the two rail bills total at most \(2b\) and at most \(O(b/h)\) cells use two additional rungs of price \(O(Q)\). Group boundaries retain distinct unused closing rungs of price at most \(Q\).

Apply [Pass 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md). The coordinate range is at most \(O(b)\) and there are \(\Omega(m/(h\log b))\) eligible boundaries. After the prescribed parity choice the reciprocal density is \(O(h L^{a+5})\). Its logarithm is \(O(\log h)\). The number of refinement rounds is at least of order \(\log b/\log h\), which dominates \(\log h\). The starting scale for the last refinement has logarithm \(O(\log h)\) since \(Q\) is bounded by a fixed power of \(L\). This forces a dyadic on a true simple closing cycle. Therefore the missing pivot pattern implies the first alternative in all cases.

## Realizing the nine states

Assume from now on that the first alternative fails, with the fixed loss exponent large enough for all preceding applications. Omit any tip at a port when choosing the rungs, a loss of at most four. The pivot pattern now exists on every retained subfamily of at least \(b/L^{a+4}\) elements, in every requested orientation.

For a perfect matching joining the left port of the first rail to the right port of the second, and the other two ports to one another, take the pivot \(e\) as one fixed crossing. It joins the first left to the second right when \(e\) is earlier on the first rail. The complementary path from the second left to the first right may cross once at \(i,j\) or \(k\), or three times successively at \(i,j,k\). It stays disjoint from that fixed path. A reversed placement of \(e\) gives the same construction with the rails interchanged. If \(P_i,P_j,P_k,P_{ijk}\) denote the complete prices, cancellation of the rail contributions gives
\[
                        P_{ijk}+P_j-P_i-P_k=2r_j.
\]
For a bare middle this has the required form. For a weak middle again use an actual layout with a single unit change twice in (1). Reversing the second rail proves the same for the other perfect matching between different rails.

For the straight perfect matching, split each rank order at its median. Either the two diagonal quadrants both contain at least a fifth of the rungs, or the two antidiagonal ones do, by the row and column totals. Reverse the second rail in the second case. We have two consecutive pairs of subintervals, disjoint on each rail, with rich rung families. Apply the preceding crossing construction on both pairs and concatenate through the intervening rail segments. Two swaps give the straight pairing. Vary on just one of the two pairs, fixing the other at any baseline choice. The same argument can use internal rungs of each quadrant after omitting its outermost contacts. These omissions have bounded cost in cardinality.

For a single specified pair on opposite rails orient them as first left to second right. A single crossing at any of three increasing rungs or the three consecutive crossings work, giving the same identity. For a single pair on the same rail take that whole rail or replace one segment through two rungs of an ordered triple and the intervening second rail. If \(V\) is the straight price and \(V_{ij}\) denotes the replacement, then
\[
                         V_{ij}+V_{jk}-V_{ik}-V=2r_j.
\]
The triple is interior, so unused ports can be avoided. The same unit-change convention handles weak middles. Every layout just constructed uses at most the two complete rail bills and at most eight chosen rungs of price \(O(Q)\). Hence the asserted cap holds. This proves the dichotomy.

## Compression, parity and a stable reference length

Let many such flexible sites be vertex-disjoint, and let physical path segments of positive fixed prices join their ports, using each port at most once. Assume the segments have private open interiors avoiding every site. The resulting abstract graph has degree at most four, allowing parallel edges. A nonempty connected even edge set lifts to a simple circuit. Take an Euler tour of the edge set. The prescribed visits at each vertex specify one of its nine states, which provides all needed local paths, disjoint even for two visits by the same tour. All simultaneous price choices for these states lift. Require that any circuit under consideration genuinely uses distinct physical edges, as happens in the two-path application.

Give each abstract edge the bit equal to its price parity plus its two incident port colors. For each state define its reference cost
\[
                                r=(A+C+1)/2.
\]
A tour has reference length equal to the edge prices plus all the state reference costs, once per visited vertex. The following hold.

* With \(m\) visited vertices and \(m\gg b^5\) in the sense \(m/b^5\to\infty\), every integer within \(m/4\) of the reference length having parity equal to the sum of the edge bits occurs. Indeed group the visited states by their exact price quadruples. There are \(O(b^4)\) types. Pair off equal types. One pair realizes totals \(A+C\) and \(B+D=A+C+2\), centered at the sum of their references. The at most one unpaired site per type uses \(A\), shifting the center by \(O(b^5)\). Each pair contributes one unit of radius, and parity is as claimed by the common port coloring, even when the alternative has two separate unit changes.
* Minimize the reference over the Euler tours of each connected even support \(E\), and call the result \(R(E)\). For two such supports let \(k=|E\triangle E'|\). Then
\[
 \left|R(E)-R(E')\right|
 \le \sum_{e\in E\triangle E'} w(e)+O(kb)
\]
where \(w(e)\) denotes the fixed price. Starting with a minimizing tour, keep all its pairings away from the at most \(2k\) affected vertices. Choose arbitrary legal state pairings at these vertices. Cutting the old single tour there creates \(O(k)\) pieces when \(k>0\), and the new edges add at most \(k\) further pieces. The resulting circuits thus number \(O(k)\). As long as two circuits meet, change one pairing at their common vertex to join them. Connectedness ensures this process reaches a single tour. At most \(O(k)\) states were changed, each with \(O(b)\) reference. Reversing the roles proves the absolute bound.

In particular, for two long disjoint rails with these sites as a matching between them, erase the terminal pieces before the first and after the last site on each rail. The compressed graph is the union of two Hamiltonian paths on the sites. Their orders are arbitrary. The graph need not have minimum degree three near its ends.

**One parity choice works globally on two rails.** Use parent rail coordinates for the common bit \(x+y+r\bmod 2\) at each flexible site, before any local order reversals. Keep sites of the more common bit, losing at most half. Unselected sites simply revert to their original two straight rail segments at the fixed chosen prices. Color the full first rail by coordinate parity, the full second by coordinate parity plus the chosen bit. This gives exactly the needed port coloring at each remaining site and makes every edge bit zero. In particular all the displayed reference intervals now supply their even integers. Reaching a given reference length still needs a separate argument.

[Finite controls](check_flexible_sites.py) check the pattern logic, physical local matchings, parity and stable references on small instances. [Receipt](check_flexible_sites.txt). The quantitative reduction is a written argument.
