# Half-density exclusion for mixed four- and eight-edge hub spokes

Consider a unit-edge spine with \(n\) ordered sites in a dyadic-free physical graph. A served site \(i\) has a private arm to a designated member of a set \(X\) of \(h\) exterior hubs. Each arm meets the spine only at its served site and meets \(X\) only at its designated hub. Supports of different arms are disjoint except for the possible shared hub. Two arms at different sites together with the intervening spine give a simple cycle if their hubs agree and an internally \(X\)-avoiding simple passage if their hubs differ. Use the [equal-price link bound](external_vertices.md#recovering-the-real-endpoints) when charging passages. That bound holds in general by the dyadic-free average-degree theorem, and in the least-counterexample setting by a smaller-graph comparison.

Let all \(r\) arms have a selected price \(p_i\in\{4,8\}\). At each of all but \(f\) sites, suppose there are prices \(q+s,q'+t\) of size at most \(K\), where \(q,q'\ge2\) are powers of two and \((s,t)\) can be any of
\[
             (-2,-1),\qquad (-1,+1),\qquad (+1,+2).
\]
The powers and the type may vary with the site. For fixed \(K\) there are constants \(\epsilon_K>0,C_K\) such that
\[
              r\ \le\ (1/2-\epsilon_K)n+C_K(h+f+1).
\]
The argument is written and uses a finite exhaustive certificate. It has no new Lean replay.

## Which arms supply the costs

Assume each nonexceptional arm is connected and dyadic-free, has two distinct specified ends, and every nonterminal has internal degree at least three. Suppose its order is at most \(K\) and strictly less than \(N-1\). Remove the \(e\) terminal leaves, where \(0\le e\le2\), and replace each removed terminal by its inward neighbor as new port. A coincidence of these two ports, including removal of one leaf directly adjacent to the other port, precludes the original transit of length four or eight. All surviving ports thus have degree at least two, and all other sites retain degree at least three.

In this core three separate comparisons supply costs \(q_0-2,q_1-1,q_2\), with the powers allowed to differ. Add a fresh two-edge path between the ports. The smaller resulting graph has at most one bivalent vertex, the fresh intermediate vertex. Its dyadic opens to a simple path of length \(q_0-2\). Adding a missing terminal edge gives \(q_1-1\), and an existing terminal edge already gives \(1=2-1\). A shared neighbor gives \(q_2=2\); otherwise merge the ports after removing their mutual edge if present. The new graph is simple and the merged degree is at least two even if the edge was removed. A forced dyadic through the merger uses one port on each side, since otherwise it would occur in the original graph, giving a physical transit of length \(q_2\). These are the order comparisons in [terminal_comparison.md](terminal_comparison.md). Restore \(e\) leaf edges to shift all three prices by \(e\). Omitting the unshifted power term leaves exactly the two shifts in the theorem. The selected 4- or 8-edge price may be any actual transit.

## Local equality under half-density

For any fixed cost \(D\) that is a power of two, all collisions of two private arms with intervening spine distance giving total \(D\) affect \(O_D(h+1)\) possible sites in the spine. Take a maximal subfamily with disjoint closed spine intervals. Off-spine interiors are disjoint by privacy, so different-hub members are charged to the equal-price link bound, and same-hub members are already forbidden cycles. Every remaining interval hits a chosen one and lies within \(D\) sites of it. Costs do not need to agree within an individual arm, only the tested physical total.

Let \(A=\{i+p_i\}\) and \(B=\{i-p_i\}\) be the plus and minus images of the served sites. Repetitions within either image imply a collision of total \(2\max(p_i,p_j)\). Thus both images have size \(r-O(h+1)\). For \(D=32,64\), a point lying in both \(A\) and \(B+D\) would also give a collision of total \(D\). The inequality \(D>2\max p_i\) fixes the physical ordering of the two tips. This yields \(2r\le n+O(h+1)\).

If the strict theorem fails, take a sequence with \(n\to\infty,\ h+f=o(n)\) and \(r/n\ge1/2-o(1)\). Indeed any violation with proposed constants \(\epsilon=1/j,C=j\) has this property by the preceding upper bound. Around a uniformly sampled spine site take a local weak subsequential limit of the finite-alphabet words recording service, its chosen power, and the two bounded additional prices and shifts where available. Endpoints, exceptional sites, and every fixed-radius neighborhood of the finitely many bounded-price collision errors have vanishing density. For each of \(D=32,64\), \(A\) and \(B+D\) now partition the entire line: overlaps are negligible by the conflict test, and missing sites are negligible by the lower density of the two images. Image multiplicities are one. These are local statements, valid simultaneously at every integer almost surely. It follows that \(A\) and \(B\) both have period 32 and are complements. Write \(R=A\bmod32\).

For either additional price \(a\le K\) at a served \(i\), choose a fixed power \(D>K+32\). If \(i+a\) were in \(B\), then \(i+a-D\) would also be in \(B\), giving a prohibited physical total \(D\). If \(i-a\) were in \(A\), then \(i-a+D\) would likewise be in \(A\). Hence
\[
                  i+a\bmod32\in R,\qquad i-a\bmod32\notin R .
\]
The observation holds for the chosen baseline price as well. All small exact dyadic conflicts between an additional price and another tip's baseline are prohibited in the limiting layout.

## Exhausting possible layouts, including nonperiodic input graphs

The baseline matching sends the minus position \(i-p_i\) to the plus position \(i+p_i\), a positive displacement of 8 or 16. It preserves each residue modulo eight. By bounded displacement, plus and minus counts per period within each such residue are equal: count in an interval of many periods and discard the boundedly many endpoints. Each of the eight residue classes therefore has two plus and two minus positions in its period of four slots.

In each class the matching is uniquely determined on the infinite line from its four-slot word. If plus and minus alternate, each minus only has the next plus available, so the jump is one slot. If the minus slots are consecutive, rotate to the repeating order minus, minus, plus, plus. The first minus can only reach the first plus and the last plus can only be reached from the second minus, so both jumps are two slots. This proves actual periodicity of the **selected baseline tips and powers** even when all additional prices and the finite input graphs are nonperiodic. Discard words in which two baseline edges have the same midpoint.

The six ways to choose two plus signs in each of eight four-slot classes give \(6^8\) words. Rotations preserve every test. For a baseline template and a served residue \(i\), test all possible additional prices \(q+s\) for each needed shift. The representative powers \(2,4,8,16,64\) suffice: all powers at least 32 give the same positive and negative endpoint residues and costs greater than 16. Keep a price only if it has the required image orientation and cannot form a cycle or passage of total 4, 8 or 16 with a baseline at either sign of the positive required gap. As baseline sites and powers repeat, this last test needs no periodicity assumption on the additional choices. Failure at one residue means no choice at that site realizes the necessary two prices for any leaf type.

The checker counted 52,496 rotation classes, 5,008 with distinct baseline tips, and 295 in which every tip still allows one of the three pairs by residues alone. None of the 295 survived the exact small-price tests. This excludes equality in the limit and establishes the inequality. Run `python mixed_power_hub_density.py` for the integer enumeration.

This excludes adjacent low powers \(\{4,8\}\) for half-density ordinary spokes. The [mixed modular scaffold](equal_power_hub_density.md#why-an-arm-dependent-power-is-a-substantive-change) shows that the second shifted-power comparison can be necessary. General variable bounded powers and the extraction of suitable private arms remain separate obligations.

