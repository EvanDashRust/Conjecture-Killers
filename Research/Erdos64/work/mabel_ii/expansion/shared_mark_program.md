# Computing weak path thresholds when true two-contact pieces are bounded

1 January 2027 UTC. This is a finite-program variant of the [boundary certificate](../../astra63/boundary_certificate.md). This optional argument supplies a computable input to [the component grouping step](shared_mark_groups.md#4-paying-for-all-exceptional-paths-only-once) in a polynomial low-site range. Only the termination argument uses [the qualitative no-lines theorem](../../astra63/no_lines.md), on **finite components** in a limiting law. The input graph need not be 2-connected. No numerical evaluation of the program is claimed. The later [weighted extraction](shared_mark_finite.md) removes the quantitative ambient assumption.

## 1. Statement with supplied cut sizes

Fix \(B\ge0\) integral, a rational \(0<\eta<1\), and a computable sequence of positive integers \(s_j\) for \(j\ge1\). We can compute R with the following property.

Take a finite simple dyadic-free graph F of order \(R<n<N\), with N a numerical one-defect cutoff as in [prescribed sites](shared_mark_depth.md). Let Z include every site of degree below three. Suppose
\[
     \text{every nonempty connected }U\subseteq V(F)-Z
       \text{ with }|\partial_F U|\le2\text{ has }|U|\le B.       \tag{1}
\]
For each \(1\le j\le R\), suppose at most \(n/j\) vertices can be deleted to leave components of order at most \(s_j\). The deletion sets need not be nested. If \(\mathcal P\) is any family of p pairwise vertex-disjoint simple paths in F with \(|Z|+2p\le n/R\), then
\[
                        \sum_{P\in\mathcal P}|V(P)|<\eta n .     \tag{2}
\]

Condition (1) permits a new termination argument. Without this condition a long serial chain could persist after taking the finite components, and a path on the chain need not be a path in one block.

## 2. Rational programs

For \(r=3,4,\ldots\) use the following finite feasibility test, with the ball and ordered-pair conventions of [the boundary program](../../astra63/boundary_certificate.md#one-rational-program). Stop at the first infeasible round, returning \(R=r\).

1. Take a common mass \(\sigma\in[0,1/r]\) of marks and path endpoints, with degree frequencies \(c_i\ge0,\ 3\le i\le r\) off those sites. Require
   \[
    \sum i c_i\le4,\qquad m_d=\sum_{3\le i\le d}c_i,\qquad
    0\le 1-m_d-\sigma\le4/(d+1)\qquad(3\le d\le r).
   \]
   For each d use a table of masses on radius-r rooted induced balls of maximum degree at most d. Each vertex carries its original degree i in \([3,d]\), a lost-incidence bit, one flag per power from 2 through \(r+2\), a path-membership bit, a break bit and r cut bits. Selected path edges are directed. The table has total mass \(m_d\) and mass \(c_i\) at roots of each original degree i through d. Impose the finite ordered mass-transport equalities of row 6 there, including all ordered tests at distance at most t and neighborhoods of radius at most t when \(2t\le r\), with all decorations.
2. Use rows 1 and 2 there with omitted mass \(1-m_d\) and sparsity parameter 2. In particular forbid dyadics in the ball. Interior sites, at depth less than r, have degree at most their original degree, with any drop recorded by the lost-incidence bit. A drop of two or more requires the price-two flag. At each power price \(p\ge4\) through \(r+2\), any simple path in the ball of length \(p-2\) between distinct lost-incidence sites has a price-p flag on it. Root flag mass at each p, including two, is at most \(2(p-1)(1-m_d)\).
3. Test (1) in the ball on connected sets of interior sites **without** lost incidences. Their boundary is fully visible. For the next tests adjoin one formal vertex linked to all lost-incidence sites of the ball. Require that no one-defect witness of order at most r embeds in this augmented ball after deleting at most two vertices of the witness. In every simple dyadic-free 2-connected subgraph of the augmented ball of order at most r with two specified vertices and all others full, require the terminal maximum at least twice minimum plus two and difference gcd one. The whole augmented ball need not be dyadic-free at a finite round.
4. Path edges are between path sites, use at most one direction of any edge, and contain no directed cycle in the ball. Each site has at most one incoming and one outgoing path edge. At every interior path site both are present unless the break bit is set. Root path mass is at least \(\eta-(1-m_d)\) and root break mass at most \(2(1-m_d)\).
5. At each \(j\le r\) root mass with cut bit j is at most \(1/j\). In the ball after deleting sites with this bit no connected component has more than \(s_j\) sites.

All alphabets, radii and degree bounds are finite per round. Every constraint on type frequencies is rational linear.

**Necessity at a violation.** For a proposed violating graph at round r remove Z and the path endpoints initially. Their union gives \(\sigma\). At table d additionally remove all remaining sites of original degree above d, writing Y for the entire deletion. The common degree bounds hold since F is 2-degenerate at strict order. Use actual frequencies of the rooted balls outside Y, divided by n. At each fixed power p take a maximal packing of paths between different sites of Y with disjoint open interiors off Y at price p. Their projection is simple by doubling and dyadic-free by lifting, so there are at most \(2|Y|\) by strict comparison. Flag the interior sites as in [the boundary proof](../../astra63/boundary_certificate.md#one-rational-program). A repeated label at a putative new dyadic opening would already give a dyadic in F.

Every interior set without losses has unchanged stars, so (1) applies. The augmented-ball tests hold because \(r<n<N\) and [the additive estimate](../../astra63/full_third.md) and [gcd test](../../astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) apply to the qualifying small graphs. There is no claim of lifting a cycle through the formal vertex to F. Orient the original paths. Only their neighbors of removed sites along selected edges can be breaks, so at most \(2|Y|\) flags are needed. The original cut sets restrict to each table without increasing component sizes. The transports are finite double counting. Thus infeasibility at any round r certifies §1 at that r.

## 3. The two limits

Suppose tables exist for arbitrarily large r. Apply [the two-limit argument](../../astra63/boundary_certificate.md#termination-via-two-different-limits). Pass to convergence of each \(c_i\), and at every fixed d of every bounded-radius marginal with a finite initial list of labels. Since \(\sigma\to0\), the limiting \(m_d\to1\), and \(\sum i c_i\le4\). At each d of positive limiting mass, normalize by it to obtain a unimodular locally finite rooted law. Its existence follows by consistency of the marginals and the indicated transports. No projection from one d table to another is used.

For \(m_d\ge1/2\), the expected original-degree tail beyond b is at most \(2\sum_{i>b}i c_i\) using the limiting histogram. The degrees are uniformly integrable. By mass transport the chance of seeing a neighbor in a rare event is at most the expected degree on that event. Iteration gives tight orders on fixed balls and disappearance of every fixed neighborhood of vanishing events. Now pass to a further limit as d grows. The law on the root component G is unimodular by truncating ordered tests to bounded neighborhoods of both ends before removing the truncation. Its expected degree is finite.

Almost surely the following hold throughout G.

* Adjoining one vertex z linked to all lost-incidence sites gives a simple dyadic-free graph \(G^+\) with every ordinary site full. Indeed all fixed power flags disappear. Thus at most one incidence was lost at each site and a new dyadic through z would open to a forbidden path between lost-incidence sites.
* In G each connected finite set without lost incidence and with at most two exterior neighbors has order at most B. In \(G^+\) all finite witness, additive and gcd tests of row 3 hold at every fixed order. Even a disconnected finite pattern is visible within one sufficiently large ordinary ball and the extra vertex.
* The directed paths give disjoint directed double rays, called lines, with root probability at least \(\eta\) of being on one. Indeed break flags disappear and every directed cycle was forbidden.
* The cut set \(D_j\) of sites with bit j has root probability at most \(1/j\) and leaves all components of order at most \(s_j\), a fixed local test at each j.

The graph G cannot be finite. With at most one lost incidence G itself violates the finite witness test. With at least two use \(G^+\).

## 4. Finite components in the law

Fix j. For a component K of \(G-D_j\), put
\[
                E_K=\{v\in K:v\text{ has a neighbor in }D_j\}.
\]
This is nonempty since G is infinite and connected. Form L from K by including z with all its edges into K if any exist. Mark \(E_K\) and the possible z. These at most \(2|E_K|\) sites cover all low sites of L. We claim that its block count, including bridges, is \(O_B(|E_K|)\).

Use the block accounting in [the rooted induction](shared_mark_depth.md#2-paths-starting-at-a-root-in-the-whole-graph). Every leaf block has a mark off its joint by the one-defect test, or the low leaf at a bridge. The marked and branching nodes of the incidence tree have total degree \(O(|E_K|)\) when marks are appended as leaves. Include as special the centers of blocks containing z. In any remaining chain of \(l\ge2\) blocks, the open part between the two extreme articulation sites is connected and has at least \(l-1\) sites. Each end block minus its extreme joint is still connected to the inner one. Every internal site has all ordinary neighbors in the chain and has no lost incidence in G. An incidence to z would put its block among the special ones or give a further block at a chain articulation. An incidence to \(D_j\) would put the site in \(E_K\). Both are excluded on the open chain. Thus its exterior in G contains at most the two extreme sites. Condition (1) in the limit gives \(l\le B+1\). This proves the claimed block count, including single blocks or singletons directly.

There are at most \(|E_K|\) portions of directed lines inside K, by the entrance of each portion. They are disjoint actual paths. Splitting at block transitions gives only \(O_B(|E_K|)\) portions since the paths are disjoint and transitions require articulation sites. Total block order is at most \(2|L|\), and the sum of all internal low counts of the blocks is \(O_B(|E_K|)\) by the block-articulation incidence sum. Thus for any fixed \(\xi>0\)
\[
              |\{\text{line sites in }K\}|
                       \le \xi |K|+C_{B,\xi}|E_K|.                \tag{3}
\]
Indeed use [no lines](../../astra63/no_lines.md) on the individual nonbridge blocks at tolerance \(\xi/4\). All finite inputs hold by §3. Pay blocks above its permitted low fraction by their low counts, and short paths, bridges and transition endpoints by the number of portions, as in [the weak path proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md#2-uniform-weak-all-scale-path-coverage-in-arbitrary-g). Since \(|L|\le2|K|\), the long paths fit the first term. Importantly \(C_{B,\xi}\) is independent of j and \(s_j\).

Divide (3) by \(|K|\) and average over roots outside \(D_j\), taking zero on \(D_j\). By mass transport a within-component proportion averages to the corresponding root probability. Hence
\[
        \eta\le\Pr(o\in D_j)+\xi+C_{B,\xi}\Pr(o\notin D_j,\ o\sim D_j).
\]
The last probability is at most \(\mathbb E[\deg(o)\mathbf1_{\{o\in D_j\}}]\) by mass transport. It tends to zero by integrability. Take \(\xi=\eta/2\) and let j grow, a contradiction. This proves termination without inserting any unknown no-lines constants into a program.

## 5. A computable cut sequence

Suppose F is an induced subgraph of a dyadic-free graph X of order \(u\le2N\), with \(n\ge\beta u\) for a fixed rational \(0<\beta\le1\), and X has at most \(u^{4/5}\) sites below degree three. Keep the strict \(n<N\) guard. Let \(C=2^{340000}\). For each j choose \(s_j=2^l\) with l a positive integer satisfying
\[
                          C(1+l)2^{-l/3}\le\beta/(2j).
\]
Cubing permits integer comparison. At \(u\le s_j\) use the empty cut. Otherwise the [explicit partition](expander_partition.md#1-partition-statement) with only the original low sites of X marked gives a cut of size at most
\[
       C\{u s_j^{-1/3}\ln(2s_j)+u^{4/5}(u/s_j)^{1/6}\}
                   \le \beta u/(2j)+C u^{29/30}.
\]
Thus \(u\ge (2CR/\beta)^{30}\) supplies the cuts through R by restricting them to F. This needs the polynomial low-site hypothesis only in the ambient graph, even if the comparison on F has more marks. One may use any exponent below \(5/6\) with the corresponding change of 30. The unrestricted vanishing-defect case still has the separate qualitative test.
