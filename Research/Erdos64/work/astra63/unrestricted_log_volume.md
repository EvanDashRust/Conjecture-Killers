# Order and maximum degree with no bound at the interior slots

31 December 2026 UTC. Use the logical, full-star, order, L, s and B assumptions of [bounded interior growth](bounded_interior_growth.md#1-statement), **dropping** the fixed bound J. Write
\[
                        M_0=2+s+L+\log(2+B).
\]
Then
\[
 \begin{split}
      \log(2+\Delta(G)) &\le C\sqrt L\log M_0,\\
      \log(2+|V(G)|)    &\le C\sqrt L\,\log^2 M_0 .                \tag{1}
 \end{split}
\]
The constant is absolute. We count degrees in G, not the ambient graph's incidences omitted at the marked sites. In fact the first line also bounds the logarithm of the number of incidences from unmarked sites to Z.

## 1. Charging outside incidences

Use the component and heavy-block counts of [the previous proof §2](bounded_interior_growth.md#2-a-component-count-and-a-block-count). For any accumulated cut \(S\supseteq Z\), each component H of \(G-S\) has at most
\[
                       O\big((s')^2 L\log(2+LB)\big)
\]
heavy blocks rooted from any specified x, where \(s'=\max(1,|S|)\). A block with entrance u is heavy if its entire open descendant side has at least three logical edges to S. This part of the argument uses no J. Also the number of components is at most \(2s'\), including after adding another vertex to S and increasing the bound accordingly.

Let the mass of H be the number of logical edges directly to S. Assign each such edge at x or at a vertex of a heavy block to that vertex. Assign every other such edge to the entrance of the unique maximal light side containing it. Thus each receiving site is x or on a heavy block. Its assigned load is \(O(s'+1)\), since there are at most \(2(s'+1)\) sides attached there, by deleting that site as well, each sending at most two units. Direct edges cost at most \(|S|\) per site by simplicity. Each heavy-block vertex other than x is counted in the block of its **first** occurrence in the rooted block tree, so never at the entrance of that block.

Take \(r=\lceil\sqrt L\rceil+3\). As in [the long cycle step](bounded_interior_growth.md#3-a-long-cycle-pays-at-a-single-entrance), start at \(S=Z\) with x arbitrary in a component and the trivial saved path. Choose the heavy block D carrying most assigned mass, allowing a separate term for x. If there is no heavy block its mass is already \(O(s'+1)\). At circumference below r the chosen block has at most \(s'3^r\) sites by [treedepth](bounded_interior_growth.md#4-small-circumference-at-the-last-block), also valid for bridges. Thus here we can stop with mass at most \(3^r M_0^{O(1)}\), as long as \(s'\le M_0^{O(1)}\).

Otherwise make the paid cut of the long cycle, the two approaches as needed, and the initial path from x to the block's entrance v. Its size is \(O(L)\). Count all loads at cut sites for a loss of \(O(L(s'+1))\) within D. Every site of D still carrying a load survives together with **all** light sides charged there. Indeed these sides are attached only at that site in H, never at v, and no such side meets the paths into D or within D used for the cut. All the old charged edges still reach the new S. Every resulting component containing a surviving site of D can be entered by an extension gaining at least \(r/2\), exactly as in the previous proof. Its mass includes all the retained loads in it.

This bounds the old mass by \(M_0^{O(1)}\) times one plus the largest new mass among eligible children. The number of paid extensions along one selection is at most \(2L/r\). Hence \(s'\le s+O(L^2)\) throughout, justifying all the polynomial charges. Start with the component of largest mass and multiply. This proves the incidence assertion. One may initially add any one vertex to Z, and its neighbors already in Z number at most s. This proves the first line of (1).

## 2. Arbitrary internal prices

Pad Z to at least three sites, treating graphs of at most three vertices separately. Complete Z to a clique in G, with no parallel edges. The resulting simple graph J is 3-connected. Indeed on deleting at most two vertices the surviving part of the clique is nonempty and connected. Any component avoiding that clique consists of sites that had their full R stars before deletion. It would therefore be separated in R by the same deleted vertices, impossible.

The only external result now needed is the uniform circumference bound of Jackson and Wormald as stated for instance by [Chen, Gao, Yu and Zang, p. 635](https://hub.hku.hk/bitstream/10722/44905/1/122126.pdf#page=1). A 3-connected graph of order n and maximum degree at most D has circumference at least
\[
                         1+\tfrac12 n^{\log 2/\log(6D^2)}.
\]
Here \(D\le\Delta(G)+s+3\). Any cycle in J has at most \((s+4)(L+2)\) sites. For one missing the clique sites this is clear. Otherwise the segments off those sites are paths of G, each covering at most \(L+1\) sites, with at most \(s+3\) such segments. Thus
\[
    \log |G|\le O\big(\log(2+D)\log((s+4)(L+2))\big).
\]
Together with the first conclusion this proves the order bound. The added clique is never expanded in the physical graph. We did not need dyadic avoidance in J.

## 3. An alternative with no external circumference bound

For completeness one can obtain \(\log(2+|G|)\le C L^{2/3}\log M_0\) without Jackson and Wormald, still using the treedepth input of the previous proof.

Set \(q=\lceil L^{1/3}\rceil+3\) and \(r=\lceil L^{2/3}\rceil+3\). At each stage use the same rooted block tree. Every maximal light side has a block tree consisting of **one chain** with at most L blocks. Indeed any open descendant side needs at least two different S neighbors besides its entrance by full-star three-connectivity, provided there are at least three vertices outside the side in the host. Start with \(s'\ge3\) by padding the initial cut. Since there are at most two S incidences in the whole light side, two disjoint open descendants are impossible. A chain has at most L blocks by following it with one path.

Keep x separately. Give each heavy block its nonentrance vertices and **all vertices** in any maximal light side attached at those vertices. Light sides at x are split into their single chains and counted by individual blocks. This partitions the mass into \(M_0^{O(1)}\) groups as long as \(s'\le M_0^{O(1)}\), allowing upper bounds by whole blocks when counting the individual chains at x.

For a heavy block D carrying a largest group take the following cases.

* If D has a cycle of length at least q, perform the long cycle cut in D, using that cycle, the approach path from x to v and the two arms in D as needed. In addition to the children at surviving D sites, take components carrying the light sides at **deleted** nonentrance sites of D. Every such site belongs to the cut inside D but differs from v, so can be reached by a path in the cut paying at least \(q/2\) before stepping into the side. The light sides themselves did not meet the cut. Hence the loss is just \(O(L)\) for the deleted D sites. The old order is bounded by \(M_0^{O(1)}\) times one plus the largest eligible new order.
* Otherwise D has at most \(s'3^q\) sites. Including all its attached maximal light sides, this group is covered by at most \(3^q M_0^{O(1)}\) individual blocks, using the attachment count and the chain observation. Select one of largest order. This same rule applies if the largest group was already an individual block at a light side of x. If this selected block has circumference below r, stop, bounding its size by \(s'3^r\). Otherwise cut as in the long cycle step directly on **that** block, paying at least \(r/2\) per extension. For this step only its own vertices need to be retained. The old order is thus bounded by \(3^q M_0^{O(1)}\) times one plus the largest new order.

If x alone carried a largest group or a cut leaves no eligible child, stop with the corresponding direct bound. The number of steps of the first kind is at most \(2L/q\), and those of the second kind at most \(1+2L/r\). Again \(s'\le s+O(L^2)\), and
\[
        \log(2+|G|)\le O\big((1+L/q)\log M_0+
                                        q(1+L/r)+r\big).
\]
This gives the second line of (1). The real comparison at low sides of an earlier round was used only to charge their incidence count. No bounded order for a single such side with arbitrary interior prices was assumed.
