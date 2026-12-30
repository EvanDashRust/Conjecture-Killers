# Dyadic cycles from paths with spread matching edges

30 December 2026 UTC. Finite theorem. This uses [the arbitrary-scale turn argument](unbounded_polygon_scales.md), but the input sites are now **paths**, including intervals of a single Hamiltonian cycle. There is no need for a pre-existing factor of disjoint long cycles. The main step produces suitable cycles by taking shortest circuits in a restricted class, removing only the vertices actually used.

## 1. Statement and application

Take disjoint paths covering n vertices, each of order between b and \(2b\), and a matching M on those vertices using edges outside the paths. The ambient graph is finite and simple. Assume M misses at most \(10^{-3}n\) vertices. Write
\[
        L=1+\lceil\log_2 n\rceil,\qquad
        m=\max_{U,V}\#\{\text{matching edges between paths U and V}\},
\]
including \(U=V\), where an internal edge counts just once. Then
\[
            \boxed{\quad m\le \frac b{10^{40}L^3}
                \quad\Longrightarrow\quad
               \text{there is a simple dyadic cycle.}\quad}           \tag{1}
\]
It suffices to work in the union of these edges and paths. No minimum-order or maximum-degree assumption is made.

In a cubic graph a Hamiltonian cycle can be cut into paths of the above orders whenever \(b\le n\), taking the complementary matching for M. The same works on any spanning 2-factor whose components all have order at least b. Thus a dyadic-free graph would require a pair of intervals (possibly one interval against itself) with **more than** \(b/(10^{40}L^3)\) matching edges for every such partition. The test allows arbitrary concentration between two entire members of the original 2-factor provided some partition into path intervals disperses it. Small b relative to L and repeated concentrations inside short intervals are genuine remaining cases.

Assume the bound on m and suppose there is no dyadic cycle. Since \(m\ge1\) we have \(b\ge10^{40}L^3\).

## 2. Producing the polygons

A candidate is a simple physical cycle using \(h\ge8\) matching edges. This gives h visits, each a path in one of the original paths between two successive matching edges. Require at most four of those visits to use fewer than \(b/8\) path edges. Call such visits short. The same original path may supply several visits, which must have disjoint vertex sets. The order of a candidate lies in
\[
                              [hb/16,\,2hb].                      \tag{2}
\]
Indeed at least half of its visits are long. Count the matching edges by charging one per visit.

While there is a candidate, choose one with smallest h and remove just its vertices, retaining all surviving edges. Call the resulting disjoint cycles the selected polygons and their total order S. The remaining path pieces are intervals of the original paths, and a removal with h visits increases the number of pieces by at most h. Thus the number p of nonempty final pieces satisfies
\[
                           p\le n/b+16S/b.
\]

The number of remaining matching edges is at most
\[
                    (b/4+1+9m)p\le0.26b p .
\]
For the proof discard edges internal to a single remaining piece, at cost at most mp. If there are more than \((b/4+1+8m)p\) other edges, repeated removal of a piece with at most \(b/4+1+8m\) remaining incidences leaves a nonempty subsystem with every degree above this threshold. Start with any one edge and extend a simple path on distinct pieces, always using turns of length at least \(b/8\) in the pieces. At the terminal piece at most \(b/4+1\) contacts are too close to the arrival. Exclude also the last seven preceding pieces at cost at most \(7m\). A permitted exit exists. If its target is already on the path the part from that target to the terminal and the new edge give a candidate, even allowing the pivot turn to be short. Otherwise the path grows. Both possibilities contradict finiteness and the stopping rule.

Each removed vertex destroys at most one matching edge. Therefore
\[
                           0.4995n-S\le0.26n+4.16S,\qquad S>n/25.   \tag{3}
\]

## 3. A bound on parallel contacts from short arcs

Fix a selected polygon C with h visits. A block here is a consecutive **linear** interval of at most \(\lfloor h/8\rfloor\) visits, with every strictly internal visit long. Consider two disjoint such blocks, either both in C, or one in C and the second in a subsequently selected polygon, with the same length bound in terms of h. The second block may instead be just an interval of one final unselected path piece, counted as one visit.

There are at most \(36m\) matching edges between the two blocks. To prove this take any two such edges. Denote by d and e the absolute differences of their visit indices in the two respective linear orders. On each block the path between the two contacts traverses d or e matching edges and at most two partial visits. If a difference is zero, this path uses just the relevant portion of a single visit. Both contacts are distinct since M is a matching. The two paths together with the two chosen edges form a **single simple physical circuit**, because the two blocks are vertex-disjoint and neither of the chosen edges is internal to a block. It has \(d+e+2\) matching edges, strictly fewer than h, and at most four short visits. It was available at the step choosing C, since all later or surviving vertices were then present. Minimality gives \(d+e+2<8\). Thus the occupied endpoint indices on each side lie in at most six consecutive positions. Each of the at most 36 pairs of positions uses at most m edges, even when the original path names agree.

Within a single such block of C, a matching edge cannot have indices differing by seven or more. Otherwise it alone with the intervening path forms a shorter candidate. Hence there are at most \(13m\) edges per visit in this within-block count, including edges on a single visit.

To partition C into blocks, first cut the circular order into successive lists of at most \(\lfloor h/8\rfloor\), then separate any short visits as singletons. This uses at most 24 blocks since \(\lfloor h/8\rfloor\ge h/16\) and there are at most four short visits. Thus at most
\[
                        \big(13h+36\binom{24}2\big)m\le1300hm
\]
edges of M have both ends on C. This includes its own matching edges.

Let E be the number of matching edges touching at least one selected polygon, except those with both ends on the same polygon. By (2), (3), and the original bound on unmatched sites,
\[
              2E\ge S-0.001n-41600mS/b,\qquad E>0.47S.            \tag{4}
\]

## 4. Use the selected polygons at their own scales

Assign each edge counted by E to the smaller dyadic scale of its two incident selected polygons, or to its unique selected polygon's scale for an edge going to an unselected piece. At scale \(t=2^j\) use exactly those assigned edges. Active sites are the selected polygons of orders \(t\) through \(2t-1\). Passive sites are windows of at most \(t/32\) vertices on the larger selected polygons and on every final unselected path piece. For each such object take the minimum number of windows, splitting only into consecutive subpaths. The total number of passive sites in this test is at most
\[
                p+32 n/t+n/(2t)\le300n/b,
\]
since \(t\ge b/4\) by (2). Thus in particular \(j\ge100\).

We claim that between any two sites in this test the multiplicity is at most
\[
                                      M_0=10^8m .
\]
For an active polygon C of h visits,
\[
                           t/(2b)\le h<32t/b .
\]
Between two active polygons take the one selected earlier and use its h for the partition into blocks of §3 on both sides. Their visit counts differ by a factor at most 64, so each uses at most \(16\cdot64+8=1032\) blocks. The same estimate works between an active polygon and a window on a larger polygon **selected earlier**: in this case the earlier polygon has at most as many visits as the active one, and the ratio of counts is at most 64. The first assertion uses the greedy choice of h. The same candidate class persists when vertices are removed, so the chosen h values do not decrease.

For a window of a **later** selected polygon, use the h of the active one. The window touches a run of at most
\[
                        t/(4b)+6\le h/2+6
\]
visits, since every fully included long visit contributes at least \(b/8\) vertices. There may also be two end visits and four short visits. Enlarge the window to those visits before the partition. In case it meets all visits use the whole polygon. Again 1032 blocks suffice. A window on a final piece takes just one block. Now the two-block estimate \(36m\) gives the claim in all cases, since \(36\cdot1032^2<10^8\).

We use the single-scale extension and deletion argument of [the polygon theorem, §§3–5](unbounded_polygon_scales.md#3-paths-at-one-scale). The extra passive windows need only be disjoint paths of the indicated cost, with no passive-to-passive edges among the tested edges, both true here. The multiplicity required in that argument can be replaced by any scale bound \(M_0\ge1\) with
\[
               (H_j+5)M_0\le 0.015\,t/64,\qquad H_j=10^{21}(j+1).
\]
Indeed this is exactly the inequality used to leave enough choices in the arrival block, and passive deletions cost at most \((H_j+5)M_0\) per window. In our case
\[
          (H_j+5)M_0\le 2\cdot10^{29}L m
                          \le 2\cdot10^{-11} b/L^2 ,
\]
which suffices since \(t\ge b/4\).

The active blocks are charged at most \(3S/8\) in total. There are at most L scales used, so all passive windows together are charged at most \(6\cdot10^{-9}n/L\). Therefore
\[
                             E\le 3S/8+6\cdot10^{-9}n/L<0.47S
\]
by (3). This contradicts (4) and proves (1).

This argument keeps the entire chosen seam matching available when testing the shortest permissible circuit in the residual paths. It never contracts a path for the purpose of asserting a physical cycle length. The large constants are sufficient choices, with no claim of optimization.
