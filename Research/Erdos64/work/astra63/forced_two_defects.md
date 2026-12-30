# Forced smaller two-defect projections at a tight one-free boundary

30 December 2026 UTC. Written finite argument using only the [one-free incidence comparison](capacity_stars.md#physical-license-for-a-free-branch). This result concerns the one-defect or unrestricted order license. It deliberately **forces** graphs of the two-defect type rather than treating their existence as a contradiction.

Take two disjoint sets A of branches and B of middles, with a and b sites respectively, in a finite simple dyadic-free graph. Use chosen incidences with middle degrees two and three. Suppose a selection using zero or two incidences at every middle and at least three at every used branch except possibly one must be empty. This is the one-free license. It holds at order at most the one-defect minimum N, and also at order at most the unrestricted minimum by the order check in the cited argument. A choice of two incidences at a middle produces a physical two-edge path, giving one edge in a simple dyadic-free projection on the used branches.

Assume
\[
                       \sum_{y\in B}(\deg y-1)=2a-2.            \tag{1}
\]
Thus these are the actual one-free equality incidences, for example in either orientation of a bipartite four-loss graph after the usual trims. No degree cap on the branches is imposed. The results hold separately at every allowed trim.

## 1. A two-defect projection for every remote target

Fix a branch f and **any** middle y not adjacent to f. There exists a physical selection giving, after at most one leaf pruning, a nonempty simple dyadic-free graph of minimum degree two with exactly two bivalent vertices. Its order u satisfies
\[
                    u\le \min\{a,\lfloor(2b+2)/3\rfloor\}.
\]
One defect is a neighbor of y in the incidence relation. The other is f itself or a branch sharing a middle with f.

The following strengthening holds in this same relation. If v is any cubic branch sharing **no** middle with f, at least one of the three y adjacent to v admits this projection with **f itself bivalent**, with no pruning at all. Consequently for fixed f there are at least one third as many distinct such y as there are cubic v meeting the condition. The projections may be different and cannot be combined without a further check.

### Shift the incidence polynomial

Write T for the full binary space of even words on each middle, of dimension \(2a-2\). For any binary word x on all incidences write
\[
         q_i(x_i)=\sum_j (x_i)_j+\sum_{j<k}(x_i)_j(x_i)_k,
        \qquad F_f(x)=\prod_{i\ne f}(1+q_i(x_i)).
\]
The quadratic excludes weights one and two, so only \(t=0\) in T contributes to \(F_f(t)\). All sums below are binary. The functions
\[
  H_f(x)=\sum_{t\in T} F_f(x+t),\qquad
  L_f(x)=\sum_{t\in T} F_f(x+t)\sum_j(x_f+t_f)_j
\]
have degrees at most zero and one, respectively. Indeed, after linear parameterization of T, summing kills every monomial missing any of the \(2a-2\) parameters. Thus \(H_f=1\) identically and \(L_f\) is linear since it vanishes at zero. Both functions are invariant under adding any member of T and under adding the three incidence bits at a cubic branch different from f, since the local cubic test is unchanged on complementary words.

Shift by a single incidence at y. There is an odd number of contributing words \(x+t\), all with even counts at other middles, odd count one or three at y, and every used branch other than f full. Drop **any one** of the selected incidences at y. This no longer alters f since y does not see it. The resulting projection is nonempty since the chosen branch at the dropped incidence had at least three edges before dropping and hence at least two now.

The one-free license implies that the dropped incidence created a bivalent branch and f has degree one or two. If f is a leaf prune it. The branch at its other end cannot be the bivalent: otherwise prune this next leaf as well, giving a smaller nonempty graph with at most one bivalent. Nor can its neighbor be of degree at least four. In either case the remaining selection would violate the one-free license, since deletions are made with the entire corresponding paired incidence through each middle. Thus f's neighbor becomes the other bivalent in this case. There is at most one edge per middle, giving the order bound. Also both resulting bivalents are in the same component and the whole graph is connected, since a component with at most one bivalent by itself violates the same license.

### A prescribed endpoint

For an incidence at y the value of \(L_f\) is independent of which incidence was used, by the T invariance. The three values around a cubic v as stated sum to zero. Thus one y has value zero. Among the odd number of solutions for y, the number in which f has odd degree is even, so some solution has degree two there. The dropped edge at y does not touch f. The three-to-one bound on distinct y follows since each middle has at most three neighbors.

## 2. Both alternatives at a neighboring cubic site

There is a stronger conclusion at the interface of f with the ordinary cubic region. If a cubic branch v different from f shares a middle with f, then two projections as above can be forced. One has f itself bivalent, while the other has f as a leaf before the pruning. These use the two other middle neighbors of v as targets, in some order.

Indeed on a middle touching f, evaluate \(L_f\) using the incidence at f itself. Only the zero state of T contributes by the one-free assumption. Thus \(L_f=1\) there. The two remaining neighbors of v are both nonincident with f by square exclusion. Their \(L_f\) values differ by linearity and the cubic identity. The target with value one forces a state with f a leaf. The other forces one with f bivalent.

In particular, if there is any cubic branch, take f sharing one of its middles, available since every middle has at least two incidences. The leaf projection after pruning uses at most \(b-1\) middles, and has at most \(a-1\) branches. Consequently, writing M for the least order of a dyadic-free graph with minimum degree at least two and at most two bivalents,
\[
                       M\le\min\{a-1,\lfloor2b/3\rfloor\}.       \tag{2}
\]
If the value-one target is a bivalent middle, the post-pruning middle count is at most \(b-2\), since that target loses its only selected incidence and cannot be the neighbor removed with f.

For example, take a bipartite crossing graph of minimum degree two with four bivalents in the one-free comparison. In both orientations the weighted bounds are tight: they sum to equality, with \(m_2+2m_{\ge3}\le2a-2\) from [weighted capacity](capacity_stars.md). If some trim in each orientation leaves a cubic branch, then its order is at least \(2\lceil3M/2\rceil\). A sufficient condition is a cubic site in each part with all its neighbors of degree at most three. In fact a specified cubic site can always be retained cubic by choosing incident triples to include it. No alignment between trimmings in the two orientations is needed.

Every projected cycle still has a single simultaneous physical lift, so the [two-defect circumference exclusion](paid_extended.md) through 40 implies a circumference of at least 82 in the original incidence subgraph under (2). In particular this applies before adding back any noncrossing edges. The result concerns a specific physical bipartite subgraph and does not imply that such a subgraph must occur at a first obstruction.

## 3. A further specified second endpoint

If g is a bivalent branch not sharing any middle with f, use for x both incidences at g, still with \(H_f(x)=1\). In every contributing state the unshifted t must have both incidences selected at g: otherwise \(q_g(x_g+t_g)=1\). Every used branch outside f,g is full, and the projection is nonempty. The one-free test forces f to be used at degree one or two. Thus g survives as a bivalent and f survives as a bivalent or transfers a defect by the same leaf pruning. The neighbor-sharing exclusion ensures removing f cannot change the degree at g.

In all these conclusions the smaller graph has two defects and is not claimed to violate the one-defect or unrestricted minimum. This is a strict structural alternative, not a disproof or a proof of the unrestricted conjecture.

### A four-loss application at N

Let G attain finite N with the fewest edges second and suppose it has a bivalent q. The neighbors of q are cubic and high vertices are independent by the elementary [minimum comparison](terminal_comparison.md#exact-reduction). Suppose a single edge deletion suffices to make \(G-q\) bipartite. Then
\[
                         N\ge 1+2\lceil 3M/2\rceil\ge125.
\]
Moreover the resulting crossing graph already contains a cycle of length at least 82.

Indeed \(G-q\) has precisely two bivalents, so its order is at least \(M\ge41\). The bipartite graph after deletion has deficit at most four, and no isolate. Both weighted one-free inequalities force equality and total deficit four. The sides differ by at most one in order. No crossing vertex can have degree one, as removing that branch from a tight orientation loses at most one unit of middle charge instead of two. Likewise every branch keeps at least two contacts under every trimming to triples. Thus no bivalent sees a high and a cubic cannot see two highs. Since the high vertices are independent, on either side all highs have pairwise disjoint cubic neighborhoods. If a side of order a has no cubic, the other side must therefore have at least \(4(a-4)>a+1\) sites, since \(a\ge20\). This proves that each orientation has a possible trim retaining a cubic branch. Apply (2) with both choices. This application uses the actual crossing graph and does not assume that a minimum always has such a deletion.
