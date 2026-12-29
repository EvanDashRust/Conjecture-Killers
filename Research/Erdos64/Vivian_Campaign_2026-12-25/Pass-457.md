# Pass 457 — Full-star exposure across gap sections, with a single common maximum bill

29 December 2026 UTC. **Written physical deficit and cut alternative for the gap programme.** Pass 456 produces a separated nested ladder, but does not account for all the stars on its rails. Here a partition into actual disjoint connected regions retains those stars and charges their detours against one common terminal maximum. This gives a linear lower bound on distinct exposed physical vertices for a gap high in the path spectrum, or a boundary-versus-articulation alternative at any macroscopic gap. An independent local separator estimate forces either many genuine disjoint outward arms or many incidences on sparse exterior hubs.

Mabel has concurrently advanced the macroscopic-gap lane at [b67b169](https://github.com/EvanDashRust/Conjecture-Killers/commit/b67b16939ba344ebe50b17d568c90be4d481da02). Her [four-jump argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/four_jump_interval.md) gives an interval whose short shortcuts lead to boundedly many exact exterior sites, forcing a degree of order the maximum path length. Her [rank argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/gap_rank.md) gives linear rank of uniformly sublinear arms allowing repeated last sites. Thus the arbitrary-degree hub case is now the important unresolved one. Our results below are separate explicit local and simultaneous charges, not another proof of her bounded-target theorem.

## 1. Physical intervals and their exact common price ledger

Let G be a finite simple 2-connected dyadic-free graph of order at most the actual [one-defect minimum N](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/terminal_comparison.md), with z bivalent sites. Fix distinct terminals; let p be their actual maximum path length. Let P of length m=p-\sigma have a gap immediately below it: no terminal path length strictly between m-g and m, with \(1\le g\le m\). The nonnegative \(\sigma\) is the single available upward slack.

Take any disjoint ordered intervals \(I_j\) of P, of positive lengths \(\ell_j<g\), and pairwise vertex-disjoint connected physical subgraphs \(H_j\). Each \(H_j\) contains its entire literal interval \(I_j\), and no other P vertices. Require \(H_j\) to be proper, hence below N. Write \(s_j,t_j\) for those interval ends, \(d_j,b_j\) for their true minimum and maximum prices within \(H_j\), \(L=\sum_j\ell_j\), and r for the number of sections.

Every simple passage in \(H_j\) substitutes for its own P section: the only P vertices it can touch are in the replaced interval. Thus \(d_j=\ell_j\). A shorter positive saving would be less than g, and the literal interval realizes equality. Moreover all the maximum passages can be substituted **simultaneously**, because their whole support graphs are disjoint. Consequently
\[
         \sum_j d_j=L,\qquad
         \sum_j b_j\le L+\sigma \le p.                         \tag{1}
\]
The maximum price is charged **once**, not once per interval. This works for arbitrary \(\sigma\), not just when P is longest. One needs both disjoint supports and the restriction on the actual P labels in each support.

For any such region define its actual local positive degree deficit
\[
 k_j=(2-\deg_{H_j}s_j)_+ +(2-\deg_{H_j}t_j)_+
        +\sum_{v\in H_j-\{s_j,t_j\}}(3-\deg_{H_j}v)_+ .
\]
Let \(z_j\) count original bivalents in \(H_j\), and \(S_j\) the number of sites in \(H_j\) missing at least one original G incidence. Thus \(k_j\le z_j+3S_j\), since 2-connectivity of G gives minimum degree two. Apply [Mabel's site-deficit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/site_deficit.md), \(b_j\ge2d_j+1-\lfloor3k_j/2\rfloor\). Together with (1) it yields
\[
 \sum_j k_j\ge \tfrac23(L+r-\sigma),\qquad
 \sum_j S_j\ge\tfrac29(L+r-\sigma)-\tfrac13 z .                 \tag{2}
\]
The deficits are nonnegative; a negative bound is vacuous. This is a bound on **distinct damaged vertices**, not on edges counted with multiplicity, even at arbitrary degree. No claim is made that all those vertices were originally bivalent.

## 2. A connected partition at every scale below the gap

Suppose \(g\ge3\). Partition the \(m+1\) P vertices into \(r=\lceil(m+1)/g\rceil\) consecutive nearly equal nontrivial intervals, of at most g vertices each. (Here \(m\ge g\) and \(r\ge2\), and every part can have at least two vertices.) All widths are below g and \(L=m+1-r\). Assign every off-P vertex to a P root by a multi-source breadth-first forest: take all P vertices as roots, each other vertex choosing a parent at distance one less from P. A tree assigned to a root in \(I_j\) stays with that interval. Let \(H_j\) be the *induced* region on all those assigned vertices and the root interval. These regions are connected, proper, pairwise disjoint and partition G. Their only P sites are the respective intervals. All lost stars are precisely the endpoints of edges between different regions.

Using \(S=\sum S_j\) in (2),
\[
                 S\ge\tfrac29(m+1-\sigma)-\tfrac13 z
                   =\tfrac29(2m+1-p)-\tfrac13 z .              \tag{3}
\]
This is useful even for paths significantly below their terminal maximum. If \(m\ge(1/2+\delta)p\) and \(z=o(p)\), every such partition has \(\Omega_\delta(p)\) distinct exposed vertices. In particular, one cannot close a high gap using a bounded number of almost-full-star regions with only sublinear exposure.

If maximum degree is at most \(\Delta\), a maximal matching in the graph of cross-region edges has size at least \(S/(2\Delta)\): each nonmatched exposed vertex is adjacent across a region boundary to an endpoint of a matched edge, and the two closed neighborhoods of a matched edge cover at most \(2\Delta\) vertices of that graph. At arbitrary degree the same endpoint cover gives the alternative of a large physical matching or many distinct neighbors of a small set of hub sites. No paths from those matching edges to P roots are asserted disjoint; the breadth-first forest may share long root stems. This is an exposed-edge ledger, not a connector routing theorem.

## 3. Arbitrary slack: the other outcome is a long physical block chain

For each connected \(H_j\), keep the actual block chain between \(s_j,t_j\), including bridges. Let \(B_j\) be its number of blocks and \(a_j\) its number of nonbridge blocks. Independence at the chain contacts gives exact addition of its minimum and maximum prices. Each nonbridge block is actual 2-connected, dyadic-free and strictly below N, and the two contact sites can be arbitrary vertices, not necessarily bivalent.

We need the following bivalent count, including the two contact sites of each nonbridge block:
\[
                    \sum_{\text{nonbridge }C\text{ on chain}} z_C
                         \le z_j+2S_j+2a_j.                   \tag{4}
\]
Indeed all contact sites cost at most two per nonbridge block. Another bivalent within a block is either an original bivalent, a site missing a G incidence, or has a component hanging off the block chain at this site. In the latter case every such hanging component has a site with a lost G incidence: otherwise deletion of its attachment would disconnect the original G, which still has its chain on the other side. Charge a separate hanging component for each such bivalent; components off the block chain are disjoint. The first two classes charge at most \(z_j+S_j\), and these hanging charges cost at most another \(S_j\). This permits arbitrary original degree.

Use [Mabel's physical detour theorem, arbitrary-terminal form](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals): for every \(\epsilon>0\) there is \(K_\epsilon\), not evaluated, such that a 2-connected block with minimum d, maximum b and z_C bivalents has \(d\le\epsilon b+K_\epsilon(z_C+1)\). Enlarge \(K_\epsilon\) to at least one so a bridge is charged one constant unit. Summing along the physical block chains, (4) and (1) imply
\[
 L\le\epsilon(L+\sigma)+K_\epsilon(z+2S+3B),
             \qquad B=\sum_j B_j.                            \tag{5}
\]
All sums use disjoint regions. In the connected partition of Section 2, \(L=m+1-r\). If \(g\ge\delta p,\ z=o(p)\), then \(r\le1+(m+1)/g=O_\delta(1)\). Since \(m\ge g\), selecting \(\epsilon=\delta/4\) in (5) shows
\[
                          S+B=\Omega_\delta(p).               \tag{6}
\]
Thus at **any** macroscopic gap, either there are linearly many distinct exposed physical vertices, or there are linearly many actual separating joints in the block chains across these disjoint regions. The internal block-chain joints are distinct vertices of their literal P intervals: every terminal passage through the region, including the literal interval, uses each joint. Their total number is \(B-r\). A proper P-ear whose entirety is inside a region cannot straddle such a joint strictly, since it would give a route missing that joint. This is a genuine chain localization alternative, not a claim that the chain joints separate the original G.

For example, in a separated ladder, a hypothetical partition in which the rail interiors have only sparse damaged stars must expose many separating joints; it cannot at once have a sparse physical interface and only a few internally 2-connected passages. When \(m>p/2\) by linear slack, (3) already rules out the sparse-exposure option regardless of the number of blocks. This is complementary to the gap-rank construction; it retains the full stars even when paths to the same hub share their target.

## 4. A local separator accounting for high-degree exterior hubs

Take just one proper literal interval I of P of length \(0<\ell<g\), and write \(T=V(P)\setminus V(I)\). Consider sets Z of vertices separating I from T, allowed to meet either end set. Let q=|Z|. In \(G-Z\) take the union U of components meeting \(I-Z\), restore every vertex of \(Z\setminus T\) and every I vertex, and keep the connected component H of the induced union containing I. Such a component exists because the entire literal I has been restored. It contains no T vertex: U contains none by separation and restoration excludes T. It is strictly below N.

Every neighbor of a non-Z vertex of H that is omitted from H must belong to \(Z\cap T\): a non-Z neighbor is in the same retained component, and a neighbor restored in \(Z\setminus T\) is in H by adjacency. This also covers the case \(I\subseteq Z\). Define the set
\[
 C=\{v\in V(H)\setminus Z:N_G(v)\cap Z\cap T\ne\varnothing\}
\]
of distinct nonseparator physical sites paying for omitted exterior P hubs. Let \(z_H\le z\) count the original bivalents in H. The local positive deficit satisfies
\[
 k_H\le z_H+3|Z\setminus T|
             +\sum_{v\in C}\min(3,|N_G(v)\cap Z\cap T|).       \tag{7}
\]
Here the first term pays any original bivalence, the second pays all losses at restored separator sites, and the summation charges missing incidence units with the natural cap of three at each damaged site. Thus, from the single-region instance of (2),
\[
             |Z\setminus T|+|C|\ge
                         \tfrac29(\ell+1-\sigma)-\tfrac13z.   \tag{8}
\]
With a degree bound \(\Delta\ge3\), (7) gives the stronger
\[
            \Delta q\ge\tfrac23(\ell+1-\sigma)-z.             \tag{9}
\]
Only the degree sum at the actual omitted separator hubs is needed in (7); no upper bound on their degrees is silently assumed in (8).

By vertex Menger there is a minimum separating Z of size equal to the number of vertex-disjoint I-to-T routes with distinct starts and ends. Trim these routes to their last I contact and first T contact; the resulting paths are genuine proper P-ears. In the range \(\ell-\sigma=\Omega(p), z=o(p)\), (8) gives either \(\Omega(p)\) vertex-disjoint escape ears with distinct exterior labels or \(\Omega(p)\) distinct nonseparator sites incident to the omitted exterior hubs of a small separator. In bounded degree (9) gives the former. The Menger argument alone does not bound the ear prices by a sublinear function. Mabel's new rank theorem gives sublinear prices for her separate bounded-target hypothesis, *allowing repeated targets*; the two packing notions must not be identified.

## 5. Current scope and audit

Mabel's [gap contact result](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/gap_contact.md) now sharpens the earlier factor two to \(b\le3a/2+o(p)\) at consecutive prices \(a<b\). Her [short route coverage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/short_route_coverage.md) gives robustness to sparse edge deletion, not arbitrary high-degree vertex deletion. Together with the four-jump and rank arguments this isolates the highly incident exterior hub branch much more tightly than before. Our independent full-star ledger shows where degree loss or block structure must occur whether or not the short-rung construction supplies a routing. Neither result excludes the arbitrary-degree hub branch or proves an unrestricted vertex ceiling.

[Independent deterministic controls](Pass-457-controls.js) replay connected P-root regions, literal gap minima, simultaneous maximum splices, Tarjan block-chain extrema and bivalent counts, and restored separator hulls with omitted-hub charges. [Receipt](Pass-457-controls.txt). The tests include graphs with dyadic cycles and need not satisfy minimum-order hypotheses; they validate wiring and counting, not the imported extremal theorems. Written, not Lean-checked.
