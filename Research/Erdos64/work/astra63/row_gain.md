# The sum of two gains and a constrained negative turn

Use a finite simple 2-connected dyadic-free X below N, with four distinct designated contacts, all other degrees at least three. For sites p,q write \(g(p,q)=M(p,q)-2d(p,q)\) with the true distance and longest simple length. The unused contacts may occur internally. By [site deficit](site_deficit.md), all these gains are at least minus two.

**Row inequality.** For any three of the four contacts x,y,z,
\[
                               g(x,y)+g(x,z)\ge-1 .             \tag{1}
\]
**When one turn loses exactly one.** Suppose the four sites are \(x,x'\) and \(y,y'\), with cross gains
\[
                 \begin{pmatrix}-1&0\\0&1\end{pmatrix}
\]
in that order. Then both \(xx'\) and \(yy'\) are actual edges. In particular
\[
               |d(x,y')-d(x,y)|,\quad |d(x',y)-d(x,y)|\le1 .    \tag{2}
\]
The estimates have different roles in [the one-active-cut argument](single_cut_coverage.md). The first prevents accumulating too many negative costs at both adjacent choices. The second controls the price change in the tight case. We use [the prescribed turn](prescribed_turn.md) and the same older transport estimates. No charge in this proof is a physical modification.

## A common calculation for two targets

To violate (1) the gains would have to be minus two and zero by [prescribed continuation](prescribed_turn.md) and the lower bound of minus two. In both applications below write \(g(x,y)=b<0,\ g(x,z)=0\), so z and the fourth site \(x'\) are bivalent by the strict deficit at x,y. Neither y nor z is adjacent to x. Indeed any adjacent target with nonpositive gain has no path from x longer than two. By square exclusion there is at most one two-edge path. Every vertex belongs to an x-to-target simple path, impossible with four distinct contacts.

Here is the calculation when both deletions \(X-\{x,y\}\) and \(X-\{x,z\}\) leave a connected graph. The required degree check at a large pruned end will be given at each use.

Prune from x with the target pair on the right exactly as in [the two separate distances](prescribed_turn.md#the-separate-terminal-distances). Only \(x'\) may be a spare. Now, for a left arm of minimum \(a_i\) and maximum \(2a_i-1+\sigma_i\), any crossing from its attachment to target j has length h satisfying
\[
 D_j-a_i\le h\le2(D_j-a_i)+1-\sigma_i+g_j,\qquad
                 D_j=d(x,j),\quad g_j=g(x,j).
\]
Again at most one arm can lose a unit in \(\sigma_i\). In the chart cases the two matching sums p,q of proper minima would satisfy \(\max(p,q)\le 2+1+b\le2\). Equality with both sums two forces all four cross edges, a square. Thus the pruned core is 2-connected with an interior pair in the separator chain.

Start on the right with minimum score \(-D_j\) and maximum score **\(-M(x,j)\)** at target j. These are two independent initial offsets in the transport. Every joined minimum has score at least zero and every joined maximum has score at most zero. On prefix extension one still adds only actual lengths. No identity between the two initial scores enters a local step. With the [two-start quantities](four_start_charges.md#transport-with-unequal-starts),
\[
   H_R=-b,\quad I_R=1-b \quad\text{initially},\qquad
   I_L+O_R\le0,\quad H_L+\Psi_R\le0\quad\text{at a join}.         \tag{3}
\]
The calculations of [the charged budget](positive_cross.md#the-budget) apply since all prices are integral, \(U\ge F\) sitewise, and the selected minimum or maximum score of a prefix remains its score when adding any fixed new length. In particular the occurrence of the one spare can cost at most one across the local transfers. The left starting bound is minus one before that loss. A larger left end here requires each of its marks bivalent within the core.

If \(b=-2\), joining just after the first right step gives \(I_L+O_R\ge -1+3-1=1\), impossible. If \(b=-1\) and y,z are nonadjacent, the first right step is either an interval or a rung of length at least two. For an ordinary interval or such a rung one gets \(O_R\ge H_R+2=3\) and the same contradiction even allowing the left its spare loss. A rung with the spare also has length at least two. For an interval containing the spare, \(O_R\ge I_R-1=1,\ \Psi_R\ge H_R+3=4\). The opposite approach is ordinary. It must have \(I_L\le-1\), hence \(H_L\ge-2\) by [the ordinary approach estimate](spare_detour.md#budget-and-ordinary-approaches). A larger ordinary left end would already give \(I_L\ge0\) by its positive initial bound and ordinary transport. Now \(H_L+\Psi_R>0\), again impossible. Here the first left and right steps are distinct by the interior pair. This proves the common calculation.

## Deleting the starting site and its zero-gain target

The following deletion arguments apply to the stated gains independently of order minimality. If deleting x and either target disconnects X, each component sees both ends. A component missing any other bivalent gives a turn of gain at least one by the [ordinary block account](prescribed_turn.md#eliminating-a-separated-target). Hence there are two components and each contains one spare. The sides between the two deleted sites are block chains, each of gain at least minus two. We recall where equality is used. With k nonbridge blocks and a spare within a block off the chain ends, the gain is at least \(3(k-1)-(k+1)\). With the spare at a junction the bound is \(3k-(k+2)\). Thus equality at minus two needs a two-edge path or one block with the spare internal, of gain zero, with a leaf at each end. With one leaf and one nonleaf endpoint the bound improves to minus one, requiring one initial leaf edge and a single zero-gain block with the spare internal. Without any leaf the gain is nonnegative.

First take the deletion of x,z. Let C be the side containing y and \(D=d(x,z)\). The x,y gain in C is at least minus one, and nonnegative if x has more than one incidence there, by the initial-chain argument in [the prescribed proof](prescribed_turn.md#eliminating-a-separated-target). Hence if \(b=-2\) we are done. Otherwise x is a leaf there. The target z is also a leaf on each side. The distance through C is D or \(D+1\).

* If it is D, the branch through the other side followed from z to y in C gives positive gain, by the two shared first-edge calculation of the prescribed proof. Indeed for \(s=d_C(z,y)\) we have \(d_X(x,y)\le D+s-2\) and a simple path of length at least \(2D-2+2s-1\), since x is a leaf of C.
* If it is \(D+1\), equality at minus two on C gives a single block with ends u,v toward x,z and with y internal. The two-edge case is impossible since \(D\ge2\). Write \(r=D-1\) for its u,v distance and \(p,q\) for the distances to y from u,v in the block. Its u,v maximum is \(2r\). The negative x,y gain and the path via z give
\[
              1+2p\ \ge\ M(x,y)\ \ge\ 2r+1+M_C(v,y)
                              \ \ge\ 2r+1+2q ,
\]
where the subscript on the last turn uses only the indicated block, by one spare. Thus \(p=r+q\). A u,v path through y yields \(2q\le r\). A v,y path through u gives \(M_C(v,y)\ge2r+q>2q\), impossible.

Consequently \(X-\{x,z\}\) is connected.

## The negative target and the row inequality

Suppose \(X-\{x,y\}\) disconnects and put \(D=d(x,y)\). Both sides have minimum D. For \(b=-2\) the two sides must attain equality, so both x and y are leaves on each side. Taking the side containing z and using the same shared first-edge calculation gives positive gain from x to z, impossible. In particular both deletions in the common calculation are legitimate in this case.

For (1), minimize a violation by order and then edge count with x and the two targets fixed as roles, permitting at most one further bivalent. The negative target requires that further bivalent, so there are four distinct contacts. All preceding arguments apply. If there are three or more left marks, removal of an arm at a mark of core degree above two preserves 2-connectivity by the [arm argument](prescribed_turn.md#the-separate-terminal-distances). It cannot lower a distance or raise a maximum. This would give a smaller violation, so the left-end degree check holds. The common calculation at \(b=-2\) proves (1).

## The equality row started at a bivalent

We show the following for use at a tight table. If x is bivalent and its gains to y,z are minus one and zero respectively, then y and z are adjacent. It remains to deal with possible disconnection on deleting x,y. Write C for the side containing z. If y has just one incidence there, both endpoints are leaves and the shared-edge contradiction applies again.

Suppose y has more than one. By the one-leaf count, C is the edge xu followed by one nonbridge block with terminals u,y and z inside. Write \(r=D-1\) for its u,y distance. Its u,y gain is zero. Since \(g(x,z)=0\), the u,z gain in the block is at most one, by extending from x with the initial edge. Consequently the y,z gain in the block is at least three. Indeed if only two of the sites are bivalent those two have gain at least three by [ordinary detour](full_third.md) and must be y,z. If all three are bivalent use [the sharp total gain](sharp_three_port_gain.md). The triangle exception would give \(D=2\) and a square using both sides. Now the other side followed by that y,z turn gives a simple x,z path of length at least \(2D-2+2d_C(y,z)+3\), greater than twice its distance. This is impossible.

Thus both deletions leave a connected graph. The left marks are exactly two since x is bivalent. The common calculation with \(b=-1\) proves adjacency of y and z.

## Both sides of the tight table

Suppose the displayed matrix preceding (2) holds. The minus one forces \(x',y'\) bivalent. At least one of x,y is bivalent too. Otherwise the \(x',y'\) gain would be at least three by the ordinary bound. Say y is bivalent. The equality-row result starting at y gives \(xx'\), and its proof rules out disconnection after deleting x,y. The zero-target deletion for the start x and target \(z=y'\) was handled independently above.

If (2)'s edge conclusion failed for this table, take a failure of minimum order and then size. Only a high starting site x needs consideration now. At a large left end, deleting any arm at a mark of core degree above two cannot remove \(x'\), since otherwise there would be no spare for the negative x,y turn. The y and \(y'\) incidences are unchanged since the left marks are disjoint from the targets. All gains can only stay or decrease. By (1) the three entries minus one, zero, zero must be unchanged. By [positive crossing](positive_cross.md) the fourth must remain positive and hence one. If it is now the case that both x and y are bivalent, both adjacency conclusions follow from the preceding section. In all cases the missing target edge cannot be created by deletion. This contradicts minimality and gives the required core degree test. Now the common calculation at start x and \(b=-1\) forces \(yy'\). Interchanging sides covers the other choice of bivalent start.

The final distance inequalities follow by one edge of metric comparison on each side. The argument for (1) and for the equality table uses proper subgraph comparisons at different stages. Neither requires rerooting a least one-defect graph or supposing different largest turns can be realized on disjoint paths.
