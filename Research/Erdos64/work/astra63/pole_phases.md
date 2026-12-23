# Matching phases across several physical poles

Use finite simple dyadic-cycle-free graphs of order strictly below the one-defect minimum N. Every actual full pole is connected, with two specified *bivalent* terminals and all other degrees at least three. We can take it with bridges. All comparison graphs below have order below N by omitting other disjoint poles, as detailed where used.

### Two poles in one comparison

Let X,Y be disjoint full poles, each of terminal distance at least 3, and put A and B for their two terminal length sets translated by +2 each. This convention counts one actual attachment edge at each end. Whenever the two poles together with seven fresh vertices have order below N,
\[
        (A+B+T)\cap\mathcal D\ne\varnothing
        \quad\text{for each}\quad
        T=\{-1\},\{0,1\},\{2,3,4,5\}.
\]
Here and below the intersection is separately required for each displayed set, and \(\mathcal D=\{4,8,16,\ldots\}\).

Add a cross-edge between one terminal of X and one of Y. Link the other two terminals via a two-edge path, or by edges to distinct corners of a fresh triangle, or by edges to a pair of bivalents at distance three in mask 439472 of spare.md. The latter graph has seven vertices, all degrees at least three apart from its three bivalents. Its chosen turn has length set contained in [3,6], and it is dyadic-free. Explicitly, its edges are 05,06,13,16,24,25,34,36,45. The bivalents are 0,1,2, the cycle lengths are 3,5,6,7, and the 1,2 paths have lengths 3,4,5,6 by listing simple paths. There is now just one possible bivalent. Every dyadic cycle must cross both poles, since the pieces are dyadic-free and the two joins are the only route around them. The added prices before subtracting four are respectively 3, {4,5}, and a subset of [6,9]. This proves the assertion.

Also, -2,-3,-4 are each available as singleton shifts by using two direct joins and changing zero, one or both to vertex identifications. At the stated distances the graphs remain simple with the required degrees. For a single pole in the +2 convention we use the ordinary comparisons giving shifts \(0,\{1,2\}\). Identify its terminals after surrounding them with two edges to a new common bivalent (equivalently just add a path of length two), or add a path through a fresh triangle with one attachment edge at each of its distinct corners. These comparisons use at most three new vertices.

### Freeze across a general parallel split

For any split of binary_poles.md, denote the length sets of its two child poles translated by +2 by A,B. Let L,R be the sets of prices between the two attachment sites in the left and right side pieces (the single value zero at coincidence). Every length in A+B+L+R gives a simple cycle. Moreover each of
\[
              A+L,\quad B+L,\quad A+R,\quad B+R
\]
contains a dyadic. To see this join **both** terminals of the chosen child to the two attachment sites in the chosen side by edges, even if one join was not originally present. The new side incidences have the original multiplicities, all child degrees are restored to at least three, and just the old side terminal can be bivalent. Simplicity holds even at coincident attachment sites. Both parts by themselves are dyadic-free. This forces the claimed physical sums, without asserting these comparisons are individually cycles in the original graph.

Consequently, if the four displayed families together lie in an interval containing just two powers, each of the four comparisons has a unique power. Opposite entries have different powers. In particular if the split width is bounded, the parent distance d tends to infinity and its maximum is \(2d+E\) with E bounded and nonnegative, then \(d=P+O(E+H)\) for a dyadic P, H the width. Indeed the four sets lie in \([d-H,2d+E+2H]\), of ratio below four eventually, and therefore include two different powers P and 2P. Here a path between two contacts has length at most the sum of their maximum lengths from the side terminal. Approach the path from the terminal to the first hit and follow either portion separately. The same proof applies for \(E=o(d)\).

### Two paired transits with both outer triangles

Consider the following actual region in a full pole X. At s there is the triangle on s,a,b and at t the triangle on t,c,d. A pair x,y between them carries an edge. The only other parts are four private disjoint full poles, joined by two edges each between a,x and b,y on the left and x,c and y,d on the right. Write A,B,C,D for the four translated length sets in this order. Pole interiors here include both of their own terminal vertices, distinct from all eight named positions. We assume their terminal distances are at least three and their orders suffice for the two-pole comparisons above (it suffices that the two unused poles plus the eight named vertices supply seven vertices).

1. The left pair closes at either offset 2,3 and similarly the right. All four close at any offset 2,3,4. These cycles use the two inter-site routes on either outer triangle, and for a single pair the central edge. The four-pole cycle uses x,y once each, and omits their edge.
2. Every terminal path uses one pole on each side. The offset available with their translated prices is 2,3,4 if they share a central site, and 3,4,5 otherwise. These are simultaneous simple choices. Indeed neither side triangle permits a second trip back after entry from its initial terminal, and the only transition between opposite central sites using no additional pole is the unit edge.

Suppose first that the extrema of A,B are \(m,2m+1\) and those of C,D are \(n,2n+1\), with m,n at least 8. We show this graph is impossible.

Let P be the first dyadic strictly above m. If m=P−1 use both minima and the available offset two. Otherwise \(m\le P-2\), and every shifted test at \(+1,+2\) on A and B supplies \(P-1\) or \(P-2\) since \(m+1>P/2\) and \(2m+3<2P\). Any combination closes at 2P unless both offer just \(P-2\). If \(m>P/2\), the shift-zero test then gives P, closing with the other \(P-2\). Hence m itself is a dyadic, each of A,B offers \(2m-2\), and the same holds on the right at n.

If \(m>n\), then \(m\ge2n\). Each sum of an A price and C price, or B and D, with one of the shifts between −1 and 5 is strictly between m and \(4m\). Indeed the lower bound is \(m+n-1>m\) and the upper is \(2(m+n)+7\le3m+7<4m\). In the comparison of A and C take a witness at shift j in [2,5] giving \(2m\). If \(j\le3\) take the B,D witness at shift zero or one. If \(j\ge4\) take the B,D witness at shift −1. The sum of shifts is 2,3 or 4. Thus a physical four-pole cycle has length \(4m\). Reflect when \(m<n\).

If \(m=n\), the terminal extrema of X are \(2m+2,4m+7\). Identify s,t, with no terminal edge or common neighbor. The resulting graph has all degrees at least three and smaller order, so the forced dyadic opens to a terminal path in X of length \(4m\). It uses one left and one right pole with offset j in [2,5]. If j is four or five, take the two unused poles at their maxima \(2m+1\) each, and close all four with offset \(j-2\). If j is two or three, take one unused maximum and one \(2m-2\) price, and close with offset \(j+1\). Both cases give a physical \(8m\) cycle, impossible.

### Deriving these extrema at additive slack three

Assume only \(b(X)=2d(X)+3\) and the decomposition of the previous paragraph. For each pole with minimum translated price m_i the maximum M_i satisfies \(M_i\ge2m_i+1\) by full_third.md. The two terminal paths through opposite central sites give
\[
       2b(X)\ \ge\ 10+\sum_i M_i
                      \ \ge\ 14+2\sum_i m_i.
\]
The two routes changing no central site give \(2d(X)\le4+\sum_i m_i\). Hence equality holds throughout. Thus every \(M_i=2m_i+1\), and both cross sums of the minima agree while both straight sums agree. The left minima therefore coincide and similarly the right. The order-seven test is available, and \(m_i\ge8\) follows from \(M_i-m_i\ge9\) by the physical private spread (or from spare.md on the trimmed ordinary child, giving \(M_i\ge16\)). This proves impossibility for the actual additive-three case.

For a slope \(\lambda=2+\rho\) with positive small \(\rho\), if every child instead has \(b_i-\lambda d_i\ge C\) then the same two comparisons give
\[
                   b(X)-\lambda d(X)\ \ge\ 2C-3-6\rho .
\]
Thus \(C>3+6\rho\) would exclude this decomposition for a graph at excess at most C. A preliminary exclusion of large additive-three poles could permit a constant C just above three by integrality. No such exclusion for arbitrary structures is assumed here.
