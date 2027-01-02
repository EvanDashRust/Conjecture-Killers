# A positive density of bounded changes on one rail opposite a shortest path

2 January 2027 UTC. The positions on the shortest path can be in any order, including equality. The only metric comparison is that actual paths between two of those sites cost at least their separation. This is used in [the mixed-chain calculation](shared_leviathan_dense.md).

## 1. Arithmetic and its physical meaning

Fix a positive integer B. Take a sequence of actual rail positions \(x_i\), strictly increasing different integers in \([0,m]\), and integer coordinates \(y_i\) along another path, with **no** order assumption on the y's. There are k records. Take one integer \(0<\mu\le B\) and a nontrivial set \(A\subseteq\{0,\ldots,B\}\) containing zero with gcd g. Suppose all x's agree modulo g and all y's agree modulo g, and arbitrarily large powers of two are congruent to \(\mu\bmod g\). Suppose
\[
                    |y_j-y_i|\le x_j-x_i+\mu \quad (i<j).
\]
If \(k\ge\epsilon m\) at fixed \(\epsilon>0\), then for all sufficiently large m some pair \(i<j\) gives an attainable power at least four in
\[
                 \boxed{x_j-x_i+\mu+|y_j-y_i|+(j-i-1)A.}        \tag{1}
\]
The last term means a sum of \(j-i-1\) independent copies, empty for consecutive records. The threshold depends only on B and \(\epsilon\).

The physical use has disjoint successive portions of a true block chain, away from a shortest path Q. Call the portions packets. Each one has a reference passage through a station with an arm to a Q position of coordinate \(y_i\). The arm avoids its reference after leaving its station and visits Q only at its last site. Arm interiors between different packets are disjoint. Let a common price p be available at each station, a common reference length l, and a common within-packet entrance distance u to its station. For a whole packet suppose a through menu \(b+A\) is available, containing the reference cost l and minimum b. Fix all other costs along the chain.

Measure \(x_i\) at each packet's **entrance**, using b at all these packets. At \(i<j\) use the first reference from its station onward and the last up to its station. With the two arms and no Q portion yet, the sum of the two flank prices and arm prices less the nominal b at the first position is
\[
                       \mu=2p+(l-u)+u-b=2p+l-b .
\]
Every intervening packet can change independently by its A menu. This is a true simple path between Q sites, or already a simple cycle when they coincide. The metric comparison follows by minimizing the intermediate terms when the Q sites differ. Restoring the Q interval gives (1) as a **single simple cycle** for every selection. No variable packet is entered twice, and the station arms are used only at the two end packets.

For \(g=1\) the congruence is automatic. For any g it suffices that p be a power and that the highest power of two dividing g divide \(2p\), because \(g\mid l-b\). Indeed multiplication by a sufficiently large fixed power of two acts identically modulo the odd part of g and both numbers are zero modulo its power-of-two part. Thus infinitely many powers congruent to \(2p\bmod g\) exist, at bounded multiplicative spacing for fixed B. Bounded packet parameters allow a positive-density sublist with all these data fixed, including the two coordinate residues. Freeze discarded packets at their original baseline b prices before using the sublist.

## 2. A long interval without a large jump

Suppose a denial sequence has \(k\ge\epsilon m\). There are consecutive groups of N records on a subsequence, \(N\to\infty\), with
\[
           x_{\rm last}-x_{\rm first}\le C_\epsilon N,\qquad
               \max_{\rm consecutive}(x_{j+1}-x_j)=o(N).        \tag{2}
\]
Indeed take the dyadic N in \([k^{1/4},k^{1/2}]\). For any fixed \(\xi>0\),
\[
 \sum_N N\#\{j:x_{j+1}-x_j>\xi N\}
                                   \le 2m/\xi ,
\]
charging the geometric series to each gap individually. Choose \(\xi\to0\) slowly, for example \(1/\sqrt{\ln k}\). For some N the number of long gaps is \(o(k/N)\). Partition into groups of N consecutive records. All but \(o(k/N)\) complete groups have no long gap, and at most half have span above \(4N/\epsilon\) since their spans are disjoint on the original axis. This proves (2).

## 3. Crossing a power in its residue

For any fixed nontrivial A as above write \(H=\max A\). For t copies, every multiple of g in
\[
                       [C,\ tH-C]
\]
belongs to \(tA\), with C depending only on B. Indeed divide by g and consider residues modulo \(H/g\). Their nonnegative sums form the entire cyclic group, since every inverse is a nonnegative sum too. Each residue has a representative using at most \(H/g\) terms by taking a shortest representation and deleting loops. For a sufficiently large target append copies of \(H/g\) and pad to t terms with zeros. For example \(C=2B^2\) suffices including the term budget.

In the group of (2), there is an i among the first \(\lfloor N/4\rfloor\) records for which
\[
                    x_j-x_i\le 10 C_\epsilon(j-i)
                         \quad\text{at every later j in this group}.
\]
Otherwise start at its first record and jump to a violating later one until past this quarter. The accumulated displacement exceeds \(10 C_\epsilon\lfloor N/4\rfloor\), impossible.

Take the largest power D at most \(N/4\) in the required class. Then \(D\ge c_B N\) for all sufficiently large N by eventual periodicity of powers modulo g. Consider
\[
           f(j)= x_j-x_i+\mu+|y_j-y_i|+(j-i)/2 .
\]
It starts at \(\mu\) and ends above \(N/4\). Its step magnitudes are at most twice the maximum gap plus \(\mu+1\), which is \(o(N)\). At the first \(j>i\) with \(f(j)\ge D\) the overshoot is \(o(N)\). Also \(j-i\gtrsim_{B,\epsilon} N\) by the displayed slope bound and the metric comparison. The residual
\[
                   D-(x_j-x_i+\mu+|y_j-y_i|)
                              =(j-i)/2-o(N)
\]
is a multiple of g and lies in \([C,(j-i-1)H-C]\). This gives (1) and contradicts the denials. No positive lower bound on consecutive spacings of the exterior contacts, or even distinctness of those contacts, is required.

[Checks](shared_dense_check.py) and [receipt](shared_dense_check.txt) include a finite enumeration of the residue calculations, crossing examples with changing direction on the shortest path and actual packet lifts.
