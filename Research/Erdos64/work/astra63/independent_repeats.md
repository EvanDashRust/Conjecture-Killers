# Arbitrary repeated seams between independent triangles and pentagons

**Written finite proof, 27 December 2026 UTC.** Let a nonempty finite simple cubic graph have a spanning factor of triangles and pentagons, with no seam between two designated triangles. Then it has a simple cycle of length a power of two. A seam is an edge outside the factor. No restriction on repeated incidences, order comparison or assumption of large girth is used.

This extends the [independent triangle proof](independent_triangles.md). First, keep **the full seven** in the menu from socket 1 to 3 or 4 of a fused piece. This gives one more unit at the upper endpoint than using only the prices through six. Second, permit all turns at a fused piece, protecting ordinary diagonal turns by an immediately preceding run of ordinary pentagons. A parity check confines the one remaining nonordinary exception to a thick closing socket.

## Pieces and prices

Argue by dyadic avoidance. A seam within a pentagon gives a square. Two seams between two pentagons give a square or octagon by the [factor proof](pentagon_factor.md). Two seams from a triangle to a pentagon have to end at diagonal pentagon sockets or there is a square. Three are impossible, and two different doubled triangles at one pentagon would give an octagon. Indeed the four occupied pentagon sites have a matching of two unit arcs, each joining the triangles since the old pairs were diagonal. Use also the four seams and a unit arc in each triangle.

Thus all doubled triangle-pentagon pairs are disjoint as pairs of sites. Fuse each into one site F, with pentagon \(01234\), triangle \(567\) and internal seams \(05,26\). Use P for remaining pentagons and T for remaining triangles. Each site has distinct physical sockets for the remaining seams. Call a pentagon socket thin and a triangle socket thick. Every seam has a thin end. Here are the internal lengths for a passage. The F rows are checked by enumerating the paths of the indicated eight-site graph.

| Site | Type or socket pair | Internal lengths |
|---|---|---|
| P | consecutive | 1,4 |
| P | diagonal | 2,3 |
| T | any | 1,2 |
| F | G, meaning 34 | 1,4,5,6 |
| F | E, meaning 13 or 14 | 2,3,5,6,7 |
| F | M, meaning 17 | 3,4,6,7 |
| F | R, meaning 37 or 47 | 3,4,5,6,7 |

There is no loop in the quotient. For two remaining parallel seams check the two endpoint menus, adding two for the seams. The only surviving possibility is M at one end, and G or an ordinary consecutive P pair at the other. Indeed a diagonal at P opposite a T would be an original unmerged double. All other possibilities give four, eight or sixteen directly. This also excludes three parallel seams, since a double needs the unique 17 pair at one end and there are three pairs of seams to test. In particular an ordinary T has three distinct neighbors.

Take a simple logical circuit on at least three distinct sites. Expand each M or R turn for counting as one pentagon, one triangle and the seam between them. Vertices used in actual internal transits need not equal this accounting. Write

* h for the expanded site count and a for the expanded triangle count,
* \(b\) for the number of ordinary diagonal P turns, and \(e,g\) for the counts of E,G,
* \(\delta=h-2a\) for the number of thin–thin seams, and \(S=2h+e\).

The formula for \(\delta\) follows by counting the two thick ends per expanded triangle. There are no thick–thick seams. Independent actual choices on the visited sites give simple cycles. Their extreme lengths are
\[
        L=S+b,\qquad U=4h+\delta-b+3e+2g=2S+\delta-b+e+2g.     \tag{1}
\]
These are **exact** prices. An E contributes three extra units above the ordinary good pentagon maximum of four, and only one above its minimum.

If \(a+b+e\ge2\) or any R occurs, every integer in this interval occurs. An ordinary triangle or diagonal gives a unit increment. From M,E,R the increment sets are respectively
\(\{0,1,3,4\},\{0,1,3,4,5\},[0,4]\).
Any two of the counted sets give an interval of width at least two. The others then have successive gaps at most three and preserve contiguity. We can use any integer interval with \(U\ge2L-2\), since the first power at or above \(L>1\) is at most \(2L-2\).

## Price exceptions

For a full interval in (1), the following are necessary conditions to miss every dyadic.

* With \(b=0\) there is no miss. With \(b=1\), a miss requires \(S\) dyadic and \(\delta=e=g=0\). Indeed the interval starts at \(S+1\) and ends at or above \(2S-1\).
* With \(b=2\), either S is dyadic and \(\delta+e+2g\le1\), or \(S+1\) is dyadic and \(\delta+e+2g\le3\). This follows by taking the last power strictly below \(S+2\). In particular **when \(\delta>0\)** only the latter is possible and it requires \(e=1,\ g=0,\ \delta=1\). In the first case e would have to be even, hence zero, making \(h=S/2\) even and positive \(\delta\) at least two. In the second case e must be odd, so \(e=1,\ g=0,\ 1\le\delta\le2\). Now \(S+1=2h+2\) is dyadic. Hence h is odd and so is \(\delta=h-2a\), forcing **one**. This last parity observation was found during independent review.
* For any b in a full interval, \(\delta+e+2g\ge3b-2\) suffices for a hit.

For use with the shorter menus, a single E with no other counted increment fills all but possibly the increment two. Its minimum is odd, so this always works. A G without counted increments supplies increments zero and three through five. With the remaining G turns restricted to consecutive P choices, it gives zero and every increment from three through \(3h+2\). If the missed power is \(2h+2\), take \(4h+4\) instead. A single unit increment and one G leave at most a gap at increment two, using that M supplies a unit and a three independently. For \(b=1,\ a=e=0\) the gap is odd. For \(a=1,\ b=e=0\) with a G, the maximum with one G is \(5h\), so a missed \(2h+2\) is again harmless when \(h\ge4\). With two G turns and a triangle at \(h=3\), six plus six plus one plus the three seams gives sixteen.

With \(a=1,\ b=e=g=0\) and no R, the totals are
\(2h+3i+j,\ 0\le i\le h-1,\ 0\le j\le1\).
This uses exactly the same prices for an M as for a triangle, a good pentagon and a seam. For \(h=4,5,6,7,8\) take respectively 8,16,16,32,16.

## The path and its suffixes

Take a longest ordered simple path \(x_0,\ldots,x_m=v\) in the quotient, with its actual seams, subject to two rules for **ordinary diagonal P turns only**. Call these bad turns.

1. Immediately before each bad turn come at least seven consecutive seams between ordinary P sites. In particular its index is at least seven.
2. The indices of bad turns differ by at least seven.

Break ties by fewest bad turns. There is a path of at least two edges, by using distinct neighbors at T, sockets 1 and 3 at F, or consecutive sockets at P if all sites are P. Every turn at F or T is allowed. A good exit at v is one making no new bad turn. It must reach a site on the path. A pivot is an earlier site \(x_i\), \(i\le m-2\), joined to v by such a closing seam or later by a bad exit. At a pivot its forward turn uses this seam and the path edge toward \(x_{i+1}\). Its backward turn uses the path edge toward \(x_{i-1}\) when defined. At a P with a good original path turn the two cannot both be consecutive.

Let s be the last bad index if one exists. Close a suffix via a good exit to a pivot i. With r old bad turns strictly inside, \(r\le b\le r+1\). If \(r\ge2\), at least \(1+7(r-1)\) thin–thin seams occur. This counts the edge into the first old bad turn and the disjoint runs into subsequent ones. The interval is full and (1) forces a dyadic since \(1+7(r-1)\ge3(r+1)-2\).

For \(r=1\), \(\delta\ge1\). The only possible misses are:

* a pure P suffix with good forward turn at i and just the one old bad turn,
* a suffix of **type Z**. Here the pivot is an ordinary P with bad forward turn, \(b=2,\ e=1,\ g=0,\ \delta=1\) and \(S=D-1\) for a power D. The sole thin–thin seam is immediately into s. Thus \(i=s-1\) since the seven immediately preceding seams are thin–thin, and **the closing seam must have a thick end at v**.

For \(r=0\) the only possible misses are:

* a pure P suffix,
* one expanded triangle, \(b=e=0\), no R, no G unless \(h=3\), and either \(h=3\) or \(h\ge9\). At \(h=3\) the triangle is ordinary, since an expansion would need at least four expanded sites. At most one G can occur,
* **alternation**, with \(b=1,\ \delta=e=g=0\) and S a power. The bad turn must be at the ordinary P pivot. All seams join unlike socket types.

These follow from the price exceptions. In alternation the expanded order h is even, so \(h\ge4,\ S\ge8\).

## No terminal F

At F there is always an exit through a thin socket forming E or R. From 1 or 7 take socket 3, and from 3 or 4 take socket 1. By the parallel test this exit does not return to the predecessor. On closing its suffix, type Z is impossible since the outgoing socket is thin. Neither E nor R can give the single-triangle exception. Alternation would require a bad ordinary P pivot and hence a thin–thin closing seam, also impossible.

## No terminal T

The two other seams go to different earlier sites \(p<q\le m-2\). The longer closure cannot be pure P.

If it is Z, then \(p=s-1\), so \(q\ge s\). The shorter closure has only unlike seams since the sole thin–thin seam of the longer one entered s and the new closing seam ends at T. It has no old bad turns inside. It must therefore be alternating, since \(\delta=0\) implies \(h=2a\ge4\). Thus p and q are ordinary P pivots. Write \(S_p=D-1\) and \(S_q=D'\) with \(D,D'\) powers. We have \(D'\ge8\), and \(D\ge2D'\) by strict nesting since these pivots and the endpoint are ordinary. On the middle cycle \(x_p,\ldots,x_q,v\), the expanded order is \(h_p-h_q+2\) and the E counts subtract. Hence
\[
                         S=S_p-S_q+4=D-D'+3 .
\]
There are between one and three bad turns, counting the turn at p, the possible s strictly inside and the backward turn at q. With the T at v the interval is full and contains D, since \(D-D'+6\le D\) and \(2(D-D'+3)-3\ge D\).

If the longer suffix is alternating, the shorter one also has only unlike seams. It cannot have just one expanded triangle since \(h_q\ge3\) and \(\delta=0\). Thus both are alternating with ordinary P pivots and S values that are distinct powers of two at least eight. The middle cycle has \(S=S_p-S_q+4\) and at most two bad turns. Its seams are all unlike, so \(a\ge2\). Here \(S_p\ge2S_q,\ S_q\ge8\), so \(S+2\le S_p\) and \(2S-2\ge S_p\). The full interval contains \(S_p\).

The remaining longer suffix has just the terminal triangle and ordinary P sites, since its logical order is at least four. Its forward turn at p is good. The shorter suffix then has a good forward turn at q too. So q gives a bad backward turn, the middle cycle has \(a=b=1\) and \(\delta>0\), and the full interval works.

## A P endpoint

There must be a terminal P. Its two consecutive choices at the incoming socket lead to distinct sites because these choices are diagonal to one another. If one returns to the predecessor, that site is F using the parallel pair M to v. Use the seam at its socket 1 to enter v instead of the other one if necessary. This leaves all bad turns and the two path rules unchanged. The predecessor is now using E on the path, since it must have arrived at socket 3 or 4. Close via the good exit different from this parallel pair. Its suffix includes E. Alternation is impossible. Type Z is impossible since the outgoing socket at v is thin. This disposes of the repeated neighbor.

Let the two good pivots be \(p<q\). Suppose s exists and \(p<s\). Since Z requires a thick closing socket, the longer closure is pure P. Thus s is the unique old bad turn strictly inside and the pivot at p has good forward turn. On the middle cycle via p and q the v turn is bad.

* For \(q<s\) the q suffix gives a good forward turn as well. This gives a bad backward turn since q was good internally, hence two bad turns on the middle cycle.
* For \(q>s\) there are two or three bad turns on the middle cycle of at least four sites.
* For \(q=s\) the backward turn at q must be good to avoid two bad turns on the middle cycle. Rotate to \(x_0,\ldots,x_q,v,x_{m-1},\ldots,x_{q+1}\). This removes s, all earlier bad turns keep their protected preceding runs, and no other bad turn appears. This violates the tie-break.

Here we used that in pure pentagons two bad turns always work and three work from four sites onward, by [the elementary checks](pentagon_factor.md#three-local-tests).

## A pure tail and the final exits

We are left with no old bad turn strictly inside the longer suffix at p. Alternation cannot occur, as the ordinary P pivot required to be bad would supply a thin–thin closing seam. The only alternative to a pure P suffix is therefore one T or one M, no G since there are at least four logical sites, and no ordinary bad turn on the closure.

If this exceptional site lies after q, the shorter suffix also forces the ordinary P site at q to have a good forward turn. Thus q has a bad backward turn and the pure P middle cycle has exactly two bad turns. If the exception lies before q, or is T at q, the middle cycle retains a single expanded triangle with \(e=g=0,\ \delta=h-2>0\) and one or two bad turns. This works by the price tests. If q is M on the longer suffix, the seam to v must use 3 or 4. Its middle turn is E or R. There is just one bad turn, at v, and the seam from q to v is thin–thin. The interval works in either case.

Thus the tail from p through v consists entirely of ordinary P sites with no bad turn strictly inside. As in the [pure argument](pentagon_factor.md#the-last-bad-turn-is-far-enough-back), its length \(m-p\) is at least seven. Indeed on the middle cycle the v turn is bad, so the only misses have both pivot turns good or are all-bad triangles. In the first case \(q-p\ge3\) and \(m-q\ge4\) by the one-bad tests on the middle and the shorter suffix. In the second case \(q=p+1\) and the longer suffix has one bad turn. It cannot have length three, four, six or seven and the length five would give a square on the shorter suffix.

Both diagonal exits at v are consequently permitted. Each must reach an earlier pivot, since the predecessor is P and the quotient has no P–P doubles. If one reached before s, with \(r\ge1\) old bad turns inside its suffix, there would be at least \(7r\) thin–thin seams from the gaps between those turns and the final run. Then \(r+1\le b\le r+2\), so \(7r\ge3b-2\) gives a hit. At or after s the suffix has one or two bad turns. A landing before p supplies at least seven thin–thin seams from the pure tail. If such a suffix contains any T or F the full interval or the G test works. With no such sites there can be only one bad turn, at v, since two always work on pure P cycles. Thus both new pivots are ordinary P sites with good forward turns, and the path from the earliest pivot onward consists of P sites.

All four pivots are distinct by absence of P–P doubles. Name the exits in order following the incoming seam at v as A,B,C,D so that A and D lead to p and q respectively. If the middle cycle via p,q is not an all-bad triangle then p has a good forward turn. Use the diagonal pair A,C. The later pivot has a good path turn and good forward turn, hence a bad backward turn, giving two bad turns with v. Otherwise q has a bad backward turn. Use B,D. If B is earlier the cycle has two bad turns. If D is earlier the backward turn of B is bad, so the only possible miss is another all-bad triangle. The two triangles sharing the seam from q to v give a pure P square, impossible.

This proves the result under the stated independent-triangle hypothesis.


## Reproduction and verification limits

An independent review of the proof led to the parity simplification \(\delta=1\) in type Z. The [price checker](check_fused_prices.py) enumerates the actual F menus by simple path search and checks the small increments. Its [receipt](check_fused_prices.txt) describes local cases only.

[FusedPrices.lean](FusedPrices.lean) checks the gap inequalities, the parity simplification for two bad turns, and the two interval hits at an ordinary triangle endpoint. The hypotheses of those lemmas include the given counts and, for ruling out a gap, coverage of the whole stated interval by simple cycles. The construction of the paths and cycles, the local price lists and the graph-level case split are written proofs. No full graph-level Lean result is claimed.

~~~sh
python -B check_fused_prices.py
lean FusedPrices.lean
~~~

[Pinned Lean 4.34.1 receipt](fused_prices_lean.txt). Also checked in 4.33.1 and 4.36.0.
