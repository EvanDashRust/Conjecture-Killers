# Diameter obstruction for a triangle expansion with omissions

Let H be a finite connected simple graph with circumference h and diameter d. Let t be a nonnegative integer. Suppose that no cycle of H has a length s for which the interval [2s,3s−2t] contains a power of two. Then

**h < 262144·max(1,t,d).**

For a cubic H with t vertices left unexpanded and all others replaced by triangles, every cycle of length s lifts to all lengths from 2s−j through 3s−2j, where j≤t counts its omitted vertices. Thus if h≥262144·max(1,t,d), its mixed triangle expansion has a dyadic cycle. The theorem has no requirement tying h to the total number of vertices.

Take the largest power P≤h. We can assume P≥2¹⁷. Write r=P/2¹⁷, an integer. If t>r the conclusion is immediate. If h=P then the h-cycle is good because 2P≤3h−2t, so h>P. Take a shortest cycle C of length L>P. A proper ear is a simple path off C with endpoints on C and length c strictly smaller than either of the two circular endpoint distances. A chord qualifies. For clockwise separation s the daughter lengths a=s+c and b=L−s+c are both smaller than L and thus at most P. As [2a,3a−2t] and [2b,3b−2t] cannot contain 2P, both daughters are at most B=⌊(2P+2t−1)/3⌋. Also a daughter of length at most P/2 is at most ⌊(P+2t−1)/3⌋, or its expansion would contain P.

Call a cycle vertex active if it starts a proper ear of length at most r; for each active vertex choose one such ear. We first find 8r consecutive inactive vertices.

If D=L−P<2t, assign a chosen ear to a bin based on its ordered daughters (a,b): first 2a≤P, second 2a>P and 2b≤P, third both >P/2. In each bin the possible values of a differ by at most 2t+2r. This follows from the preceding daughter inequalities and a+b=L+2c with 1≤c≤r. In particular, in the third bin a lies between P/2 and L+2r−P/2; in the first its lower bound is L+2−B and its upper bound (P+2t−1)/3. In the second use a≤B and a≥L+2−(P+2t−1)/3.

Start with an arc of length P/4 vertices. For each of the three bins in turn, take the current arc, of dyadic length 16m, and consider its first m vertices and the m vertices beginning at position 13m. It contains a subarc of m vertices with no start of that bin. Indeed, if the two subarcs contained starts of the same bin, their clockwise difference x would satisfy 12m<x<14m. Relabel the starts 0,x, and write s,u for their chosen forward spans and c,c′ for the ear lengths. Their far contacts strictly alternate as 0<x<s<x+u<L. First, x exceeds the difference between the two spans since their ordered daughter lengths differ by at most 2t+2r; moreover x<P/4 and every span is between L−B and B. A shared interior would give an off-cycle path between the starts of length at most 2r−2. It is a proper ear since x and L−x exceed 2r. Its second daughter L−x+1 or longer exceeds B, impossible. The two distinct ears and opposite arcs thus produce a simple cycle of length ℓ=2x+u−s+c+c′=2x+(a′−a)+2c. Here m≥8r and t≤r, and the resulting inequalities ℓ≤32m and 3ℓ−2t≥64m certify the dyadic lift 64m. Each of m=P/64,P/1024,P/16384 is dyadic. After all three bin removals the retained arc has P/16384=8r vertices and no active starts.

Suppose instead D≥2t. Every proper ear, of any length, has both daughter lengths in [A,B], A=P/2+1: if one were ≤P/2, its sum with the other would be at most (P+2t−1)/3+(2P+2t−1)/3, below L+2c. Put Z=min(3D,P−3D+4t). If there is at least one active start, Z≥0. For every proper ear of length at most j and span s, its two daughter bounds give |3(2s−L)|≤Z+6j. Let x range over the 8r consecutive integers beginning with ⌈(3B+3+Z+6r)/6⌉. Throughout this range

```
3B+3+Z+6r ≤ 6x ≤ 3L−3−Z−12r,
Z+6r < 3x,         2r < x < L−2r.
```

The range fits by substituting P=131072r, 0≤t≤r and the definition of Z; the integer inequalities are kernel-checked. If two active starts had separation x in this interval, their two chosen spans again give the strict alternating order 0<x<s<x+u<L. Shared interiors would produce a proper ear of length at most 2r−2 and span x, impossible since 3(L−2x)>Z+12r. The two-ear cycle ℓ=2x+u−s+c+c′ satisfies B<ℓ<L by the displayed inequalities. For ℓ≤P the cycle has a robust dyadic lift of length 2P; for ℓ>P it contradicts the choice of L. From one active start this yields an arc of 8r consecutive inactive vertices; if there is no active start the same conclusion is immediate.

Select a vertex at circular distance at least r from the complement of the inactive arc and a cycle vertex outside the arc. Any simple path of length <r between them has successive contacts with C. Before the first exit from the arc, an excursion off C is not a proper ear, since its start is inactive and its length is <r. The circular distance between its endpoints is then at most its length. A cycle edge has the same property. Summing circular distances contradicts the distance at least r to the arc complement. Thus d≥r, giving h<2P=262144r≤262144d.

`2026-11-28_MixedDiameter.lean` kernel-checks the five bin, interval and contact calculations under Lean 4.33.1. Its replay log is `2026-11-28_mixed_diameter_check.txt`. The graph-level arc and path arguments are given above.
