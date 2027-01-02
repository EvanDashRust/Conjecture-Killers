# Pass 853 — long receiver paths must migrate into strictly smaller high-ratio owners

**New physical descent budget from Mabel's newest exterior theorem.** Pass 852 forces expensive exposure along a shortest receiver path. Here we exclude the possibility that the giant receiver's unbounded detour is merely an accumulation of many bounded-proper-ratio attachments to that path, even with unrestricted arities, repeated visits and different price scales. More generally the same bound works recursively on an arbitrary connected actual label skeleton. The remaining obstruction is unbounded proper ratio inside genuinely smaller physical regions and the cost of connecting their labels at the next scale. No unconditional hard ceiling is obtained.

We use Mabel II's [radial_exterior theorem, §1 equation (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_exterior.md#1-statement), with its stated guarded signed-price dependencies. Its exterior bound, not its global exponent estimate, is used.

## 1. Connected label skeleton and actual child components

Take a true physical receiver arc G of the series class in H, with real external terminals s,t. Each open ordinary vertex retains its entire original H star except for the possible original q. G has order strictly below N. More generally take a connected strict-sub-N open test \(G\) consisting of a connected ordinary interior U and its true external labels L, with all actual incident edges and no label-to-label edges. Here \(|L|\ge2\); all ordinary U sites are full except possibly original q. In the first receiver arc, labels can be its s,t. Choose **any actual connected subgraph F of G containing all labels**. Write \(s_F=|E(F)|\); its site set has at most \(s_F+1\) vertices.

Remove the actual F vertices; for each nonempty connected component Z of the ordinary residual graph, restore its contacts in V(F) and all actual incidences to them, no edges between contacts. These open interiors are disjoint, and every inner star is retained. Every such Z in the original H sees at least two different contacts: a sole actual attachment would disconnect H on deletion of that site, since the strict test has no additional outside contacts away from F. Even if some vertices of G have already been included in the label set, all of them are in F, so the same reasoning applies. The individual child test has strict order (it is contained in G). At most one open low site occurs, on original q. Denote its number of contacts by k_Z, proper minimum between distinct contacts by D_Z and maximum by P_Z, measured only on actual simple passages with nonempty open part in Z.

Fix R≥1. Call a child moderate if \(P_Z\le R D_Z\), high-ratio otherwise. These are all-pair extrema, not a claim that an individual pair has an equally high detour ratio.

## 2. Actual path families and a uniform cost of moderate children

Use any family of simple physical paths contained in G, with their ends in F, whose union is a subgraph of one real simple path (or one real simple cycle) of H. Equivalently for the counting here, the paths are edge-disjoint and the total incidence at each vertex from all the paths is at most two. This allows several separate excursions of an original long path, some sharing their true boundary ends consecutively; the family is not an invented walk or a sum of maxima.

Split each path at its actual visits to V(F). The edges in F (more precisely the edges with both ends in V(F), whether or not F selected them) and all the proper excursions into individual child Z's give the complete path length. Between two consecutive visits, the open part is wholly in one connected child Z, and the endpoints are distinct contacts because the path is simple. Every such contact can be used at most twice in the path family. Consequently, across all paths and all children, there are at most \(|V(F)|\) excursions in total and at most k_Z in any one child. **Do not divide by two again**: a contact may be the meeting vertex of two consecutive excursions.

Edges with both ends in V(F) used by the actual family number at most \(|V(F)|\), not their full graph multiplicity, by the same degree-two bound.

Let \(D_0=\lceil2 A_R\rceil+1\) be sufficiently large for Mabel's exterior theorem, where \(A_R\) is its low-loss and minimum-price threshold constant. Apply that theorem to the list of moderate children with D_Z≥D0. They all satisfy \(D_Z\ge A_R(1+z_Z)\), since \(z_Z\le1\). Their true exterior labels lie in the same connected real F, whose connector cost is at most \(s_F\). Every incidence in the exterior projection is cyclic because F is connected and each child has at least two distinct labels. The theorem gives
$$
               \sum_{\text{moderate},\,D_Z\ge D_0} k_Z D_Z
                                  \le C_R s_F .
$$
This is its local exterior inequality, with no proper arity bound, no relation between the individual scales, and no use of the guarded global support exponent. Since the family uses at most k_Z passages in Z, each of length at most \(P_Z\le R D_Z\), the total actual length spent in these children is at most \(R C_R s_F\).

For all other moderate children their individual excursion prices are at most \(R D_0\). There are at most \(|V(F)|\) such excursions altogether, hence their total actual price at most \(R D_0(s_F+1)\). Adding the fixed-coordinate edges gives the uniform result
$$
 \boxed{\text{actual path-family length outside high-ratio open excursions}
                                  \le C'_R(s_F+1).}             \tag{1}
$$
The bound pays the actual number of times a component is used on the family. It does not assume that several proper maximum paths in one child can coexist, and does not use a maximum degree or a uniform ratio of any unselected child.

## 3. Apply to the giant series receiver

Take F to be a true shortest s–t passage Q of length d in the physical receiver, and take the path family to be a fixed true longest receiver passage of length P. It need not contain Q internally. Then (1) states
$$
 \boxed{\text{length of that longest passage in high-ratio off-Q children}
                                      \ge P-C'_R(d+1).}          \tag{2}
$$
In particular if the remaining receiver has diverging maximum/minimum ratio, then for **every fixed R**, the fraction of any longest passage not lying in high-ratio off-Q excursions tends to zero uniformly. Its large price cannot be due merely to many comparable-price attachments, many cheap local returns, or many visits to one bounded-ratio owner. Every surviving high-ratio child has strictly smaller open vertex order than the original G, and the terminal list consists of actual sites of the shortest route Q.

Together with [Pass 852](Pass-852.md), this says the shortest receiver path not only has a linear fraction of sites exposed to noncheap owners at each fixed cutoff in the large-bank setting; the receiver's immense detour itself lives almost entirely in the higher-ratio owners. This is a physical migration, not only a large scalar extremal price. It is not yet a single strictly smaller two-terminal receiver with the same dyadic gap. The all-pair ratio \(P_Z/D_Z\) may compare distinct pairs of contacts, and a child may have very many labels. Those distinctions must not be suppressed.

## 4. A nested actual connector budget

There is an exact recursive form of (1). Start from G with the original actual path Q' (or cycle), and select a connected physical skeleton F_G containing its label set. For every high-ratio residual child, select its own actual connected skeleton containing **all of its true contact labels**, and continue. At every recursive open test the skeleton contains an ordinary site, since there are at least two labels and no label-to-label edges; require this at the initial receiver as well (automatic for its growing shortest price d≥2). Each child test then has strictly smaller open order because the parent removes its skeleton; the remaining ordinary interiors are nested and siblings are disjoint. In the extreme case a skeleton removes all ordinary vertices, leaving no child. If a child with an empty ordinary remainder is ignored the same convention applies.

At each node propagate only the original physical path sections entering that node: start with the fixed path Q', split its visits at the node's skeleton, and keep the genuine excursions in high-ratio children. Every propagated collection obeys the same degree-two and edge-disjointness condition, because it consists of actual subpaths of the initial simple path or cycle. The endpoints in each child are its true labels, not arbitrary repeated cuts. No separate maximum is chosen in another region.

Apply (1) over this finite descent. Every edge of the original path is paid at exactly one terminating step (in a selected skeleton or a moderate child). Thus
$$
 \boxed{|E(Q')|\le C'_R
           \sum_{\text{visited high-ratio descent tests }i}(s_{F_i}+1).} \tag{3}
$$
Include the initial test in this sum. Skeletons can be arbitrary connected actual routes/trees spanning the indicated labels; each bound is against its own cost. Their selected edges lie inside their tests, with no edges joining two external labels in a child, so the ordinary interiors and skeleton edges at different levels are not invented or silently reused.

This gives the missing kind of variable in a possible well-founded physical descent: it is necessary to pay a growing **total connector skeleton budget** to support the unbounded passage. If one could prove a bound of order d on this total for some legal recursive choices, equation (3) would contradict the diverging ratio of Pass 850. One cannot assert that sum bound from the fact that every child has smaller order. Nor does a small proper minimum between *one* pair imply a small skeleton joining all contacts. Mabel's new [radial_label_clusters](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_label_clusters.md) and [rank-price bounds](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_rank_cover.md) are potential controls for those connector costs, but their presently available forms do not give this bound at all relative scales.

This pass therefore isolates a concrete strict descent mechanism with explicit failure modes, rather than a formal recursion on abstract terminal sets. The original ceiling, unrestricted radial growth and Erdős #64 remain open.

[Controls](check_pass853.js) and [receipt](check_pass853.txt) verify the endpoint-incidence accounting and recursive path-edge partition as finite identities; the analytic exterior comparison retains the named Mabel hypotheses.
