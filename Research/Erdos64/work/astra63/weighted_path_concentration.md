# Linear repeated concentrations in paths of variable-price pieces

30 December 2026 UTC. A finite consequence of [the path extraction](uniform_path_edges.md) with [variable turns](short_quotient_packing.md). Every occurrence of a true short cell on a traversal supplies one or two units of flexibility. This removes the loss depending on the length of a path interval in the required concentration. Neither logical nor physical girth enters.

## Statement

Take the **variable** convention of [the short-cycle quota](short_quotient_packing.md#1-statement), on an n-site subcubic quotient Q with no dyadic realization. We may ignore edges in Q. Suppose there are disjoint paths covering its sites, each with at most \(2b\) sites and their total number at most \(1.1n/b\), where \(b\ge2\). Singletons are allowed. Put
\[
                  D_B=10^{32}B^3(1+\lceil\log_2 B\rceil).
\]
Any matching outside the paths missing at most \(10^{-3}n\) vertices contains **more than \(b/D_B\)** links between some two specified paths or within one path.

In particular in the cubic case take a Hamiltonian cycle, or any 2-factor with all component lengths at least b. Cut it into intervals of orders between b and \(2b\) and use the complementary perfect matching. At least \(n/1000\) sites must belong to matching edges whose unordered pair of intervals has multiplicity **greater than \(b/D_B\)**, counting loops to a single interval. Indeed discard all those edges and apply the statement. This holds at every integer b and for every such cut. Thus even when a large fraction of the edges stays between two whole partner cycles, one needs concentrated **subintervals** at every scale.

For a physical application take disjoint three-port regions with one exterior seam per port. It suffices to have at each pair two actual passage lengths, differing by one or two, bounded by \(B-1\). Only the simple circuits of the quotient are used. Extra local options cannot harm the result. All bounds are on the quotient, so very short internal cycles of a region are allowed.

## Extraction

Assume otherwise, with maximum multiplicity \(m\le b/D_B\). In particular \(b\ge D_B\). Apply [§§3–4 of the uniform path test](uniform_path_edges.md#3-extraction-on-the-original-paths) **entirely with logical edge counts**. The proof of the extraction does not use any price or any previous exclusion of short circuits.

For clarity, take successive shortest candidates by number h of matching edges, with \(h\ge16\) and at most six short visits of fewer than \(b/8\) path edges. Remove just the vertices used. The results are disjoint logical polygons with orders between \(hb/16\) and \(2hb\), of total order \(S>n/25\), and at most \(18n/b\) final path segments. Keep direct matching links between polygons, and pair as many other contacts as possible in each remaining segment into links between different polygons. These latter links have labels given by their segments. Before any simultaneous realization is imposed, the count E satisfies
\[
                                      E>0.47 S .
\]
The numerical inputs used there are
\[
        1+17m\le0.01b,\qquad
         640000mS/b+12000m\cdot18n/b<0.03 S ,
\]
which follow here as well. Each segment carries at most b links. Shorter-candidate tests on two different labels still charge at most \(64b\) links between short blocks, and at most \(256m\) direct matching edges between them. These tests require actual paths and cycles in Q only.

## Scale tests

Assign links to the dyadic scale t of their smaller selected polygon, as before. Use active polygons and passive windows as in [the variable-price proof](short_quotient_packing.md#3-a-scale-and-its-blocked-neighbors). In particular shorten the passive windows to at most \(t/(128B)\) sites, and use active blocks of sizes \(t/(256B)\le D\le t/(64B)\). One has \(t\ge b/2\).

The same variable proof works with a bound M replacing 400 on both the number of links per site pair and the number of links of one label **at any one site**. It needs only
\[
      (4H+20)M\le0.015\,t/(256B), \qquad H=10^{10}B^2,
\]
and any link interior off the polygons to have order at most \(t/(10^6 B)\). In fact terminal extension excludes at most \(2HM+8M\) incidences, and the labeled blocker argument uses only distinct target and label choices. The interior bound gives the same price estimate for the long sections, including first hits on the already used part of a label. Consequently all links can be charged at most \(3D/8\) per active block and at most \((4H+20)M\) per passive window.

For \(t\le10^{30}B^3 b\) use the first edge only of every assigned link through a final segment, choosing an active end. Split the final segments into additional passive windows. They and the windows on larger polygons number at most
\[
                18n/b+260Bn/t\le540Bn/b .
\]
All tested links are now actual direct edges with private labels. The partition count in [the original scale application](uniform_path_edges.md#5-applying-two-different-scales-of-the-test) gives \(M=10^{10}m\), since we only shortened the windows. Therefore
\[
                   (4H+20)M\le 5\cdot10^{20}B^2m
                     \le\frac{5\cdot10^{-12}b}{B(1+\lceil\log_2 B\rceil)} .
\]
This suffices for the extension and charges at most \(10^{-6}n\) to all passive sites of this regime, since there are at most \(120(1+\lceil\log_2 B\rceil)\) scales.

For larger t keep the labeled paths through the final segments, using the latter only as labels. The interior order bound holds since each segment has at most \(2b\) vertices. As in the original proof \(M=10^{10}b\) suffices. The passive bound per window is now at most \(5\cdot10^{20}B^2 b\), sufficient for extension. Summing over scales, with at most \(260 Bn/t\) passive sites each time, charges at most
\[
               260 Bn\cdot5\cdot10^{20}B^2 b
                       \frac{2}{10^{30} B^3 b}<10^{-6}n .
\]

In both regimes together the active charge is at most \(3S/8\). Therefore \(E\le3S/8+2\cdot10^{-6}n<0.47S\), a contradiction. This establishes the statement, without requiring a consistent choice of turn lengths on different logical cycles.

The [finite controls](check_turn_quota.py) and [receipt](check_turn_quota.txt) include the bounds on the price and counting parameters. They complement the physical shortcut checks in [the unweighted version](check_uniform_path_edges.py).
