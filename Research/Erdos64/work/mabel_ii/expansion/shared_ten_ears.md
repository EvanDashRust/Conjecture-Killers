# Ten selected starts give a seven-tenths cycle bound

1 January 2027 UTC. This is a computer-assisted strengthening of [the circular savings estimate](shared_circular_gap.md). It uses the inactive-site bound and a finite system of **linear inequalities over the reals**. The separate [strict two-thirds result](shared_circular_strict.md) has a written geometric proof and does not require the infeasibility calculation here.

## 1. Result

Let G be finite, simple, dyadic-free and 2-connected on \(n\le2N\) sites with z sites below degree three and the one-defect tests available strictly below N. Let m be its circumference. Assume integers \(0\le W<H\le m\) such that no cycle has length strictly between \(m-H\) and \(m-W\). Under the [finite site-deficit input](../../astra63/site_deficit.md) and the check of §3,
\[
                      \boxed{H<3m/10+10240(W+z+1).}              \tag{1}
\]
Thus at consecutive distinct cycle lengths \(a<b\),
\[
                         a>7m/10-10240(m-b+z+1).
\]
In particular a growing 2-connected ordinary or one-defect minimum with at most one low site has a second distinct cycle length, and it is at least \(7m/10-O(1)\). For the existence at large m one may take \(W=0,\ H=m\) if no such price existed. For a cutvertex in an ordinary minimum, the same test is available separately inside each true lobe. The coefficient is deliberately loose, except for the leading \(7/10\). This is a gap bound, with no assertion of an interval containing a dyadic.

## 2. Ten actual ears, with possible coincidences of their far ends

Suppose (1) fails. Set \(E=W+z+1\), \(D=1024E\) and take a longest cycle S. Thus
\[
                       H\ge3m/10+10D,\qquad W\le D .
\]
In particular \(m>15W+12+6z,\ H\ge4(W+1)\), and \(N\ge4\). Define a crossing ear by \(\rho(x,y)-r\ge H\) as in [the circular proof](shared_circular_gap.md#1-setting), where r is its true price and \(\rho\) is the shorter S span. This includes crossing chords. At most \(50E\) S sites have no such incidence. Indeed pay the \(20W+5z\) from the circular cover, \(4(W+4)\) from excessive-order components, \(16(W+1)\) from the passive windows, and z for the original losses. Here sixteen windows suffice since \(H>3m/10\). Each particular component off S has at most \(2W+8\le 8E\) contacts in total, by taking four windows in the [contact estimate](shared_circular_gap.md#3-the-exceptional-orders-and-the-circular-cover). Existence of an active site gives \(2H\le m\), hence \(m\ge50 D\).

For \(i=0,\ldots,9\), in the closed interval \([im/10,im/10+D]\) of S coordinates choose eleven candidate starts and a crossing ear at each. Make all starts different. Require all off-cycle components used by the candidates with nonempty open ears to be different. Indeed take the 110 choices successively, omitting the inactive sites, all contacts of at most 109 previously used components, and the at most ten already chosen starts in this interval. This loses at most \(50E+109(8E)+10<D\) sites in a window of at least D sites. An incident chord needs no component.

Independently select one candidate uniformly from each list. Conditional on the choice in list i, its endpoint can coincide with a selected start in another list with probability at most \(1/11\), because **all** candidate starts are distinct. Its own endpoint is different by the true span test. The union bound \(10/11<1\) gives a choice with no endpoint of any selected ear equal to any selected start. There is no claim that the ten far endpoints are distinct from one another. Each selected open ear is disjoint from all the others and from S.

## 3. The exact real calculation

Use units of D. Write \(M=m/D,\ h=3M/10+10,\ x_i\) for the selected starts, \(y_i\) for the respective ends, and \(p_i\) for their prices in these units. We use just
\[
 \begin{gathered}
 M\ge50,\quad iM/10\le x_i\le iM/10+1,\quad
 0\le y_i<M,\quad p_i\ge0,\quad y_i\ne x_j\quad\text{for every }i,j,\\
          h+p_i\le (y_i-x_i)\bmod M\le M-h-p_i .
 \end{gathered}
\]
The modular expression here uses one of the two linear forms \(y_i-x_i,\ M+y_i-x_i\) according to the order. No integer rounding is imposed on any variable.

The [list of orders](shared_ten_orders.json) specifies 306 conditional rows. Numbers 0 to 9 denote the \(x_i\), and 10 to 19 the \(y_i\). A row lists the four or six endpoints of two or three selected ears, followed by one parity. Its condition is that these entries occur in the **strictly increasing** order specified. A coincidence in a row makes its condition false. Use all its ears, and the circular rail arc from each entry of the given index parity to the next entry. Indices start at zero, and a last-to-first arc uses the full wrap. The verifier checks that for each row the resulting graph on the listed endpoints is connected and 2-regular with no repeated edge. Its abstract rail arcs have disjoint interiors and contain no other listed endpoints. Consequently this is one genuine simple physical cycle whenever the condition holds. Passing an unlisted endpoint on S imposes no restriction. No other arm of that endpoint is being used. A chord cannot duplicate a rail edge in a validated row.

For that real cycle length l in the normalized units impose
\[
                        l\le M-h\quad\text{or}\quad M-1\le l\le M.
\]
Indeed the real saving is either at least \(H/D\ge h\) or between zero and \(W/D\le1\). The implication is made separately for each checked row. No price required by another row has to be installed on the same cycle.

Run the [verifier](shared_ten_verify.py) with Python, NetworkX and Z3. It uses just the checked JSON rows, physical connectivity and direct sums of retained arcs and prices. The [receipt](shared_ten_verify.txt) reports 72 two-ear and 234 three-ear rows, and infeasibility of the rational linear system. The initial system without the cycle rows is checked feasible. Thus the assumed gap is impossible.

For independent regeneration [the search](shared_ten_search.py) starts with a different encoding by absolute endpoint difference, prices the **omitted** arcs minus ear prices, checks connectedness after contracting the ears and adds violated orders from each provisional rational model. It is unnecessary to enumerate all orders. Any subset of valid rows proving infeasibility suffices. The list can depend on the solver version, so use the verifier directly to check the stored rows. The receipt is a solver check, not a formal proof object validated by an independent theorem prover.
