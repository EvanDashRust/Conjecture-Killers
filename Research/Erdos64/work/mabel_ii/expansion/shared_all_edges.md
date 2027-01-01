# A simultaneous moment for adjustable returns at every physical edge

1 January 2027 UTC. This removes the per-vertex exceptions in [the spoke estimate](shared_spoke_moment.md). The argument uses [physical section packing](../section_packing.md), the [marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices), and a propagation cost paid by **local** connections on each star. There is a direct comparison with any simple-cycle basis. No vertex or edge degree bound and no edge tie-break are needed.

**Quantitative scope after Vivian Pass 804.** The comparison (1) needs only the stated fixed-parameter section packing. For its [arbitrary-order proof](../section_packing.md#4-arbitrary-order-by-literal-paths), assuming its compression and folded cover inputs, one may replace the disputed power path bound there by [Pass 806 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md). Indeed with section order bound D the number of retained logical sites and slots is \(O_D(nV^{-\rho})\), and total open slot order is at most D times the sum of the orders of their disjoint physical open paths plus D per slot. Apply that weak path estimate with \(\gamma=1/(4D)\) to get \(n\le n/4+O_D(n V^{-\rho}+1+b+n/N)\), forcing V bounded. The packing input still depends on the other compression, cover and finite hypotheses there. Statements (2)–(3) additionally require the indicated **uniform** basis moment and local rank tail. They do not follow from Pass 806 alone.

## 1. Statements

Let G be either actual order minimum, of its own order n, using the [one-defect comparison](../../astra63/terminal_comparison.md#exact-reduction). Fix integers \(J,r\ge1\). For each edge e, let \(a_e\) be the least order of a support for a genuine simple cycle containing e with r pairwise disjoint copies of **one** ordinary two-port body of maximum true through price at least J. All copies avoid the endpoints of e. Each can use any of its actual through paths independently, with the rest of the cycle fixed including e. Count the entire copies in the order. The resulting prices include an interval of width r by [unit changes](../../astra63/spare_unit.md).

For every sufficiently large n, every \(w>0\) and **any** simple-cycle basis \(\mathcal B\) one has
\[
                   \boxed{\quad
         \sum_{e\in E(G)} a_e^w
                     \ \le\ C_{J,r,w}\sum_{C\in\mathcal B}|C|^{1+w}.
                        \quad}                                    \tag{1}
\]
The lower order threshold here depends only on \(J,r\). With \(p=1/(1-\delta)>1\) as in [the minimum-basis theorem](expander_basis_moment.md#1-statements), this gives for \(0<w<p\)
\[
             \boxed{\sum_e a_e^w=O_{J,r,w}(n).}                   \tag{2}
\]
In particular there is a superlinear order moment, including **all incidences of all high centers** at once. No compatibility across the separately chosen cycles is claimed in this assertion.

More specifically for \(L\ge3\),
\[
           \#\{e:a_e>L\}\ll_{J,r}
                         n L^{-p}\ln^{2p}(2L),                     \tag{3}
\]
using the local-class estimate in [the simultaneous turn proof](shared_turns.md#2-splitting-the-vertices-before-measuring-rank). A separate application to a prescribed star can have different constants. The activation cost includes the sites of every unused alternative of the specified r bodies.

## 2. A seed that works even when the prescribed edge is internal

Begin with G 2-connected. Let A be the order coefficient in [the physical section theorem](../section_packing.md#1-statement) at \(J,\max(3,r)\), increased to at least two. Choose an integer \(b>\max(6A,r+2,3)\) and invoke the same theorem at \(J,b\). Denote its constants by \(A_*,D\), increasing \(A_*\) to at least two. Call the resulting eligible ordinary bodies W **seeds**. Require their nonports to have all G incidences in W. Each seed has order at least b by the b disjoint sections on its terminal passage, and order at most D and strictly below N. One can take all eligible such bodies. They exist at sufficiently large n since at most one mark is needed on G and \(n/N\le2\).

Every edge e of a seed W has \(a_e\le D\). Apply the first invocation inside W, marking both W ports and both ends of e. Since \(|W|>6A\) and \(|W|/N<1\), it supplies a smaller eligible body B off those marks. All nonport stars in B are still full in G. Take a simple cycle in W through e and one edge meeting a nonport of B, possible by 2-connectivity. It crosses B between its two different ports since e has both ends outside B. Insert B's terminal passage with r variable copies. The enlarged support stays in W.

For e outside W, a simple cycle using e and an edge meeting a nonport of W likewise admits a variable W passage. In this case W supplies b copies. Even if an endpoint of e coincides with a port of W, we can discard at most two affected copies and retain r of one type. The replacements preserve e and both its endpoints.

## 3. A weighted distance on edges

Use the graph on original edges in which a step from one edge to another can use any simple cycle containing both, paying its physical length. Let \(g_e\) be the least total price to reach e from an edge of any seed. Thus \(g_e=0\) on every seed edge, and all costs are finite by 2-connectivity. Then
\[
                            a_e\le D+g_e .                       \tag{4}
\]
For clarity, a walk in this auxiliary graph is not itself the cycle. Take a chain of cycles realizing the cost, consecutive ones overlapping on edges. For an e outside the starting seed W, take the last member meeting an edge of W. It is mixed, since e is outside W or the subsequent overlap is outside W. On this member project the whole W passage onto one formal marker joining its two ports. A pair of parallel edges may be used in this test.

Move the current marker-containing circuit along the remaining chain. At each step the current circuit and the next cycle share an edge. To acquire the required next edge if absent, take the arc of that cycle containing it between consecutive contacts with the current circuit. There are at least two contacts due to the common edge. Replace the arc between these contacts that misses the marker. The result is one simple circuit through the marker and the newly required edge, with length increase at most the length of this step's cycle. No later cycle uses a W edge or a nonport site of W. The final exterior therefore fits in the total chain price. Reinsert the actual W traversal of §2, proving (4).

## 4. Charging the frontier of long distances

For each vertex x let \(b_x\) be the least length threshold at which its incident edges form one local class, joining a pair when it occurs together at x on a simple cycle at or below the threshold. These are the local classes of [shared turns](shared_turns.md). In particular
\[
                 b_x\le\max_{C\in\mathcal B,\ x\in C}|C|,
                 \qquad \sum_x b_x^w\le\sum_{C\in\mathcal B}|C|^{1+w}.
                                                                    \tag{5}
\]
Indeed any two edges of the star lie on a cycle, by joining their other ends off x. Hence the projections of the basis vectors onto this star span all even vectors. The graph of their two-element supports must be connected. A bipartition with no crossing pair would impose one more parity constraint.

For real \(t\ge0,\ R>0\), let \(F_t\) be the graph on the edges of price distance \(g_e>t\), dropping isolated vertices. Write \(m(t)=|E(F_t)|\), \(B(R)=\#\{x:b_x>R\}\). Mark the vertices of \(F_t\) missing any G incidence, every cutvertex of \(F_t\), and any original low vertex in \(F_t\). The number \(d_t\) of sites of the first two kinds together satisfies
\[
              d_t\le2\big(m(t)-m(t+R)\big)+B(R).                 \tag{6}
\]
To see this, take a site x of \(F_t\) with \(b_x\le R\) and no incident edge in the displayed price window. If all its G edges have \(g_e>t+R\), every cycle of length at most R containing an incident edge lies wholly in \(F_t\), by the triangle inequality of the edge distances. The local connectivity chains therefore join all incident edges through a single nonbridge block of \(F_t\), so x is full and is not a cutvertex. Otherwise its star is split between \(g_e>t+R\) and \(g_e\le t\). Along a local chain some adjacent pair has distance difference greater than R, impossible. This charges a window incidence for every remaining x. The whole local chain need not have total price R.

If \(m(t)>0\), then \(d_t\ge1\), since \(F_t\) is proper by the seed and G is connected. The section theorem at \(J,b\) with the indicated marks has **no** eligible body off its marks in \(F_t\). Such a body would have full original nonport stars by the marking and be a seed in G, although all its edges have strictly positive distance. Consequently
\[
          |V(F_t)|\le A_*(1+d_t+1+n/N)\le5 A_* d_t.
\]
Every subgraph here has at most twice its order in edges by ordinary minimality, removing a vertex of degree at most three first if its order equals the minimum. This and (6) give
\[
                m(t+R)\le \rho m(t)+\tfrac12 B(R),
                 \qquad \rho=1-1/(20A_*)<1 .                   \tag{7}
\]
This is also true for the empty graph. The count of **distinct** missing-star sites, including all cutvertices, is essential at unbounded degree.

## 5. Moment and tail

For fixed \(w>0\), choose \(1<\lambda<\rho^{-1/w}\). Set \(R=(\lambda-1)t\) in (7), then integrate against \(w t^{w-1}\,dt\) for \(t>0\). These are finite sums of elementary integrals. This yields
\[
      (\lambda^{-w}-\rho)\sum_e g_e^w
                      \le\frac{1}{2(\lambda-1)^w}\sum_x b_x^w .
\]
Use (4) and (5). The term \(D^w |E(G)|\) is absorbed since a basis covers every edge in a 2-connected graph. This proves (1). Take a minimum total length basis for (2).

For (3) use the same \(\lambda\) with \(w=p\) so \(\rho\lambda^p<1\). By [the local parity estimate](shared_turns.md#2-splitting-the-vertices-before-measuring-rank), \(B(R)\ll n R^{-p}\ln^{2p}(2R)\) at \(R\ge3\). At bounded R use the trivial bound n. Iterate (7) backwards from t, with successive inputs \(t/\lambda^j\) through scale one. The errors sum to \(O_{J,r}(n t^{-p}\ln^{2p}(2t))\) by the geometric ratio \(\rho\lambda^p\). The remaining term is \(O(n t^{-p})\). Apply (4), absorbing bounded cutoffs. At the ordinary cutvertex, apply all statements within the two actual lobes, requiring seeds to avoid the original low vertex there. Both lobes have order \((n+1)/2=N\) and their simple-cycle bases split. The same bounds therefore hold on G.

The price moments show ubiquity of adjustable **individual** returns. The constants in these estimates vary with the activation requirement. No comparison between the fixed part of the return and the order of its selectable interval has been deduced.
