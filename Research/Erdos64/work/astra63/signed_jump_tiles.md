# Assembling the far turns and the untouched tiles with no loss of slope

31 December 2026 UTC. Written local expansion in a **single** original rigid skeleton, with unrestricted degree. Use [the joint and entrance construction](signed_joint_arms.md). The relevant distance in this note is unweighted logical length. Every additive term is a menu of actual physical prices.

## 1. Local conclusion

Let G be as in [joint arms §1](signed_joint_arms.md#1-a-local-test-inside-one-rigid-opening). Use its p, S, T and D. Give G two prescribed logical terminals whose true through maximum \(p_G\) is at most p. Write m for their logical distance. At most six sites have lost R incidences. We produce, inside the terminal menu of G, a fixed nonnegative integer cost U plus an independent sum of these types of terms.

* Small terms \(A_i\) with unit difference, \(|A_i|-1\ge c_1\max A_i\) and \(\max A_i\le C_2T\).
* True integer intervals, with no bound on length needed.
* Exposed **heavy raw** terms, meaning immediate raw terms of maximum above T in slots of the original rigid opening. Their full menus remain available.

For the first two types, writing \(a_i,b_i\) for the minimum and maximum, define
\[
                \Phi=\sum_{\text{first two types}}\!
                              (b_i-(2+\gamma)a_i)-(1+\gamma)U .
\]
For sufficiently small absolute positive \(\gamma\), absolute \(c_1>0,\ C_2\ge1\) and a fixed \(\lambda=4\), the output satisfies
\[
                       \Phi\ge\lambda m-O(p/S^{18}).             \tag{1}
\]
Heavy raw terms contribute zero to this accounting until they are expanded separately. They are immediate in the **same** opening as G. A realized combination gives one logical terminal route with complete slots, on which these heavy terms occur in full. Exposing the whole terms makes no price claim concerning a second alternative at any one visit.

Here is an elementary operation used throughout. To unpack a logical edge keep every raw term of its slot, exposing the heavy terms and treating all others as small terms. Pay its actual joins as fixed cost. For a bare edge use its one unit. Each ordinary raw of extrema a,b satisfies \(b-2a\ge2+\gamma_0 b\) by [the two-unit margin](bare_count_prices.md#1-statement-and-charging-convention). Thus every small raw pays two units at rate \(1+\gamma\) for sufficiently small \(\gamma\), since \(a\le b\) and \(b\ge1\). All raw terms have the stated unit and cardinality properties. Since the number of joins in a nonbare slot with l terms is at most \(l+1\le2l\), the decrease in \(\Phi\) when unpacking j steps is at most
\[
                  (1+\gamma)j+2(1+\gamma)\,n_{\rm heavy}.       \tag{2}
\]
Here \(n_{\rm heavy}\) counts only new exposures. In any one realization all exposed maxima can be taken at once, so their count in the entire output is at most \(p/T\).

## 2. Choosing and joining intervals on P

If \(m<p/S^{20}\), unpack any shortest P and stop. The local bound before summing recursive costs in this case is \(\lambda m-O(p/S^{20})\), by (2). Otherwise apply [joint arms §§2–6](signed_joint_arms.md#2-localizing-contacts-at-the-cost-of-a-small-set-of-sites) to P. A record consists of a distinct start x, its matched entrance to t, a hanging piece with the distinguished exit y, and the other exit z. We retain all records except the \(O(|Z|^2+|Z|)\) explicit drops at the end of that argument. Every remaining designated y off P occurs at least twice.

* For every on-P y take the interval with ends x and y. Its jump is the single arm.
* For each distinct off-P y take **one** interval, from the earliest to the latest of its assigned starts x. Use their two arms joined at y for the jump.

Each interval is nontrivial. The union V covers **every** retained start, including those at which no actual jump is selected. For an interval of length l the sum of the radii \(R_x=|f(y)-f(x)|\) of its one or two arms is at least l by the triangle inequality. The off-P pairing uses the label only once and different such intervals have different off-P labels.

Take a minimum-cardinality subcover of V by those intervals. In each component they have strictly increasing left and right ends, and only consecutive intervals can meet. Indeed containments or any triple overlap would make an interval redundant. Read the selected jumps from left to right, following P **backwards** on each consecutive overlap and forwards on the gaps. At a shared endpoint use a zero-length join. Nonconsecutive spans are disjoint. The jumps are private off P and may share P endpoints only at their indicated joins. No fresh assigned start is a label, and the off-P jumps visit no other P sites. Thus this gives a simple terminal path, allowing any chosen internal turn on each used arm. This is the [interval-chain layout](geodesic_weak.md#augmenting-an-arbitrary-interval-chain).

Let O be the sum of overlap lengths, measuring lengths in edges and giving point intersections zero. Write \(N_a\) for the number of used arms. Then
\[
                \sum_{\text{used}} R_x\ge |V|+O,\qquad
                N_a=O(p/r).
\]
Indeed the maximum of each used inner turn is at least \(r-20B-2A-2\ge r/2\), and all can be installed together. Use the matched entrances at minima, paying at most \(2AN_a=O(p/S^{60})\) by [the short-link proof](signed_joint_arms.md#4-private-short-entrances). Unpack the at most two further lead slots of each arm separately. At each inner turn use one of the three alternatives of [joint arms §5](signed_joint_arms.md#5-a-long-two-terminal-test-within-w). For a paid turn the contribution to \(\Phi\) is at least \(c_2 q_y\) for an absolute \(c_2>0\), and \(q_y/R_x\to\infty\). In particular, for any fixed constant K chosen in the remaining estimates and eventually at all turns, this gives
\[
                             \lambda R_x+K D .                  \tag{3}
\]
This uses **fixed** \(\delta\), since \(R_x\ge r/2\) and \(r=\lfloor\delta D\rfloor\). For a recursive turn make a subordinate call at its two sites in J inside the same R. Its logical distance \(m_J\ge R_x-2A-2\). Its maximum is \(q_y>C_2 T\) and, by the separate compatibility comparison, \(q_y\le p_G-T\).

## 3. Restoring almost all untouched tiles

Here we verify the restoration before estimating its cost. We will use **no vertices of V** on which to base an independent tile. In each surviving interval of P vertices off the closed union V, partition into disjoint tiles of D consecutive sites, leaving at most \(D-1\) sites unused. Fix the constant \(0<\delta<1/100\) sufficiently small for §4 below. Drop any tile meeting the coordinate neighborhood of radius \(3r\) of \(f(y)\) or of x for any **used** arm. Each of these exclusions costs at most a constant number of full tiles since the tiles are disjoint. Thus, apart from overlap edges and the vertices bypassed in V, the number of unassigned P edges is at most
\[
                    C_3(D(1+N_a)+1+p/D)                        \tag{4}
\]
for an absolute \(C_3\). This includes all connectors between adjacent tiles.

Call a component U of [joint arms §2](signed_joint_arms.md#2-localizing-contacts-at-the-cost-of-a-small-set-of-sites) eligible in a retained tile if it was not put aside for expensive fresh transit and **all** its fresh contacts lie at least \(2r\) steps inside that tile. Only components with at least one such contact are considered. Each eligible U belongs to just one tile. It contains no used jump piece or used entrance, since each is in a component with a fresh contact at the used start in V. The latter also holds for a hanging piece with a trivial entrance at the start itself.

Use the union of the cores of all eligible U, with their fresh sites, **without P edges**. A common P site belongs to only one tile. There is a cut C of size \(O(|Z|^2+|Z|)\) separating these fresh sites from all relevant joints still in this union. Indeed take the maximum linkage of [joint arms §4](signed_joint_arms.md#4-private-short-entrances), from before the drops. Its retained paths start in V, and their interiors are in components outside this union. Such paths meet this union nowhere. Any disjoint family in the current problem could therefore be added to the retained paths to give a linkage in the original problem. By maximal **cardinality** the number added is at most the number dropped. Apply vertex Menger, allowing cut sites at either end, including for a shared source and target.

In each tile restore the following graph.

1. Start with its P portion. In the eligible cores keep the components after removing C that meet surviving fresh sites, and restore their incident C sites with their edges into those components. Keep every fresh P site of the tile, whether or not in C. A core edge from a kept site outside C to an omitted site cannot occur within these eligible cores. No kept core site off C is a relevant joint.
2. At each kept core site outside C and outside failed-joint marks, restore all hanging parts with their incidences. A hanging part at such a joint in an eligible component sees only Z exits within f-distance less than r of its joint. The joint lies within \(20B\) in f of the tile's interior fresh contacts. Thus **all** required Z labels have f-coordinate inside that same tile. Restore also all direct edges to Z from kept core sites, except that missing edges at already marked sites can be ignored. Such an edge changes f by at most one. At a P site include its direct edges to Z whenever the Z coordinate lies inside the same tile. If this fails the P site is within one step of a tile end. No further edge between P sites is needed since P is shortest in logical steps in a simple graph.
3. Mark all restored Z sites, the cut sites, failed joints and endpoints. A single P joint can belong to several cores. Its incidences from an ineligible U can still be lost. Mark the two boundary strips of length \(3r\) in the tile and the fresh contacts of components put aside for high transit in §2 of the previous note. These marks suffice for all such omissions. Indeed any other U with a fresh contact more than \(3r\) inside a tile has all its fresh contacts at least \(2r\) inside by the \(10B\) bound. If a P site has itself been separated from an active joint by C, the preceding restoration keeps all its eligible incidences unless it is already marked.

Include all physical slots on retained edges. Keep the component containing the tile, which includes all those P edges. Every unmarked site has its full original R star. Direct and hanging contacts to a Z vertex of arbitrary degree need only restore the one actual vertex, since we use all its relevant incidences within one tile. Different tiles do not share one. None of these restored labels can be used internally on a selected jump since the coordinates of all used labels were excluded. An on-P label with retained f-coordinate on the tile is that very P site. The hanging interiors lie within their own eligible components, irrespective of the heights they wander through, and distinct components meet only at the named contacts. This explains why the construction does not treat a label as an independently usable copy in each incident part.

The tiles are therefore disjoint from each other and from the jumps and reversed connectors. Any choices of their respective through paths, with all remaining P portions fixed or unpacked along the chain, lift to a single actual terminal traversal. The number \(z_i\) of sites of one retained tile missing logical incidences satisfies
\[
                            z_i\le 6r+o(D) .                    \tag{5}
\]
Indeed \(|Z|\), \(|C|\), the total failed-joint count and the \(O(p/S^{60})\) fresh contacts put aside are together \(o(D)\). We can include the tile endpoints in the bound. There are at most \(z_i\) low physical sites in its expansion with those ends counted.

## 4. Tile contributions

The distance between the tile endpoints in the retained graph is exactly \(D-1\) logical steps by the original shortest path. The [sparse logical detour theorem](sparse_logical_detour.md) thus gives, for any sufficiently large **fixed** Q, a choice of fixed \(\delta>0\) in (5) forcing the physical maximum \(p_i\ge Q D\) on each tile for sufficiently large p. Indeed otherwise choose \(\delta\downarrow0\), and counterexamples increasing fast enough that all the other damage terms divided by D also vanish. This would violate the sparse theorem at bounded ratio and vanishing loss. Only this fixed Q version is needed.

For each tile with \(p_i\le T\) take the whole menu. By [ordinary counting](linear_terminal_unbounded.md), [the through-core unit test](physical_tile_cut.md) and [the damaged margin](damaged_margin.md), at a sufficiently large fixed Q the menu has a unit difference, linear excess cardinality and contributes at least \(c_3p_i\ge\lambda(D-1)\) to \(\Phi\). The constant \(c_3>0\) is absolute, taking \(\gamma\) sufficiently small once at the start. For the at most \(p/T\) other tiles unpack the \(D-1\) original logical edges instead, since the tile maxima can be taken simultaneously. This adds at most \(pD/T\) fixed-edge charges besides the exposed heavy terms in (2). The choice of Q and \(\delta\) is now complete. In (3) the extra K will be an absolute constant independent of \(\delta\).

## 5. Accounting through the recursion

Write \(N_b\) for the number of paid arms and \(N_c\) for the recursive ones, so \(N_a=N_b+N_c,\ N_c\le p/T\). When writing a call inequality retain the unknown contributions \(\Phi_j\) of recursive tests of distances \(m_j\). Let \(\mathcal J\) be these tests. From §§2–4 we have
\[
 \begin{split}
 \Phi\ \ge\ &\sum_{j\in\mathcal J}\Phi_j
       +\lambda\sum_{\rm paid} R_x+KDN_b\\
       &+\lambda(m-|V|)-C_4\left(D(1+N_a+p/T)+1+p/D\right)\\
       &-(1+\gamma)O-O\big((A+1)N_a+p/T\big) .                \tag{6}
 \end{split}
\]
Here the standalone O subtracted with coefficient \(1+\gamma\) denotes the **actual overlap length** of §2. The final big-O term denotes an error bound, with absolute coefficients. In detail, (4) and the high-maximum tile count together lose at most the indicated \(C_4\) cost after charging uncovered forward edges by (2) instead of crediting \(\lambda\) per edge. Exposed heavy terms on any of the unpacked portions charge at most \(O(p/T)\) in (2). The entrance and lead charges cost \(O((A+1)N_a)\). Only the overlap pieces of P are read backwards. Their precise charge coefficient matters. The \(C_4\) constant can be fixed before choosing K in (3), since the length calculation uses just D and the number of used arms.

Take \(K>C_4+1\). For recursive records use \(R_x\le m_j+2A+2\). As \(\sum R_x\ge |V|+O\) and \(\lambda>1+\gamma\), the overlap terms give a nonnegative net contribution even if all their P steps were bare. Equation (6) yields
\[
       \Phi-\lambda m
           \ge \sum_{j\in\mathcal J}(\Phi_j-\lambda m_j)
                    -O\big(D(1+p/T)+1+p/D+(A+1)p/r\big) .
\]
The total error here is \(O(p/S^{38})\). Together with the possible initial small-m case, each call thus incurs at most \(O(p/S^{20})\) loss from the **same** \(\lambda\) coefficient. There is no constant multiplicative decay of that coefficient with depth.

At a recursive node the sum of the children's true maxima is at most its own by the actual chain construction. Each child has maximum above T. If there is just one child, its parent's maximum exceeds its own by at least T by [the separate compatibility test](signed_joint_arms.md#6-reserving-a-second-large-price-for-a-maximum-comparison). Thus the tree is finite and has \(O(1+p/T)\) nodes in total. For example the leaves use disjoint maximum budgets, the unary drops telescope, and branching nodes number fewer than the leaves. This is a tree of operations within the original skeleton only, before expanding a single heavy raw occurrence emitted by the operations. Summing the inequalities proves (1).

All intervals obtained by linear omission remain independent terms, including any whose own maxima exceed the cutoff. They are full intervals and will cost nothing in the final interpolation error.
