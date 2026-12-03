# Exterior trees at forty-vertex patches

Let P be the union of p≥1 vertex-disjoint copies of the named bipartite T40 in a finite simple cubic graph. Choose a maximum cut among colorings that keep the two parts of each copy opposite. Assume this cut contains no simple dyadic cycle with zero or two monochromatic edges. Write x for the number of crossing edges from P to its exterior, N for the number of exterior vertices, and b for the number of those vertices with no physical neighbor in P. The direct crossing joins among patches form a forest with u edges and k=p−u components. The audited patch-boundary argument gives x≥8p+k. Its flips of whole forest components are available with the present restriction; its remaining steps only construct literal cycles. Flipping all of P shows that the number of physical spokes is at most 2x, whence N≤2x+b.

Consider each connected component in the crossing subgraph induced on the exterior. A spur is a crossing spoke entering it from P. Let a count components with one spur and q count those with at least two.

**One-spur components.** Flipping the component shows its total physical boundary has size at most two. Exterior single-site flips imply every exterior site has at least two crossing neighbors in the full graph. Thus inside the component all sites except possibly the spur endpoint have crossing degree at least two. The component contains a crossing cycle: it cannot be a singleton or a finite tree with two leaves. The cycle is even and cannot have length four, so the component has at least six vertices. At order six it is a spanning C6. Every possible crossing chord gives a C4. Cubicity and the two-edge boundary would require at least two additional internal edges, necessarily disjoint monochromatic chords. On the C6 each 3-vertex color class supports at most one disjoint chord. Normalize the first chord to 0–2 along the rim. The second chord is 1–3, 1–5 or 3–5. The respective four-cycles are 0,1,3,2; 0,2,1,5; and 0,2,3,5. All use two mates. Consequently each one-spur component has at least seven vertices. If it has seven then boundary parity forces exactly one outside incidence, so at least six sites are bare. At larger order at least six are bare as well.

**A tree pairing.** In each component with s≥2 spurs choose a spanning tree of its crossing exterior edges and attach the s spokes as leaves. Actual patch ports are distinct, while several spokes may end at one exterior vertex. Choose an even number of spokes. On the tree keep the edges that separate an odd number of chosen leaves from the remaining chosen leaves. The retained edges have degree two or zero at each exterior vertex, since parity there is even and the augmented tree is subcubic. Each chosen leaf has degree one, so the resulting paths are vertex-disjoint and pair up exactly the chosen ports.

In any simultaneous choice, paths of physical length at most 13, together with the u direct joins, form a multigraph forest on the patches. A circuit through r≥2 patches would have total connector length at most 13r and all edges crossing, so the verified port-cycle lemma applies. A loop may have length C=2 when its ports share an exterior neighbor. In the full range 2≤C≤13, the archived common path menus include 32−C for the required parity, producing a simple C32. Thus there are at most k−1 short paths in every simultaneous pairing.

**Fractional count.** In an even-spur component choose all s spurs with weight one. For odd s≥3, omit a uniformly chosen spur, use the other s−1, and give every paired path weight s/(s−1). In either case the weighted number of pairs is s/2. For odd s, an exterior tree edge that separates i spurs on one side is used with probability i/s when i is even and (s−i)/s when i is odd. Both are at most (s−1)/s. Thus its weighted expected use is at most one, as is immediate for even s. Since all path weights are at most 3/2, the expected weighted number of short paths is at most 3(k−1)/2. Each remaining path uses at least twelve exterior tree edges, its two spokes contributing the other two edges. The q trees therefore have at least

```
12[(x−a)/2 − 3(k−1)/2] = 6(x−a)−18(k−1)
```

edges in total, and the number of their vertices exceeds this count by q. The a one-spur components contribute at least seven vertices each, disjoint from the trees just counted. Hence

```
N ≥ 6x−18(k−1)+a+q,
b ≥ 4x−18(k−1)+a+q ≥ 32p−14k+18+a+q.
```

When all twenty ports of every patch go to the exterior, x≥10p and k=p, giving b≥22p+18+a+q. Also a+q≥1, since x≥8p+k>0. In particular any cubic host with such vertex-disjoint patches and b≤18p+18 contains a dyadic cycle. For fully external ports b≤22p+18 suffices. One chooses a patch-preserving optimum, which always exists, and obtains a zero- or two-mate dyadic in that cut. The assertion for an arbitrary globally maximum cut applies when it preserves the patch bipartitions.

The unweighted argument also validates the proposed weaker inequalities. Taking floor(s/2) pairs per tree gives 3L≥x−a. The a singleton-spur components are disjoint from all paired paths. Since a short path has at least one exterior vertex and a long one at least thirteen, N≥13L−12(k−1)+7a. Nothing in this count requires distinct exterior neighbors for the original spokes.
