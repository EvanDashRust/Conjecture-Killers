# A long nested ladder between two poles cannot keep a common folded exit

We use the full finite one-defect tests through all finite orders in an asymptotic contradiction, as in [the terminal comparison](terminal_comparison.md). In particular we may use a fixed ordinary dyadic-free two-pole F for closing comparisons whenever existence of one follows from the sequence. Let M tend to infinity and write \(L=\log_2(2M)\). The hypotheses on M below are on **path lengths**, not on the order of the whole network.

## A short arithmetic fact

Suppose there are n independent optional gains. Each can be omitted or taken at an even integer \(q_i\in[D,6D]\), these integers all distinct. When taken it can also be varied in a menu \(B_i\subset[-D,6D]\) containing \(q_i\), whose differences have gcd one or two. Assume \(n\ge D^{.88}\) and \(D\to\infty\). Then the choices give **every even integer** between \(o(nD)\) and \(nD/2\). More precisely the starting threshold may be taken \(O(D^{1.85})\).

Here are details to allow arbitrary holes in each menu. Use a batch of \(\lfloor D^{.85}\rfloor\) indices. In increasing order of their \(q_i\), pair consecutive terms. At least a constant times \(D^{.85}\) pairs have difference at most \(100D^{.15}\) since their differences sum to at most \(6D\). Some fixed even difference \(g\le100D^{.15}\) occurs at least \(cD^{.70}\) times. Choosing exactly one of each of these pairs gives a grid of step g and length at least \(cD^{.70}\). Every starting price used so far is even.

Use a second batch of \(\lfloor D^{.85}\rfloor\). In bins of width \(\lfloor D^{.67}\rfloor\) group these terms by residue modulo g. There are \(O(D^{.48})\) groups. Drop those with fewer than \(D^{.34}\) terms, losing \(O(D^{.82})\) terms. In the others pair lower half to upper half in order, ignoring a median if necessary. This gives differences at least \(D^{.34}/3\) but less than the length of the first grid. They are multiples of g, so selecting exactly one term per pair extends the grid by their sum, at least \(cD^{1.19}\).

Reserve g fresh indices. At each such index use the full menu \(B_i\), keeping it active. Modulo g its differences generate a subgroup containing all even residues. The ordinary sum of these menus covers every even residue. Indeed if adding one more menu fails to increase the number of residues then the previous set is invariant under its differences. Every intermediate sum contains an even residue by the designated \(q_i\)'s. The claimed coverage thus occurs by g additions.

The gains for this last operation are between \(-gD\) and \(6gD\), negligible compared to the grid length. For every even target in the common range of these translates choose the necessary residue. This gives an even interval longer than \(6D\). The entire starting price used is \(O(D^{1.85})\). Each unused index with choices \(0,q_i\) extends such an interval by \(q_i\), yielding the assertion. All sums use actual optional gains, each at most once.

## Physical ladder

Use two disjoint rails with contacts \(x_i\) on the first and \(y_i\) on the second, each strictly increasing in its own direction. A rung consists of a connected interior disjoint from the rails, with edges to both contacts. Different interiors are disjoint. Each rung interior also has edges to one common vertex z off the rails and interiors. In the application z is a single folded label, and we require that the resulting graph, including both rails and all these incidence edges, be dyadic-free. Suppose the following hold.

* Each interior vertex has degree at least three counting just its rung and z. If two of \(x_i,y_i,z\) have a single edge into this rung, their inward ends are distinct. The three incidence sets are nonempty and the graph is simple.
* A rung passage from \(x_i\) to \(y_i\) avoids z. Its maximum price \(b_i\) belongs to \([D,2D)\). Its price differences have gcd one or two. For \(i<j\), with \(l_{ij},r_{ij}\) the distances along the respective rails, require
\[
                     b_i-b_j\ge l_{ij}+r_{ij}.                 \tag{1}
\]
* The prices from a contact to z through its own rung are bounded by \(M+2\), allowing that route to use the other contact. Use \(L^{200}\le D\le M\). Assume the comparison pole F above exists and the full one-defect comparisons are available.

**Claim.** There are fewer than \(D^{.94}\) rungs eventually. More precisely this holds along every growing sequence, including varying rung interiors and no bound on the orders in terms of D.

### A flexible passage along a subladder

Take an interval of consecutive indices, excluding both its end rungs. Give each remaining i the bit of \(b_i\) plus the two contact coordinates modulo two. Keep a largest bit class and pair it consecutively. For each pair \(i<j\) we may independently take the first rail straight, or cross rung i, take the second rail to j and return on rung j. The maximum gain on this pair is
\[
                 q_{ij}=b_i+b_j+r_{ij}-l_{ij}.
\]
It is even by the bit choice and lies between \(2b_j\) and \(2b_i\) by (1). Thus the gains are strictly decreasing between successive pairs. Their menus, when used, have difference gcd one or two by varying the two individual rungs. Every available gain lies in \([-D,5D]\), since \(l_{ij}+r_{ij}\le b_i-b_j<D\) and both passage maxima are below \(2D\). A negative gain is an actual shortening of the path.

If the number n of pairs is at least \(D^{.88}\), the resulting simple paths between the first-rail contacts of the two **excluded** end rungs give every price of the first-rail parity from \(O(D^{1.85})\) to \(nD/2\), by the arithmetic fact and the fixed rail distance at most D. They miss z, the interiors of both end rungs and the two opposite end contacts. The second-rail sections are disjoint and used only between strict interior indices.

### Closing at the same power

Suppose there are \(m\ge D^{.94}\) rungs. Take \(A=\lceil mD/L^2\rceil\). In each rung make a comparison between the first contact and z. Keep the opposite contact also. At any of the three sites having just one incidence, trim its leaf and use the inward end as its socket. At the others use the site itself. The three sockets are distinct by hypothesis, and have degree at least two. Every other vertex has degree at least three. Connect the first and z sockets by \(k=\lceil3A/(1+d_F)\rceil\) disjoint copies of F in series with \(k+1\) single edges, where \(d_F\) is the minimum F price. The unused socket can be the only bivalent. Every dyadic must pass once through the chain and a simple socket passage, by simplicity, separation and the dyadic exclusion on each piece. Restoring the zero, one or two trimmed end edges gives an actual first-contact to z price
\[
                      P_i-t_i,\qquad A\le t_i\le C_F A.
\]
Here \(P_i\) is the forced power, and \(t_i\) is the price of the chain less the restored edges. A trimmed opposite contact need not be visited. For an untrimmed opposite contact a visit is permitted.

There are \(O(L)\) different powers since \(m\le D+1\) by (1) and the upper bound on prices applies. Group by power and the parity of \(t_i\) plus the first-rail coordinate. Two extremes of one group have index gap \(\Omega(m/L)\). Use their arms and the subladder between them. Its n is \(\Omega(m/L)\), exceeding \(D^{.88}\). The needed price \(t_i+t_j\) has the first-rail parity and lies between \(2A\) and \(2C_F A\). These bounds fit the interval just obtained since \(D^{1.85}=o(A)\) and \(A=o(nD)\). The two end arms and the chosen passage now form one simple cycle through z of length **exactly \(2P_i\)**. Every possible meeting at an opposite contact has been excluded. This proves the claim.

In the presence of an actual successful common fold the contradiction is in the folded graph itself. No assertion that the two z arms would hit the same label after unfolding is used. The argument is written and applies under the stated comparisons.
