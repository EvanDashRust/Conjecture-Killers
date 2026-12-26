# Short detours after deleting a small connected subgraph

## A boundary distance theorem

Let H be finite simple 3-connected, \(X\subseteq H\) connected and dyadic-free, with \(|X|\le N\) for the [one-defect comparison](terminal_comparison.md). Let \(B\to\infty\) bound the circumference of X. Let C be a nonempty connected subgraph of X. Assume for fixed \(\delta>0\)
\[
   |C|+\#\{v\in X:\text{some H incidence at v is missing in X}\}
                         =O(B^{1-\delta}).
\]
In a single component of \(X-V(C)\) take two distinct sites s,t adjacent in X to C. There is \(\xi>0\) depending only on \(\delta\) such that eventually
\[
                  \operatorname{dist}_{X-V(C)}(s,t)<B^{1-\xi}.    \tag{1}
\]
Degrees of vertices of C and the **number of sites losing incidences to C** have no bound. All distances and powers concern simple paths and cycles. This is a written consequence of [the gap sections proof](gap_sections.md), [the exterior potential](exterior_potential.md), [polynomial interpolation](polynomial_interval.md) and the physical and finite inputs specified there. In particular the contradiction uses full comparisons at all finite orders in an unbounded sequence, and gives no numerical test of a fixed finite minimum.

Suppose (1) fails along a growing sequence. A path through C completes **every** simple s,t path off C to a cycle, so its maximum length is at most B. Fix a shortest such P, of length d. Put
\[
 \nu=\min(10^{-10},\delta/10),\quad a=\nu/10^6,\quad
 \xi=a/100,\quad k=\lfloor B^a\rfloor,\quad h=d/k,\quad
                 d\ge B^{1-\xi}.
\]
The empty intervals between exits are handled by polynomial interpolation. If there are exits everywhere, the signed potential gives ordinary choices on the spine.

## Cleaning, short arms and disjoint cells

Clean off P in X by [the fan argument](distant_rails.md#cleaning-off-the-geodesic). This uses connectivity, the marked host incidence condition and protection of P, without requiring P shortest **in X**. The cleaned \(X_0\) has \(O(B^{1-\delta})\) damaged sites and all surviving off-P sites have three internally separate approaches to distinct P sites in X. In \(X_0-V(C)\) keep the component F of P, retaining incidences to C as actual exterior edges in X. P is geodesic there. Use the original C even if cleaning discarded some of its sites. All simple paths in F have price \(B^{O(1)}\). Indeed after adding st to X if necessary, P lies in a 2-connected block with every cleaned site in F by the fans. Each cycle using a new edge consists otherwise of a simple s,t path. Split that path at its visits to a fixed simple s,t return through C. Between consecutive visits a nontrivial new portion completes to a cycle of length at most B along the return, or is a single common edge. Thus even the new cycles have length \(O(B^2)\). Use [the vine bound](vine_triples.md) in the block. This bound is used only inside logarithms.

The proof of [the local approach bound](gap_sections.md#proof-of-1) applies to F with spine P and exterior labels \(V(C)\). For an interval Z of P or a single site off P in F it gives
\[
  O\big(B^{1-\nu}+(B^{1-\delta}+|Z|)\log(2B)\big)                \tag{2}
\]
disjoint approaches from \(P-Z\) to Z, with repetition allowed only at their last sites. Here the proof uses geodesicity, the bound on simultaneous substitutions, circumference and polynomial path bound, and the stated comparisons. It uses no price gap. In the high-distance test the socket minimum is at least \(B^{1-\nu}/2\), still sufficient for the exponent \(10^{-8}\).

We also need simultaneous shortening of any disjoint approaches from P through F to C, again allowing repetition at their actual ends. With prescribed starts and targets, all but
\[
       O\big((B^{6\nu}+B^{1-\delta+\nu})\log(2B)\big)
                                                                    \tag{3}
\]
may simultaneously have price at most \(B^{1-\nu}\). For detail, apply the same marked-prefix proof in F with the entire P as terminal set, marking distance \(\lceil B^{1-2\nu}\rceil\) on the rails. Third tips now connect in C, disjoint from F. This gives the same \(O(B^{6\nu})\) transversal. The private hanging components have only their joint, C and the transversal as possible neighbors except in components containing old marks. The opening cost is \(O((|C|+B^{6\nu})\log(2B))\). For the remaining three-socket tests group by prescribed target, dyadic floor of the distance \(d_i\ge B^{1-\nu}/2\), and bins of that floor on P. There are \(O(|C|B^\nu\log(2B))\) groups. Two in one give an outside return of price \(O(d_i)\) through their common label and the short intervening P segment. The two arms use disjoint interiors and private prefixes as in the [original proof](short_gap_approaches.md#terminal-comparison-in-the-disjoint-hanging-components). Every W passage with this return is a simple cycle in X and hence costs at most B. Polynomial interpolation excludes the pair. This verifies (3) without assuming that C itself is a path.

Split P into k intervals \(J_i\) of nearly equal length separated by gaps of \(\lceil B^{1-1000a}\rceil\) vertices each. Thus each length is \((1+o(1))h\). There are vertex-disjoint connected sections \(F_i\subseteq F\), meeting P exactly in \(J_i\), with complete H stars counting the original C except for \(O(B^{1-900a})\) marked sites in total. To verify the split, use [the two separators](gap_sections.md#disjoint-sections-retaining-the-original-labels-only). Between different intervals a disjoint linkage in F has size \(O(B^{4000a})\) by the long-rung argument there, with one detail changed. For the private components off the two rails use the **original X** for fans. Omit also any private component meeting C, at most one because C is connected and avoids the two rails. In every other private component short crossings are impossible by geodesicity in \(X-V(C)\). All cycles in the argument have length at most B. Thus the union of the pair separators has \(O(B^{4002a})\) sites. For the second cut use (2) per such site and per intervening gap. The bill including interval restorations is
\[
 O\big(B^{4002a}(B^{1-\nu}+B^{1-\delta}\log(2B))
               +B^{1-999a}\log(2B)\big)=O(B^{1-900a}).
\]
This also checks that lost incidences on the boundaries of the gaps are paid.

## No empty run

Call a cell occupied if it has more than \(B^{1-500a}\) disjoint approaches to C from its interval inside the cell up to the last edge. Require the interiors off P and allow equal last sites. Apply (3) to their union over occupied cells. Discard also any shortened approach meeting a section mark before the last edge. The latter loss is at most \(O(B^{1-900a})\), since the shortened approaches are simultaneous. The remaining arms stay in their own sections until their last edges, by completeness of unmarked stars. Select one in every occupied cell.

Suppose some maximal run of cells is unoccupied. In each of these cells, separate the interval from all sites with an X edge to C, costing at most \(B^{1-500a}\) vertices by trimming a disjoint linkage to approaches. Keep the components touching the surviving interval and restore the separator with induced edges, marking its sites. Keep the component of the interval and omit C. There are now no unmarked losses, counting all the original marks as well. Connect these cleaned cells in order by the intervening straight P gaps, marking every gap vertex and the joins. The resulting graph G has at most
\[
       O\big(B^{1-900a}+k B^{1-500a}+B^{1-999a}+k\big)
                        =O(B^{1-499a})
\]
sites of lost H incidence. Its extreme interval ends have distance \(n\gtrsim h\) given by the P span, since all its vertices avoid C. Its maximum is at most B by substitution and the external connection through C.

Use the P intervals outward to the two nearest occupied arms, using instead the edge from s or t to C on a side with no such cell. Join their ends by a simple path in C, trivial if they coincide. This is a physical outside return for G. Its two straight portions lie outside the run except at the end sites, each costs \(O(h)\), and its arms are disjoint outside C in other cells. The price is \(O(h)+O(B^{1-\nu}+|C|)=O(n)\). Since \(n\gtrsim B^{1-\xi-a}\), the damage is \(O(n^{1-400a})\) and \(B\le n^{1+4a}\) eventually. All hypotheses of [polynomial interpolation](polynomial_interval.md) hold with damage exponent \(400a\) and interpolation exponent \(4a\). The return completes every passage to a simple cycle in X. This is impossible, so every cell is occupied.

## All occupied gives a dyadic as well

Use the physical arm of each cell, with P coordinate \(x_i\), price \(\ell_i\le B^{1-\nu}\) and last vertex \(y_i\in C\). Terminal maxima over cells sum to at most B. In at least half the cells the maximum is at most \(H_0=2B/k\). For these cells apply [the exterior potential](exterior_potential.md) and [congruence](congruent_section_distance.md) exactly as in [the ordinary menu calculation](no_macro_gap.md#independent-cells-with-two-kinds-of-choices). Path lengths are polynomial in B and the combined mark and label bill is \(o(h/\log^{202}(2B))\). In particular both width and signed size are \(\gtrsim h/L^{202}\), \(L=\log_2(2B)\), and difference gcd is one or two.

Take one gcd, one parity of the cell index and one bit of
\[
                  x_i+\ell_i+\operatorname{depth}(y_i)
\]
in a fixed rooted spanning tree of C, keeping \(\Omega(k)\) indices. In t intervening cells of this class, \(t\gtrsim B^{a/2}\), we can use every even gain from
\[
                C_1 H_0^2 L^{204}/h\quad\text{to}\quad
                         c_1 t h/L^{202}.                    \tag{4}
\]
In the block proof of (3) in [no macroscopic gap](no_macro_gap.md), only the width upper bounds change. For blocks of \(r=\lceil8\log\log(4B)\rceil\) menus, maximum block width is at most \(rH_0\), total width at most \(tH_0\), and the sum of excess sizes remains \(\gtrsim th/(rL^{202})\). This gives the stated two endpoint losses, with the right endpoint decreased by at most the same loss. It is negligible there since \(H_0/h\le2B^\xi\) and \(2\xi<a/2\).

Apply [the slope and subcell argument](no_macro_gap.md#hitting-slightly-below-a-power) to just the coordinates \(x_i\), with total range d, spacing \(\gtrsim h\), subdivision count \(N_0=2^{\lceil205\log_2 L\rceil}\), and smallest tested power \(d B^{-a/2}\). The proof uses \(\Omega(d/h)\) coordinates, each final cell length \(\gg h\) and a divergent number of divisions. It gives two indices i,j with \(t\gtrsim D/h\) intervening class members and a power \(D\ge d B^{-a/2}\) satisfying
\[
             4D/N_0\le D-(x_j-x_i)\le8D/N_0 .
\]
The two arms and their tree path cost \(o(D/N_0)\). Subtract their cost too. The residual is even by the bit choice and lies in (4), since \(D/h\gtrsim B^{a/2}\) and \(2\xi<a/2\). Use just intervening cells for the gains. The arms in the excluded end cells and the tree path form an outside return for this route, even for a shared target. The resulting simple cycle in X has exactly D edges. This contradiction proves (1).


The same bound holds when the total order hypothesis on C is replaced by two bounds. Only \(O(B^{1-\delta})\) of its sites are adjacent to the component under study, and there is a tree in C containing all those sites with diameter \(O(B^{1-\delta})\). Indeed use only those adjacent sites as labels and that tree for all outside connections. In the private-component argument all of C still meets at most one component. For the cleaning step, the component of the cleaned graph off C lies in the original component. This variant does not give a bound for an unrestricted disconnected set of exterior vertices. No Lean certification is claimed.
