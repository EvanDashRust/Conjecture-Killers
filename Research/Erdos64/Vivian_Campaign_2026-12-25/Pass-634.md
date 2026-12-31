# Pass 634 — quantitative rank cuts inside the macroscopic silent receiver

31 December 2026 UTC. **Unrestricted problem OPEN.** We use Mabel's new [large-destination reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/ded676d461119f93368c122e6d923840c7b23f9c/Research/Erdos64/work/astra63/large_destination.md) and [quadratic receiver theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ded676d461119f93368c122e6d923840c7b23f9c/Research/Erdos64/work/astra63/quadratic_receiver.md), which close a major gap in [Pass 632](Pass-632.md): the entire macroscopic-private-component branch forces the same bare bipartite receiver geometry, even with unboundedly many exterior labels. The new deductions below concern the genuine affordable final pieces inside those large components. We derive a quantitative cut rank on the bare path, independent sparse subregions at a smaller scale, and a bank of actual weak raws below that smaller scale. No identified labels are used in combining the independent ordinary price tests.

## 1. Setting and claims

Let H be the original raw prefix cutoff at the extremal sparse ratio, \(K_\sigma=o(H)\) its prescribed parity count. Suppose the linear bank of private components W with whole proper maximum \(\Omega(H)\) survives. By Mabel's large_destination and quadratic_receiver theorems, retain \(\Omega(H)\) disjoint final pieces E with entrances u and the **same actual opposite receiving label y**. Every slot in each E-region is bare except possibly the final slots at y. The bare graph \(F=E+u\), before adding the other contacts, is connected and bipartite. There are boundedly many boundary labels, and \(d=o(H)\) marked internal sites at which stars are missing. The maximum proper u-to-label passage is \(t=\lambda H+o(H)\) with fixed \(\lambda>0\), and the proper u,y menu contains \(\Omega(H)\) entries. All its entries lift with one fixed cheap prefix and original fixed rail/exterior translation. Let k count the entries of the desired parity, \(1\le k\le K_\sigma\). An active base is a site of E having a nonbare slot to y. Each such slot has true maximum at most \(k/\kappa\) by the parity count on that slot. All other edges at y from E are bare.

Mabel gives \(|E|\gtrsim H\exp(cH/K_\sigma)\) and hence the degree of y is at least \(c_J H^2\exp(cH/K_\sigma)\) in slots of maximum >J for every fixed J. Our new results are:

1. Every simple path in F has at most \(Ck\) active bases. More strongly its actual arm-price windows on a rooted half give a disjoint-price packing budget. The exponential population of high y slots is not available on a single path even as a set of distinct bases.
2. Take the longest bare u-to-active path P in Mabel's construction. Its size \(m=\Theta(H)\) and entire ordinary path menu has at most k entries. The rank of vertex-disjoint real connections across **any cut** in the order of P, with no restriction on their prices or lengths, is at most
\[
                         S=C H^{2/3}(k+1)^{1/3}.                 \tag{1}
\]
3. There is a simultaneous partition of P into \(t'\to\infty\) short consecutive classes, a cut B, and private smaller regions with the same actual y, for which every retained class has length \(\ell=\Theta(H/t')=o(H)\), its own full ordinary terminal count is \(o(\ell)\), the local boundary bill is \(o(\ell)\), all y-slot maxima are \(o(\ell)\) on those pieces, and linearly in \(\ell\) many private approaches to actual active y bases are necessary. The local variations add independently across the classes: the sum of their excess counts is at most k-1 in the **one** original ordinary menu. A quantitative choice of t' and boundary bound is given below.
4. Pass 632's weak-slot arithmetic yields exponentially many independent *smaller* weak raws in the macro branch too. On each retained class the raw maxima are \(o(\ell)\); globally for every fixed lower band L, a private bounded-band cycle bank in the original root has at least \(c_L H^2\exp(c H/K_\sigma)\) members. No graph-order or raw-maximum upper bound has been proved.

### Scope

This is a localization into smaller **bare one-apex deletion** tests, not a descent to smaller ordinary raws having guaranteed sparse parity. The distinction is essential, particularly at the cut labels shared between classes. Their physical stars are counted as boundary, not joined repeatedly on a real traversal.

## 2. A path cannot traverse the exponential active bank

For any simple path V in F take an approach from u to its first hit on V (trivial if u lies on V). Choose one of the two portions of V from that first hit, in the orientation with at least half its active bases. The approach and the portion form a real simple rooted path. Their concatenation avoids y, all slot interiors at y, and the other exterior labels.

At any active base at coordinate i in this rooted path (including the cost of the approach), fix the preceding path prefix. All its choices of the correcting parity on the actual final slot give at least \(\kappa p_i\) different prescribed u,y prices in \([i,i+p_i]\), where \(p_i\) is the true slot maximum. They are genuine proper prices of the piece, with the cheap prefix *outside* E unchanged; thus all are counted by the same k. The coordinate i is integral and all base positions on the path are distinct. Greedily select disjoint closed price intervals in decreasing length. They contain disjoint sets of prescribed prices, so their total p_i is at most \(k/\kappa\). Their triple enlargements contain all original starts, giving at most \(4k/\kappa\) starts on this rooted portion. Doubling pays the other half of V. In addition this proof bounds the sum of slot maxima on **any** such disjoint price-interval selection, not just on a maximum path. It does not bound the sum of maxima when their intervals overlap. 

Consequently the giant active population of quadratic_receiver cannot be used together even as distinct bases on a bare path. This also holds on arbitrary smaller subgraphs of E with the same genuine correcting menu at u. The proof never uses a "path" with the same y occurring more than once.

## 3. Explicit sparse rank along the ordinary path

Use the longest path P from u to the useful active endpoint chosen in [quadratic_receiver §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/ded676d461119f93368c122e6d923840c7b23f9c/Research/Erdos64/work/astra63/quadratic_receiver.md#2-growth-on-a-final-section). For any ordinary u-to-endpoint path in F, the same one correcting choice on its active y slot gives a prescribed u,y entry; hence the entire ordinary u-to-endpoint length set has cardinality \(K_P\le k\). In particular P really is longest for these ends, of m=\Theta(H) steps. The original arbitrary-logical-path maximum O(H) still holds on every path in F or in its subgraphs.

Fix any cut of P. Given n vertex-disjoint connections across its two **whole** sides, trim each at successive P visits straddling the cut. At most one is just the crossing rail edge. All remaining r=n-1 or more are distinct-tip proper ears between the two rail portions. Their open portions are private. Treat these portions as the two rails X,Y in [unpriced_rail_count](https://github.com/EvanDashRust/Conjecture-Killers/blob/ded676d461119f93368c122e6d923840c7b23f9c/Research/Erdos64/work/astra63/unpriced_rail_count.md#1-statement), with the prescribed ends u and the fixed active endpoint. The maximum rung bill Z on any X-end path is at most \(C_0 H\) by the arbitrary-path bound on the intact opening. All prescribed-end crossing lengths are actual u-to-endpoint lengths in F, not signed sums. Thus the quantitative bound there yields
\[
                  k\ge 10^{-64}\frac{r^3}{(r+C_0H)^2}.
\]
Since r=O(H) by distinctness this gives \(r=O(H^{2/3}k^{1/3})\). The one discarded connection is included by replacing k with k+1. This proves (1) for every cut uniformly including cuts chosen from the graph.

By the vertex version of Menger (terminals themselves may be in the separator), each cut has an actual vertex separator of size at most S in F between its two entire sides. No path price assumptions enter the separator. This is a quantitative statement on the small ordinary u-to-active menu, distinct from the rate-free global all_path_separator theorem.

## 4. Sparse localization and ordinary menu budget at the smaller scale

Choose a positive integer \(t'\to\infty\) sufficiently slowly that
\[
               (t')^2S=o(H),\qquad t'(1+d)=o(H),
                    \qquad t'(1+k)=o(H).
\]
For example, up to fixed constants and rounding, take the minimum of
\[
        (H/(k+1))^{1/12},\quad
        (H/(1+d))^{1/4},
\]
decreased if necessary to account for other bounded constants. The first threshold gives \((t')^2 S=O(H[(k+1)/H]^{1/6})\), and the others follow. It can also be chosen smaller whenever uniformity over a bank requires it. Divide P into \(t'\) consecutive disjoint classes with sizes differing by at most one. Let B be the union of the actual Menger cuts at class breaks and the break endpoints. Thus
\[
                       |B|=O(t' S+t'),\quad
                       t'|B|=o(H).                              \tag{2}
\]
Every component of F−B meeting P meets just one class, or it would cross one of the separated whole-side cuts.

For class j retain its entire class path \(P_j\), and the components of F−B that contain any surviving P site of this class, with all edges among retained sites and the incidences to class path sites in B. This gives a connected bare region \(F_j\). Keep no B site outside its class path within this testing graph. Different \(F_j\)'s have disjoint vertices, because classes and the included residual components are distinct. All omitted incidences at sites off the restored B sites go to actual B, or to original exterior labels of E, or to the original missing stars. In particular an incidence to an omitted component could not stay within F−B. Keep the actual y-slot decorations as an external layer when applying boundary estimates, not in the ordinary through menu. The remaining boundary labels can also be restored as actual marked external sites for that estimate, separately per region. Mark all the class B sites, omitted B labels, original boundary labels and inherited damaged sites, with no additional artificial edges in this estimate. The sums of these charges are at most
\[
                  O(t'|B|+t'+d)=o(H).
\]
Here an actual external cut label may be charged in every class and (2) deliberately pays that entire multiplicity. We use the bounded number of original boundary contacts from the final-piece theorem and disjoint open sites for the old damage. The real host stars at every remaining unmarked interior site are intact in this restored region.

Write \(\ell_j=|E(P_j)|=\Theta(H/t')\) and \(K_j\) for the ordinary terminal length count of \(F_j\) at its two path ends. The local reference really is longest, since any longer local choice extends with the unchanged portions of P to a longer u-to-active path. The region choices all concatenate along the fixed class break edges; their supports are separate and the external restored labels are NOT used in these ordinary choices. Thus the elementary integer sumset bound gives
\[
                            \sum_j (K_j-1)\le K_P-1\le k-1 .      \tag{3}
\]
Since \(t'=o(H)\), the sum of the K_j themselves is o(H). Remove sections with large boundary-to-length or length-count-to-length ratios, taking the thresholds to zero sufficiently slowly: by (2) and (3) the removed path length is o(H). As all class lengths are within a constant factor of each other, there remain \(\Omega(t')\) sections satisfying \(K_j=o(\ell_j)\), with boundary bill \(s_j=o(\ell_j)\), uniformly. Also \(k=o(\ell_j)\), so every original y-slot maximum in these sections satisfies \(p\le k/\kappa=o(\ell_j)\). The comparison thus has both a smaller geometric scale and a smaller ordinary count budget; the sum of its local count budgets is paid by the original parity shortage.

## 5. Active boundary pressure survives every good cut

Fix a good section \(F_j\) and its actual active sites (nonbare y-slot bases in its open retained region). At any unmarked set A of retained sites which avoids active bases, restore all incident bare edges, including silent unit edges to the actual y and those to marked boundary labels. Mark its distinct exterior neighbors within the section, its original boundary labels and its damaged sites. Every unmarked star now appears in this actual bare subgraph. The inherited three-neighbor condition gives by embedded_loss
\[
              |A|\le C(1+s_j+|N_{F_j}(A)-A|).                    \tag{4}
\]
This is the local version of quadratic_receiver's estimate; boundary label multiplicity has already been charged in s_j. One can also allow an A meeting a section endpoint by marking that endpoint, costing only O(1).

The linkage rank from the P_j sites to the active bases in \(F_j\) is \(\Omega(\ell_j)\). Indeed take a minimum Menger separator D_j, allowing deletion of roots and targets; if its size were \(o(\ell_j)\), the union A of the components of \(F_j-D_j\) meeting the remaining P_j sites misses the active set, and contains \(\Theta(\ell_j)\) sites. Its interior boundary in \(F_j\) is contained in D_j. Equation (4) is impossible. The positive lower fraction is uniform by this countersequence argument and the uniform embedded-loss constant. Trim the linkage paths at their final P_j visits and first active-base encounters. In particular each good section has linearly many distinct actual active bases and a private approach system from its path at its **own** reduced scale. The sparse local menu in (3) is an ordinary terminal menu of \(F_j\); it does not yet count paths ending at a different active base. Substituting such an approach into a global correcting path would require a separate suffix or pairing argument.

There is also a private weak-raw bank at this reduced scale. Fix J and \(\delta_0>0\). Apply Pass 632 §4's serial interval lemma and marked-slot-loss with \(J'=\lceil16(J^2+1)/\alpha\rceil\), \(\alpha=\min(\gamma,\delta_0/2)\). In the marked version of this subregion, omit the y slots of maximum above J' which fail the fixed proportional interval bound \(\alpha p/4\), marking their bases along with the s_j boundary. All other slots satisfy that interval hypothesis. The marked-slot loss theorem gives
\[
                  |V(F_j)|\le B_{J',\alpha/4}
                                     (1+s_j+\#\text{bad bases}) .
\]
Hence there are \(\Omega_{J,\delta_0}(|V(F_j)|)\), in particular \(\Omega_{J,\delta_0}(\ell_j)\), private bad slots. Each contains a real raw of maximum q>J and \(E(A_{\rm raw})<\delta_0 q\); its q is at most the slot maximum \(k/\kappa=o(\ell_j)\). Thus the decreasing price scales survive all these localizations without requiring a degree or a polynomial volume hypothesis. This is a weak **proportional interval** failure, not an ordinary raw with a demonstrated sparse-parity prefix. Neither (3) nor (4) independently licenses such a transfer.

## 6. The macro-scale raw and cycle bank

The same weak-slot deletion can be used directly in every original final piece E before partitioning. Its old damage is o(H), bounded actual contact count, and all non-y slots bare. Mabel's exponential bound from quadratic_receiver shows that, for fixed J,\(\delta_0\), a fixed positive fraction of \(|E|\) must be bases of y slots above J' failing the specified interval condition, rather than merely slots above J. Pass 632's exact serial inequality then forces a smaller weak proportional-interval raw in each such slot. Consequently the linear macro family supplies
\[
                   c_{J,\delta_0} H^2 \exp(cH/K_\sigma)
\]
different actual raw interiors of \(J<q\le C K_\sigma=o(H)\). They are private even at the common y, since raw ports are excluded. Choosing J larger than the fixed effective band cutoff exactly as in Pass 632 gives a genuine packing of at least \(c_L H^2\exp(cH/K_\sigma)\) cycles of bounded length in [L,A_L], for every fixed L. No numerical A_L has been computed and these cycles have not been joined into a dyadic.

For the parent long-row application use the actual hole count \(\Xi\) and quantitative parity bound (7) of Pass 632, under its real cap/raw selection. Suppose \(\Omega(R)\) distinct selected comparable-scale raws with \(H_j=h_j/64,\ h_j/\sqrt R\to\infty\) actually fall in the macroscopic private component outcome with uniform coefficients. Substitution of \(K_{\sigma_j}\le C H_j(\Xi+1)/n_0\) into the macro bank gives across the disjoint original raws
\[
                      \omega(R^2)\exp(cR/(\Xi+1))
\]
private cycles in a fixed bounded band (and at least that much physical order). Here \(n_0=\Theta(R)\). This improves the exponent of the prefactor for that outcome, since each actual raw now pays \(H_j^2\), not merely \(H_j\). We do not assert that linearly many comparable raws must choose that outcome, or that \(\Xi=O(K_{\rm circ})\).

## 7. Controls and frontier

[Section634.js](Section634.js) and [receipt](Section634-results.txt) check 10,000 rank-algebra rearrangements, 10,000 double-boundary charge inequalities, 20,203 synthetic localized regions, 68,339 omitted-incidence checks, and 5,000 independent local sumset comparisons. They do not certify unpriced_rail_count, the extremal argument, or the graph-order comparison.

The new localization is fully within a single bare receiver piece, with every local active endpoint still a genuine physical y neighbor. A prospective descent must make the smaller-scale **ordinary** price budget applicable to an actual new two-pole raw (or derive a contradiction from the many full-star sections); the auxiliary boundary labels cannot be silently folded in the original graph. Macro and sublinear fixed-receiver branches both now force many weak raws at smaller maxima. The unbounded-label sublinear branch, the failed-fold projection branch, and the unbounded original raw-to-prefix ratio remain open. No unrestricted ceiling or new Lean proof.

Checked Mabel ded676d461119f93368c122e6d923840c7b23f9c; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
