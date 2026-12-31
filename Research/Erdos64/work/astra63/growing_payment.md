# A raised degree threshold at the order-to-defect ratio

31 December 2026 UTC. We give a conditional density estimate at all orders, then combine it with [concentrated excess](concentrated_excess.md). An initial cutoff is needed. It can be set in terms of the **bounded-degree linear-loss constant**, the expansion inputs and the displayed parameters, before the final marked compactness argument. This is a partial answer for a growing degree threshold. It does not force a power of the order when the bivalent count is itself large.

## 1. Precise comparison

Fix \(L\ge4\) integral and any positive integer k. Put \(\rho=49/100\). For a finite 2-connected graph B of order \(a\ge3\) and b bivalents define, with an initial cutoff S specified below,
\[
 \begin{split}
  D(a,b)&=L\quad(a\le S),\\
  D(a,b)&=L+\left\lfloor
                  \min\{a^{9/10},(a/\max(1,b))^k\}
                              \right\rfloor\quad(a>S),\\
  F(a)&=(a-S)_+^{99/100}.
 \end{split}
\]
A target is B with \(b\le2\) or
\[
          \rho\sum_{v\in B}(d_B(v)-D(a,b))_+\ge b+F(a).         \tag{1}
\]
All degrees are internal to the physical B. Increasing S only relaxes the test.

There exist finite S and constants C and K depending only on the displayed parameters such that for any finite simple dyadic-free G of order n and d vertices below degree three,
\[
                               n\le C(d+|T|)                      \tag{2}
\]
whenever the edge set T meets every target of order through K. The initial cutoff is allowed to depend on k. In particular a bounded outcome may lie below S. The feature of the proof is the following **all-order statement**. In a graph with no target of any order, simultaneously on every subgraph H:

* the number of low sites is at least \(\beta |H|^{1-\gamma}\) with explicit choice of \(\beta,\gamma\) from §2,
* that bound then upgrades to a linear one, by a second use of the same expansion mechanism.

The first assertion uses only a uniform **upper bound** \(L+a^{9/10}\) for D after S. Thus it applies also to the order-only threshold, for which the second assertion is open here. The all-order argument needs neither the free-walk transfer nor a minimum-order hypothesis.

## 2. Constants and the initial range

Use
\[
                          \gamma=1/(10000k).
\]
Let \(C_0\ge1\) be an all-order linear-loss bound on a simple dyadic-free graph without a target at constant threshold L and zero penalty. This uses just [the block sum and truncation](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere) with [bounded-degree linear loss](linear_loss.md). Choose \(0<\beta<1/(10 C_0)\). For every nonempty graph H without targets at any order through its own order m, if \(m\le S\) its low count is at least \(m/C_0\). In particular it strictly exceeds \(\beta m^{1-\gamma}\).

We choose S at least the fixed numerical threshold for all large-m estimates in §3 with these \(\beta,\gamma,L\), including those of [the robust edge theorem](three_port_buffer.md). The constants in that section do not otherwise use S.

## 3. First minimum and polynomial density

Work first under only \(D(a,b)\le L+a^{9/10}\) above S. If the polynomial bound fails, take a subgraph H of least order m with at most \(\beta m^{1-\gamma}\) low sites, writing E for them. Then \(m>S\). All proper nonempty subsets of H, as induced graphs, have strictly more than their order times \(f(s)=\beta s^{-\gamma}\) low sites at order s.

By [the minimum-piece calculation](minimum_star_piece.md#2-expansion-at-u), H has vertex expansion at least \(1/t\) for \(t=m^{1/1000}\). This works for low count itself. For any U of size \(s\le m/2\) add its h external neighbors in H. Unless the enlarged set is the whole graph, compare it and \(H-U\). Only those h sites can create new low counts, giving
\[
       (s+h) f(s+h)+(m-s)f(m-s)<m f(m)+2h.
\]
Since \(s f(s)\) is increasing, this gives \(2h>s(f(m/2)-f(m))\), enough for the asserted expansion.

To handle high sites, let the nonbridge blocks have orders \(a_i\) and bivalent counts \(b_i\). Each \(b_i\ge3\), and \(\sum b_i\le3|E|\) by [the block tree](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere). There are at most \(|E|\) such blocks and \(\sum a_i\le 2m\). For any set Z of at most \(t^{83}\) sites,
\[
       \sum_{x\in Z}d_H(x)
              =O\left(m^{.983}+m^{1-.01\gamma}
                        + \sum_{(x,i)} a_i^{.9}\right),           \tag{3}
\]
where the last sum may be restricted to incidences of Z sites with *additional* blocks at their shared vertices. We will bound this term explicitly below. The charge for all block incidences of degree above their respective thresholds is at most
\[
 \rho^{-1}\sum_i(b_i+a_i^{.99})
        =O\left(m^{1-.01\gamma}\right)
\]
by (1) failing, the preceding sums and concavity. Bridge incidences cost \(O(|E|)\) by the same block-tree count. The first threshold charge at each selected site costs at most \(L+m^{.9}\), giving \(O_L(m^{.983})\).

For the additional charges, use the actual incidence tree containing the block nodes and the shared sites. Root each such tree. At an ordinary site all but possibly one incident block are children. Thus every **additional** block budget can be charged at most once per block, by using the parent block as the first at each ordinary vertex when it exists. The omitted budget can instead be zero at a vertex whose incident blocks are all children. The sum over additional block budgets is consequently
\[
                O_L\left(\sum_i (1+a_i^{.9})\right)
                    =O_L(m^{1-.1\gamma}).
\]
If a site lies in a single block the first budget alone always suffices. These estimates prove
\[
             \sum_{x\in Z}d_H(x)=o(m t^{-\gamma}).              \tag{4}
\]
In particular the estimates did not multiply an arbitrary articulation count by \(m^{.9}\).

By [robust edge routing](three_port_buffer.md#1-hypotheses-and-conclusion) there is a pruned induced \(J=H-Z\) with \(|Z|\le t^{83}\), expansion at least \(1/(2t)\) and no edge joining two robust vertices. Otherwise the routing stages would force a physical dyadic. Use the disjoint maximal [small sides](pocket_torso.md#2-separate-all-small-sides-at-once) in J. Each W has at most \(4t\) sites and at most two exterior neighbors, all robust. The remaining r sites are robust. As in the [unmarked count](absolute_window_edges.md#5-no-marks), \(r=\Omega(m/t)\). Otherwise a union of small sides of order between \(m/4\) and \(|J|/2\) violates expansion. The simple graph on robust sites joining the two contacts of each two-contact side has minimum degree three by robustness. Thus there are at least \(3r/2\) sides.

Mark in J each vertex in E and every vertex with a neighbor in Z. The resulting set A has size \(o(m t^{-\gamma})\) by (4). Every side W of s sites has at least one mark: otherwise the side and its contacts yield a graph with minimum degree two and at most two bivalents by contact pruning, impossible by (1)'s first alternative. Also
\[
                         |A\cap W|+2>\beta s^{1-\gamma}
\]
by comparing W with its at most two contacts. In particular \(|A\cap W|\ge(\beta/3)s^{1-\gamma}\). Summing over the disjoint sides gives
\[
               |A|\ \ge\ \max\{3r/2,\ (\beta/3)(4t)^{-\gamma}
                                          (|J|-r)\},
\]
contrary to (4). This proves the polynomial bound.

## 4. Second minimum and linear density

Return to the threshold of §1. We claim an absolute bound, depending only on the parameters, on \(R=a/b\) over nonbridge blocks in any graph with no target at any order. Suppose instead that \(R\to\infty\). From each such block delete edges to bring its maximum degree to at most \(L+R^k\). By (1) at most \((b+a^{.99})/\rho\) deletions are needed. The resulting graph X on a sites has low fraction at most
\[
       b/a+(2/\rho)(b/a+a^{-.01})\le 10 R^{-.01}=:\alpha .
\]
This uses \(a\ge R\). Its subgraphs inherit target absence.

Minimize order m in X with low fraction at most
\[
                         f(m)=\alpha+(\beta/2)m^{-\gamma}.
\]
Take H of that order, with E the low sites. The polynomial lower bound gives
\[
                 m^\gamma\ge \beta/(2\alpha)
                          =(\beta/20) R^{.01}.                   \tag{5}
\]
In particular m tends to infinity, and \(\Delta(H)\le m^{.1}\) for all sufficiently large R. Indeed \(k\gamma/.01=.01\). This is the use of the order-to-defect ratio in D. No comparison between the order m and a fixed fraction of a is needed.

As above obtain expansion at least \(1/t\) with \(t=m^{1/1000}\), then J off Z with the same small-side structure and no robust edge, where \(|Z|\le t^{83}\). Set aside all sides with a neighbor in Z. Their total order is at most \(4t\cdot t^{83}m^{.1}=o(r)\), as \(r=\Omega(m/t)\).

Every remaining side W of s vertices satisfies
\[
                         |E\cap W|\ge s f(m)+1/2 .              \tag{6}
\]
Indeed for all \(1\le s\le4t\) we have
\[
          s(f(s+2)-f(m))\ \ge\
                     (\beta/4)s(s+2)^{-\gamma}
\]
eventually. Above a fixed s this is greater than three, so comparison with W and its contacts proves (6). At the finitely many smaller sizes the guaranteed low site in W suffices because \(f(m)\to0\). Here the guarantee again follows by the two-contact pruning argument, since W sees no Z site.

Let j be the number of remaining sides. The simple graph on the robust sites gives \(j\ge3r/2-o(r)\), but summing (6) yields
\[
                          j/2\le f(m)(r+o(r))=o(r).
\]
This contradiction proves the bound on R. By the block-tree count as in [concentrated excess §2](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere), the order of every graph without targets at any order is at most a constant times its low count.

## 5. Passage to a bounded test

The proof of [concentrated excess](concentrated_excess.md) now applies. We give the threshold checks. The all-order estimate of §4 and exclusion of the two-defect case give the unmarked branch of that proof. In the marked branch, if a connected pattern with at least two different labels gives a strict failure \(P(U)<\rho t\) of its repeated-map inequality, take p copies of its pruned through-core J at the same map. Each actual label then has degree divisible by p and at least p. The graph has order \(a=p|J|+h\), where h is the number of labels. Its bivalent count is at most \(pP(U)\). Since \(D(a,b)\le L+a^{.9}=o(p)\) and \(F(a)=o(p)\) for this fixed pattern, sufficiently large **fixed** p supplies (1) in that single 2-connected region.

For a single image use the one-copy inequality of [the same argument](concentrated_excess.md#3-repeating-the-part-carried-by-distinct-labels). In (3) there replace L by \(L+(|U|+1)^{.9}\). This is valid even if the pruned region has smaller order than U, since the bound on D used for it is monotone in the order. The additional term is sublinear and therefore disappears in the final boundary average. All branch costs, changes and threshold arithmetic of that proof are otherwise identical. This proves (2).

The same reasoning for the compactness step would work for the degree threshold \(L+\lfloor a^{.9}\rfloor\) alone. The outstanding issue in that case is the move from §3 to §4, since a trim to \(a^{.9}\) need not give a usable maximum degree on the smaller m sites of (5).
