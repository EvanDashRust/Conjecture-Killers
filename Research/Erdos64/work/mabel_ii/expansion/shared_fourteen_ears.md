# A five-sevenths lower bound on the next cycle length

1 January 2027 UTC. This strengthens [the ten-ear result](shared_ten_ears.md) by locating fourteen starts jointly and testing a larger list of permitted topologies. The geometric input remains the [circular savings estimate](shared_circular_gap.md). There is no hypothesis on order or overlap between labels at unselected ends of ears.

## 1. Statement and selection

Let G be simple, dyadic-free, 2-connected and of order at most \(2N\), with z actual sites of degree below three. Use the strict one-defect comparison through orders below N, the finite site-deficit theorem and the computer-assisted verification in §2. Let S be a longest cycle of length m. Suppose integers \(0\le W<H\le m\) satisfy
\[
                      (m-H,m-W)\ \text{contains no cycle length}.
\]
Then
\[
            \boxed{\quad H< 2m/7+3072W+768z+9600 .\quad}         \tag{1}
\]
In particular if \(a<b\) are **any** consecutive attained lengths of simple cycles, \(a>5m/7-3072(m-b)-768z-9600\). At the largest price take \(b=m\). A second distinct length exists if \(5m/7>768z+9600\), by applying (1) with \(H=m,W=0\) if it did not. The bound at \(z=0\) applies to an ordinary 2-connected minimum. For a true one-defect lobe one may use \(z\le1\). This controls the next attained length and does not imply the presence of an intervening power of two.

Suppose instead \(H\ge 2m/7+12D\), with \(D=256W+64z+800\). We have \(H>m/4\), \(H\ge4(W+1)\), \(m>15W+12+6z\), and \(N\ge4\). As in [the circular proof §§2–4](shared_circular_gap.md#2-one-noncrossing-component-including-the-complementary-arc), at most
\[
            20W+5z+4(W+4)+16(W+1)+z=40W+6z+32
\]
sites of S are inactive. Every other site has a crossing chord or proper ear, of true price p, whose shorter S span is at least \(H+p\). Thus \(H\le m/2\), giving \(m\ge56D\). The contacts of any particular off-cycle component number at most \(2W+8\), using four windows of span at most \(m/4<H\).

Form the fourteen disjoint windows \([im/14,im/14+D]\), \(i=0,\ldots,13\). There are at least \(L=216W+58z+768\) active sites in each. Fix any one crossing ear at each such site, allowing a chord. Take independent uniform active starts, one per window. The probability that some two selected ears with nonempty open interiors use the same component is at most \(91(2W+8)/L\), by conditioning on one of each pair. The probability that any selected far endpoint equals any selected start is at most \(14/L\). Indeed the far endpoint of a chosen start is in at most one other window. Their sum is less than one. Consequently we can fix fourteen ears whose interiors are disjoint off S, with all starts avoiding all far endpoints. The far endpoints may coincide with each other.

## 2. Verification and guard

Use price units D, \(M=m/D,\ h=2M/7+12\). For the selected starts, far endpoints and prices in those units we have
\[
 \begin{gathered}
 M\ge50,\quad iM/14\le x_i\le iM/14+1,\quad 0\le y_i<M,\quad
               x_i\ne y_j\quad(0\le i,j<14),\\
 p_i\ge0,\qquad h+p_i\le (y_i-x_i)\bmod M\le M-h-p_i .
 \end{gathered}
\]
The [order list](shared_fourteen_candidate.json) has 939 implications of the type [specified for ten starts](shared_ten_ears.md#3-the-exact-real-calculation), now with indices \(0,\ldots,13\) for starts and \(14,\ldots,27\) for their respective far endpoints. Each row uses a **strict** order on the endpoints of two or three ears. If the order holds, the listed parity of alternating S arcs together with the ears forms one connected cycle on the listed endpoints. All listed endpoints differ, the open rail arcs are disjoint, and the open ears are private. The cycle length l must satisfy
\[
                         l\le M-h\quad\text{or}\quad
                                 M-1\le l\le M.
\]
This weakening uses \(H/D\ge h,\ W/D\le1\). An unlisted end met along a rail arc contributes no extra incidence, since its ear is unused. No conclusion uses the missing strict-order rows when some far endpoints coincide.

Run [the verifier](shared_fourteen_verify.py) in Python with NetworkX and Z3. It validates each topology, sums the retained rail arcs and actual ear prices, checks the initial constraints satisfiable and obtains **unsat** in quantifier-free rational linear real arithmetic after adding the valid rows. See [the receipt](shared_fourteen_verify.txt), with 157 two-ear and 782 three-ear rows. This is a solver-based calculation. It is not a proof object checked by an independent proof assistant.

[The generator](shared_fourteen_search.py) uses contracted-ear connectivity and the savings from omitted arcs, and can be run separately if a new list is wanted. The exact list need not be canonical. Any validated finite subset giving infeasibility is sufficient. The ten-ear file is a smaller and faster separate check with a weaker ratio.
