# Pass 435 — Mixed triangle/pentagon factor: spaced turns measured in surplus seams

29 December 2026 UTC. **Written unconditional theorem for the indicated factor configurations**, extending the [pure pentagon path proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/pentagon_factor.md). No order-minimum argument is needed in Sections 1–4. This is an additional class eliminated at every order, not an unrestricted bound.

Suppose a nonempty cubic graph has a partition into disjoint real triangles T and pentagons P, with one remaining seam at every corner. Suppose the quotient Q on the pieces is simple, T sites are independent, and Q has **no triangle containing a T site**. Then the physical graph has a simple dyadic cycle.

The last two conditions concern the quotient, not the physical graph's short cycles. If the partition consists of the isolated T and P clusters of [Pass 247](Pass-247.md), the quotient simplicity holds under dyadic exclusion: P-P and T-T parallel links immediately give four or eight, while a T-P parallel with diagonal pentagon sockets gives a physical pentagon crossing the pieces and hence not two distinct short-cycle clusters. The other T-P case gives a dyadic. The theorem still permits pure P triangles in the quotient. The new point is to space bad turns by P-P seams, rather than by path length. This pays exactly for the triangle visits.

## 1. Arithmetic of a mixed circuit

A T turn has augmented price \(\{2,3\}\) (one seam included). A P turn is good at adjacent sockets, \(\{2,5\}\), or bad at diagonal sockets, \(\{3,4\}\). A simple quotient circuit has independent actual prices at all its sites. Let \(h=t+p\) count its T and P visits, \(q\) count its bad P turns and \(w\) count its P-P seams. Since T is independent, \(w=p-t\). The prices are exactly
\[
        2h+q+3i+j,\qquad 0\le i\le p-q,\quad 0\le j\le t+q .
\tag{1}
\]
If \(t+q\ge2\) this is the complete integer interval with lower \(L=2h+q\) and upper \(U=2L+w-3q\). Indeed shifts by multiples of three of an integer interval of width at least two overlap or abut. A hit is immediate whenever \(w-3q\ge-2\).

The following sharper tests are used.

* If \(t\ge2,q=0\), there is a hit.
* If \(t\ge1,1\le q\le2\), a miss is possible only when the circuit is wholly alternating, so \(w=0\), and \(h\) itself is dyadic. For \(q=1\), if the lower endpoint misses the first preceding dyadic D, the inequality \(U<2D\) requires \(2(L-D)<3-w\). Here \(L-D\ge1\), giving \(w=0,L-D=1,D=2h\). For \(q=2\), \(L\) is even and \(D\) is even, and \(2(L-D)<6-w\) gives \(w\le1,L-D=2,D=2h\). Since \(h\) is now even and \(w=h-2t\) is even, \(w=0\).
* If \(t\ge1,q=3,w=0\) and \(h\equiv2\pmod4\), there is a hit. Here \(h\ge6\) (three P turns and alternation), \(L=2h+3\equiv7\pmod8\), and the preceding dyadic \(D\ge8\) has \(L-D\ge7\). Thus \(2D\le2L-14\le U=2L-9\). It lies above L. 
* For pure P circuits use the elementary [factor tests](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/pentagon_factor.md#three-local-tests): two bad turns always work; three work for \(h\ge4\); every four-site circuit works; one bad works for \(h=3,4,6,7\). Two all-bad triangles of the quotient cannot share a site in a dyadic-free physical graph. If they share an edge, their other edges form a four-site P circuit. If only a site is shared, match the four used pentagon sockets by two unit arcs pairing the two excursions (deleting the fifth socket leaves a path of four sites). The old pairs are both diagonal so the matching pairs different excursions. The six seams, four two-edge arcs at unshared sites, and two unit arcs make a simple physical C16.

The preceding dyadic \(D\) is the largest power strictly below L; if L itself is dyadic we already have a hit. This convention applies to all the interval arguments.

## 2. A longest path with surplus-spaced bad turns

Choose a longest simple quotient path \(x_0,\ldots,x_m=v\) among those satisfying: between two consecutive bad internal P turns, there are at least **seven P-P path edges**. Break ties by the fewest bad turns. The path has at least one edge. At T every turn is good. At P goodness means the two sockets are adjacent. Call a terminal exit good if it is good with the incoming socket. There are two other good exits in either case. By longestness they both lead to the path. Their pivots \(i<j\) are different from the predecessor and from each other, by simplicity. As usual, the forward turn at a pivot uses the connector to v and the forward path edge; the backward turn uses the backward path edge when defined.

A good-exit suffix with r old bad turns strictly inside has at most \(r+1\) bad turns, including the pivot. If \(r\ge2\), it has at least \(7(r-1)\) P-P seams along these old turns. Thus its price interval has excess at least \(7(r-1)-3(r+1)=4r-10\ge-2\), a hit. Hence every good-exit suffix has at most one old bad turn.

### A T cannot be terminal

Both good pivots of a T-terminal \(v\) are P sites. Write them \(i<j\). If the longer suffix at i contains at least two T sites, its miss by Section 1 requires one or two bad P turns and full alternation with a dyadic length \(h_i\). The shorter suffix at j is also alternating and contains at least two T sites: it starts at P, ends at T, and cannot use just the predecessor edge. Its miss then also requires a dyadic length \(h_j\). These lengths are distinct and at least four.

The middle cycle using the segment from \(x_i\) to \(x_j\) and the two edges to \(v\) is alternating, with length \(h_i-h_j+2\ge6\), congruent to two modulo four. It has at most three bad turns, since there is at most one old bad turn and its two pivots may each add one. If it has zero bad turns it hits by the first arithmetic test; one or two hit because its length is not dyadic. Three hit by the third arithmetic test. Contradiction.

If the longer suffix contains only v from T, it has at least one P-P seam, because it contains at least two P sites. A miss with one or two bad turns is impossible, so it contains no bad turn, and the forward turn at i is good. The shorter suffix also forces a good forward turn at j. The old path turn at j is good since the longer suffix contains no old bad turn. Therefore the backward turn at j is bad: the two distinct neighbors of one socket in C5 are diagonal. The middle cycle now contains just v from T, with at least one P-P seam and exactly one bad P turn at j. This again hits. Neither case is possible.

This endpoint exclusion itself did **not** use the absence of mixed quotient triangles. It applies to every simple T-independent quotient of the stated factor type.

## 3. Good suffixes at a P terminal are pure pentagon

Now v is P. Its two good exit pivots are \(i<j\), and their sockets at v are diagonal. On the middle cycle at v the turn is therefore bad. We show that the longer suffix at i has only P sites, using the extra assumption that Q has no triangle containing T.

If it contains T and the pivot i is P, its closing seam is P-P. Thus \(w\ge1\); a miss with one or two bad turns is impossible, and a miss with \(r\ge2\) has already been excluded. By the first arithmetic test the suffix has exactly one T and no bad P turn. In particular the forward turn at i is good. If the unique T is on the segment from i to j inclusive, the middle cycle has that one T, has a P-P seam (the closing edge \(v x_i\)), and has one or two bad turns (v and possibly j). It hits. If the T is strictly after j, the shorter suffix also contains T and a P-P closing seam and thus has no bad turn. Then j is P, good both on the original path and forward; its backward turn is bad. The middle cycle is pure P with exactly two bad turns and hits by the factor test.

If the pivot i is T and the suffix has no old bad turns, the suffix has just one T (at i), since more would hit. Thus j is P. The middle cycle has one T, a P-P seam \(vx_j\), and one or two bad turns (v and possibly j). It hits.

The remaining case is i at T and exactly one old bad turn in its suffix. A miss must be alternating of dyadic length \(h_i\). If j is T as well, the shorter suffix is alternating and contains at least two T sites, because j cannot be the predecessor of v. It must also miss at dyadic length \(h_j\), with exactly one old bad turn (pivot and terminal good). Their middle cycle is alternating, length \(h_i-h_j+2\equiv2\bmod4\), with at most two bad turns (one old and the bad at v). This hits. If j is P, its shorter suffix contains a T (since q is not the predecessor and the longer suffix alternates), and has a P-P closing seam. A miss requires exactly one T and zero bad turns. But its alternating path starts and ends at P, hence the suffix is the three-site TPP triangle. This is forbidden by the additional quotient hypothesis. All alternatives with T in the longer good suffix are ruled out.

Without the no-mixed-triangle assumption, the proof has identified the explicit unresolved arrangement: the earlier good pivot is T with an alternating dyadic suffix containing one old bad P turn; the later pivot closes a good TPP triangle at the same P terminal. It is not legitimate to apply the pure P rotation argument to this exceptional suffix. 

## 4. Finish on the pure tail, including bad exits

Write s for the last old bad turn if there is one. The good pivots \(i<j\) have pure P suffixes by Section 3. First \(i\ge s\) whenever s exists. If \(i<s\), its suffix has exactly one old bad turn and a good forward turn at i (two bad would hit). If \(j<s\), its forward turn is likewise good and its old path turn good, so its backward turn is bad. The middle cycle would have two bad turns. If \(j>s\), that cycle contains s strictly inside and at least four sites, with two or three bad turns; again a hit. If \(j=s\), its backward turn must be good or there would be two bad turns in the middle cycle. Rotate to \(x_0,\ldots,x_j,v,x_{m-1},\ldots,x_{j+1}\). This eliminates the single old bad turn at s, creates none at j or v, and preserves earlier bad turns and their P-P spacings. It contradicts the tie-break.

The pure P middle cycle between i and j either has good turns at both pivots (exactly one bad at v), or is an all-bad triangle. For the former \(j-i\ge3\) by the small tests, and the good old path turn at j with its good backward turn implies a bad forward turn. Its suffix then gives \(m-j\ge4\). For an all-bad triangle \(j=i+1\); the forward turn at i is bad, and a one-bad suffix cannot have lengths 3,4,6,7. If its length were five, the shorter suffix would be a pure square and hit. Thus in both cases \(m-i\ge7\). The path from i to v is pure P, so it contains at least seven P-P seams. When s exists these seams are all at or after s.

The two other exits from v are bad turns. They cannot extend to an unvisited site, since the required separation from the last bad turn is now satisfied. Thus they reach earlier pivots too. For either pivot strictly before s, the suffix would have r≥1 old bad turns strictly inside, and there would be at least \(7(r-1)+7=7r\) P-P seams (seven between successive old turns and seven on the terminal tail). Its bad count is \(r+1\) or \(r+2\); the full interval has excess at least \(7r-3(r+2)\ge-2\). Contradiction. Thus all four pivots are at or after s. If a bad suffix contains T, it starts before i because the good tail is pure P. It has at least seven P-P seams and one or two bad turns. Its full interval hits by the arithmetic in Section 1. Hence all four suffixes are pure P and no old bad turn is strictly inside. The forward turn at either additional bad-exit pivot must be good or its suffix has two bad turns.

The final diagonal-pair argument of the [pentagon factor proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/pentagon_factor.md) now takes place entirely in this pure tail. For clarity name exits A,B,C,D in cyclic order after the incoming socket, with A,D good and A earlier than D. Every middle cycle of a diagonal pair has the single bad turn at v plus its pivot turns; any miss needs both pivot turns good except an all-bad triangle. If A,D are not exceptional, A has good forward turn. On the diagonal pair A,C the later pivot has a bad backward turn, because both forward turns are good and the later pivot was old-good (all pivots at or after s). This gives exactly two bad turns. If A,D form the all-bad triangle, D has bad backward turn. B,D cannot be another all-bad triangle sharing v; either their later pivot is D with known bad backward turn or it is B whose good forward and old-good turns force bad backward. Again a contradiction. There is no endpoint of the chosen longest path. This completes the asserted theorem.

All arithmetic used here applies to the exact simple quotient circuits, whose physical lifts choose one internal arc in each distinct module. The path optimization and rotations use P-P seam counts; replacing those counts by the number of vertices would not pay the triangle deficit.

## 5. Additional minimum-order dilation and the remaining case

At a genuine least subcubic one-defect counterexample, the quotient argument of [Pass 434](Pass-434.md) extends to a mixed triangle/pentagon/edge/singleton partition when its quotient is simple, smaller and has the one-defect degree property. On a simple dyadic quotient cycle of length \(k\), let \(t,a,q\) count triangles, adjacent pentagon turns and diagonal pentagon turns respectively, and \(b_0,b_1\) count fixed noncycle turns of augmented lengths 1 and 2. The exact attainable set starts at \(2k-b_0+q\), ends at \(4k+a-t-3b_0-2b_1\), and has independent increments \(t+q\) copies of one and \(a\) copies of three. Thus the arithmetic tests for the two targets \(2k,4k\) use respectively
\[
 z_2=b_0-q,\qquad z_4=a-t-3b_0-2b_1
\]
where \(z_4\) is measured down from the maximum. Each target is attained exactly when its z belongs to the finite sumset \([0,t+q]+3[0,a]\). In a pure T/P partition this simplifies: a dyadic quotient circuit lifts if \(q=0\), or if \(a\ge t\) and \(q>0\). In the latter case at least two unit terms fill all residues; if only one unit term occurs then \(t=0,q=1,a=k-1\equiv0\) or 1 modulo three, which still works. In particular the troublesome mixed cycles necessarily have \(q>0\) and \(a<t\).

This suggests concrete next constraints: handle the exceptional TPP triangle in Section 3, perhaps by a bounded richer module, or prove a charge system ensuring \(a\ge t\) on dyadic quotient cycles. Section 4 establishes a whole configuration class without needing that minimum-order or charge certificate. No implication for arbitrary residual uncovered vertices or high-degree host vertices is made here.

## 6. Finite controls

`Pass435MixedFactorControl.js` independently verifies the exact interval and exceptional arithmetic for the mixed cycles, the spacing inequality, the diagonal-pair power test, and the factor-two/four target formulas. These are finite controls of individual arithmetic claims, not a completed formal graph proof or an exhaustive graph census. The universal unrestricted ceiling remains open.
