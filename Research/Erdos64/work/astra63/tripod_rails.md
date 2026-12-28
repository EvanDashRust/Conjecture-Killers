# Arbitrarily weighted tripods between rails

This extends the crossing estimate of [power rails](power_rails.md) to an arrangement with a third contact. All arms here are private edges or paths of arbitrary positive integer lengths. No power, comparison order or bounded total volume is assumed. Within one tripod different pairs of arms are alternatives. No resulting single path uses a tripod twice.

A rail is a path with its two end sites specified, allowing a single site. Rails are vertex-disjoint. Tripods have their three distinct leaves on the rails and otherwise miss the rails. Different tripods are vertex-disjoint. Use only these paths and their actual edges. For every positive number m of tripods the following hold, with absolute positive constants.

1. **Three rails.** Each tripod has one leaf on each. Between any prescribed end of one rail and any prescribed end of another there are at least \(\sigma m\) different lengths of simple paths.
2. **Two rails.** Each tripod has two leaves on X and one on Y. In each tripod the path between its two X feet has price different from the intervening X gap. Between any prescribed ends of X and Y there are at least \(\rho m\) different lengths of simple paths.

For the application split a path P at any cut between consecutive sites. For any collection of straddling tripods, if every pair of leaves on the same side admits that strict change, choose the more numerous type as the two-X family. Thus their number is bounded by a constant times the number of **actual unsigned** end-to-end lengths on P and these supports. Signed combinations below are used only in intermediate estimates.

## Tools and small selections

For finite integer sets use the elementary sumset bound \(|A+B|\ge |A|+|B|-1\). If some translate of \(A+B\) consists of attainable lengths counted by M, we use
\[
             M^2\ge |A|\,|B-B|,\qquad
             M^4\ge |A|^3\,|3B-B| .                            \tag{1}
\]
The short proof in [power rails](power_rails.md) via a minimum-growth subset applies exactly.

We record the selection constants so the proof only needs sufficiently small **absolute** constants. A constant fraction of a list with distinct feet on each of at most three rails can be split into four large groups, with their ranges on each rail disjoint and in some order or its reverse. Specifically the groups each have at least \(\eta m\) members for some fixed \(\eta>0\), sufficient for \(m\ge m_0\). Partition each rail into 1000 consecutive bins of size at most \(2m/1000\). Keep bin tuples containing at least \(m/(4\cdot1000^3)\) records. A greedy choice of tuples with distinct bins on all rails keeps at least 100 tuples, since one selection conflicts with at most \(6m/1000\) records. Order on the first rail and use the elementary increasing/decreasing subsequence theorem twice to get four monotone in both remaining coordinates. When starting with only half the original records and those bin-size caps, at least 41 tuples are guaranteed. We use that version only for two rails, where ten suffice. For three rails use the full family, giving at least 100 tuples, more than the 81 needed before the last step of the increasing/decreasing test.

For ordinary private joins ordered on two rails we also use selection 2 of [power rails](power_rails.md), following Chen, Hao and Shan, [Lemma 3.2](https://arxiv.org/html/2612.39949v1). One obtains blocks in increasing order on both rails with disjoint closed ranges. Block h has a pivot and \(t_h\) other joins. The pivot is first on one rail and last on the other. With t blocks and n joins,
\[
                        n\le t+4\sum_h t_h .
\]
This is just an ordering assertion. A proof by maximum rank displacement is included in the cited local note. We will also use a direct modification for double X feet.

## Signed growth on two ordered rails, with arbitrary prices

Use three separated groups of ordinary private joins on two rails R,S, with the groups ordered in the same direction on both rails. Each foot is distinct on its own rail. Use the first and last groups as guards and let n count the middle group. For the set B of lengths between any specified starting rail on the left and finishing rail on the right, one has
\[
                           |B-B|\ge c_0 n                         \tag{2}
\]
for a numerical \(c_0>0\). The direction conventions can be chosen independently on the two physical rails. In particular only ordering of the three groups is needed, not ordering within the middle one.

Apply the pivot selection to the middle group. If \(t\ge n/2\), use disjoint consecutive triples of pivots. A detour from R through two pivots and S changes the R length by \(p_i+p_j+\Delta S-\Delta R\), with positive pivot prices. Among three such detours at least one changes the length, since the sum for successive pairs minus the outer pair change equals twice the middle price. These changes add independently along R. The guards allow an initial or final change of rails, giving (2), reducing the constant for small n.

Otherwise \(\sum t_h\ge n/8\). Keep the parity of the block indices with higher mass, dropping empty blocks. At least \(n/16\) other joins are retained. Between successive retained blocks there is a skipped pivot. In a block orient the two ranges together so the pivot f goes from \(R_0\) to \(S_q\), where the ranges have actual lengths r,q. A remaining join e goes from \(R_i\) to \(S_j\), \(i>0,\ j<q\), with price \(p_e\). Use the two local families
\[
 U:\ p_f+q-j+p_e+r-i,\qquad V:\ i+p_e+q-j .
\]
The first returns to R by traversing f, then S in reverse to e and crossing e. The second goes from R to S using e. Include f alone in V. The differences \(p_f+r-2i\) are all different. Thus \(|U-V|-1\ge t_h/2\) if \(t_h\ge2\). For one other join, V has two distinct values unless \(p_f=r+q+p_e\). In that equality reverse both ranges and exchange the two joins as pivots. The analogous equality is impossible by positivity. This last choice removes the need for any noncoincidence hypothesis on the prices.

Use the U families in order, reversing paths back if a block was read backwards. The starting and ending rails in each family are fixed. Use a skipped pivot between groups if a change is needed and the outer guards for the same purpose. Independently do the same with the V families. Unused ranges are traversed on just the selected rail. This gives two translates of the sums inside B, so \(B-B\) contains a translate of the sum of the \(U-V\). This proves (2), for example with \(c_0=1/100\).

## Three rails

Orient the groups by X, one of the two designated rails. Orient Y and Z to agree with that group order. Use induction on m, with \(\sigma\) sufficiently small to handle \(m<m_0\) by the single-tripod route. The X starting end is on the left. If the prescribed Y end is on the right, use the first group for a path from the X left end of the group to its Y right end, giving at least \(\sigma\eta m\) choices by induction. On the other three groups use a Y-to-Y path continuing in order on Y,Z, viewing their tripod arms to these two rails as single joins. Formula (2) gives signed growth \(c_0\eta m\).

If the prescribed Y end is on the left, put the induction group last, using its left X to left Y prices. On the first three groups use an X-to-X path in order on X,Z for (2). Keep Y straight there to reach its prescribed left end on the way back. The connections between the two systems are fixed and disjoint. Both cases give a physical translate of a sum, so (1) gives \(M^2\ge \sigma c_0\eta^2m^2\). This closes the induction at sufficiently small \(\sigma>0\).

## A split family for the two-track count

Put m tripods on two rails, with their two X feet \(x_i,z_i\) separated by a *common* cut on X, all x before all z. Write \(y_i\) for their Y foot. Use two disjoint tracks through the whole system from the two left ends to the two right ends, permitting either final pairing. Denote the set of total lengths by A. Then
\[
                             |A-A|\ge c_1m                       \tag{3}
\]
with \(c_1>0\) absolute. No condition on the two X arm lengths is needed here.

Choose four large groups by the three coordinates x,z,y. If the x and z ranges increase in the same order, use the first three groups with X split into its two ranges, taking the joins in each tripod between x and z. Formula (2) with a start on the first of those rails and finish on the second gives signed growth. This is one simple track along X, using the two disjoint ranges as separate rails and the corresponding outer tails. The other track is the unchanged Y.

Otherwise in the first group choose a pivot with smaller x and larger z than every tripod in the last group. Its y is outside the y range of the last group. If y is later, connect X on the left to Y on the right by its x,y route. The other track can use all three rails of the last group, from Y on the left to the right-hand X range on the right. They are disjoint from the two tails of the pivot track. If y is earlier, use the pivot from Y on the left to X on the right and the remaining three rails from X on the left to Y on the right. In either case the three-rail result supplies actual linear growth, proving (3). For small m use \(|A-A|\ge1\).

## Arbitrary tripods with two X feet

Retain the nonzero single-track change between the X feet in each tripod. Use induction on m to prove the second claim. All small constants in what follows are absolute and independent of \(\rho\), which will be chosen last, in particular at most one. One tripod handles the bounded initial range.

Partition X into 1000 bins by the \(2m\) endpoints, and Y into 1000 bins. If at least \(m/2\) tripods have their two X feet in different bins, a fixed pair of X bins contains a positive constant fraction. Together with Y this is exactly the three-rail case between the first X bin and Y, keeping the initial X tail. Thus we may take at least \(m/2\) tripods with both X feet in the same bin. The bin tuple selection gives four groups each of size \(\eta' m\) or more in order on X and one of the two orders on Y. A single X bin accounts for at most \(3m/1000\) records at sufficiently large m, sufficient for the two-rail selection. Orient both rails from the prescribed ends.

If the four groups are in decreasing Y order, orient Y in their order, now towards its prescribed end. Use the first group for induction and the last three for a Y-to-Y signed count (2), using just one join per tripod between rails. These choices extend independently and in order. Inequality (1) yields the required linear bound with \(\rho\) chosen sufficiently small.

In the increasing case use the first group for two disjoint tracks, with price set A, allowing either matching. Let B be the prices between the left ends of the ranges of the last three groups. A translate of \(A+B\) is physical by joining both tracks to the two initial sites of B. Here are the two bounds needed on B, where n is the size of the third group.
\[
                |B|\ge \rho\eta' m,\qquad |3B-B|\ge n/3.          \tag{4}
\]
The first is immediate by induction on the subsystem or just the third group. To see the second, put \(x_i<z_i\) for the X feet in the third group. Every arm from a chosen X foot u to a Y foot v of price p gives \(l=u+v+p\) in B with coordinates relative to the left ends. Choose a closing join g in the last group. For any two joins in **different** tripods in the third group ordered \(u<u'\) and \(v>v'\), the track exchange and g give
\[
 l_g-\big(u'-u+v-v'-p-p'\big)\in B,\qquad
                  2(u'+v)\in 3B-B.                            \tag{5}
\]
Scan the third group by increasing \(x_i\). At each strict drop below the preceding y maximum use the preceding maximum and the current \(x_i\) in (5). This gives distinct signatures. Among the remaining records, the y maxima increase strictly in x order. On this list, if the current \(x_i\) is smaller than an earlier \(z_j\), take the greatest such preceding z. The inversion with the current higher y gives the distinct signatures \(2(z_j+y_i)\). At each leftover record its interval \([x_i,z_i]\) starts beyond every preceding interval of this list. These leftover intervals are disjoint. Their nonzero single-track changes add along X before g and so contribute at least their number of prices to B. Each of the three classes separately gives a lower bound for \(|3B-B|\), proving (4).

### A displacement selection keeping the two X feet

In the first group, or any recursive range thereof, rank all X feet. Rank two copies of each Y foot in its Y order, breaking their tie by **decreasing X rank**. Choose a pair of corresponding ranks with greatest absolute displacement d. Reverse both rankings if needed so it has X rank a and Y rank \(a+d\). For \(d\ge 8\) take d later X feet with earlier Y rank, necessarily with X ranks at most \(a+2d\) and Y ranks greater than \(a-d\). Omit the possible same-tripod occurrence. At least \((d-1)/2\) other tripods remain. Both X ranks of each such tripod and of the pivot are between \(a-2d-2\) and \(a+2d+2\), since the Y ranks of its two feet are consecutive. The Y ranks in use lie between \(a-d\) and \(a+d+1\).

Keep these whole tripods as one block. For the two further calls use only tripods all of whose X ranks are below \(a-5d-5\), respectively above \(a+5d+5\). This gives disjoint ordered ranges on both rails by the displacement bound, including strict separation of actual Y sites. Only \(O(d)\) tripods of this call have been omitted from the two further calls. In fact the two X ranks of any tripod differ by at most \(2d+1\), so none skips the intervening band. At \(d<8\) simply keep one tripod as a block at a chosen X rank and clear a sufficiently large fixed band (100 ranks on each side suffices), recursing as before. The total over the selected disjoint ordered blocks of their charges d, counting charge one in the small case, is at least a positive constant times the first group size. Reversals in the selection are undone in using the ordered blocks.

For each large block at least half of the other tripods just retained are of one of two kinds.

* Both X feet are after the pivot X rank. Use its X-to-Y join as one track and induct on these other tripods for the other track. They lie strictly after its X tip and strictly before its Y tip. Their designated ends are the initial Y and final X. This gives at least \(c_2\rho d\) prices on the pair, for some fixed \(c_2>0\).
* The two X feet straddle the pivot position. Use (3) on those tripods to get at least \(c_3d\) elements in the difference set of the pair totals. The pivot is not required for the resulting two tracks.

Each block also gives at least two actual totals by using a single nonzero X change and keeping Y straight. This covers all small blocks. The ranges of different blocks permit independent concatenation of track pairs, regardless of the permutations. Thus there are constants \(c_4,c_5>0\) independent of \(\rho\) such that
\[
                 |A|\ge c_4\rho m\quad\hbox{or}\quad
                 |A-A|\ge c_5m .                                \tag{6}
\]
Indeed use the kind carrying at least half the total charge. In summing the local counts minus one, each local count is at least two and hence its contribution at least half the count.

In the first case of (6) use \(M^4\ge |A|^3|3B-B|\). In the second use \(M^2\ge |B|\,|A-A|\). By (4) both contradict \(M<\rho m\) once \(\rho>0\) is sufficiently small, independent of m. This proves the two-rail assertion.
