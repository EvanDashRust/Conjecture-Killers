# Rate and gap consequences at the actual comparison order

The hypotheses of this note are deliberately separated. BC-RADIAL alone is a lower volume law. The transfers here use actual one-defect minimality and separate price or packing inputs. No change of root or reassembly is used to strengthen the radial hypothesis.

## 1. What counts as a long string?

Call a **run** a true private full-star chain of ordinary nonbridge blocks, with both port degrees two in each block, open vertices outside the original defect, and a real single joining edge between consecutive terms. The two outer port incidences into the exterior are unrestricted. For fixed \(J\), let \({\cal R}(J)\) be the assertion that all such runs of individual maximum price at most J have uniformly bounded length.

* BC-RADIAL gives \({\cal R}(J)\) for every J by [DetourBridge §2](DetourBridge.md#2-bc-radial-suffices-without-changing-the-ambient-graph). This direction uses just the finite order and height calculation. Equivalently one can impose the same run bound at every fixed cap on individual **order**.
* Conversely, with W, the strict unit input and the bounded-mean catalogue result of M/radial_uniform_catalogue.md, these run bounds suffice for BC-RADIAL. The extracted chain at fixed thinness A has linearly many ordinary terms and bounded mean order by V808. The catalogue gives a fixed cap on their individual orders. Its needed sublinear price bound follows from W applied to each block, taking a uniform sublinear envelope from its additive inequalities. The true reallocation cost bounds the number of identifications by the smallest minimum. Thus one consecutive run has unbounded length with a fixed order cap. This avoids an extrapolation from bounded words at **one** cap to all prices.

This distinction matters when measuring the cost on many much smaller induced tests. A bounded-order run is priced in the original graph and is not a claim about a class in an arbitrary auxiliary quotient.

## 2. A full local path bound under the radial hypothesis

Use P of the [ledger](DependencyMap.md), the strict fixed-ratio D2 input, and the additional serial interpolation inputs in M/serial_neighborhood.md §§1–3. Fix \(0<\delta\le1/4\) from P and put \(p=1/(1-\delta)\). In a connected subgraph W of the true minimum, of order w with z exposed sites covering all missing stars and the original defect, every system of k vertex-disjoint paths has
\[
          \boxed{\sum_i |V(P_i)|\le C w^{1-\delta}
                                     (1+z+k)^\delta.}           \tag{1}
\]
The hypothesis on the series obstruction here is just \({\cal R}(J)\) at a sufficiently large **fixed** J. In particular BC-RADIAL suffices with those inputs. One may use BC-STRONG directly, but no unbounded-price class bound is necessary in (1).

For the proof use the stronger bridge bill, M/radial_uniform_bridges.md (2), with its last qualification. It gives the right side of (1) plus the number of real joining edges in the bounded-price strings, in \(O(1+z+k)\) separate strings. To recall why it is exactly these strings, mark path ends and losses, and split the block forest at marked sites and branching nodes. Special blocks have \(O(1+z+k)\) path visits and all the strings have private open stars. An entire used string is traversed between its ends, and the sum of one largest maximum per string is bounded by P by choosing one passage per maximizing block and trimming both ends. Inside any string above the fixed price cutoff the sum of the individual maxima is bounded by a constant times the largest, by the serial interpolation and detour dichotomy. This includes its low-price constituents. In a string below the cutoff, reallocation bounds the number of identifications by J and each run between them has bounded length by \({\cal R}(J)\). Thus the extra price is \(O(1+z+k)\), absorbed in (1) or by the trivial bound w. All slot tests use individual strict-order blocks. If W itself has order N and is a single block use P directly.

A variant uses a bounded donor **only if needed**. If all ordinary blocks of H have maximum above a chosen cutoff, one needs an independently supplied bound on a donor before applying the serial dichotomy. The statement of (1) includes its bounded-donor input. The weaker connected detour of DetourBridge does not need this input, since there a bounded term is forced by a putative violation.

## 3. All-root endpoint improvement and distributed crossings

Let \(O\) be a nonempty connected source in H. Use ambient graph distance from O. Suppose the level at distance L is nonempty. Let \(w=|B_L(O)|\) and let d be the minimum number of sites meeting all O-to-level-L paths in this ball, including terminal deletions. Under (1),
\[
                            w\gtrsim d L^p .                       \tag{2}
\]
This is the cut schedule of M/radial_uniform_annuli.md using the preceding bounded-run reduction. Here is a short direct proof. For \(j=1,\ldots,J\) use consecutive slabs of widths \(\ell_j=\lfloor L/2^j\rfloor\), \(J=\lfloor\log_2 L\rfloor\). Small L uses d disjoint source-to-level paths. At slab j let \(k_j\) be the minimum cost to separate its source ball and its last level within the enlarged ball. Each such cut separates O from the last level L, hence \(k_j\ge d\). It may lie on either endpoint layer. At the first \(j<J\) with \(k_{j+1}\le16k_j\) take the disjoint paths certifying \(k_j\). They all survive in a test X made by restoring the next cut and retaining the components on its inner side. Indeed take all components meeting the j-th ball off the next cut. None meets the next outer level, and all vertices now missing stars lie in the restored cut. The test contains the j-th ball. Use its connected component containing that ball. Then (1) gives
\[
                  k_j\ell_j\ll w^{1-\delta} k_j^\delta,
        \qquad w\gtrsim k_j\ell_j^p\gtrsim d L^p .
\]
Here \(k_j\ge16^{j-1}d,\ \ell_j\ge L/2^{j+1}\). If no such j exists, \(w\ge k_J\ge16^{J-1}d\) suffices. This also proves a lower bound on the volume supporting persistent independent annular crossings. A crossing may meet many other paths outside its certified slab.

For a single root an extra gain at the **same** prescribed exponent follows from [connected detour](DetourBridge.md). For every fixed C there is \(L_C\) such that
\[
                         |B_L(v)|> C L^p
             \quad(L\ge L_C\text{ completed, all roots}).        \tag{3}
\]
Indeed, suppose \(w\le C L^p\). Put \(l=\lfloor L/2\rfloor\) and apply (2) with source \(B_l(v)\) and width \(L-l\). Its minimum cut to level L costs \(O_C(1)\). Keep the inner components and restore that cut as above, obtaining a connected test of order at most w containing the entire \(B_l(v)\), with \(O_C(1)\) exposures. Between v and any level-l site the minimum is exactly l by a retained geodesic. Its maximum by (1) is at most \(C' w^{1-\delta}O_C(1)=O_C(L)\), contradicting (1) of DetourBridge at fixed ratio and bounded exposure. All constants can be fixed in this order independently of N. The same proof gives the little-o inverse at **any bounded d** in (2) for any connected source, by keeping an original geodesic from a nearest source site. This path is shortest also between its individual endpoints.

Equation (3) uses more than BC-RADIAL. The exponent supplied by P need not come close to two. In the arity-independent annular argument the number of actual cut sites appears, not the number of incident edges.

## 4. A near-top gap law independent of its lower endpoint

This section uses only [DetourBridge Theorems 1–3](DetourBridge.md), with their two alternative routes. Take an actual connected subgraph W with terminals s,t, z exposed sites, consecutive simple path prices \(a<b\), gap \(g=b-a\), and headroom \(U=P-b\) at its true maximum P. Fix \(R\ge1\) with \(U\le Rg\). There is a constant \(C_R\) such that the following holds.

In any connected subgraph F of W keeping s,t and some high path (length at least b), let \(z_F\) count actual H exposures. If
\[
                            g>C_R(1+z_F),                       \tag{4}
\]
then a low path (length at most a) survives in F and **every edge of every terminal path of F belongs to some low path in F**. The low path may depend on the edge. For instance all deletions of j edges keeping some high path qualify if \(g>C_R(1+z+2j)\), by taking the surviving component. This works for every fixed headroom-to-gap ratio, even when \(a/g\) is arbitrarily large. The finite factor-two test M/radial_release.md and V842 instead give explicit constants in their own small-headroom range without Broken Chain or D2.

If no low path survives, the new minimum is at least b and the maximum is at most \(b+Rg\le(1+R)b\). The connected detour theorem contradicts (4). Let L be the union of the low paths. For any two different sites x,y on L there are disjoint approaches in L from the two terminals to them in some order, of **summed** length at most a. If one low path contains both, take its corresponding end portions. Otherwise take one low path for each site. Send half a unit from each end of its path to the designated site there. Each source supplies one, each chosen site receives one, and vertex load is at most one. The integral minimum-cost two-unit flow in the split-vertex network supplies the approaches at no greater total length (trivial approaches are allowed). This is the access lemma of S/short_route_coverage.md.

Each component Z off L with at least two contacts has all its F stars when those contacts and their incidences are included. It misses at most \(z_F\) H stars in its open part. At any two different contacts x,y use these same two fixed approaches to extend **every** proper passage through Z. All extended paths must be high since they visit a site off L. Hence \(d_{xy}\ge g\) and \(p_{xy}-d_{xy}\le U\le Rg\). Apply (3) of DetourBridge at \(1+R\). This is impossible under (4). Every vertex on a high path outside L would give just such a component. Finally any edge between two L sites can itself be used with disjoint approaches at cost at most \(a+1<b\). This proves the assertion.

The argument gives a simultaneous local charge even below the threshold in (4). When L exists, for every such Z write \(z_Z\) for the actual exposures of F in Z. Then \(g\le A_{1+R}(1+z_Z)\). At \(g\ge2A_{1+R}\) there are at most \(2A_{1+R}z_F/g\) components off L meeting it twice. This counts physical sites only once even when a deleted boundary vertex lies on all the relevant high routes.

## 5. A necessary family of disjoint crossings at a gap

Fix an actual b-path Q in W, with \(U\le Rg\) and \(g\ge 4C_R(1+z)\), increasing \(C_R\ge2\). Give Q its linear coordinates. A shortcut is a proper ear, with internal sites off Q and not a Q edge, shorter than its span along Q. Its saving is at least g, by substituting it once. Put
\[
                  h=\lfloor g/(8C_R)\rfloor .
\]
Every set of at most h edges outside Q misses a shortcut. In fact after those deletions (4) guarantees a low path. If no ear shortens its span, splitting that path at successive Q visits gives total length at least b by the triangle inequality. This proves the edge hitting bound without assuming arbitrary short ears are disjoint.

Partition Q into consecutive bins of at most \(\lfloor g/4\rfloor\) vertices, their number t at most \(1+8(b+1)/g\) for \(g\ge8\). Use only pairs of bins containing some pair of positions of separation at least \(g+1\). For each such pair, consider all proper Q-ears between them, **without a price restriction**. Permit repeated tips but no shared edge. The maximum cardinality is the minimum off-Q edge cut meeting all such ears. This follows by merging each of the two terminal bins separately and omitting every other Q vertex and all Q edges. Parallel actual incidences keep their individual capacities. The sum of these minima over pairs must exceed h, since otherwise their union hits every shortcut. Thus some two separated bins have a packing of more than \(h/\binom t2\) real edge-disjoint ears between them. Every span there is at least \(g/2\). Each ear has price at most its span plus U by substitution on Q, and either saves at least g or has no positive saving.

This gives \(\Omega_R(g^3/b^2)\) such routes at a growing gap, linear in g for \(b=O(g)\). At a fixed degree cap the vertex version follows with a constant loss by replacing each vertex of an ear transversal by all its incident edges, but neither distinct tips nor vertex disjointness is automatic at high degree. In general **any** transversal of these ears has incident-degree sum greater than \(h/\binom t2\). These are necessary demands, distinct from the near-full matching required by M/inversion_holes.md or V845. The packing does not assert that all the packed ears are shortcuts, nor that all can be used as switches on one cycle.
