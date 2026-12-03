# Three simultaneous rim links bound actual terminal-path spread

Let P be a simple s–t path of length L and Z a disjoint simple cycle
of length h in a finite simple graph H. Write d,b for the extreme
simple s–t path lengths. Suppose three distinct sites of Z link to
three distinct sites on P by mutually vertex-disjoint paths, of
lengths l_i, whose interiors avoid P and Z. For each pair i,j let
delta_ij be their shorter cyclic distance in Z. Let c index the
middle of the three feet in their linear order along P. Then

    2b − d ≥ L + 2l_c + 2h − sum_(i<j) delta_ij.              (1)

For either cyclic arc between sites i,j, replace the P interval
between their feet by the two links and that arc. This is a simple
terminal path, even if one foot is a terminal. Take the two long-arc
lengths for the pairs containing c and subtract the short-arc length
for the opposite pair. The two P distances from the extreme feet to
the median sum to their mutual P distance, so cancel exactly. The
result is the right hand side of (1). Each positive length is at most
b and the subtracted length is at least d. The three *witness paths*
in this inequality may differ; no disjointness amongst them is needed.

The three shorter cyclic distances sum to at most h (bound each by
the cyclic gap between consecutive sites avoiding the third site).
For any globally longest P this gives b−d ≥ h+2l_c. In particular,
if F=H+st is simple and 3-connected, s,t nonadjacent in H, every
cycle disjoint from a longest P has length at most b−d−2. Vertex
Menger supplies three links since both sets have size at least three;
truncation at ends excludes the artificial edge which is internal
to P's vertex set. No induced or connected-complement hypothesis
is needed here. In a narrow pole with b≤2d, deleting a longest
P consequently leaves a graph of circumference at most d−2.

For three consecutive rim sites and h≥4 the distance sum is four.
Consequently

    b−d ≥ h−2 + l_c + ceil((L−d)/2).                         (2)

If Z is induced, every rim vertex has degree at least three,
K=H−Z is 2-connected, and consecutive sites have distinct choices
of outside neighbors, then some consecutive triple links into *any*
s–t path in K when F is 3-connected as above. In fact adjacent rim
sites have an independent pair of links: take distinct first neighbors
in K, then apply set Menger in K to them and P, allowing zero-length
links for neighbors on P. Use the matroid of disjoint links from a
subset of Z into P (split the rim sources from the interior, disallow
transit through any rim site). Its rank is at least three by Menger
in F. If every consecutive triple were dependent, each consecutive
pair would span the next site. Induction round the rim would give
rank at most two. Thus (2) applies to a path of maximum length L
in K. Distinct first neighbors are automatic if H is triangle-free.
More generally one can replace all the conditions on K and first
neighbors by independence of every consecutive pair and rank at
least three. The identical estimate holds for two marked rails
when the other rail and both closing edges can be fixed and all
three links and Z avoid them: add their fixed contribution to
L,d,b, using the extremes over the allowed physical totals.

For a square-free calibration at the small orders tested in
peripheral_spread.py the Petersen edge deletion has d=4, b=8 and
a peripheral pentagon. Thus b−d=h−1 there. This example has
physical octagons. Formula (1) is a spread bound, not a prescribed
shortening of a near-power or an assertion that the interval is full.
