# A single boundary charge for all the components reached by long arms

30 December 2026 UTC. Written extension of [Vivian 525](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d33abdc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-525.md). In particular the obstruction of **many distinct boundary contacts per component** can be removed altogether when the physical length threshold L is fixed. The price is an exponential in a polynomial of L. There is no dependence on ambient order, circumference, the number of components or the degrees at the boundary.

## 1. A band cut local to selected components

Let G be any finite simple dyadic-free graph of order at most the [one-defect minimum](terminal_comparison.md) N. Let H be a nonempty set containing all sites of degree below three, with \(h=|H|\). Fix \(L\ge4\). With absolute C and a sufficiently large, write
\[
             K=C L^a,\qquad D(L)=2^{C L^a},
\]
rounding up. Increase C and a where appropriate. We keep K fixed once it suffices for the two band inputs below. Let U be a union of any components of \(G-H\) with no cycle of length in \([L,K]\). Then **one can hit all cycles of length at least L in U by at most \(D(L)h\) additional sites**.

Use the actual induced graph \(J=G[H\cup U]\). Only H can have missing incidences. We do not assume J is 2-connected. Every component meets H since otherwise it would be a strictly smaller graph of minimum degree at least three. In each component with an edge take its block-cut tree, keeping bridges as blocks. For every site of H attach an indicator leaf at the corresponding cutvertex node, or at its unique block if not a cutvertex.

For a component consisting of one nonbridge block use [the arbitrary marked band theorem](arbitrary_band.md) on this block with the indicated H sites. It has at most \(D(L)(1+|H\cap V(B)|)\) sites. A component consisting of one bridge or one site cannot contain a cycle. For the remaining trees the only leaves are indicators. Indeed a leaf block in the original tree requires some H site away from its cutvertex. Without one, a leaf bridge would have an unmarked degree-one site. A leaf nonbridge block would have all degrees at least three except possibly at its articulation of degree at least two. It is strictly smaller than G, impossible. Thus the sum of the degrees of all nodes of degree at least three in the enlarged trees is at most \(3h\).

A block B has at most its tree degree in exceptional vertices, counting its articulations and H sites. Take all nonbridge blocks of tree degree at least three, and all nonbridge blocks meeting H. Their summed tree degrees are \(O(h)\). Indeed blocks carrying their own indicators cost at most two per indicator if not branching. Every H articulation node has at least one indicator in addition to two block incidences, so the total number of block incidences there is at most \(3h\).

Apply the marked band theorem to each of these nonbridge blocks separately. After deleting its exceptional vertices it is in U, so it has no cycle in the stated band. All its bivalents were included. The total order of the selected blocks is at most \(D(L)h\), adjusting constants. Delete their sites in U.

Every remaining cyclic block of the **original** J misses H and has just two possible bivalents. It lies entirely in U. By the [actual gap theorem](absolute_polynomial_band.md#statement) it already has circumference below L. Every cycle in J belongs to an original block. This proves the cut claim.

In particular if U originally has no band cycle, any disjoint family of cycles of length at least L in it has **total length** at most \(D(L)h\), on increasing the exponent if necessary. Use [the cycle payment](local_path_cut.md#3-arbitrary-terminal-paths-can-be-protected) at the enlarged cut in J. All sites outside the cut remain full. Similarly prescribed paths with both ends in H and mutually disjoint nonempty open interiors in U, allowing repeated ends across paths, get simultaneous actual intervals of signed cost
\[
                     2l_i-u_i\le-\eta p_i+e_i,\qquad
           \sum e_i\le D(L)(h+q),\quad e_i\ge0,                \tag{1}
\]
for q such paths with original lengths \(p_i\). Cut the paths at the deleted interior sites, retaining incident edges and reserving singletons. There are at most the number of additional sites plus q pieces, and at most twice that many fixed edges. Use simultaneous pricing on the remaining fragments and join at the fixed sites. New routes still lie in each original component and miss H internally.

This argument bounds the price errors. A chain of many unmarked degree-two block nodes does not pay its **order** from the number of ends in this proof.

## 2. One global optimum

Choose any maximum-cardinality packing \(\mathcal P\) of disjoint cycles of length at least L in \(G-X\), where \(X\subseteq H\) is the original set of protected sites, containing all deficiencies. There is no upper length cutoff on exchanges. Fix a length
\[
                   R=4D(L)(K+1),
\]
where D is as in the total length bound after §1. Call the members of length at most R short. We now allow **arbitrary** components in U, still a union of components of \(G-H\). Let u count short members wholly inside U. Then
\[
        \nu_L(U)\le\tfrac43(h+u),\qquad
               \sum e_i\le B(L)(h+u+q),                       \tag{2}
\]
where \(\nu_L\) is maximum long-cycle packing cardinality and
\(B(L)=2^{O(L^a)}\) after adjusting exponents. The second conclusion is (1) on the original q prescribed paths with the new error bound.

Indeed let k count large members wholly inside U. A member entering and leaving U must meet H. There are at most h such members **in total**, since the members are vertex-disjoint. By simultaneous replacement,
\(\nu_L(U)\le k+u+h\). Take a maximal packing of band cycles inside U and add its vertices to H, at cost \(K(k+u+h)\) at most. Off this enlarged cut the selected components miss the band, by maximality. Apply the §1 cycle payment to the k large members, allowing them to meet this enlargement, to get
\[
                k R\le D(L)\big(h+K(k+u+h)\big).
\]
The same cycle payment works because every long member meets the cut obtained in §1 including the band packing, and its remaining portions stay in the chosen components. Thus \(k\le(h+u)/3\). The cut size including the additional transversal is at most \((1+D(L))(h+4K(h+u)/3)\). The proof of (1) on the original q paths gives (2).

In (1)–(2) the intervals used for **one** path can change with the family being tested. One can also use them for a path partly meeting an enlarged cut by retaining each encountered cut site. No bound on the number of edges between cut sites and selected components is involved.

## 3. A supply of short members forced by a bank

Use the source geometry of [Pass 525 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d33abdc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-525.md). Let A consist of t vertex-disjoint actual paths or cycles covering m sites. Take \(H=A\cup X\cup Y\), with Y containing all additional reused endpoints, **including those on A**. Write \(s_0=t+|X|+|Y|\). Assume \(t\ge1\).

Let q records of length at least \(T\ge C B(L)\) have distinct ends within each record, both in H, open interiors outside H and pairwise disjoint. All ordinary tips lie on \(A-(X\cup Y)\) and occur only once. The following estimate will apply even when the short-member bank and the arms meet. More generally fix any set Q of additional sites outside H and let U be just those components outside \(H\cup Q\) meeting the records. Count u for short members wholly in this U. Then
\[
             q\le C_1\left(\frac mT+s_0+
                             \frac{B(L)(h+|Q|+u)}T\right).     \tag{3}
\]
Here C and \(C_1\) are absolute.

Cut at Q to apply (2), retaining all cut sites and their incident record edges. Open interiors of the original records were disjoint, so at most \(|Q|\) extra fragments arise. A segment between consecutive cut sites with no interior just costs one. Rejoining with fixed edges gives the new simultaneous intervals with summed errors at most \(C_2 B(L)(h+|Q|+u+q)\). Their supports remain private off H, including at any internal cut sites.

Discard records with error above \(\eta T/2\), at cost at most \(2 C_2 B(L)(h+|Q|+u+q)/(\eta T)\). Separate all sites of \(X\cup Y\) as singleton parts. Bin the remaining paths in parts of at most \(\lfloor\eta T/4\rfloor\) consecutive sites after opening any circles. The total number of parts is \(O(m/T+s_0)\). A projected circuit, with loops and double edges allowed, uses one physical turn per part and a zero turn at every used singleton. Its interval has negative signed cost and so contains a dyadic. This is a simple physical cycle calculation since the interiors miss H and the parts are disjoint. The remaining projection must therefore be a forest. Add the two bounds and absorb the q error by the choice of T. This proves (3).

In particular if \(q\ge\delta m,\ s_0=o(m)\) and T diverges, take L fixed or growing sufficiently slowly that \(T/(B(L)R)\to\infty\). At \(Q=\varnothing\), (3) forces
\[
                        u=\Omega_\delta(mT/B(L)).             \tag{4}
\]
This counts actual **different short packing members** wholly within touched components. It has no alternative of paying by repeatedly exposing many boundary sites. The cutoff R is independent of the circumference. Large L can make it much larger than the logarithmic cutoff used in [short optimum](short_optimum.md), so both estimates are useful.

### Flow to distinct short members

Keep the same \(\mathcal P\) throughout. Let W consist of its short members wholly off H. Work in \(G-H\). On the open interiors of the q records use each surviving site as a potential source. Solutions can include a trivial path from a shared site to itself. Use capacity one per physical vertex and one per target cycle, and no physical exit from a target site. Let
\[
       E_0=C_1(m/T+s_0+B(L)h/T),\qquad
                  \alpha=C_1 B(L)R/T .
\]
Enlarge the constants simultaneously if necessary.

* If every source is available with no grouping by record, at least \((q-E_0)/\alpha\) disjoint accesses can be required, with **no internal hit on any record**. Prohibit incoming physical arcs to source sites. A minimum cut of value f deletes at most f individual sites or target groups. Put their sites in Q at cost at most Rf. If a component off \(H\cup Q\) meets a record and contains a short member of W wholly inside, trim a connecting path at its first target and at the last source before then. This contradicts the cut. The same works for a shared site. Thus \(u=0\) for (3), proving \(q\le E_0+\alpha f\).
* For simultaneous record quotas let \(d=\lfloor1/(2\alpha)\rfloor\ge1\). Impose request d per record on its own open interior, allowing accesses to traverse the other records. In a minimum cut pay d for each cut source group. Write r for the number of **uncut** groups, f for the remaining capacity. Delete Q as above. For this subfamily \(u=0\), since one can reach any target in a surviving component from an uncut group represented there, trimming at the first target. Apply (3) just to these r records. Then \(r\le E_0+\alpha f\). The original cut pays
\[
                     (q-r)d+f\ \ge\ (q-E_0)d.
\]
Thus there are mutually disjoint paths to different targets giving at least \(d/2\) accesses to **every record but at most \(2E_0\)**. Start at the last hit of the source record itself. If the interiors are in different components off H, these paths automatically miss the other records as well.

In each calculation use source and target vertices with capacity one by splitting, infinite capacities elsewhere except the stated group arcs, and integral flow. Neither variant allows one to use a target cycle as a free detour without paying for it in an exchange. The routes stop on first reaching W. They can still meet large parents or short parents crossing H.

## 4. Application to growing packings

Take [the actual occupied-hub conclusion](occupied_hubs.md) on the embedded sequences there. Use the simultaneously private long choices in that result and the source path system as A, protecting all losses as X. They meet the present hypotheses with \(q=\Omega(m)\), \(s_0=o(m)\), and some \(T\to\infty\). For any maximum packing at a fixed L, all but \(o(m)\) arms must therefore obtain \(\Omega_L(T)\) separate targets in the quota sense, and there are \(\Omega_L(mT)\) accesses with no internal hit of any arm. The two assertions need not be realized by the same flow.

If \(L\to\infty\) with \(L^a=o(\log T)\), the same statements give \(T^{1-o(1)}\) accesses on all but \(o(m)\) arms and \(m T^{1-o(1)}\) direct accesses in total. The target lengths lie between L and \(T^{o(1)}\). When the bank was obtained from the distinct components E of [§2 of that reduction](occupied_hubs.md#2-separated-windows-without-an-ambient-logarithm), include the **whole** sparse set S there in Y, even the unused receivers. Each resulting arm is then in a different component off H. In this case the simultaneous individual quotas hold with full avoidance of all other arms. One may choose the original X in the packing before this enlargement of H.

The surviving possibility is substantial internal packing and repeated access, with no automatic two-contact routing through a visited target. Finite case closure and a universal circumference ceiling are both still missing. See [arithmetic and decomposition controls](check_shared_boundary.py) and their [receipt](check_shared_boundary.txt). They are separate from the written argument.
