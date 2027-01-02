# Rotating the shortest of eighteen selected ears

2 January 2027 UTC. This gives a further computer-assisted improvement to [the fourteen-start bound](shared_fourteen_ears.md). Rotation is performed **after** the disjoint supports have been fixed, by a fraction of the circumference. It does not select extra arms or force a grid position to be a graph vertex.

## 1. Result

In a simple dyadic-free 2-connected graph of order at most \(2N\), with z sites below degree three, let m be the circumference. Use the strict one-defect comparison below N and the finite site-deficit input of [circular savings](shared_circular_gap.md). Let \(0\le W<H\le m\) be integers with no simple cycle of length in \((m-H,m-W)\). Under the verification in §2,
\[
               \boxed{\qquad H < (5/18)m+4200W+72z+15300.\qquad}   \tag{1}
\]
Thus for consecutive cycle lengths \(a<b\),
\[
                        a>(13/18)m-4200(m-b)-72z-15300 .
\]
At \(b=m\) the leading ratio is about 0.722. A second length exists once \(13m/18>72z+15300\), by testing \(H=m,W=0\) if it does not. The smaller certificates can still be useful at larger W. This is a tail estimate for actual cycles. It does not apply to a list of arbitrary terminal lengths.

Argue as in [the fourteen-window selection](shared_fourteen_ears.md#1-statement-and-selection) with
\[
            D=350W+6z+1275,\qquad H\ge 5m/18+12D .
\]
Then \(H>m/4,\ H\ge4(W+1),\ m>15W+12+6z,\ N\ge4\). There are at most \(40W+6z+32\) inactive sites on a longest cycle. Every other site has a chord or proper ear whose true price is at least H **below both** arc lengths. In particular \(2H\le m\), so \(m/D\ge54\).

Use 18 disjoint start windows \([im/18,im/18+D]\). Each has at least \(310W+1243\) active sites. Fix a crossing ear at each such site, permitting chords. Choose independently one uniform active start per window. Every off-cycle component has at most \(2W+8\) contacts by the [four-interval estimate](shared_circular_gap.md#3-the-exceptional-orders-and-the-circular-cover). The probability of two chosen ears in the same off-cycle component or a far endpoint at any chosen start is at most
\[
                   \frac{153(2W+8)+18}{310W+1243}<1 .
\]
For the first term use all unordered pairs of windows. For the second term condition on one chosen ear, whose other end belongs to at most one other window. Fix a choice without these coincidences. The far ends can still coincide with one another.

## 2. Rotation and the finite test

Use units D, \(M=m/D\), \(h=5M/18+12\). Write \(x_i,y_i,p_i\) for the start, far end and actual price of each chosen ear. Rotate by a multiple of \(M/18\) so that a chosen ear of **least shorter circular span** has index zero. If its shorter arc runs backwards, reflect every coordinate t by \(t\mapsto(1-t)\bmod M\) and reorder the indices. This sends \(iM/18+\theta\) with \(0\le\theta\le1\) to \((-i\bmod18)M/18+(1-\theta)\). It leaves the index zero start inside \([0,1]\) and turns its shorter arc forward. There is no wrap around 0 on that arc since its length is at most \(M/2\). These operations preserve every physical disjointness and price property above.

Put \(D_i=(y_i-x_i)\bmod M\) using representatives in \([0,M)\). The actual data satisfy
\[
 \begin{gathered}
           M\ge50,\quad x_i\in[iM/18,iM/18+1],\quad
          0\le y_i<M,\quad x_i\ne y_j,\quad p_i\ge0,\\
           h+p_i\le D_i\le M-h-p_i,\qquad
          h\le y_0-x_0\le\min(D_i,M-D_i)
 \end{gathered}
\]
for all relevant indices. For a strict order on two or three selected endpoint pairs keep the specified alternating rail arcs and all those ears, as in [the initial certificate](shared_ten_ears.md#3-the-exact-real-calculation). Only rows giving one connected 2-regular graph, with different endpoint vertices and no duplicate edge, are used. The corresponding true simple cycle of length l then satisfies
\[
                         l\le M-h\quad\text{or}\quad M-1\le l\le M .
\]
The implication is vacuous on coincident endpoints. Every used ear is taken whole. Unused endpoints on an arc do not cause another visit.

The [stored list](shared_eighteen_candidate.json) uses indices 0 through 17 for the increasing starts and 18 through 35 for the respective ends. Its parity field selects consecutive pairs starting at that parity of the listed endpoints, with the last entry paired to the first when required. [The verifier](shared_eighteen_verify.py), run with Python, NetworkX and Z3, checks the listed topologies, sums the actual **retained** arcs and true ear prices, and finds the rational linear system infeasible. The [receipt](shared_eighteen_verify.txt) records 1,224 two-ear rows and 390 three-ear rows. The initial constraints before these implications are satisfiable. This proves (1) under the solver check.

[The generator](shared_eighteen_search.py) uses only the opposite pricing convention, summing omitted arcs and subtracting the prices. It initially inserts the four possible alternating orders of each pair with both parity choices. It then adds orders violated by successive provisional models. The verifier does not rely on this enumeration being exhaustive. Its result is a computer-assisted check of the listed implications, without an independently formalized proof of the solver.
