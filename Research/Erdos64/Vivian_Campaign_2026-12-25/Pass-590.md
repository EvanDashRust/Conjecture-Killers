# Pass 590 — Reverse exterior parity descent and the remaining local bare bill

30 December 2026 UTC. Mabel's head remains [8b056266](https://github.com/EvanDashRust/Conjecture-Killers/tree/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63). This pass transports the new [ordinary parity count](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/linear_raw_parity.md) in the *other* direction, to the actual outside network of a nested proper body. It removes a possible long accumulation of cheap ancestor transitions from the chosen-parity obstruction. The price of one or two actual local bare routes remains. The argument does not count an artificial marker as a physical edge.

## 1. Result and physical scope

Work at a genuine one-defect minimum \(H\) with bivalent vertex \(q\). Use its [actual root block ring](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) from \(H-q\), and the ordinary body trees of these proper blocks; all their raw bodies satisfy the cited comparison scope below \(N\). A proper raw body has exactly two actual exterior contacts and has both its ports bivalent inside it. The true exterior \(T_P\) of a body \(P\) is the graph obtained by removing its edges and open interior, leaving both ports. Every real exterior edge is on a path between those ports by 2-connectivity of \(H\).

Define \(B\ge1\) to be the maximum number of **bare logical edges** on a simple path in an opened atom in this derivation, with the marker removed. (A completed-atom path using the marker splits into at most two such paths, but the actual bypass and separate tracks never use it.) Use the actual atom expansion, counting a nonbare slot separately as a whole transit, not as a bare step. Two disjoint simple tracks in one atom cost at most \(2B\) bare edges in total. If \(M\ge3\) bounds the marker-free logical circumference of all atoms, the [elementary route bound used in the price argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/no_raw_prices.md) gives \(B\le M^2+4\). It is better to retain the actual local bare prices rather than automatically replace them by \(M^2+4\).

Let the maximum true port-to-port length of \(T_P\) be \(V\). Let \(k_r\) count the exterior lengths of specified parity \(r\in\{0,1\}\). We prove, using the written ordinary linear count, ordinary movement and parity inputs,
\[
                       \boxed{\quad V\le C(k_r+B+1)\quad}          \tag{1}
\]
for either parity, including the case of an absent parity. In the absent case the whole exterior in fact has bounded order. The constants are absolute, not evaluated. More sharply, for an attainable chosen parity its maximum length is bounded by \(C(k_r+1+b_{\rm reset}+b_{\rm pivot})\), where these last two quantities count bare edges of at most one local bypass and at most one local two-track movement in actual atoms (zero when not needed).

For any full exterior-visible skeleton-pair observation after deleting a nonport receiver, write \(p\) for the unrestricted maximum and \(k^{\rm obs}_r\) for either chosen parity count (including zero). Then
\[
                        p\le C'(k^{\rm obs}_r+B+1).                \tag{2}
\]
At a deleted marker port the surviving observation needs no exterior and the analogous bound follows directly. These are chosen-parity comparisons with a local bare-route allowance. They are not an unconditional bound on \(B\) or on the minimum order.

## 2. Exact reverse exterior recurrence

Choose the actual inclusion chain \(P_0,\ldots,P_h=P\) from a top block of the ring. Write \(T_i\) also for the exterior **price set** of \(P_i\). At transition \(i\) the child is a raw member of a real ordinary slot \(g\) of its parent's opening. Let \(U_i\) be the true movement menu through that child and the incoming marker as in [the actual movement formula](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/no_raw_prices.md#1-actual-menus-and-maximizing-steps), excluding the marker price. In other words, pay the two serial flanks around the child, and the two disjoint tracks joining the slot ends to the parent ports, in either pairing. All interior choices are fixed or independent exactly as in the forward movement; only the interpretation of the outside price is reversed. Let \(F_i\) be the prices of genuine bypasses between the child's ports entirely inside \(P_i\) and avoiding all edges and open interior of the child. This can be empty.

There is the exact recurrence
\[
                         T_{i+1}=(T_i+U_i)\cup F_i.               \tag{3}
\]
Indeed a real simple exterior passage of the child either stays completely inside the parent or makes a whole exterior passage of the parent. Any excursion into the outside of the parent has to enter at one of its ports and exit at the other; it cannot leave and return to the same site on a simple path. Cutting its actual outer passage leaves the two tracks and the serial flanks. Conversely the two track approaches are disjoint, all within the parent outside its child, and the actual exterior of the parent meets them only at their two indicated contacts. Thus replacing the outer passage by any true member of \(T_i\) gives a real path. This argument permits a trivial track, a shared port across levels, and identified serial joins. The marker is used to indicate which real passage is substituted, never as a fictitious unit or zero-length physical traversal.

Write \(\Delta_i=\max U_i>0\). A plain step has \(U_i=\{2\}\), with the one continuing child between two actual leads in a parallel atom. Otherwise the [ordinary movement estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) gives
\[
                         \Delta_i\le C_0(|U_i|-1).                \tag{4}
\]
This input is local to the chosen continuing child. To check its use for an arbitrary selected chain rather than a downward globally maximizing route: the advance is the same two-track menu for the marked incoming edge and the real slot containing that child, plus the other independent raw terms on its two flanks. If all other nonbare slots are compatible with these two marks, the two-track theorem applies to those marks, and the flank terms are charged by the ordinary linear count. In the incompatible case the three-edge cut with the two marks gives the same two local one-spare turns and other raw terms in the movement proof. A nonplain parallel advance has at least one other raw term. The nonplain difference-one-or-two input in the same proof concerns these local configurations, not the global optimality of a parent through route. Hence its estimate applies to the full selected-slot movement. No assertion that a nonplain menu has both parities is made; it may have only two-step changes.

At a plain step let \(C_i\) denote the opposing parent cap (its true port passage menu, not including the two continuing-child leads). A unit cap has the single price 1, type U. A nonunit cap, type E, is the ordinary opposite serial branch with its actual leads; it has both parities in linear number by the new ordinary parity theorem for ordinary chains. It has an even power \(Q_i\ge4\) by the smaller comparison of the [ordinary geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/general_pole_geometry.md#a-maximizing-descent). Put \(Q_i=1\) at U. The alternative child outside passage via this cap includes 2 plus any \(C_i\) price.

For a fixed suffix ending at \(h\), use the maximum movement prices and write
\[
                           t_i=\sum_{j=i}^{h-1}\Delta_j.
\]
At every plain step of the suffix all \(t_i+C_i\) are genuine prices in \(T_h\), even if a maximum exterior passage in \(T_h\) used a different bypass before or after that step. For \(i<j\) both plain, there is an actual simple cycle with prices
\[
                             C_i+C_j+t_i-t_j.                    \tag{5}
\]
Take the outer cap at \(i\), the chosen through transitions down to \(j\), and the inner cap at \(j\). The inner and outer branches meet only at the intended ports; intermediate actual movements are disjoint outside their continuing bodies. This is the real forward cap cycle, with the reverse clock. It is not a cycle made by combining two exterior paths that might share a trunk.

## 3. Charge the bare bill of a single local maximum

Use [Pass 589 §1](Pass-589.md#1-interval-hull-coverage-without-simultaneous-routing): on any fixed simple real path with independent complete ordinary raw-body or slot-chain passages their summed true maxima are \(O(k_r)\), for either chosen parity of the entire path family containing those substitutions. It is valid even when the fixed maximizing path itself has the other parity. If there are no such passages their total charge is zero.

Take a maximum local bypass \(F_j\) when present and extend it to the target exterior through fixed real subsequent movements. In that path, independently variable raw terms on the two flanks and nonbare slots on the bypass route are pairwise private and whole. Their total maximum price is \(O(k_r)\). The physical edges between the sibling raw terms on the flanks number at most their number plus two, and are therefore \(O(k_r+1)\), since each has positive maximum. The bypass in the atom excluding both marker and continuing slot is a single logical path; its remaining bare steps are at most \(B\). Thus
\[
                           \max F_j\le C(k_r+1)+b_{\rm reset},
       \qquad 0\le b_{\rm reset}\le B.                           \tag{6}
\]
Here the actual number \(b_{\rm reset}\) on a maximum bypass suffices.

The same argument for a maximum movement \(U_j\), by extending its two real approaches using *one actual earlier exterior return* and fixed later movements, gives
\[
                           \Delta_j\le C(k_r+1)+b_{\rm pivot},
       \qquad 0\le b_{\rm pivot}\le 2B.                           \tag{7}
\]
Its two disjoint tracks contain at most \(2B\) total bare edges. This estimate is available even if that one movement is the only way to change parity along a chosen suffix, and even if the ordinary movement menu has very few lengths in the final parity. All real nonbare transits in the chosen realization are charged by their independent menus, not by assigning a nonphysical parity switch to a whole movement.

The top exterior \(T_0\) travels through the actual \(q\) return and the other top blocks of the real ring, not around a fictitious marker. Its independent full ordinary passages are charged by the same Pass 589 argument along the complete root-through path to the target. The number of real joins is at most the number of those other blocks plus two, by the serial ring decomposition. If there are no other blocks the exterior is the two-edge \(q\) return. Consequently
\[
                              \max T_0=O(k_r+1).                \tag{8}
\]
This uses the root ring, not an arbitrary exterior of unknown structure.

## 4. Chosen-parity maximum: at most one uncharged movement

Suppose parity \(r\) is attainable. Pick a length of maximum such parity in \(T_h\), denoted \(V_r\). By (3) this realization originates in either \(T_0\) or one local bypass \(F_j\), and then uses an independent suffix of movements. Call its complete originating menu \(A\). The whole family of sums of members of \(A,U_i,\ldots,U_{h-1}\) is physical in \(T_h\). We can bound the sum of the *unrestricted* maxima of these movements even if \(V_r\) uses different maximizing prices.

If \(A\) has both parities, fix one choice of each parity in \(A\); every member of the full sum of the movement sets maps into the prescribed target parity by selecting one of the two choices, with at most two preimages. Since the cardinality of an integer sum is at least one plus the sum of excess cardinalities,
\[
                          \sum_{i}(|U_i|-1)\le2k_r-1.
\]
If \(A\) is monochromatic and some movement \(U_j\) has both parities, fix a base price and one choice of each parity in that \(U_j\); exactly the same argument charges every other movement. If at least two such movements exist, repeat with a different pivot, and the sum of all excess counts is at most \(4k_r-2\). If every set is monochromatic, all sums have the same parity, which is \(r\) because the chosen length originates there; the sum of excess cardinalities is then at most \(k_r-1\).

Apply (4) to the charged nonplain movements. The only possible uncharged maximum occurs if the base is monochromatic and there is exactly one mixed-parity movement. Use (7) on that pivot. Thus, with \(D=\sum_{\rm nonplain}\Delta_i\) on this actual suffix,
\[
                           D=O(k_r+1+b_{\rm pivot}).              \tag{9}
\]
No requirement that every nonplain movement changes parity has entered. The originating maximum itself is \(O(k_r+1+b_{\rm reset})\) by (6) or (8).

## 5. Reverse cap reflection pays all its plain steps

Let \(n\) be the number of plain steps on the suffix, \(T=2n+D\), so \(t_i\le T\). By the ordinary parity theorem on each type E cap and \(t_i+C_i\subseteq T_h\), every such cap's maximum is \(O(k_r)\), regardless of the size or parity of the inherited outside return. This is the essential new simplification: the cap can be priced directly in the chosen final parity, rather than assuming it is small from saturation of a different menu.

The \(t_i+Q_i\) at E sites are distinct: if \(i<j\) gave equality, (5) gives twice the larger power. The values \(t_i+1\) at U sites are distinct. Two consecutive plain U steps are impossible, for (5) would be a square. Within any run of consecutive plain steps, \(t_i\bmod2\) is constant; there are at most \(D+1\) runs since every nonplain maximum is positive.

Consequently at most \(k_r\) E sites have \(t_i\equiv r\pmod2\), and at most \(k_r\) U sites have \(t_i\not\equiv r\pmod2\). The remaining U sites number at most \(k_r+D+1\) by the no-consecutive-U rule on runs of the first phase. Thus for
\[
                    I=\{i:\text{E site},\ t_i\not\equiv r\pmod2\}
\]
we have \(n-|I|\le3k_r+D+1\).

If \(I\) is empty this already bounds \(n\). Otherwise let \(S\) be the first power strictly greater than \(2\max_{i\in I}Q_i\), so \(S=O(k_r)\). At each \(i\in I\) put two arithmetic images
\[
                             t_i+Q_i,\quad t_i-Q_i+S.
\]
They are distinct. Two equal-sign images collide only if (5) gives twice one of their powers. An equality \(t_i-Q_i+S=t_j+Q_j\) forces \(t_j-t_i=S-Q_i-Q_j>0\), hence \(j<i\), and (5) gives \(S\). The same-site equality is excluded by \(S>2Q_i\). All the images lie in \([1,T+S]\) in the same parity opposite \(r\). There is room for at most \((T+S+1)/2\) of them. Therefore
\[
                    2(n-3k_r-D-1)\le n+(D+S+1)/2,
              \qquad n=O(k_r+D+1).                             \tag{10}
\]
Only the underlying cycles of (5) are physical; the images themselves are counting devices.

Summing (6)–(10), the selected parity maximum obeys
\[
                     V_r\le C(k_r+1+b_{\rm reset}+b_{\rm pivot}).
                                                                    \tag{11}
\]
Equivalently \(V_r=O(k_r+B+1)\). In particular a failure of a linear parity count on the physical maximum-price scale would require a genuinely large bare path in a single local reset or a large bare two-track movement at the unique potential pivot. Arbitrarily deep queues of small ordinary advances cannot cause such a failure.

A related useful form: if at some earlier \(P_i\) the actual exterior has both parities, then all subsequent nonplain maxima on any fixed chain to the target are charged by two fixed parity choices from that exterior. Applying the reflection directly to that suffix gives \(\sum_{j\ge i}\Delta_j=O(k_r+1)\), with no bare allowance at all. A type E plain cap already creates this binary parity availability in the next exterior. Any huge price further down then has to be inherited from some single bypass or the earlier exterior, not the accumulated movements.

## 6. From a chosen maximum to the unrestricted exterior maximum

For completeness the exterior parity-balance argument can be made directly, following the [central-path proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/parity_global.md#both-parities-on-every-edge-at-the-comparison-order). The actual exterior \(G\) is a real through network: every edge is on a port-to-port passage, with at most \(d+2\) originally low sites, where \(d\le1\) in the genuine minimum. Adding a port edge for connectivity only makes it 2-connected, because after removing a vertex each remaining site reaches at least one surviving port along a true through path. Never count that edge in a price.

If parity \(r\) occurs but its maximum \(m=V_r\) is smaller than \(V\), let \(Q\) be a true longest port path. If \(V\le2m+2\) there is nothing to prove. Otherwise mark as central the indices \(m<j<V-m\). Every proper return from a central site to another \(Q\) site has the same parity as its \(Q\) interval, for otherwise substitution gives a path of the chosen opposite parity retaining more than \(m\) edges. In each off-\(Q\) component meeting a central site the assertion extends to every pair of distinct labels by a first-hit approach to an internal passage. Such components have at least two labels and no odd cycle: an odd cycle would have two disjoint approaches to different \(Q\) labels, in the graph augmented only for connectivity, stopped at their first \(Q\) hits. The two arcs yield opposite parity. The artificial port edge cannot occur before a first hit since both ports lie on \(Q\). Thus these components have colorings consistent with the alternating \(Q\) coloring.

Keep \(Q\), chords touching central sites, and all the indicated components with their complete incidences. This is a genuine bipartite dyadic-free subgraph, with at most \(2m+d+4\) low sites, since every originally full central site retains its incidences. The [bipartite volume bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/physical_three.md), at order at most \(N\), gives \(V=O(m+d+1)\). If parity \(r\) is the maximum's own parity this inequality holds trivially.

If one parity is absent, \(G\) has no odd cycle at all: two disjoint links from its real ports to different hits on an odd cycle would provide both parities (the augmentation edge is not used because both ports are separate starting sites). Hence \(G\) is bipartite and its entire order is \(O(d+1)\) by the same low-site bound. With \(d\le1\), (11) proves (1) for both parities, also when one is absent. This argument is specific to an actual through exterior. It is not a parity-balance claim for a graph containing arbitrary unreachable pendant odd components.

## 7. Full deletion consequence and relation to the ceiling

At a rigid nonport observation \(P,y\), the full actual exterior price menu appears translated in the real receiver-deleted skeleton-pair menu, by the prior exterior visibility theorem. Apply (1) with the parity transported by the fixed internal linkage, which may depend on the observation: its maximum exterior price is \(O(k^{\rm obs}_r+B+1)\) for either chosen observation parity. A real maximum path in this observation uses at most one such exterior passage. It also uses at most \(B\) bare real skeleton edges, and the total physical prices of its independent surviving ordinary nonbare slots are \(O(k^{\rm obs}_r)\) by Pass 589, if there are any. If \(k^{\rm obs}_r=0\) such a nonbare slot is impossible, and the absent exterior parity is bounded as above. These estimates prove (2) without requiring the original maximum path to have parity \(r\). At a deleted port no exterior passage contributes; apply the latter two bounds directly.

Since all actual lengths are positive integers, the ordinary cardinality of that full observation is at most \(p\). Thus Mabel's [global sparse spine](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/sparse_spine.md) now transfers to a selected-parity cost \(C(k_r+B+1)\). In particular in a growing family with \(B=o(\operatorname{circ}(H))\), all nonport observations sufficiently sparse in *either specified parity* on the actual global circumference scale lie on the single inclusion chain of that theorem, at most two adjacent receivers per node, with a deeper observation in their common slot. This does not assume the existence of two incomparable macroscopic bodies as Pass 589 did. If the allowance \(B\) is itself macroscopic, the proof isolates the large bare price at a local route, a local two-track movement, or the bare part of the observed route. It does not discard that case. An absolute finite ceiling still needs a bound or a contradiction for these actual bare structures, and enough exact integer placement to realize a power of two.

## 8. Independent controls and status

[Arithmetic controls](CheckReversePrices590.js) checked 8,249 finite parity-charge choices (including monochromatic, single mixed pivot, and two mixed pivot cases), and 6,000 reverse phase/reflection cases with 123,880 plain positions and 111,984 reflection images. [Physical recurrence controls](CheckReverseExterior590.js) checked 250 nested actual graph expansions, 1,031 exterior recurrences, 9,694 actual price classes and 66 cap-cycle realizations. The temporary marker label in the control extracts the two real approaches only; the recurrence is compared to actual physical paths after removing the child. The generated control graphs may contain dyadic cycles. These checks validate arithmetic and wiring, not the asymptotic ordinary count or bipartite comparisons, whose written sources are cited. No unrestricted proof or counterexample.
