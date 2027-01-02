# Transfers to the expansion contradiction

See [the ledger](DependencyMap.md) for exact revisions and the names E, F, B, P, T and T+. All graph orders in a local application refer to physical vertices unless a minor is named explicitly.

## Choice of theorem

| Route | Sufficient evidence on growing induced X, \(u\le 2N\) | Extra input |
|---|---|---|
| E | \(\alpha u^b\to\infty,\ d=o(\alpha u)\) for a fixed \(b<1/2\), \(b>0\) | M/expander_half.md |
| F | \(t\ge1\) integral, \(\alpha\ge 1/t,\ u\ge 2^{50000}t^3L^3,\ 128td<u,\ L=\lceil\log_2(2u)\rceil\) | M/expander_finite.md |
| B | \(\alpha\ge cu^{-a},\,0<a<1/2\), \(d=o(u),\ d=O(\alpha u)\), a block on at least \(\beta u\) sites for fixed \(\beta>0\) | fixed-modulus input in addition to the price and expansion construction |
| Strict upper | \(\alpha u^{a_*}\to\infty,\ d=o(\alpha u)\), \(a_*=1/(2-\zeta)>1/2\) | P plus M/expander_beyond_half.md, including moment and shorter trial hypotheses |
| T | same block and loss assumptions as B, exponent up to \(A=1-1/(2+\eta)>1/2\) | M/mass_terminals.md §2 and M/expander_terminal_majority.md |
| T+ | violation of a simultaneous terminal, minor, depth or pair inequality below | all the extra dependencies in M/terminal_endpoint.md |

For the strict routes M uses \(0<\delta\le1/4,\ e=(\delta/4)^2/10^5,\ \eta=e/8,\ \zeta=e/32\). No numerical \(\delta\) is assumed. An upper estimate with an unevaluated constant at a fixed exponent does not exclude matching that power with a smaller constant. Either divide as in [§3](BridgeTheorems.md#3-a-direct-lower-certificate-with-no-structural-transfer), or use an available strictly larger exponent. In B and T the relative low-count conclusion is a divergence, so a fixed positive lower coefficient is enough. Do not invoke B on a region with no large block.

## One cut instead of all sets

[Theorem 4](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target) converts a lower bound for **balanced** cuts alone into the small-o ratio in E. The returned graph has more than half the original order and is induced. It may be damaged. The threshold at every step includes all damage that the current cut could inherit. In particular this gives a converse inequality requiring neither P nor the large-block theorem. For an explicit finite certificate use §6 there.

For \(u\to\infty\) with \(\alpha\ge c u^{-a}\) and \(d=o(u^{1-a})\) the converse price is \(\mu(X)\gtrsim u^{1-a}\), which divided by \(d+u^{1-b}\) diverges for \(a<b<1/2\). This also explains the sense in which the two versions of the primary target coincide. In the other direction (6) need not imply \(d=o(u^{1-b})\) **at that same exponent**. If a power lower bound and an absolute damage upper bound at the same exponent are desired, an intermediate exponent works when there is power separation. In full generality (6) itself is a valid contradiction and avoids an unwarranted power separation.

## Opposing blocks and matching unions

In M/opposing_blocks.md take \(\rho=1-\gamma\) and \(g(v)=R^{-\rho}v^{-\gamma}\). At \(\alpha\gtrsim g(v),\ d\ll\alpha v,\ d=o(v)\), B needs \(v^{a-\gamma}\gtrsim R^\rho\) on one of the large induced blocks. The difference between the exponent \(\rho/(a-\gamma)\) and 1 is \((1-a)/(a-\gamma)\). It tends to 1 as \(a\uparrow1/2,\gamma\downarrow0\). T reduces that limiting gap to \(1/(1+\eta)\). In a bounded-price string BC-STRONG removes a separate possible loss, since \(g_{\rm blocks}\le K+1+\min d_i\) by [Proposition 2](BridgeTheorems.md#2-the-additional-force-of-bc-strong-off-balls). It does not scale the order of a *single* constituent up to \(R^{\rho/(a-\gamma)}\). A block of order \(O(R)\) even with two contacts is consistent with the scalar lower selection.

For a partition into connected cells of orders in \([cT,T]\) with a uniform cap on distinct inside contacts, the M/matching_union.md lower test is a matching bigger than \(k^\rho\) on **every** union of k cells up to a constant multiple of \(T^{(1-a)/(a-\gamma)}\), with enough cells. Its more general hypothesis requires internal expansion and control of contacts lost on rounding. The minimum-cover proof restores actual physical sites, ensuring \(d\le1+\lambda |U|^\rho\). It gives a bounded ratio which may need B. Large numbers of incident edges at a hub do not imply the matching. Theorem 4 avoids rounding inside cells if a whole induced union already has expensive balanced physical cuts and much smaller external damage.

## Width, terminal and depth charges

Keep the two derivations separate. A superlinear bag cost at any \(1<p<2\) can be tested by the lower descent M/shared_tree_descent.md and B with \(1-1/p<a<1/2\). The upper moment at \(p<2\) is also obtained from the full marked partition following E, without B. Using T one can take \(1<p<2+\eta\).

For a physical model of a simple minor J on M sites put \(t=n/M\), charging unused sites as well. Write \(f_k\) for the fewest deleted sites plus summed **actual** exterior occurrences needed for nonadjacent groups of size at most k in J. M/minor_lower.md obtains \(f_k\ll_p M(t/k^{p-1})^{1/p}\). A useful lower certificate is a fixed positive contact fraction for every set of size through k in the minor, where \(k^{p-1}/t\to\infty\). Indeed if the deletion has order y, the distinct exteriors cost at least \(c(M-y)\). For a fixed c, if \(M_k\) is the greatest order of a minor with \(f_k\ge cM_k\), the simultaneous test is
\[
                         \sum_{k=1,2,4,\ldots} k^{p-1}M_k=O(n).
\]
The comparison scale for any *one* high-cost minor is the largest k still having that cost. It may use entirely different models elsewhere. No minor length is a physical cycle length.

T chooses \(\lfloor\theta|L|/16\rfloor\) terminals in a prescribed pool L under outside expansion \(\theta\le1\). Deleting j through one third of that list retains all but j in a component retaining all but \((1+1/\theta)j\) vertices. A robust terminal set in an actual 2-connected test at \(m=O(h^{2+\eta}), d=O(h)\) is forced by terminal majority into a component of order \(O(h)\) containing \(\Omega(h)\) initial low sites after \(O(h/\ln^5(2h))\) deletions. Force retention of \(\omega(h)\) mass at those losses or avoid that many original low sites to contradict this alternative. The terminal list alone is insufficient.

Under T+, at \(p=2+\eta\) one has \(f_k=o(M(t/k^{p-1})^{1/p})\) at growing k. In particular \(k\asymp t^{1/(1+\eta)}\) now suffices for a linear opposite price. In M/shared_depth_endpoint.md the previous deletion becomes the new terminal list. At depth cap h the total cost is \(o(n/h^{p-1})\). A family of subgraphs with depth above \(4h\) and pair load at most one has total weight \(o(n/h^p)\) by M/shared_sparse_torso.md. The actual common set of at most \(o(n/h^{p-2})\) virtual pairs is charged at least \(h^2/49\) times inside every such physical support. One can use different depths with \(2\le q<p\) in the strong moment there. Do not use the endpoint strong moment.

The [nested examples](Obstructions.md#4-even-two-sided-polynomial-growth-and-a-local-power-path-saving-can-coexist-with-failure) have tree decompositions with bounded bag order and bounded adjacent overlap sum at every node, hence \(O(n)\) moments for every fixed power. Their modules have tree-depth \(O_B(1+j)\) at j generations by deleting one bounded bag per level. At a depth h one can delete the ports of every cell at generation \(\lfloor h/C_B\rfloor\) above the bottom and leave the cell interiors as groups, with total cost \(O_B(n B^{-\lfloor h/C_B\rfloor})\), or use no deletion if the graph already fits. Only the three ports in the cell need be charged as its exterior. This makes all of the above polynomial-scale tests compatible with the geometric obstruction. It does not model the additional physical comparisons.

## Real terminal pairs

M/radial_same_pair.md gives \(p_{xy}\ge2d_{xy}-8-3z\) at **some** proper label pair. It uses lengths, not a full interval. M/label_signed.md §5 under its additional guarded inputs gives a full interval of excess at least \(\gamma d_{xy}-\epsilon p_{xy}-J_\epsilon(1+z)\) at one actual pair. On disjoint open components with a common exterior label set, nonnegative offers form a forest including exclusion of parallel pairs. A single component cannot be reused on that circuit. This is useful at a separator with many components, but a single connected child of unbounded detour ratio remains possible. V841 now records that the broadened two-receiver numerical example fails the newer eligible comparison. The single-receiver window example survives the listed scalar tests. Neither numerical outcome decides physical realizability.

## Short-cycle update

This uses M at [f0461c2](https://github.com/EvanDashRust/Conjecture-Killers/tree/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion), files cycle_neighborhood.md, cycle_reach.md and double_tree.md. Take the exact path, generator and quotient hypotheses there. At \(R=\lceil n^r\rceil\), \(1/q<r<1\), put
\[
        q=1+1/(1-\delta),\quad \rho=\delta q/(q+1-\delta),
        \quad g(r)=r+\rho((1+1/q)r-1/q).
\]
For any \(\xi<\min(1,g(r))\) the relation of lying on a common physical cycle of length at most R has vertex connectivity at least \(n^\xi\) eventually. For \(g(r)>1\) the proof of §2 there actually gives completeness at sufficiently large n. A missing pair would be a separation with both sides singletons and would require more than n intervening sites.

**It suffices to control load at one most economical balanced physical separation.** Take \(G=H\), \(n=N\), and \(S\) attaining \(\sigma(H)\). If \(|S|\ge n/8\) the balanced theorem already applies at large n. Otherwise group the components of \(H-S\) into two nonadjacent sides A,B with \(|A|\ge n/4\), \(|A|\le n/2\), \(|B|\ge3n/8\). Fix \(1/2<\xi<\min(1,g(r))\). Unless \(|S|\ge n^\xi/2\), the bipartite cycle relation between A and B has a matching of at least \(n^\xi/2\) pairs. Indeed a smaller cover plus S would disconnect that relation on H while leaving both sides nonempty. Either arc of each realizing cycle crosses S. If just a constant fraction of this matching can be assigned first S sites with load \(O(n^\theta)\), for **one** minimizing S and grouping and \(\theta<\xi-1/2\), then
\[
                  \sigma(H)\gtrsim n^{\xi-\theta}.
\]
Choose \(1-\xi+\theta<b<1/2\) (positive) and apply [Corollary 5](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target) and E. This relaxes the scope of the all-sets first-exit test. It needs no T or T+ estimate. At \(r=1/2-\delta/16\) one can take \(\xi=1/2+\delta/16\) directly from M. Increasing r allows a larger exponent for load at the cost of longer cycles. In the complete regime take a linear matching and any \(\theta<1/2\). Even a fixed positive fraction of all the needed pairs is not a claim of disjoint cycles.

A separator load test formulated only at the selected S must also confront the elementary converse. If \(\sigma(H)=o(n^{\xi-\theta})\), **every** assignment of those pairs overloads by pigeonholing. A derivation from the physical cycles, independent of this cut count, is still missing. The construction in M/double_tree.md shows that the cycle relation by itself cannot give it.

M/two_shores.md instead finds a single actual cycle with any fixed number of independent unit changes on each side when both sides are large relative to the cut. Its cost includes \(|S|\) and an \(n^{1/q}\) term up to logs. M/radial_cut_forest.md removes components of total minimum price \(O_R(|T|+\sum z_i)\) under a bounded ratio \(P_i\le R D_i\), leaving a forest on the entire incidence lists. The other components can have unbounded ratio. Neither result yet gives the necessary matching load. These are further written inputs and are distinct from the purely combinatorial [cut catalogue](CutAccounting.md#4-all-arities).
