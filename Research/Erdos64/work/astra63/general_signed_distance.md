# A signed bound for every connected terminal problem with few damaged sites

29 December 2026 UTC. This uses [physical detour divergence](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) in its two-connected form and the earlier charged margins. It applies to chains with individually large blocks of poor ratio, without postulating an interval test on a fold or an expansion.

## Theorem

For every \(\eta>0\) there is a finite \(K_\eta\) and there is an absolute \(a>0\) such that in a connected finite simple dyadic-free X of order at most N, for any two distinct terminals with physical minimum d and maximum p, the set of simple passage lengths contains an interval of integers \([l,u]\) with
\[
                         u-2l\ge a d-\eta p-K_\eta(z+1),        \tag{1}
\]
where z counts **sites** of degree below three in X. Both leaf terminals and terminals of very high degree are allowed. N denotes [the one-defect order comparison](terminal_comparison.md). The constants are not evaluated.

In fact, on fixing a ratio bound R and assuming \(p\to\infty,\ p\le Rd,\ z=o(d)\), a lower bound \(a d/2\) follows. The interval need not span the whole price range.

## The chain

Use the actual blocks and bridges from the first terminal to the second. All simple terminal paths use these in order, with independent passage choices. Every hanging part off this union has one attachment. If such a component contains no deficient site of X, retain it with its joint and all edges to the joint. This omits at least one original terminal and is strictly below N. The joint is the only possibly low site. Pruning it if a leaf gives a nonempty one-defect contradiction. Hence the number of joints bearing a hanging part is at most z.

Write \(p_i,d_i\) for the local maxima and minima in the nonbridge blocks and \(z_i\) for the bivalents in a block other than its two chain terminals. Then \(\sum z_i\le 2z\): each is a deficient site in X or a joint of a hanging part. Indeed one can use the sharper count z since these charges can be made disjoint. If there are k nonbridge blocks there are at most \(k+1+2z\) bridges. Every bridge beyond one in a consecutive run has a preceding intermediate site paid by the same kinds of charge. We allow separate upper bounds.

Set aside every block with \(z_i>0\), and a possible block equal to X at order N. This costs at most \(2z+1\) blocks. All others are ordinary bodies. If one terminal within such a block had degree at least three in it, the block itself would contradict the strict comparison. In particular both are bivalent.

## Charging the large blocks

Fix a small \(\epsilon>0\). [Physical detour divergence](physical_detour_diverges.md) gives
\[
                   d_i\le\epsilon p_i+C_\epsilon(z_i+3)
\]
for every nonbridge block in this chain. Use minima on all set-aside blocks. Use minima also on the remaining ordinary blocks with \(p_i>B\), taking \(B\ge3C_\epsilon/\epsilon\). On those latter blocks \(d_i\le 2\epsilon p_i\). Thus for the union L of both kinds,
\[
              \sum_{i\in L}(d_i+1)
                 \le 4\epsilon p+O_\epsilon(z+1),               \tag{2}
\]
since \(d_i\ge1\). One extra unit is included for each such block to pay for bridge edges.

On the remaining small ordinary blocks S take a simultaneous interval in the sum of their raw passages, with endpoint losses bounded by a constant depending only on B. For example reserve \(\lceil B\rceil\) blocks with [unit changes](unit_passage.md) and absorb all other extrema by overlapping translates. With fewer than that many blocks just use all minima. By the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) the resulting surplus is at least
\[
               \sum_{i\in S}(1+\gamma p_i)-O_B(1)
\]
for some fixed \(0<\gamma\le1\). Paying the unit cost on every bridge and (2) leaves at least
\[
               \gamma\sum_{i\in S} p_i-4\epsilon p-O_\epsilon(z+1).
\]
Also \(d\le2\sum_{S}p_i+4\epsilon p+O_\epsilon(z+1)\). This proves (1) with \(a=\gamma/2\) and \(\epsilon\le\eta/8\), choosing B after \(\epsilon\). The aggregation is only along the actual chain in X.

## Short cycles through prescribed edges even after further deletions

Let G be any dyadic-free simple graph of order at most N with z deficient sites and circumference c. After deleting k edges let e be any remaining edge which is cyclic. Its ends are connected without e in the remaining graph. On the component containing them apply (1) after also deleting e. It has at most \(z+2k+2\) low sites and its maximum p is at most \(c-1\). Any simple terminal passage closes with e. Thus its interval has surplus at most one, since otherwise the translated interval would contain a power of two of at least four. Consequently the shortest remaining cycle through e has length
\[
                   \le \epsilon c+O_\epsilon(1+z+k)
\]
for every fixed \(\epsilon>0\). We may even use the longest remaining cycle length through this particular edge in place of c. This controls the two extremes without assuming that all intermediate lengths occur. It gives no uniform bound on the shortest length independent of c.
