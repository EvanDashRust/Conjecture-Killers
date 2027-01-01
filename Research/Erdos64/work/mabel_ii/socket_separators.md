# Three exits give separators and a packing of exceptional circuits

1 January 2027 UTC. This section uses the actual short construction of [short routing](short_routing.md). The graph-order comparison at N is **not** required. The separator applies to arbitrary seams among triangles and pentagons, and to other bounded pieces with the three-contact condition below.

## 1. A physical assembly

Use a finite simple dyadic-free graph containing pairwise disjoint connected pieces, with interpiece edges of an abstract multigraph J realized by nonempty simple paths. Choose one realization per edge, with disjoint interiors avoiding all pieces. Each endpoint is a socket on its piece. At each socket use at most one incidence of J. The sizes of pieces and lengths of paths are at most a fixed K. Edges of the host outside this description can be discarded. We can ignore loops for expansion.

For each three distinct sockets in one piece, consider all differences of lengths of simple internal paths for each of their three pairs. Take the gcd over these differences (zero for all zero). Assume it is one or two for every triple.

In particular this holds for a cycle of odd prime length, even with only some of its sites active. For any three contacts the three consecutive arc lengths \(a_i\) sum to the prime k. The signed differences \(k-2a_i\) sum to k and are not multiples of k. Hence their gcd is one. The same proof works at even length if the indicated gcd is two.

**Claim.** Every subgraph of J of order m sufficiently large in terms of K has vertex expansion less than \(m^{-1/7}\ln^2(2m)\) on sets of order at most half. For any \(2\le s\le m\), at most
\[
                          C_K m\,s^{-1/7}\ln^2(2s)                \tag{1}
\]
vertices, or that many edges with a changed constant, suffice to leave parts of order at most s. Sizes in (1) count pieces. The result is uniform under arbitrary subfamilies and omitted links.

### Expansion and rank

Suppose a subgraph on m pieces has expansion \(\alpha\le1\). Retain just its pieces and its nonloop paths. The resulting physical graph X has order \(n=\Theta_K(m)\) and expansion \(\Omega_K(\alpha)\). Here is a direct check. Assign the open vertices of each interpiece path to one end. This partitions X into connected bags of size at most \(B=K+K^2\). Each logical edge between different bags has an actual edge between them. For \(S\subseteq X\) of order at most half put \(b=|\partial_X S|\), and let F,H be the lists of bags wholly inside and wholly outside S. Every split bag costs at least one of the b boundary vertices. If \(b\ge |S|/(2B)\) we are done. Otherwise both F and H have at least \(|S|/(2B)\) members. If F is the smaller list, every neighbor bag off F is split or meets the physical boundary. If H is smaller, each neighbor of H outside H is split or is a full bag adjacent to an outside boundary site. The latter count is at most Kb by the bound on external incidences per outside bag. Thus \(\alpha |S|/(2B)\le(K+1)b\) in either case.

If \(\alpha\ge m^{-1/7}\ln^2(2m)\), apply [short routing §1](short_routing.md#1-statement) to X at \(h=2\), with t a sufficiently large constant times \(m^{1/7}/\ln^2(2m)\). Its size test \(t^7\ln^{10}(2n)=o(n)\) holds. The small-divisor case is impossible by [the link closure](short_routing.md#7-one-actual-path). Thus the output U has a central skeleton T, every path in U between its distinct anchors has a fixed endpoint residue modulo \(H>2\), and it has \(\Omega_K(n/t)\) anchors. Only \(O_K(t^5\ln^6(2n))=o(n/t)\) vertices were omitted.

No anchor is internal to one of the chosen interpiece paths. Those vertices have degree two and an anchor has at least three independent directions in U. Thus some anchor x belongs to a piece P surviving intact in U, since the pieces have bounded size. There are three disjoint paths in U from different sockets of P to distinct anchors outside P, avoiding P after their starts. Use sources at the surviving external incidences with only outgoing arcs and take all anchors off P as targets. A path may stop at its first target. After any two network vertex deletions, simulate a lost source by deleting its sole external neighbor in U. Other deleted vertices off P are deleted as themselves. These at most two deletions leave x connected to another surviving anchor outside P by 3-connectivity of T and its disjoint expansions. Indeed each loss disables at most one anchor or one link. At the **last** exit from P the corresponding source is available. This proves rank three, including the terminal capacities, by Menger.

For each pair of these three paths, use the same fixed external portions and any one internal passage between their sockets. The result is a simple path between the same two distinct anchors of T. Therefore H divides every internal price difference on all three pairs, contradicting the hypothesis. This argument uses only two paths in each individual test, but their three different entrances are simultaneously guaranteed.

### From expansion to cuts

For completeness, above a sufficiently large stopping size s take a current part of m sites, choose a nonempty set of \(k\le m/2\) sites with fewer than \(k m^{-1/7}\ln^2(2m)\) outside neighbors, erase the incident crossing edges and recurse on the two sides. The maximum logical degree is K. Charge the cost equally to the smaller side. In each dyadic range \([2^i s,2^{i+1}s)\) a site pays at most once, since its next size has at least halved. Summing \(K(2^is)^{-1/7}\ln^2(2^{i+2}s)\) gives (1). Instead one may delete an endpoint of each erased edge. Small s are covered by increasing the constant. The comparison uses only subgraphs of the original physical assembly.

## 2. Many short obstructions in a mixed pairing

Now take [paired pentagons](pentagon_smoothing.md#2-a-finite-three-price-budget) with the three prices there. Suppose every socket is paired, with the ambient simple graph still dyadic-free. On a circuit C of the pentagon multigraph, let j be its length, D the least power of two at least j, \(z=z(C)\) the total charge (two for each direct link and one per short link) and f the number of turns joining diagonal sockets. Include loops and parallel digons among circuits. Call C exceptional if
\[
                j=D\quad\text{or}\quad 6j-2z+f\le 4D .           \tag{2}
\]
There are absolute \(k,c>0\) such that the number of direct links plus the maximum number of vertex-disjoint exceptional circuits of length at most k is at least cp. **With just short and long links this gives a linear packing**. On every exceptional circuit,
\[
                           f+3z>3j,\qquad z>2j/3 .               \tag{3}
\]
When every link is short or long, each exceptional circuit has strictly more than two thirds of its links short, and its length is dyadic (allowing one or two) or satisfies \(D/2<j<4D/7\).

To see the restrictions, if \(f+3z\le3j\), the number \(x=2j-z\) is at least j. The cycle supplies
\[
                      [\,6j-2z+f,\ 11j-3z-f\,] .
\]
Indeed the independent link increments through x absorb the gaps of three in adjacent turns for \(j\ge2\). A loop under that hypothesis is long or short with an adjacent turn, or long with a diagonal turn, each already excluded. The upper endpoint is at least \(8j\) and the lower at most \(7j\), ruling out both cases of (2). This proves (3). With only short and long links the interval applies to all \(j\ge2\) and its upper endpoint is at least \(7j\), giving the extra strict bound at a nonpower j. Any remaining short loop is already counted.

Consider any subgraph obtained by deleting edges so that no exceptional circuit remains, retaining all p vertices. Write b for the new number of unpaired sockets, o the number of odd hole counts, c' the component count, e the number of remaining edges, M the capacity and r the rank. This graph is simple and has no dyadic circuit length by (2). If \(r>0\), take an edge-disjoint family from [rounded slack](../astra63/dyadic_slack_rank.md#1-a-necessary-score-near-powers-of-two) with \(\sum(D-j)\ge r\). Outside (2) we have \(4D< 7j-2z\). Writing Z for the remaining charge, and d for the number of remaining direct links, we have \(Z-z(F)\le e-\ell+d\). Thus
\[
 \begin{split}
                   4r&<3\ell-2z(F)\le M-2Z+2e+2d,\\
                   2Z&< M+2e+2d-4r=p+(b+o)/2+2d-4c'.
 \end{split}
\]
Use [the positive coefficient gain](shared_pentagons.md#1-result) on this same residual system. It gives
\[
         \delta p< (7b+9o)/2+6d-12c'\le8b+6d,\qquad
                          \delta=2^{-33554442}.                  \tag{4}
\]
When the rank is zero, \(b=3p+2c'\) gives (4) immediately. For a transversal of edges of the original graph, each removed edge costs two holes. Thus if \(d_0\) is the original number of direct links and \(\tau\) the edge transversal number of (2), we have \(16\tau+6d_0>\delta p\).

Apply (1) using one actual realization per link of cost at most seven. The underlying pentagons meet the three-exit hypothesis. Choose a sufficiently large fixed k so at most \(\delta p/64\) edges need be cut to leave pieces of order at most k. If \(\delta p<64\), the same assertion holds by increasing k if necessary. In the remaining multigraph take a maximal vertex-disjoint packing of exceptional circuits. Deleting all edges incident with its sites costs at most \(5k\) per packing member and kills every remaining exceptional circuit. Thus
\[
                   80k\,\#\text{packing members}+6d_0
                                   >3\delta p/4 .
\]
The selected circuits have disjoint sockets and use mutually private connectors. Their exceptional property is a restriction on the quotient configurations. It does not assert that any one of them already gives a forbidden physical length.
