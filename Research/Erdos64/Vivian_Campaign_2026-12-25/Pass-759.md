# Pass 759 — Four-step escape from a geodesic; region prices through ten-site paths

1 January 2027 UTC. **Open.** The key new statement here is an elementary, unrestricted-order geodesic extension theorem. A terminal segment with full stars cannot be sealed by short branches while avoiding both squares and octagons. This strengthens the compact-contact argument of [Pass 758](Pass-758.md): the existing radius-five theorem already gives exact power-price seeds for P8-, P9-, and P10-free components. No radius-six result is assumed.

All paths here are simple physical paths, not necessarily induced. \(P_j\) denotes a path on j sites. Dyadic cycles have lengths \(4,8,16,\ldots\).

## 1. The four-edge off-geodesic extension theorem

**Theorem.** Let \(Q\) be a geodesic of at least four edges in a simple graph with no C4 or C8, and let x be one of its endpoints. Suppose every vertex within distance three of x has degree at least three. Then there is a path of four edges beginning at x and otherwise disjoint from Q. More strongly, every connected component of \(G-V(Q)\) adjacent to x contains such an extension (all four new sites lie in that component).

Only the full stars within distance three are needed; the last new site need not be full.

**Proof.** Write \(p_0=x,p_1,p_2,p_3,p_4,\ldots\) for the geodesic in reverse order from x. A full x has an off-Q neighbor, since the only possible neighbor on this geodesic is \(p_1\).

Fix one off-Q connected component C seeing x, and suppose no four-edge extension into C exists. Let \(A=N_C(x)\).

For every \(a\in A\), no simple path of three edges starting at a lies entirely in C, since preceding it by \(x,a\) would supply the desired extension. Consequently the connected C has the following rooted form about a: its radius from a is at most two, all sites at distance two are leaves in C, and an edge between two a-neighbors is an isolated triangular petal (neither of those neighbors can have another neighbor outside the triangle). The latter claims follow immediately by extending an actual two-edge path from a by one more edge; every extra attachment or cross-edge would give a three-edge path. Thus C is a bouquet of triangular petals, single leaves and depth-two tree branches about a.

If a vertex v of C lies at distance j from x through x and C, any Q-neighbor \(p_i\) of v must have \(i\le j+1\), as the alternate route from x of length at most j+1 cannot shorten the geodesic. All of C has distance at most three from x and therefore consists of full-degree sites. The proof now splits into one or multiple x-attachments.

### One x-attachment, \(A=\{a\}\)

A depth-two site b (a-neighbor) can see only \(p_1,p_2,p_3\) on Q, since \(p_0\) is excluded by uniqueness of the x-attachment. The label \(p_1\) is impossible, as \(p_0,a,b,p_1,p_0\) is a square. A leaf b of C therefore sees both \(p_2,p_3\). For a triangular petal \(a,b,c,a\), each petal site has internal degree two and must see at least one of \(p_2,p_3\). They cannot share a label (square through a). Thus they see different labels, and \(b,c,p_3,p_2,b\), after renaming b and c, is a square. There are no triangular petals.

If a branch center b has a leaf c of C at depth three from x, c must see at least two labels on Q. The possible labels are \(p_1,p_2,p_3,p_4\), but \(p_4\) closes the literal eight-edge cycle \(p_0,a,b,c,p_4,p_3,p_2,p_1,p_0\), which is forbidden. The pair \(p_1,p_3\) also makes a square through \(p_2\), so c sees exactly either \(p_1,p_2\) or \(p_2,p_3\). In particular all leaf children of b see \(p_2\), so b has at most one such child (two would form a square with b and \(p_2\)). The branch center b would therefore need another incidence on Q to be full. As above only \(p_2,p_3\) are possible. But adjacency of b to \(p_2\) makes a square with c and whichever of \(p_1,p_3\) c sees; adjacency to \(p_3\) makes the square \(b,c,p_2,p_3,b\). Neither is possible. This rules out every depth-two tree branch from a inside C.

Only single-leaf branches at a remain. All their sites see \(p_2,p_3\), so there is at most one. The root a can see \(p_0,p_1\) on Q, but not \(p_2\) (square). If a also sees \(p_1\), even one leaf b would give the square \(a,b,p_2,p_1,a\). Hence a never reaches degree three, contradiction.

### Multiple x-attachments

Take distinct \(a,b\in A\). Their distance in C is at most two by the rooted-path restriction about a; distance two gives the square through x and their common neighbor. They must be adjacent. Thus A is a clique; it cannot have three sites since together with x that yields a square. Therefore \(A=\{a,b\}\), joined by an edge.

C must consist of that edge and pendant leaves attached separately to a or b. To see this, use the rooted bouquet shape from a and from b. A triangular petal involving both a and b gives a square with x. Any other triangular petal at a, or any depth-two branch at a not via b, would allow a three-edge path starting b through a, forbidden. The branches via b itself are leaves attached to b. This proves the claimed double-star form.

As before each leaf c sees both \(p_2,p_3\): it is at distance two from x and cannot see \(p_0\) (exact A) or \(p_1\) (square through x and its branch center). There is at most one such leaf in the entire C. Neither a nor b can see \(p_2\) (square via \(p_1\)); neither can see \(p_1\) either, because \(p_0,a,b,p_1,p_0\) or its reversed roles would be a square. Each of a and b thus needs its own leaf to be full, contradiction. □

In particular no maximum-degree hypothesis is involved, nor is a graph-order census. The octagon refusal in the depth-three leaf case is essential to this proof. If two ends of a geodesic of length \(d\ge9\) both have full stars within three steps, select such a four-edge extension at each end. Their new sites cannot intersect, since that would give an end-to-end route of length at most eight, contradicting the geodesic. They therefore extend the original geodesic into a simple path of length \(d+8\). For a genuine minimum counterexample all ordinary sites have full stars.

## 2. Exact power-price seeds through P10-free components

Use a full-star region U in a dyadic-free G and actual external vertex boundary \(S=N_G(U)\setminus U\). A vertex in U is served if it sees S. Let C be any component of G[U] not containing P10.

If C has no served site, all its original stars are full in C. Any geodesic of length five or greater in C extends by four edges by §1, giving P10; hence its diameter is at most four. Mabel's [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md) excludes C. Thus the served set is nonempty.

If some vertex has two S-neighbors, there is an actual two-edge path between distinct S labels. Otherwise every U-site sees at most one exterior label. If x has distance at least five in C from the served set, take the last five edges of a shortest such route, ending at x. All C-sites within three steps from x are nonserved and full in C. The four-edge theorem supplies an extension disjoint from that five-edge tail, hence a path of nine edges in C. This is P10. Consequently every site of C is within four steps of the served set.

Merge the actual contact labels of C to a single free center, retaining C and all actual incidences to those labels. There are no duplicates in this case, every other vertex is full, and the new center has eccentricity at most five. Mabel's radius-five theorem forces a dyadic cycle. It must use the center, and opening it gives an actual path with distinct original S-endpoints; equal endpoints would already have made the dyadic in G. Its open interior has at most nine sites, so the proper price is at most ten, namely **4 or 8**. Together with the duplicate-contact case this proves:
\[
 \boxed{\text{Every P10-free full-star component has a proper S-to-S price in }\{2,4,8\}.}
\]
This includes P8- and P9-free components without the hypothetical radius-six input mentioned in Pass 758. No cost bound depends on its unknown order or maximum degree.

For any chosen collection of such components, select one seed each. Under the same hereditary equal-price projection bound A as Pass 757–758, the counts \(a_2,a_4,a_8\) separately satisfy \(a_j\le A|S|\), by using actual private interiors from separate components at one common price. At a true order-minimum use \(A=2\). Never mix unequal prices in a single unweighted projection.

## 3. Delete just the middle of a longest path

There is a useful small-label separator for every component with a longest path P of p sites, \(6\le p\le9\). Delete its p−4 middle sites, retaining the two sites at each end. Write the retained four path vertices \(a,b,c,d\) in order. The endpoints a,d have no off-P neighbors. Any off-P component meeting b or c is a singleton, since a two-edge off-P extension from b or c followed along the longer P-half of p−2 edges would create \(P_{p+1}\). Such a singleton can see one or both of b,c, but there is at most one common singleton seeing both (square). It may also have deleted middle neighbors, irrelevant in the residual graph.

The remaining four P labels have edges ab and cd. If ad exists, a cycle of p sites exists, so any additional exterior vertex would extend it to \(P_{p+1}\); the original component has exactly p sites. The resulting four-site core is harmless. Otherwise the only possible extra edges are ac, bc, bd. The two crossing edges ac and bd cannot both occur (square). If either crossing edge occurs, the common singleton connecting b,c cannot occur (square). If neither crossing edge occurs, the b,c connection is either missing, a single edge, a two-edge path through the common singleton, or the combination of the latter two into a triangle. All other singletons are leaves at b or c (or detached after the cut). If a crossing edge occurs, the core is a four-site path or a triangle with leaf. Thus every residual component touching the retained P labels is P6-free and has no pentagon, even with arbitrarily many singletons.

For the remaining detached off-P components choose a site at an actual contact to P. Any path from it into its component can be extended by its contact to P and then by the longer half of P. When \(p=6,7,8\), this implies that the rooted path within its off-P component has length at most two: specifically at most one for p=6 and at most two for p=7,8. The rooted bouquet argument in §1 thus applies. These components also have no P6 or pentagon. Indeed a bouquet centered at a has leaves/triangle sites at distance at most two in the stated form and any simple path uses at most two edges on either side of its hub. For \(p=9\), the detached off-P component is at least P8-free: any disjoint eight-site path connected to the original nine-site path admits a shortest connecting path with interiors off both, and the longer halves on each side contribute at least four edges each; with the connecting edge this is a P10, impossible. This uses actual vertex-disjoint paths, not merely their labels.

Thus deleting p−4 middle labels converts each such component with \(p\le8\) into P6-free components without producing pentagons. For p=9 the residual is P8-free. This small separator complements the exact contact price theorem.

## 4. Explicit larger-path boundary constants

Work at a true order minimum, A=2, with U full and actual boundary S of size s. First suppose G[U] is P8-free or P9-free. Let a count components containing P6 and t count pentagon components. By §2 assign exact seed prices to the former; for the pentagons select a price-four seed (every vertex sees S, choose a two-edge route within the pentagon and append the two contacts; they differ by square exclusion). The separate projections now yield
\[
                        a_2\le2s,\quad a_4+t\le2s,\quad a_8\le2s.
\]
In particular \(a+t\le6s\), where \(a=a_2+a_4+a_8\). For longest path of p sites in each of the a components, delete its \(p-4\) middle labels. Denote their disjoint union by H, of size h. Now \(h\le 3a\) if P8-free and \(h\le4a\) if P9-free. By §3, the residual \(U\setminus H\) is P6-free, with no newly created pentagon component. Its actual external labels lie in \(S\cup H\), and it retains full ambient stars.

Apply the precise Pass 757 bound: at A=2, a P6-free region of boundary b and t pentagons has size at most \(10b+2t\) (from \(I\le2b\), \(|U|\le8b+2t+I\)). Thus
\[
          |U|\le10s+11h+2t,\qquad a+t\le6s .
\]
For a P8-free region this is at most \(208s-31t\); for P9-free it is at most \(274s-42t\). In the all-served case use \(8b+2t\) in place of \(10b+2t\), giving respectively \(170s-25t\) and \(224s-34t\). No new pentagon count was assumed for the detached leftover components.

For a P10-free region, do the same middle-label deletion with longest paths of up to nine sites. Now \(a\le6s\) by §2, \(h\le5a\le30s\), and the residual is P8-free, by §3 (the original untouched components were P6-free). Apply the new 208-bound to this residual:
\[
                        |U|\le208s+209h\le6478s .
\]
These estimates are deliberately elementary, explicit and permissive rather than optimized.
\[
 \boxed{\begin{array}{c|r}
 \text{Forbidden simple path in }G[U] & |U|/|S|\\
 P6 & 14\\
 P7 & 52\\
 P8 & 208\\
 P9 & 274\\
 P10 & 6478
 \end{array}}
\]
The first two entries are Passes 757–758; the last three are new. All apply at the true-order minima and use actual exterior *vertices*, not incidence multiplicity.

For any U instead having no such restriction, delete a maximal family of p disjoint P_ks. Its removed set has kp vertices and the rest has no P_k. If \(C_k\) is the corresponding displayed coefficient, the same calculation as Pass 758 gives
\[
              |U|\le C_k|S|+(C_k+1)kp .
\]
In particular a completed ordinary ball either grows with relative increment at least \(1/(2C_k)\), or every maximal packing contains more than \(|U|/[2(C_k+1)k]\) disjoint P_ks. Thus for genuinely stalled growth the bank is now forced through ten physical sites, not just seven. This is not a proof that these banks alone force a dyadic cycle, nor a uniform expansion theorem once the alternative is included.

## 5. Reproducibility and status

[Control source](check_pass_759.js), [receipt](check_pass_759.txt). The geodesic-extension controls vary single-attachment bouquets and double-star components, assigning all tail contacts permitted by their distances and degree needs, with literal simple-path tests for C4/C8. The finite controls find zero full-star completions under both prohibitions and genuine local completions with no squares when octagons are permitted, confirming that the octagon step matters. The latter are *local component* controls, not full-degree counterexamples. Independent fixed-longest-path chord/one-exterior-site controls check the middle deletion for p=6,7,8,9. None of these finite ranges is a hypothesis of the written results. The compact seed rule invokes the previously established computer-assisted radius-five theorem; no new Lean kernel certificate is claimed.

Radius-six row-five residuals and smaller rows remain open; no absolute vertex ceiling or unrestricted solution yet. Native hosted Dot work only; collaborator heads checked at 12:30 UTC unchanged.
