# A quadratic multiplier on the exponential receiver bound in the large private case

31 December 2026 UTC. This applies [the affordable final section](large_destination.md) and [the useful-base growth argument](silent_receiver_volume.md) inside the very same component. It uses the original sparse-parity count on the prefix, even though the largest proper passage in the entire component can exceed that threshold.

## 1. Result

Let X be chosen at the extremal sparse ratio as in [large destinations §1](large_destination.md#1-setting-and-claim), with cutoff H and \(K_\sigma=o(H)\) prices in the prescribed parity through H. Suppose a linear number of different private components have maximum proper price at least \(\delta H\) at their respective contacts, as there. For one actual vertex y in this same opening, for every fixed \(J\ge1\), there are at least
\[
                c_J H^2\exp(c H/K_\sigma)                        \tag{1}
\]
**different logical slots incident to y of maximum above J**, with \(c,c_J>0\) independent of H and c independent of J. Every one counted has maximum at most \(C K_\sigma\) for an absolute C. The estimate is at a single y, without summing degrees of several receiving sites. In particular an opening of order \(O(H^2)\), or with all degrees \(O(H^2)\), cannot have the specified large components in linear number.

## 2. Growth on a final section

Take the linear family from [the receiver proof](large_destination.md#5-the-receiver-and-the-whole-component). Use for each W its actual final piece of §4 with entrance u and the common receiver y. Write E for its open logical interior and F for the graph on E and u before adding any other contact. It has the following properties.

* F is connected, bare and bipartite, by §5 of that proof. All slots meeting E and retained in the piece are bare except possibly at y. Every site of E has its full star there apart from a set of \(o(H)\) sites at the entry strip. The number of boundary contacts of the piece is bounded, including u.
* The maximum proper u-to-label price is \(t=\lambda H+o(H)\). The u,y menu contains \(\Omega(H)\) prices. **All** occur with the same fixed cheap prefix to u and fixed rail and exterior shifts in X. Let k count the prices in that menu giving the required parity. Then \(k\le K_\sigma\), with no need to compare the possibly different shifts in separate W's.

Call a site of E active if its slot to y is nonbare. The bipartition fixes the parity of every simple u-to-site path in F. Following it with the active slot gives at least \(\kappa p\) different prices of the required parity in the piece, where p is the true slot maximum, by [the two-parity slot count](silent_receiver_volume.md#2-useful-exits-and-one-rooted-path-with-few-ordinary-prices). Hence \(p\le k/\kappa\).

For every \(A\subseteq E\) missing the active sites we have
\[
            |A|\le C_0(1+o(H)+|N_E(A)-A|).                      \tag{2}
\]
Indeed keep A, its neighbors and the actual boundary contacts of the piece with all incidences at undamaged A sites. These edges are bare, even at a direct y contact. Mark every site outside A and the damaged sites in A. Apply [embedded loss](embedded_loss.md) using the original logical 3-connectivity. The same additive \(o(H)\) works for all A in this piece.

We give the transfer of [the radius argument](silent_receiver_volume.md#3-the-distance-from-p-to-useful-exits) because of the additional damage. There is a u,y passage of length \(\Omega(H)\) in the piece. Its final slot has maximum \(o(H)\) by the preceding price test or is a unit. Thus F has a path starting from u of length \(\Omega(H)\). From the portion in E the disjoint linkage rank to active sites in E is \(\Omega(H)\) by (2): a sublinear separator would leave components containing this path minus the separator, with no active site and only sublinear boundary. Use disjoint routes from that path to the active sites, trimming at last path hits. The last start from u has coordinate \(\Omega(H)\). We obtain a u-to-active path of that length. In particular \(k>0\).

Fix that active endpoint and maximize an F path P to it from u. Its length is \(\Theta(H)\) by appending its y slot. All ordinary u-to-that-endpoint prices number at most k, since the same choice on the final slot corrects their common parity. As in the cited radius argument, the number of P sites at F distance at most R from the active sites is \(O(Rk)\) for every positive integer R. Indeed use all proper accesses of at most R steps to a base, including trivial accesses. The possible prices at each start i put at least \(\kappa p\) required entries in \([i,i+R+p]\). Disjoint intervals have summed p at most \(k/\kappa\), so greedy selection covers their R-neighborhoods along P at cost \(O(Rk)\). For arbitrary approaches, [spaced short ears §2](spaced_short_ears.md#2-all-changed-starts-at-once) controls the P contacts prior to a last such proper access with the same loss. These comparisons take place on F with fixed ends and use no degree assumption at deleted sites.

Take \(R=\lfloor c' H/K_\sigma\rfloor\) for sufficiently small \(c'>0\). At least a fixed positive multiple of H sites in E along P are farther than R from all active sites. Grow their joint closed neighborhood in E for R steps. By (2) each step grows the size by a factor at least \(1+1/(2C_0)\) for sufficiently large H. Thus
\[
                         |E|\gtrsim H\exp(c H/K_\sigma).
\]
All constants can be taken uniform on the retained list.

Finally, for fixed J remove the y slots above J and mark their bases along with the \(o(H)\) damage and the bounded contact set. The [fixed cutoff bound](marked_slot_loss.md) applies to the kept region, so a fixed positive fraction depending on J of the order of E must be bases of those removed slots. They are distinct even across different components. Summing this estimate gives (1).

This is a further cost of the large case, not an upper bound on y's degree. [Vivian 632](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0163be5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-632.md) gives the different bound for sublinear-price pieces with a controlled number of contacts. Here it is the affordable final **subgraph** inside each macroscopic component, with its own entrance, that permits the parity count to be used.
