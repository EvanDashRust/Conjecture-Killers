# A constant total charge per removed vertex in the excursion argument

31 December 2026 UTC. [Vivian 674 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/cdaf84bb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-674.md) restores the actual removed sites on each local test before applying the signed estimate. Its remaining loss was that a high vertex might need restoring in many disjoint selected bands. Add **one admissible test per removed site** to the interval cover before minimizing its cardinality. Then every site, regardless of degree, needs at most **three** restorations across the selected tests.

## 1. Statement

Take any connected finite simple dyadic-free graph G of order \(n\le2N\), where N is the least one-defect order, possibly infinite. Let z count all sites of degree below three. Remove a set Y of a vertices and b edges. Write F for any remaining connected component and w for its order. For any vertices s,t in F,
\[
         d_F(s,t)\ll d_G(s,t)+z+b+(a+b)^{1/3}w^{2/3}.          \tag{1}
\]
The exponent on w applies as written even when there are more removed sites than vertices in one component. No degree bound in G or loss charge on all neighbors of Y is needed. When \(a+b=0\) the distance is unchanged. For edge-only deletions one also has [the square-root estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/cdaf84bb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-674.md) from Vivian 674 §1.

In particular if G is a 2-connected graph with \(O(n^{1-\epsilon})\) low sites, or either order minimum, each component after \(a+b=O(n^{1-\epsilon})\) arbitrary deletions has diameter \(O(n^{1-\tau})\) with \(\tau>0\) depending only on \(\epsilon>0\) and the absolute constants. Use [the two-connected bound](biconnected_diameter.md) or [the minimum result](polynomial_three_paths.md).

## 2. Two sources of intervals

If \(a+b\ge w\), then (1) is immediate, so assume \(1\le a+b<w\). Use \(G_0\) obtained by deleting just the b edges. Low sites in \(G_0\) number at most \(z+2b\). Define \(f(v)=d_F(s,v)\) on F. Consider the following outside passages, with two distinct ends x,y in F and with open part disjoint from F.

* Take the excursions from an actual shortest s,t path Q in G of length \(q=d_G(s,t)\), as in Vivian 674. These are pieces between successive visits to F other than F edges. A missing single edge is allowed. At most \(a+b\) such pieces occur because each needs a removed vertex or edge and Q is simple. Their lengths sum to at most q.
* For each \(u\in Y\) with at least two neighbors in F in \(G_0\), choose two such neighbors at the two extreme f-values (choosing distinct sites even if equal in height). Add their **actual two-edge path** through u as another passage. These extra passages cost at most \(2a\) in total. They need not be disjoint from Q or from each other. Each gives only a separate test.

At each such passage of length l put
\[
         h=d_F(x,y),\qquad c=f(x),\qquad
                   I=[c-2h-3,c+2h+3].
\]
Use closed real intervals even beyond the range of f. Their integer cardinalities are \(4h+7\le 11h\). For each removed vertex having any neighbor in F its **entire** set of neighbor heights in \(G_0\) lies in its own interval or, in the one-neighbor case, a singleton. Indeed \(|f(x)-f(y)|\le h\). The intervals from Q together with height steps of total length at most q cover the whole real range from zero to \(d_F(s,t)\).

## 3. The physical local comparison

For a test interval I write \(V_I\) for the number of F sites there, \(z_I\) for their count of low sites in \(G_0\), and \(a_I\) for the number of **different** Y sites having some \(G_0\)-neighbor of height in I. The same localization as [Vivian 674 §§1,3](https://github.com/EvanDashRust/Conjecture-Killers/blob/cdaf84bb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-674.md) gives
\[
           h\ll l+z_I+\big((1+a_I)(V_I+a_I)^2\big)^{1/3}.       \tag{2}
\]

Indeed take a lower boundary level in \([c-2h-2,c-h-1]\) and an upper one in \([c+h+1,c+2h+2]\) minimizing level sizes, with empty levels allowed. Each size is at most \(V_I/(h+2)\). The F-induced closed band contains a shortest x,y path in F. Keep its component. Its distance remains h. Restore for this test every Y site incident to that component in \(G_0\), with the true incidences to it. At all retained F sites except the counted low sites and the two boundary levels, all \(G_0\) stars are now present by the definition of F and the height function. The graph is dyadic-free, with order at most \(2N\) and at most \(V_I+a_I\).

Delete the restored sites for the terminal measurement. By [signed deletion](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut) its interval excess is at least
\[
             c_0h-C_0\{1+z_I+2V_I/(h+2)+
                                      ((1+a_I)(V_I+a_I)^2)^{1/3}\}.
\]
Every measured path closes simply with the particular outside passage, even when this passage itself uses a just-deleted site. Thus the interval excess is below l. If \(h\le\sqrt{V_I}\), (2) is automatic. Otherwise \(V_I/(h+2)\le\sqrt{V_I}\) is absorbed in (2). No lifted cycle needs two different choices at an exterior apex.

## 4. A minimum cover

Select from all these intervals a subfamily of **minimum cardinality covering their union**. Duplicate intervals require only one test. In the selected order by left endpoints the right endpoints are strictly increasing since there are no containments. No point belongs to three selected intervals, or the middle one could be removed.

In fact **every candidate interval meets at most three selected intervals**. Otherwise take four of those it meets, in order. Replace the middle two by the candidate interval. This preserves coverage, since the first, candidate and last cover continuously from the first left endpoint to the last right endpoint. If the candidate is already present keep it without paying another copy. This gives a strictly smaller cover. Merely taking an inclusion-minimal cover would not suffice for this step.

Consequently, summing over the selected intervals only, we have
\[
    \sum a_I\le3a,\qquad \sum V_I\le2w,\qquad
    \sum z_I\le 2(z+2b),\qquad
    \#\{I\}\le2a+b,\qquad \sum l\le q+2a .
\]
For the first bound, a removed vertex with at least two distinct neighbors was given its own candidate interval in §2, and can only be charged by a selected interval meeting it. A vertex with just one neighbor costs at most two by point multiplicity. Since the cover still pays the full height range,
\[
       d_F(s,t)\le q+11\sum h
          \ll q+z+b+a+(a+b)^{1/3}(w+a)^{2/3}
\]
by (2) and Hölder. Use \(a+b<w\) to conclude (1).

## 5. Terminal spectra

For any fixed \(\epsilon>0\) remove at most \(O(n^{1-\epsilon})\) vertices or edges in total from a 2-connected graph as here, originally with at most \(O(n^{1-\epsilon})\) low sites. Equation (1) gives a fixed power saving on first positive prices between all distinct connected pairs, including in components with cutvertices. In the common range \(\epsilon\ge1/5\), [the internal mesh](unqualified_physical_mesh.md) now gives a fixed power saving on **all gaps with zero adjoined** at every such pair. Indeed delete edges first, counting their lost ends, then use the vertex-deletion result. A power saving on these gaps is still not the assertion that a specific required price occurs.

[Controls](check_excursion_cover.txt) test actual bands, charges, path closures and optimal subcovers. The order and signed constants come from the cited written proofs.
