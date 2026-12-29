# A finite label reduction for an abstract weak-interval graph

29 December 2026 UTC. Written proof. This is an existence test on a fixed finite simple graph. It does not preserve the menus of a physical slot.

On any edge allow a bare unit or an independent interval \([l_e,2l_e+1]\) with \(l_e\) a positive integer. A labeling is legal if every independent sum on every simple cycle misses the powers \(4,8,\ldots\). Suppose an \(n\)-vertex graph, \(n\ge3\), admits a legal labeling. Then it admits such a labeling with
\[
                \boxed{\max_e(l_e-1)\le(16n^3)^{n-1}.}
\]
Use \(l_e=1\) for a bare unit. No graph-degree assumption, one-defect comparison, circumferential parameter, or positional bound on the original labels enters.

## Normalization and a cycle identity

Minimize the number of active edges, then the sum of the extras \(x_e=l_e-1\). All active extras are positive, since \([1,3]\) can be reduced to the bare choice. Active edges form a forest, because a cycle of only active edges would offer a full interval of upper end at least twice its lower. A bridge cannot be active. Two active edges cannot occur on exactly the same collection of cycles. Indeed one can replace one of them by a bare unit and transfer its extra to the other. On every affected cycle the lower price stays unchanged and the upper price decreases by two.

For each cycle \(C\) let \(P_C\) be the power immediately below its lower price, allowing two. If \(k\) edges and \(a\) active edges occur, put \(x(C)=\sum_{e\in C}x_e\). The interval is \([k+x(C),k+2x(C)+2a]\). Thus
\[
 P_C=x(C)+h_C,\qquad
        \lfloor k/2\rfloor+1+a\le h_C\le k-1.                     \tag{1}
\]
Fix an active edge \(e=uv\). In \(G-e\) put capacity one on active edges and two on bare edges. Every \(u,v\) cut has capacity at least two. A zero cut would make \(e\) a bridge. A cut of capacity one would consist of a single active edge \(f\), so every cycle of \(G\) would contain either both or neither of \(e,f\), already excluded. By integral flow there are two simple \(u,v\) paths sharing only bare edges. They may share vertices, and they need not be used as simultaneous paths in any physical graph.

Closing the two paths by \(e\) gives cycles \(C_1,C_2\). Their symmetric difference has even degrees. Decompose its edges into disjoint simple cycles \(Q_1,\ldots,Q_j\) with \(j\le 2(n-1)/3\). This includes the empty difference. Since the only common active edge is \(e\),
\[
                  2x_e=x(C_1)+x(C_2)-\sum_i x(Q_i).              \tag{2}
\]
Fix one such identity per active edge.

## Halving a separated set of powers

Suppose some \(B\ge1\) splits the extras so that each is at most \(B\) or greater than \(16n^3B\), with the latter class nonempty. Call cycles meeting this latter class large. Define \(p(C)=P_C\) on large cycles and zero otherwise. The least nonzero \(p(C)\), denoted \(D\), exists since no active edge is a bridge. It exceeds \(16n^3B\) and divides every \(p(C)\). For **all** cycles,
\[
                        |x(C)-p(C)|\le 2nB
\]
by (1) for a large cycle, and by the sum of its extras otherwise.

Put \(z_e=0\) on bare edges. On each active edge set
\[
             2z_e=p(C_1)+p(C_2)-\sum_i p(Q_i)
\]
from its fixed identity. Each \(z_e\) is a multiple of \(D/2\) and
\[
             |x_e-z_e|\le (n+2)nB\le 2n^2B.
\]
Consequently
\[
   \left|\sum_{e\in C}z_e-p(C)\right|
            \le 2n^3B+2nB<D/2.
\]
The left side is a multiple of \(D/2\), so it vanishes. This divisibility step enforces every original cycle equation simultaneously even though (2) was chosen separately for each edge.

All \(z_e\) are nonnegative, since otherwise a negative multiple of \(D/2\) would be too far from \(x_e\). For \(z_e>0\) we have \(z_e/2\ge D/4>2n^2B\). Replacing \(x_e\) by \(x_e-z_e/2\) therefore keeps every active extra a positive integer. On a large cycle the lower price decreases by \(P_C/2\) and the upper by \(P_C\), preserving strict containment between \(P_C/2\) and \(P_C\). Other cycle sums stay unchanged. Some \(z_e>0\), contradicting the chosen minimum.

Sort the positive extras \(x_1\le\cdots\le x_r\), with \(x_0=1\). There can be no index with \(x_i>16n^3x_{i-1}\). Since \(r\le n-1\) by the forest property, the assertion follows.

## Use at an apex

If short local passage tests have genuinely been replaced by all path tests between distinct armed sites, add one external apex and its arms. The original cycle tests and the tests between arms are exactly the cycle tests in this augmented graph. The same reduction applies there provided no incident price is prescribed. When a prescribed set of edges must stay bare, the above construction leaves it bare. Reducing an active arm to bare is allowed only in the existential bare-or-active model. The argument makes no claim that a change to even one actual edge of an existing physical derivation is valid. It does not cap the number of graph vertices.
