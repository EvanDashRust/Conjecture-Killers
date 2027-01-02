# From one short return rule to a bound on every block of comparable circumference and width

2 January 2027 UTC. This transfer is for an arbitrary physical subgraph of the 2-connected host. Its vertices may have lost an unrestricted number of incidences. The relevant low count for the final contradiction is the one in the **host**. The intermediate cycle through the retained block can use omitted labels, but only the single prescribed initial passage is kept.

## 1. The comparison to be proved

Let G be simple, dyadic-free and 2-connected of order \(n\le2N\), with the numerical one-defect comparison strict below N. At first take at most one site of degree below three. Fix a constant B. Consider 2-connected subgraphs K of G of circumference \(p_K\) and bag size \(w_K=1+\operatorname{tw}(K)\), with
\[
                          p_K\le B w_K .                          \tag{1}
\]
No bound on degree losses **within K** is imposed. Neither the subgraphs nor the links of a single subgraph are required to be induced in G.

Use [the terminal return construction](expander_terminal_congruence.md) with [the small-support selection](width_short_support.md), the [bounded private network lemma](finite_private.md#1-local-lemma), [frontier rank](expander_front_rank.md#1-lower-bound-for-any-edge-wave) and the [local short-span estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). The last uses the explicit partition for local logarithms. We keep its finite and arithmetic inputs, with [an alternative for the crossing step](restart_unweighted.md). Subject to those inputs, for **every fixed \(q>0\)** and all sufficiently large h the following holds.

For each K satisfying (1) with \(w_K\ge h\) one can select a genuine 2-connected subgraph \(B_K\subseteq K\) with
\[
           |B_K|\gtrsim_B w_K/\ln^3(2w_K).
\]
For **any** family of such K,
\[
                 \boxed{\displaystyle
                       \left|\bigcup_K V(B_K)\right|
                                   \ll_{B,q} n h^{-q}.}          \tag{2}
\]
In particular \(w_K\le C_{B,\delta} n^\delta\) for every fixed \(\delta>0\). The sum of \(w_K\) on a vertex-disjoint family with lower threshold h is \(O_{B,q}(n h^{-q})\) for every fixed q as well. Under [the quantitative rank estimate](expander_forward_spacing.md#5-a-quantitative-consequence), with its additional inputs, the right side of (2) can be taken to be
\[
                          C_B n\exp(-c_B\ln^{4/3}(2h)).            \tag{3}
\]
Thus (1) implies \(w_K\le\exp(C'_B\ln^{3/4}(3n))\) on those inputs. We have not evaluated the constants. The bound on a single K at a fixed polynomial scale needs only the global logarithms in the short-span estimate. A theorem forcing (1) at a polynomial width in every large minimum would suffice for an absolute ceiling. There is no such theorem in this calculation.

## 2. The precise geometric inputs

In K take \(h_K=\lfloor(w_K-1)/2\rfloor\) terminals by [the elementary selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). Use the construction in [the smaller support](width_short_support.md) with \(\eta=0\), say \(a=b=1/100\), and \(\xi=1/200\). Write \(L_K=\lceil\log_2(2h_K)\rceil\) and \(r_K=\lceil h_K^{1/2-\xi/2}\rceil\). Use the following two outputs of the [terminal return construction](expander_terminal_congruence.md).

* On a cleaned majority J of U with \(o(h_K/L_K^3)\) explicit losses and its allowed implicit prunings, take its central 2-connected block \(B_K\), anchors, and a modulus s with the potential rule on short passages avoiding only an explicit \(o(h_K)\) list as in [the station proof](width_residue.md#1-data). In particular (2) of that proof yields \(s\ll_B1\), uniformly over the original K. The arithmetic comparison for (2) of the present note uses this bounded divisor. It need not be the initial ordinary link modulus.
* For a **single** prescribed passage with distinct usable anchor ends of length at most \(r_K L_K^2\), open visits in \(B_K\) only in the at most two specified suppressed openings and no unsuppressed block edge, the closing test can use its corrected residue modulo s. This test allows any prior explicit exclusions outside \(B_K\) on that initial passage. In particular such passages cannot represent every residue modulo s at the same usable ends. Choose a dyadic strictly inside the supplied multiplicative target range and the one initial passage giving its required residue. Use only the return for that choice. In this assertion the other possible passages need not be available after selecting one of them.

For the size, the projection of terminal mass onto the anchor decomposition gives bag size \(\gtrsim h_K/L_K^3\) in the skeleton. Indeed a centroid bag of fewer than a sufficiently small constant times \(h_K/L_K^3\) anchors would still leave strictly more than half A in a component by (2) of [the support](width_short_support.md), including the previous explicit losses. A component missing all anchors is contained in one small private part, and the mass of any component containing an anchor was allocated in one branch of the decomposition, as in [the centroid proof](expander_physical_bags.md#2-bags-with-physical-masses). Thus the number of anchors and hence \(|B_K|\) have the claimed lower bound.

Every edge f of \(B_K\) lies on a true cycle in \(B_K\) of length \(O(r_K L_K)\). Take a link passage containing f, of length \(O(r_K)\) by private cleaning. Suppress that whole link and take a short alternative between its two anchors. Such an alternative exists by 3-connectivity, costs \(O(r_K L_K)\) by the [constant-rank cleaning](expander_gate_slabs.md#4-a-cleaned-graph) and lies entirely in the block by the one-joint property. This gives the cycle. The order for cleaning is at most \(h_K^{3/2-\xi}\), so only \(\ln(2h_K)\) enters.

## 3. A bounded private change cannot be reached

Take a finite family in (2), put \(J_0=\bigcup_K B_K\) as an edge subgraph, and use \(M=|V(J_0)|\). For \(j\ge0\) adjoin every simple cycle in G of length at most
\[
              D_j=\left\lfloor h^{2/5}/(j+1)^2\right\rfloor
\]
sharing at least one edge with \(J_j\), to obtain \(J_{j+1}\). The rounds used below have \(D_j\ge3\). The sum of all the allowed lengths is at most \(2h^{2/5}\).

Take a fixed integer k greater than every possible s in §2, increasing the initial threshold on h. No \(J_j\) can contain a connected open set W of bounded order at most \(D_k^*\) with full G stars at all its sites, each of degree at least three, with exactly two exterior contacts and a proper traversal carrying k independent unit changes as in [the private lemma](finite_private.md#1-local-lemma). Here \(D_k^*\) denotes the fixed bound in that lemma, unrelated to the round lengths. To see this consider two cases.

**A block has a site in W.** In that block no anchor is interior to W, since deleting its two exterior contacts would prevent that anchor reaching an A majority. All \(B_K\) sites in W therefore occur on complete link passages. Each such passage meeting W goes through both of its contacts. Hence all belong to the same link since different links with poles share at most one vertex. Substitution on the passage gives every residue at its two anchor ends, with its other portions unchanged. It costs \(O(r_K)+O_k(1)\le r_K L_K^2\), contradicting §2.

**Every block misses W.** Take an edge meeting W and trace a chain of overlapping cycles to an edge f of some \(B_K\). On the short cycle through f in §2, keep f fixed. To advance the other designation to an edge of the next cycle not yet present, take an arc of that cycle containing the new edge between consecutive visits to the current cycle. Its ends are distinct since an edge is shared. Replace the old arc missing f between those ends. This [marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices) produces a single simple cycle through f and the new edge. If the designated edge was present already keep the current cycle. Thus some cycle through f visits W at total price
\[
                         O(r_K L_K)+2h^{2/5}.
\]
On this cycle take the arc between successive \(B_K\) sites containing the traversal of W. The ends are distinct by the presence of f. It goes through the two different contacts of W, so the entire proper traversal can be replaced. No outside arc can have another W visit. All the thus obtained arcs have the same two block sites as ends and are otherwise outside \(B_K\).

Extend these ends to two different anchors inside the block. If both are anchors we are done. For a site internal to one link and another site at an anchor, take the appropriate side of a true through passage to a pole different from that anchor. For two internal sites of the same link take disjoint approaches from its poles by Menger in the link completed with an edge between the poles. Both poles are starts so that added edge cannot be used. For two different links choose usable starting poles by [the four-choice test](expander_physical_bags.md#3-two-edge-choices-with-physical-giants) with terminal weights. Each approach in one closed link costs \(O(r_K)\), even with arbitrary ends by splitting at the poles. These are the same approaches in every replacement, internally disjoint from the altered arcs. The resulting anchor passages thus give every residue at price at most
\[
                 O(r_K L_K)+2h^{2/5}+O_k(1)\le r_K L_K^2 ,
\]
again impossible by §2. The use of f throughout makes no claim that an arbitrary designated pair of edges of a large quotient cycle has simultaneous physical substitutions.

## 4. The joint rank bill

Let \(w_j=|V(J_j)|,\ e_j=|E(J_j)|\). Let \(b_j\) count actual sites of \(J_j\) missing any G incidence. By §3 and the bounded private test marking those sites and any true low vertex, \(b_j\ge c_0 w_j\) at a fixed \(c_0>0\) for large h. We use this input at arbitrary order up to \(2N\) with its own strict small comparisons. Also \(e_j\le C_0w_j\) uniformly. Indeed at strict order every subgraph is 2-degenerate by the numerical comparison. When \(w_j\ge N\), sample a quarter of its vertices and take expectations of the surviving edge count, using \(w_j\le2N\). Bounded sizes cost a constant. The number of components \(c_j\) is \(O(w_j\ln^3(2h)/h)\) because each contains an entire original block and the size lower bound of §2 is eventually increasing.

Write \(\tau_s(G)\) for binary cycle-space codimension at short-cycle length s. The [frontier formula](expander_front_rank.md#1-lower-bound-for-any-edge-wave) gives
\[
                e_{j+1}-e_j\ge b_j/4-c_j/2-\tau_{D_j}(G)/2 .
\]
Hence as long as \(\tau_{D_j}(G)\le c_0 w_j/8\), we have \(e_{j+1}\ge(1+\nu)e_j\) at a fixed \(\nu>0\). This argument uses parity only for the number of new physical edges.

For (2) suppose \(M> n h^{-q}\). Run \(J=\lceil C_q\ln(2h)\rceil\) rounds with \(C_q\) sufficiently large in terms of q and \(\nu\). Then \(D_j\ge h^{1/3}\) throughout at large h. By [local short-span decay](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), for fixed \(Q>3(q+2)\),
\[
          \tau_{D_j}(G)\ll_Q
             \ln(2h)/h^{1/3}+n h^{-Q/3}\ln^{O_Q(1)}(2h)
                         =o(M).
\]
Consequently all J rounds grow, and \(e_0\ge M/2\). This exceeds \(C_0n\) by the final round, impossible. This proves (2). To obtain the disjoint sum split into widths \([2^i h,2^{i+1}h)\), use (2) with \(q+1\) and the lower bound for each block size, then sum the convergent series. For an individual \(w_K\ge n^\delta\) it suffices to test \(h=w_K\) and \(q>1/\delta\). Global logs in the same bound are then \(O_\delta(\ln(2h))\).

For (3) use \(J=\lceil C_1\ln^{4/3}(2h)\rceil\) instead. Again \(D_j\ge h^{1/3}\). The [quantitative rank bound](expander_forward_spacing.md#5-a-quantitative-consequence) is
\[
                       \tau_{D_j}(G)\le 1+n\exp(-c_2\ln^{4/3}(2h)).
\]
If \(M>n\exp(-c_2\ln^{4/3}(2h)/2)\), the bound is \(o(M)\), also using \(M\gtrsim_B h/\ln^3(2h)\) for a nonempty family. Taking \(C_1\) large forces the same contradiction. This proves (3).

## 5. Scope

If a globally least ordinary graph has a cutvertex, work in either [actual one-defect lobe](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). A 2-connected subgraph lies wholly in one lobe. Both lobes have order N and their orders add to \(n+1\). Thus the bills extend to that minimum with at most a factor two, and to an order minimum with no cutvertex directly. The result allows any number of incidences to the same external sites and any overlap among the tested K in the union version.

For every fixed polynomial-sized width scale the circumference divided by width must therefore diverge. A large circumference by itself still need not force large treewidth or an internally expanding induced region with few real degree losses. Bounded width at all scales is also not excluded by this theorem. No absolute order ceiling follows here.
