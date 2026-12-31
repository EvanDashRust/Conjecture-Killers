# Long escapes on a shortest physical path without a width hypothesis

31 December 2026 UTC. A signed interval test as in [shortest-route escapes](shortest_route_escapes.md). We allow a wide interval anywhere in the menu, including far above the distance. There is a logarithmic loss on the displacement scale and **no logarithmic loss in the number of disjoint paths**. The proof uses physical vertices throughout and needs no rigid decomposition.

## 1. Results

Take a finite simple connected dyadic-free graph strictly below the one-defect minimum N, with z vertices of degree below three. At two distinct terminals s,t let A be the simple path lengths, \(d=\min A,\ p=\max A\), and put
\[
     w=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-a),\qquad
     E=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-2a),\qquad
     R=1+\left\lceil\log_2(1+w/d)\right\rceil .
\]
There are absolute positive constants \(\delta,c\) such that, whenever
\[
              E\le\delta d,\qquad z+R\le\delta d,               \tag{1}
\]
the following hold on **every** shortest s,t path P. Write \(f(v)=\operatorname{dist}(s,v)\).

1. There are at least \(cd\) pairwise vertex-disjoint paths beginning at different P sites x and ending at sites y, with no internal P visit, such that \(|f(y)-f(x)|\ge cd/R\). The last site may be on or off P. In particular the order is at least \(c^2d^2/R\).
2. There are at least \(cd\) pairwise edge-disjoint proper P-ears with end separations at least \(cd/R\). Their contacts may repeat. They may all be taken between two disjoint sets of P sites whose distance from one another is at least \(cd/R\). Further, there are \(cd/O(R^2)\) such ears with the two ends in a single fixed pair of disjoint intervals of P at this separation.

There is a consequence with no growth or width hypothesis on p. Let d grow, assume \(z=o(d),\ E\le\delta d\), and let L be the longest simple path anywhere in the graph. If \(L\le d^{2-\epsilon}\) for fixed \(\epsilon>0\), there is a set S of sites with
\[
       |S|\le (1+L/d) d^{o(1)},\qquad
                         \sum_{v\in S}\deg v\ge c d .           \tag{2}
\]
In particular if the maximum degree is \(d^{o(1)}\) then \(L\ge d^{2-o(1)}\). The bound on L does not require either endpoint of a longest path to be prescribed.

## 2. Costing independent geodesic sections

Suppose disjoint connected subgraphs \(F_i\) meet P in consecutive sections with their edges, so every set of simultaneous replacements between the section ends gives an actual s,t path. Let \(d_i\) be the length of that section and \(z_i\) the number of sites of degree below three in \(F_i\). Thus \(d_i\) is also the distance inside \(F_i\). We show that for sufficiently small absolute \(\eta>0\) and sufficiently large absolute B, the following is impossible under \(E\le\delta d\):
\[
    \sum d_i\ge(1-\eta)d,\qquad
    \max d_i\le d/(BR),\qquad
                        \sum(1+z_i)\le\eta d.                  \tag{3}
\]
Here and below the constants may be chosen to require large d in (1).

Write \(p_i\) for the maximum through price in \(F_i\). Take an absolute \(\gamma\in(0,1/4)\) so small that, apart from sections of length at most \(C_0(1+z_i)\), each has
\[
 p_i\ge(2+\gamma)d_i,\quad |A_i|-1\ge c_0 p_i,\quad
                       A_i\ \text{has a unit difference}.
\]
This uses [the damaged margin](damaged_margin.md), [ordinary terminal counting](linear_terminal_unbounded.md) and [the through-core unit test](physical_tile_cut.md). All degree deficits in the margin are at most \(3z_i\). The omitted length is at most \(C_0\eta d\).

For **any** retained sublist of maximum \(P_*=\max p_i\), write \(W=\sum(p_i-d_i)\) on it. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) on the menus translated to minimum zero, these differences sum to a set covering the integer interval from at most \(C_1P_*\) to at least \(W-C_1P_*\), whenever this lower estimate gives a nonempty interval. The density used is \(\sum(|A_i|-1)\ge c_0 W\). Holding all other parts of P fixed therefore gives
\[
                        W\le(1+\delta)d+3 C_1P_* .             \tag{4}
\]
Indeed a violation makes the interval nonempty and gives \(E>\delta d\) after restoring d. This is an additive charge at **the least s,t price**, regardless of the position of any pre-existing long interval.

Fix \(\kappa>0\) sufficiently small relative to \(\gamma,C_1\). At most \(C_2R\) retained sections have \(p_i>\kappa d\), for an absolute \(C_2\). First at most boundedly many have \(p_i>w\) by the [independent list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) with cap \(\max(1,w)\). Its hypotheses are precisely the linear size, unit difference and translated independent sums above. For the others split \((\kappa d,w]\) into doubling classes. Each class holds boundedly many by (4), since each \(p_i-d_i\ge p_i/2\) and \(d\le P_*/\kappa\). This accounts for the logarithm in the statement.

Take \(\eta\) sufficiently small and B sufficiently large that the lengths of the omitted and the large-price sections together, plus the uncovered P edges, are at most \(\gamma d/8\). The remaining sublist has
\[
             W\ge(1+\gamma)(1-\gamma/8)d,\qquad P_*\le\kappa d .
\]
This contradicts (4) for \(\delta\le\gamma/4\) and \(3C_1\kappa<\gamma/4\). This proves the obstruction (3).

## 3. Disjoint escapes in separate bands

Set \(k=\lceil 4BR\rceil\). Divide the \(d+1\) integer coordinates of P into k disjoint consecutive bands of nearly equal size. Use the same bands for f. Each P length is at most \(d/(BR)\) and at least \(d/(2k)\) by choosing \(\delta\) sufficiently small. Put \(r=\lfloor \eta d/(100k)\rfloor\), positive and at least \(\eta d/(200k)\) by the same choice.

In band \([a,b]\) use only the induced subgraph at heights in that band. Take the P interval \([a+r,b-r]\) as sources and all vertices at heights a or b as targets, with vertex capacity one throughout. Let \(m_i\) be the maximum number of disjoint paths. A vertex cut of this size is allowed to include sources and targets. Take the components off the cut meeting surviving sources, restore all their neighbors in the cut, and include the entire P portion of this band. Take all edges on the retained sites. The result is connected and meets P in exactly the indicated section. Every included site retains its original degree except possibly the cut sites and the P margins. Indeed no component used in the test reaches either boundary layer. Thus the total cost in (3) over the k bands is at most
\[
                         z+\sum m_i+2kr+3k .
\]
The uncovered length is at most \(k-1\). By (3) and (1), \(\sum m_i\ge\eta d/2\) for sufficiently small \(\delta\).

The maximizing path systems are disjoint between bands. Since all \(d+1\) P sites can be visited at most once, a fixed fraction of these paths make at most a bounded number of visits. Split each at all P visits. The displacement from its start to its target is at least r, so a piece starting on P has displacement at least a fixed fraction of r. Taking one such piece per retained path proves conclusion 1.

## 4. Edge-disjoint ears and a common choice of separated sets

Take \(l=\lceil1000k/\eta\rceil\) nearly equal consecutive cells on P. An ear is long in this section if its ends belong to cells whose indices differ by at least two. This gives separation at least \(d/(2l)\). A set of edges off P hitting all long ears must have size at least \(\eta d/10\), decreasing \(\delta\) if necessary.

To see this delete the proposed edges. Every remaining component off P attaches within at most two consecutive cells, of total size at most \(2(d+1)/l+2\), or an ear would survive. No chord exists since P is shortest. Return to the k bands of §3 along P. For each P section include all components with a nonempty surviving contact list entirely in that section, and restore the surviving edges to their contacts. Use the P section itself. The graphs for distinct sections are disjoint, and a component omitted for straddling P sections can cost P incidences only within \(2(d+1)/l+2\) sites of a section end. Thus the charge in (3) is at most
\[
                z+2|\text{deleted edges}|+k(4(d+1)/l+9).
\]
For fewer than \(\eta d/10\) deletions this is below \(\eta d\). The uncovered length and maximum section length are as in §3, contradicting (3).

It is important to extract many edge-disjoint long ears without losing a factor l for their possible source cells. Form a graph on the off-P vertices in which each edge to P terminates at its own separate leaf. Give each leaf the cell label of its original contact. A path between leaves of nonadjacent different labels gives one legal long ear. Use unit edge capacities and let F be the maximum fractional packing of all such paths. The finite path packing linear program has dual nonnegative edge lengths of minimum sum F for which each such path has length at least one.

For each cell i measure distance to its set of leaves in these lengths, allowing infinity. At any vertex at most two labels have distance at most \(1/4\), and if two they are consecutive. Otherwise the two short approaches yield a forbidden short path in this metric, by erasing loops. Take a uniform random radius in \([1/8,1/4]\) and put into the cut every edge crossing the boundary of **any** cell's closed distance ball at that radius. Each long path is cut by its starting cell's ball. An edge of length x can cross only for one of at most four labels near one of its ends, each with probability at most \(8x\) by the distance inequality. This gives a cut of size at most \(32F\). The integral cut lower bound proves \(F\ge\eta d/320\).

Independently assign a fair bit to each cell. Call cells of bit one red. Call a cell blue when its bit and all its immediate neighbors' bits are zero. No red and blue cell can be equal or consecutive. For any fixed orientation of one ranked path in the fractional packing, its first label is red and its last blue with probability at least \(1/16\), by the separation. Some choice preserves fractional red-to-blue value at least \(F/16\). The ordinary integral edge flow between these sets gives at least that many **edge-disjoint** paths with those types of endpoints. Opening the leaves restores precisely the indicated ears. The red and blue P site sets have physical distance at least \(d/(2l)\), since P is geodesic. The final pair-of-intervals assertion follows by pigeonholing the \(l^2\) cell pairs.

## 5. The concentrated alternative

If \(L\le d^{2-\epsilon}\), then \(w\le p\le L\) and \(R=O(\log d)\). For each pair of nonadjacent cells a vertex-disjoint family of m long ears gives, by [almost-linear rung traversal](almost_linear_rungs.md#1-statement),
\[
                   L\ge (d/(2l))m^{1-o(1)}
\]
when m grows, since the two P sections are disjoint and the open rungs miss both sections. Thus uniformly \(m\le (1+L/d)d^{o(1)}\). Apply vertex Menger with the two original P sections, allowing terminal cuts, using only off-P vertices and their contact edges to the chosen sections. Unite these \(O(l^2)\) cuts. Every edge-disjoint ear of §4 hits the resulting S, so at least one distinct incident edge is paid per ear. This proves (2).

The calculation neither treats an arbitrary longest path as a terminal price nor assumes the opening of an individual slot preserves the whole-graph degree bound. The source of (2) can be a large number of arms sharing few high vertices.

[Finite controls](check_signed_geodesic.py) and [receipt](check_signed_geodesic.txt) include 300 weighted leaf-label systems, 434 ranges of the cut radius and 8,392 separated colorings, in addition to local tests for the signed expansion. These checks do not establish the general margin or detour estimates.
