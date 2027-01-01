# Pass 783 — A recursive collision ledger and a fixed outward charge below a two-level ancestry gap

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 782](Pass-782.md) charged mergers of distinct root-mandatory branches along physical exterior paths. Here we account for **every** multiple-parent collision, including those occurring deep inside one root branch, by using each vertex's own nearest mandatory ancestor. This gives an exact radial run ledger and an absolute, radius-independent cost for collisions on paths without deep mandatory-ancestry splits. The opposing escape is quantified as real horizontal branch changes, rather than an assumption that collisions are uniformly rare.

## 1. Every multiple-parent collision jumps in the mandatory tree

Retain the canonical dominator tree \(\mathcal D\) of the inward shortest-path DAG, from Pass 782. Write \(\rho(v)=\operatorname{dist}(o,v)\), and \(a(v)\) for the closest strict dominator of \(v\ne o\). Define a collision site as a vertex with at least two actual neighbors at depth \(\rho(v)-1\). We count distinct such vertices, not the possibly larger number of excess inward incidences.

The dominator-set recurrence of Pass 782 implies:
\[
 \boxed{v\text{ is a collision site}
             \quad\Longleftrightarrow\quad
              \rho(v)-\rho(a(v))\ge2.}                       \tag{1}
\]
If v has only one inward neighbor, that neighbor lies on every geodesic and is its closest strict dominator, at depth \(\rho(v)-1\). Conversely if two distinct inward neighbors exist, they cannot have a common dominator at their own equal depth; such a dominator would have to be each of them. Their shared dominators are therefore strictly below that depth, so the nearest mandatory ancestor skips at least one actual layer. This does not require bounded degree or a fixed BFS parent choice.

In fact \(a(v)\) is precisely the least common dominator of all the inward neighbors, by the recurrence. Thus (1) identifies every collision as a local merger relative to its own ancestor, even if all its inward neighbors share the same root-group label from Pass 782.

## 2. Direct-child exclusion within an actual mandatory-region run

Let P be a real simple path of p sites lying at depths at least r. Record sites are those at sphere r, holes Q those farther out. Fix any mandatory ancestor a of measured height \(h=r-\rho(a)\ge2\). Let \(M_a\) be the actual record indices whose vertices are dominated by a. Let \(F_a\) be those record indices whose closest strict dominator is a. These are precisely the collisions with immediate mandatory parent a, within the sphere.

Put \(D_h\) equal to the least dyadic strictly above \(2h\), and \(d_h=D_h-2h\). We have \(1\le d_h\le2h\). If \(i\in F_a\), no index \(i\pm d_h\) that exists on P can belong to \(M_a\). Indeed the latter would be a distinct vertex of the same sphere dominated by a. Since i's vertex has immediate mandatory parent a, their least common mandatory ancestor is exactly a: the other same-depth record cannot be a descendant of i itself. The Menger geometry of Pass 782 gives a true interior-disjoint join of length \(2h\) inside the open radius-r ball. Its union with the actual P-interval of length \(d_h\) is a forbidden D_h-cycle. Thus a shifted site is either a real hole or a record outside that mandatory subtree.

Consider a maximal consecutive run of indices in \(M_a\), of length \(\ell\). A site of \(F_a\) must lack both shift neighbors inside that run. Its admissible positions are confined to relative indices \(\ell-d_h\le j<d_h\) within the run, so their number is at most
\[
                   \min\{\ell,(2d_h-\ell)_+\}\le d_h.        \tag{2}
\]
In particular no direct merger in a long run of length at least \(2d_h\) is possible. Denote the number of runs of \(M_a\) by \(R_a\). Each collision has exactly one closest strict dominator by definition. Summing (2) over all such nodes gives the exact local collision upper ledger
\[
                         C(P)\le\sum_a d_{h(a)}R_a,          \tag{3}
\]
where \(C(P)\) counts all collision records of P, not only root-free ones. On a cyclic exterior spine of length L>2r the same statement holds with cyclic maximal proper runs. If \(M_a\) is the entire cycle, count its entries as zero: now \(d_h<L\) is a valid cyclic shift for every height h, so \(F_a\) must be empty. A full-circle run therefore owes no collision charge.

## 3. Convert the run bill to actual ancestry transitions

For a record v let its strict relevant ancestor set be
\[
                 A(v)=\{a:\ a\text{ dominates }v,\quad
                                       r-\rho(a)\ge2\}.
\]
For a hole put \(A(v)=\varnothing\). Assign weight \(d_{r-\rho(a)}\) to such a site a. A run begins precisely at an index whose \(A\)-set contains a label absent at the preceding index; at an open path start use empty preceding set. Thus
\[
 \sum_a d_{h(a)}R_a
     = \sum_{i}\ \sum_{a\in A(v_i)\setminus A(v_{i-1})} d_{h(a)}.             \tag{4}
\]
Use cyclic predecessors for cycles longer than 2r; ancestors present at every index start no run and incur no collision by §2. This identity is a count of actual starts, not a proxy for the total edges crossing an abstract subtree.

Set \(W_H=\sum_{j=2}^{H}d_j\), zero if \(H<2\), so \(W_H\le H(H+1)\). Any record immediately after a hole (or at an open path start) can enter relevant ancestors of total weight at most \(W_r\), since mandatory ancestors have distinct actual depths. For two consecutive records u,v define
\[
                   H(u,v)=r-\rho(\operatorname{LCA}_{\mathcal D}(u,v)).
\]
Every new strict ancestor of v not of u lies strictly **below** their actual common dominator and therefore has height at most \(H(u,v)-1\). Its total new weight is at most \(W_{H(u,v)-1}\). Combining (3),(4) gives
\[
 \boxed{C(P)\le W_r(|Q|+1)+
              \sum_{\text{consecutive record pairs }u,v} W_{H(u,v)-1}.}  \tag{5}
\]
For a cyclic spine of length L>2r the +1 can be removed. In a cycle one may also average the ledger in the two orientations to interpret the ancestry cost as half the symmetric weighted change. We do not need that variant here.

If every record in a path is dominated by one fixed proper ancestor c of height \(K=r-\rho(c)\), every collision's immediate dominator is c or its strict descendant. Therefore the first coefficient in (5) may be improved to \(W_K\), using only those mandatory ancestors inside the descendant region; consecutive-record LCA heights are also at most K. This is an actual local-depth rather than global-radius cost.

Notice the two distinct terms: real holes count outward vertices, and only genuine changes between mandatory ancestral regions count on the horizontal side. A new record beneath the same shallow region does not pay an invented ancestor-transition charge.

## 4. Absolute four-collision charge for shallow mandatory blocks

We now obtain an absolute coefficient, without the growing \(W_r\). On P call a consecutive pair of records a **deep split** if its actual least common mandatory ancestor has height \(H(u,v)>2\). Let b be the number of these actual horizontal transitions.

Partition the record indices into maximal consecutive blocks cut by any hole or deep split. Two consecutive records within a block have common mandatory ancestor at depth at least \(r-2\). This condition is transitive on such chains: for any record v, take the first node of its mandatory chain, from o toward v, whose depth is at least \(r-2\). Two records have the same such actual node precisely when their least common mandatory ancestor has depth at least \(r-2\). When r≤2 the threshold is nonpositive and the first node can be o; the assertion still holds. Thus an entire block shares a mandatory ancestor c of height at most two.

A block with just one record contains at most one collision. In a block of two or more distinct records c is a proper ancestor of every site (equal-depth distinct sites cannot dominate one another). If c is at height one, there are no collision sites in that block, by (1). If c is at height two, every collision there must have **immediate** mandatory parent c: a closer parent would be at height one, again not a collision. Apply (2) at height two. The least dyadic above four is eight, so \(d_2=4\). There are at most four collisions in the block, and none if it contains at least eight consecutive records. This includes unbounded-degree c; the bound does not count how many children c has.

A path has at most \(|Q|+b+1\) such blocks. Consequently, for every outside path at every radius in an arbitrary simple dyadic-free graph,
\[
                 \boxed{C(P)\le4(|Q|+b+1).}                 \tag{6}
\]
If r=1 no merging vertex relative to o is counted in (1), and (6) also holds. For a cyclic spine, if \(|Q|+b>0\) the number of blocks is at most \(|Q|+b\). If both are zero, the whole cycle shares a height≤2 threshold ancestor; a singleton is impossible and for L>4 no direct merger can appear (shift four is a genuine distinct cyclic index). Thus for **every cyclic spine of length L>4**,
\[
                 \boxed{C(C)\le4(|Q|+b).}                  \tag{7}
\]
For shorter cycles retain an extra one-block allowance. No global radius bound or path-width constraint was used.

For a vertex-disjoint bank of open paths and cycles of length>4 in the actual two-layer annulus \(S_r\cup S_{r+1}\), let F be the total number of multiple-parent collision records, B the total number of deep split transitions, and k the number of open paths. Their true holes are distinct vertices of \(S_{r+1}\). Equations (6),(7) imply
\[
                  \boxed{|S_{r+1}|\ge F/4-B-k.}             \tag{8}
\]
One may replace negative individual path lower bounds by zero before summing. This is an **absolute, radius-independent lower charge** for inward branching compression when a bank covers many collisions and does not spend that charge on deep mandatory-ancestry transitions. Both F and B can be counted on a concrete annulus; B is not a virtual routing defect. The remaining structural task is to force or exploit such a bank when the outward layer is thin. For example if B and k are negligible compared with F, at least a quarter as many distinct outward vertices as covered merging sites are forced. This is not yet a fixed percentage of the whole existing ball, and we do not call it universal multiplicative expansion.

## 5. Complementary detour entry law

There is also a direct distance cost of entering a mandatory region through an open descendant rather than through its root. Let \(Q'\) be any genuine oriented path, not required to be geodesic, with endpoints x,y and length \(\ell\). Its radial excess
\[
             \ell-(\rho(y)-\rho(x))
\]
is exactly its number of horizontal edges plus twice its number of inward edges, by telescoping each depth step. If it enters the descendant set of a mandatory vertex a at a site other than a, from outside that subtree, the entry edge cannot be outward: inward closure from Pass 782 would put its predecessor inside the subtree. Hence that entry pays at least one unit of radial excess. For an antichain of actual mandatory vertices their regions are disjoint, so the total number of such open-entry events into their regions is at most this excess. This does not charge nested regions multiple times. In particular a nearly outward geodesic cannot repeatedly re-enter established mandatory subtrees cheaply; new group births at root vertices are a separate mechanism, accounted as mergers in (1)–(8).

This provides another measurable constraint for the genuine exterior bypasses in a 2-connected minimum. It does not assume that a mandatory geodesic bottleneck is an ordinary graph cutvertex.

## 6. Scope

[Controls](check_pass_783.js), [receipt](check_pass_783.txt) check 28,447 actual immediate-dominator jump/parent equivalences, 75,873 shallow-LCA equivalences, 48,349 individual synthetic run charges, and 5,781 summed ledger and absolute shallow-block controls. Ordinary graph fixtures verify dominator geometry; synthetic index words verify the deterministic shift filter and run bookkeeping. They are not realizations of dyadic-free counterexamples, and the proof has not been converted end-to-end to Lean.

Equations (5),(8) join the two previously separate mechanisms: ordinary inward-parent compression and actual mandatory-ancestor structure. Next, seek a generalized bank or bound for the deep split term, possibly by the earlier cyclic/periodic record constraints, or analyze the genuine delayed bypasses that canonical mandatory regions require. The unrestricted radius floor, finite ceiling, and Problem 64 itself remain open. Native Dot compute only.
