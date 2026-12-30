# A preferred boundary label without any restriction on the number of exits

30 December 2026 UTC. This removes the small-boundary hypothesis from the switch and far-matching parts of [Vivian 520](https://github.com/EvanDashRust/Conjecture-Killers/blob/764326d5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-520.md). The local price can still be enormous. We charge the errors of all selected components together.

## 1. A cyclic component or a repeated preferred label

Use any dyadic-free graph G of order at most N, and a boundary S of at least two sites including all sites of degree below three. Let U be a component of \(G-S\), and a **specified** site of S with a neighbor in U. Put \(D=G[U\cup\{a\}]\), retaining all incidences from a to U and no other label. Suppose D has a cycle. This holds when U has any cycle, and also when U is a tree with at least two incidences from a.

Then there is a different site \(c\in S\) and two simple a,c paths with open interiors in U whose physical lengths differ by one or two. One may insist that the difference be supplied in **any chosen nonbridge block of D**, keeping the exterior approaches fixed.

Take such a block B. It has order strictly below N since at least one other site of S is missing. It therefore has at least two bivalents in B. If a belongs to B, use \(x=a\) as the entry. Otherwise use the unique B-joint x of the component of \(D-V(B)\) containing a, with a fixed approach from a. By the [movable root theorem](movable_marks.md) or [arbitrary entrance variant](arbitrary_movable.md), there is a B-bivalent \(y\ne x\) to which two simple x,y passages have the required difference. This works also if x is a full site of B.

The site y is in U. A missing incidence at y goes directly to \(S-\{a\}\), or enters a component off B within D attached to B just at y. The latter has to see \(S-\{a\}\). Otherwise its full stars with y restored, pruning y if a leaf, give a strict smaller one-defect violation. This component cannot contain a, since it is not at x. It is disjoint from the first approach. Use any one such continuation ending at the first new boundary site c. Both choices within B lift using these two actual approaches. In particular the proof does not take the first incidence of a as a prescribed edge. Including a in D before choosing a block prevents the unwanted return to a on the outward part.

An immediate corollary is that the graph on the boundary labels adjacent to a cyclic U, joining two when a private switch of this kind exists in U, has no isolated site. Choices made with different preferred labels in the same component need not be mutually usable.

## 2. Aggregate price at a physical packing

Take the setting of Pass 520 with protected sites X covering the deficiencies and a maximum-cardinality packing of r disjoint cycles of lengths at least L in \(G-X\). Their union W has s sites. Put \(S=X\cup W,\ x=|X|\). There is no need for an order or size tie-break for the following bound. Use one selected switch per component as in §1, or any actual pair of paths differing by one or two through that component. Require that both tips lie in W and are distinct across the bank. The number m of selected components is at most \(s/2\).

Each selected maximum \(p_i\) at those very two contacts through the i-th component admits a true interval of prices of signed cost
\[
                     s_i\le-\eta p_i+e_i,\qquad
              e_i\ge0,\qquad \sum_i e_i\le B(L)(s+x),         \tag{1}
\]
for an absolute polynomial B. Indeed every component of \(G-S\) has circumference below L by maximality. Use the H-endpoint form of [simultaneous local pricing](local_path_cut.md#1-statement-for-paths), with H equal to S, keeping one first and one last edge on each actual maximum route. The return choices stay in their respective components. This avoids a separate factor for the number of labels at a highly exposed component. The interval choices and the two-price choices do not need to agree.

Call a selected switch far when its tips are on different parents, or both distances between them around their one parent are at least L. Write \(m_f\) for the number of far switches. For every integer \(A\ge2\),
\[
   m_f\ \le\ \frac{B(L)(s+x)}{A}
       +O\!\left(L(s/A+r) A^{7/9}\log^{14/3}(2A)\right).       \tag{2}
\]
The constant in the O term is absolute. In particular \(m_f\le \epsilon s+C_{\epsilon,L}r\) for fixed L, \(\epsilon>0\) and \(x\le s\), with \(C_{\epsilon,L}\) bounded by a polynomial in \(L+1/\epsilon\). There is no restriction on the number of incidences, on the number of different labels of a component, or on prices. Also, if \(s/r\to\infty\), one can take \(A=\lceil(s+x)/r\rceil\) when \(r>0\).

To prove (2) first set aside every term with error greater than A. This accounts for the first term. Bin each parent into consecutive paths of at most A sites, using at most \(s/A+r\) bins. Among remaining physical returns those with \(p_i>3A/\eta\) project to a forest, even allowing loops and two-edge circuits. Indeed their intervals have signed cost below \(-2A\) each, while any simple projected circuit requires at most A actual steps per bin in its closure. Every resulting length is a genuine simple cycle length. Thus it would contain a dyadic. Set aside the forest as well.

Use the [parent-rank and bin test of Pass 520 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/764326d5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-520.md). Its only use of a small component boundary was before that test. Greedily retain a \(1/(4L-3)\) fraction of the remaining far switches with all same-parent tips at circular distances at least L. This leaves at most eleven on any single parent and at most 31 between two given parents by the stated rank argument. Remove same-parent switches, take one per nonempty bin pair and use [adjustable projection](adjustable_projection.md) at price \(O(A)\). The bin and price hypotheses now hold on the simultaneous witnesses with different components and distinct tips. This gives (2). Taking a sufficiently large fixed polynomial A in \(L+1/\epsilon\) gives the stated linear form.

## 3. The remaining obstructions

A preferred site a with only one incidence to a tree U may have no such variation. Even for cyclic components the other site can be shared by many tests or lie in X. The inequality uses an actual simultaneous matching, so choosing a different preferred label at every component does not alone justify crediting the entire collection. The proof leaves these repeated or nearby contacts open.
