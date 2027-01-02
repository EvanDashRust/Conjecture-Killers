# A path lower bound from full physical stars at a cut

2 January 2027 UTC. The [logical volume recursion](../../astra63/unrestricted_log_volume.md#3-an-alternative-with-no-external-circumference-bound) has an application directly to physical graphs. A light side may now branch and some individual restorations can have order at or above the strict cutoff. Both cost bounded factors. Separating the logarithm improves the optimization.

## 1. Statement

Let G be finite simple and dyadic-free, of order \(n\le 2N\), under one-defect comparison at orders strictly below N. Let z count sites below degree three. Suppose every simple path in G has at most L edges, increasing L to two if necessary. Then with \(k=2+z+L\),
\[
          \boxed{\quad \ln(2+n)
             = O\left(\ln k+L^{2/3}(\ln k)^{1/3}\right).\quad}        \tag{1}
\]
In particular at either physical minimum or a strict ordinary body of bounded damage,
\[
          \max_P |E(P)| \ \gtrsim\
                \frac{\ln^{3/2}(2+n)}{\sqrt{\ln\ln(8+n)}}            \tag{2}
\]
for large n. This also holds for \(z\le(\ln(2+n))^A\) at any fixed A, allowing dependence on A. The circumference can be smaller than the longest free path. Thus (2) is compatible with [subpower circumference and path length](four_landings.md#4-consequence-at-the-physical-minima).

Use [the treedepth bound for 2-connected graphs as in the small-block argument](../../astra63/bounded_interior_growth.md#4-small-circumference-at-the-last-block), the elementary block tree and strict comparison. All paths and counts are physical. No degree bound or three-connected completion is required.

## 2. Counting components and large blocks

Take any nonempty cut S containing all z original low sites, with \(s=|S|\). There are \(O(s)\) components of \(G-S\), also after arbitrary enlargements of S. Indeed if \(s\ge N/4\) this is immediate by order. Set aside the at most eight components of order at least \(N/4\). Split the rest into boundedly many sublists, each with order sum below \(N/2\), by closing a group when it reaches \(N/4\). Restore just the stars of those components into S in a group. This graph has order below N, so is 2-degenerate. Order its sites with at most two later neighbors. The first site of each component has degree at least three, so has an earlier neighbor in S. Each such site in S pays for at most two components of the group. When \(N=\infty\) one group suffices.

In a component H of \(G-S\) choose an entrance x. Root the block tree at x, counting bridges as blocks. For each block D let u be its entrance toward x, and let \(U_D\) consist of its other sites with all descendants, a component of \(H-u\). Call D heavy if at least three actual edges from \(U_D\) go into S. The heavy count is at most
\[
                     O\big((s+1)^2 L\ln(2L)\big).                 \tag{3}
\]
The case \(s\ge N/4\) is immediate. Otherwise use [the projection at a heavy side](../../astra63/bounded_interior_growth.md#2-a-component-count-and-a-block-count) on the minimal heavy blocks, those with no heavy descendant. Their open sides are disjoint. Put aside sides of order at least \(N/4\), at most eight. Separate repeated entrances into \(O(s+1)\) classes by the component count applied after adding that entrance to S. Within a class the closed sides are disjoint. An entrance of another minimal heavy block cannot lie inside an open side, since this would put a heavy block below that other one.

Restore all edges meeting one open side. Merge its actual S neighbors into one vertex. Its degree before simplification is at least three, all open sites are full and only u could be low. Before merging the order is at most \(|U_D|+1+s<N\) for large N. A duplicate gives a two-edge passage between different S sites. Otherwise a dyadic cycle must occur by strict comparison, pruning u first if a leaf. It opens between two different S sites because all other edges are real. At each fixed power price the passages in one class project to a simple dyadic-free graph on S. A duplicate closes at twice the price, and a simple dyadic lifts by the common multiplier. The paths are private off S in this class. Strict comparison there bounds their number by \(2s\). There are \(O(\ln(2L))\) possible powers. Every heavy block is above or equal to a minimal heavy block and a chain has at most L blocks, proving (3).

For a maximal light side, meaning \(U_D\) with D nonheavy and no nonheavy ancestor, there are **at most six leaves** below and including D. A leaf block's open side without even one S incidence has order at least \(N-1\). Otherwise restoring its sole joint and pruning it if a leaf is a strict one-defect contradiction. There are at most four such disjoint leaf sides for large N. All remaining leaves need different incidences into S and the whole light side has at most two. Its number of blocks is thus at most \(6L\). This is the replacement for the single chain asserted with a three-connected host. Maximal light sides attach at x or a site of a heavy block, and there are \(O(s+1)\) attached to a given site by the component count after deleting that site too.

## 3. Two cost thresholds for one path

A nonbridge block D of H with circumference less than t has at most \(s C^t\) sites for some absolute \(C>1\), also valid on increasing C for a bridge. Indeed its treedepth is at most its circumference. Delete one minimum-depth site per component at each round of a treedepth elimination. The number of components after deleting any U of its sites is at most \(C'(s+|U|)\) by the component count at \(S\cup U\). No two resulting components of D can be connected in \(H-U\) by leaving the block, since a returning excursion cannot join distinct block sites. Each round multiplies \(s+|U|\) by a bounded factor. This is the only treedepth use.

For thresholds \(3\le q\le r\le L+3\), begin at S the old lows, padding to one. Take a largest H and any entrance x. Maintain a simple path ending at x with all earlier sites in S, initially the trivial path. We specify where the next block is selected, and how additions to S pay for one extension.

Partition the mass of H into the single site x, groups indexed by the heavy blocks, and individual light blocks hanging below x without a heavy ancestor. In the last case take one group per such block with its own nonentrance sites, using the whole maximal light sides rooted at x. In a heavy block D take all its nonentrance sites, with every maximal light side attached at these sites. Attribute a shared articulation to its first appearance. By §2 the number of groups is polynomial in \(2+s+L\). Retain a largest group.

* At a heavy D of circumference at least q, use a cycle of length at least q in D and the cut below. The payment factor for the current order compared to one plus the new order is polynomial in \(2+s+L\).
* At a heavy D of smaller circumference, the count \(sC^q\), the number of possible attachments and the \(6L\) test show that the group is covered by at most \(C^q(2+s+L)^{O(1)}\) individual blocks or sites. Take a largest one. Use this block, or the selected individual block from x, at threshold r. Below r stop with order through \(C^{q+r}(2+s+L)^{O(1)}\). Otherwise make the same cut. The payment factor here includes the \(C^q\) in the selection. If x itself was the largest group, just stop.

Here is the cut, at either threshold \(t=q,r\). Use the [long cycle extension](../../astra63/bounded_interior_growth.md#3-a-long-cycle-pays-at-a-single-entrance). Take the path from x to the entrance u of the selected block, missing that block otherwise. Inside the block take the cycle of length at least t, with two internally disjoint first-hit approaches from u to distinct cycle sites if u is not already on it. Let F be the cycle and these approaches. Every site of \(F-u\) is reachable from u within F by a simple path of at least \(t/2\) edges. At a site of an approach use the other approach and the longer cycle arc, returning on just the needed part. At a site of the cycle use the longer arc from u or from a different arrival.

Add the path and F to S at cost \(O(L)\). Every component of the remaining block has two different contacts on F, hence one other than u. Through this contact extend the old path into that component, stopping at its first site. For a heavy group, the labels counted at surviving nonentrance sites and their light sides remain in the corresponding new components together. A light side attached at a **deleted** nonentrance site can itself be entered by the same extension through that site. No light side in the group attaches at u or meets the old approach to the block. Thus apart from \(O(L)\) deleted sites of the selected block, all charged mass is covered by eligible components of the new deletion. There are polynomially many by §2. If none, terminate with the same group-cost allowance. Otherwise take a largest eligible component, making its first site on this extension the new x. This proves the stated factors and maintains the path invariant.

Every extension adds at least \(q/2\) or \(r/2\) edges on **one** simple path, so there are at most \(2L/q\) and \(2L/r\) stages of the respective kinds. Hence \(s\le z+O(1+L^2)\) throughout. Multiplying the factors, absorbing additions of one by using one plus each order, gives
\[
         \ln(2+n)\ll (1+L/q)\ln k+(1+L/r)q+r .
\]
If \(\ln k\ge L\) use \(q=r=L+1\). Otherwise take
\[
            q=\lceil (L(\ln k)^2)^{1/3}\rceil+2,\qquad
            r=\lceil (L^2\ln k)^{1/3}\rceil+2.
\]
This proves (1), and (2) follows by considering just \(L\le \ln^2(2+n)\). The same bound (1) applies to each physical subgraph on its own number z of low sites. In particular one can restore a cut as marked sites to get it with z at most the number of original lows in a region plus the number of **different** outside neighbors.

## 4. A second bound for modest degrees and a degree cost

Write \(\Delta\) for maximum degree. Under the same assumptions
\[
        \ln(2+n)\ll T+\sqrt{LT},\qquad T=\ln(k+\Delta).
                                                                    \tag{4}
\]
In fact a direct count suffices. At the current S the maximal light sides have disjoint open sites and each sends an edge to S or has order at least \(N-1\). There are at most \(s\Delta+4\) of them. Thus the **total** block count in H is polynomial in \(2+s+L+\Delta\), by (3) and the number of blocks in a light side. Choose just a largest block, charging its order by the first-threshold extension with \(q=\lceil\sqrt{LT}\rceil+2\) when \(T<L\). At smaller circumference stop by the small-block estimate. This costs \(O((1+L/q)T+q)\) on the log scale. When \(T\ge L\) take \(q=L+2\), giving (4). In particular the path lower becomes \(\gtrsim_A \ln^2(2+n)/\ln\ln(8+n)\) when \(z+\Delta\le L^A\) at fixed A, considering again only \(L\le\ln^2(2+n)\).

Conversely on the original graph,
\[
                        \ln(2+\Delta)\ll \ln k+\sqrt{L\ln k}.      \tag{5}
\]
This adapts [the logical incidence calculation](../../astra63/unrestricted_log_volume.md#1-charging-outside-incidences). Put a maximum-degree vertex into the initial S and count all edges into S as the mass in a selected component. In the heavy groups of §3, charge every light side's at most two incidences to its attaching vertex, giving a count at each site of \(O(s+1)\) including direct edges to S. The only other group needed is x with its own attachments. At a large D the cut now loses only \(O((s+1)L)\) of this mass at its deleted sites. All other assigned incidence edges still reach the enlarged S in the respective surviving components. The sum on a block with circumference through q is at most \(O((s+1)sC^{q+1})\) by treedepth. The first-threshold calculation at T replaced by \(\ln k\) now proves (5). In this last argument the steps multiply the estimate on one plus the mass, not one plus the order.

[Checks](radial_path_volume_check.py) and [receipt](radial_path_volume_check.txt) exercise the rooted sides and leaf partitions, access to the two distinct cut contacts and the optimized thresholds. These finite controls do not verify the upstream treedepth theorem or the strict comparison independently.
