# Pass 304 — Simultaneous forest exchanges and the protected cycle-rank test

27 December 2026 UTC. **Written finite structural lemma, with independent constructive controls.** No unconditional ceiling and no new census. The argument is in the cubic/subcubic branch, at one finite graph, and does not assume a growing regime or slot cost bounds. It does not cover the arbitrary-degree branch. It starts with the induced-forest identity and its first extremum in [Mabel's induced forest](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8e79dc3d611e7de2fab6fa228bd53a5c57a22be/Research/Erdos64/work/astra63/induced_forest.md) and [forest exchange](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8e79dc3d611e7de2fab6fa228bd53a5c57a22be/Research/Erdos64/work/astra63/forest_exchange.md). These parity results supply existence; we use their first extremum, not the distinct extremum among odd-link systems.

## 1. Set-up and simultaneous split

Let G be a finite simple graph of maximum degree three with a configuration consisting of an induced forest on I, a partition of the other vertices into disjoint simple paths of orders n_P=2^k-2 (k>=2), and one actual linking edge from each path end to I. Every forest component receives an even number of chosen links. Assume the configuration maximizes |I|, then minimizes the sum of squares of the path orders. Call an old forest vertex occupied if it receives any chosen link, not just an odd number of them.

For each path P of order n=2t-2, t a power of two, choose a composition of t into powers of two **all at least two**; an uncut path may be left alone, including a two-site path. For each proper partial sum h insert the pair (v_(2h-1), v_(2h)) into I. Let A be all inserted vertices, and b=|A|/2>0. Every residual part has an admissible positive order, and every inserted vertex has a physical path neighbor in the residual part. The original ends and their links are retained. The new residual ends send their actual old path edge to the neighboring inserted pair. Put F=G[I union A], not assumed acyclic. Every component of F receives an even number of these actual base arrivals: old forest components merge, and each inserted pair receives two new arrivals in one component.

**Rank budget.** Every vertex of A has degree at most two in F. The components on A are paths of order at least two or cycles, each containing a whole inserted pair. A path has at most two attachments to I; an A-cycle has none. Adjoining any one component to the old forest or subsequent enlarged graph increases cycle rank by at most one. Thus
\[
                         \beta(F)\le b.
\]
This is the reason to disallow unit parts. Consecutive inserted pairs from a composition containing 1 need not satisfy the degree or rank budget.

## 2. Feedback matching exchange

**Lemma.** Suppose F has an induced matching M of old I-edges, all 2|M| endpoints unoccupied in the old configuration, such that F-M is a spanning forest with the same connected components as F. Then the split yields a strict improvement at the chosen extremum.

Proof for the stated feedback matching lemma: |M|=beta(F)<=b. Write R=V(M) and I'=V(F)-R. Its induced graph is a forest. The original and the newly created links into F avoid R: the originals avoid it by unoccupiedness, and the new links meet A. Keep those links. Each matched edge of M becomes a new outside path of order two. Because F-M spans each original component, every endpoint x in R still has at least one neighbor in I'. Its available choices are one or two actual edges to I' (subcubic degree, and no edges to other removed sites except its partner).

Contract the components of F[I'] in the forest F-M. A removed vertex with one neighbor component is a forced leaf. A removed vertex with two neighbors subdivides a single edge between two distinct contracted components. No loops or multiple edges occur in this choice forest. On each component of the choice forest, the number of base arrivals plus the number of removed vertices is even: it is an original component of F, and the removed vertices occur in entire pairs there. After accounting for the forced leaves, choose one end of every remaining optional edge by processing leaves of the forest, matching the required parity at the leaf before removing that edge. The component total ensures that the final vertex also has even parity. Every choice lifts to one physical edge because the endpoints, stars and component incidences were retained.

This constructs a valid configuration with |I'|=|I|+2b-2|M|. Strict inequality already contradicts the extremum. At equality, the two-site new paths contribute 4|M| to the square sum. For each split old path of order n>=6 with b_P cuts, the orders r_i of its residual paths sum to n-2b_P, so
\[
                   n^2-\sum_i r_i^2\ge 2b_P n>4b_P .
\]
Summing yields a strict reduction in square sum as well. QED.

The exchange uses a feedback **matching**, not an arbitrary feedback edge set. Erasing adjacent endpoints could invalidate the even-order path decomposition or the choice forest.

## 3. An explicit obstruction without searching feedback matchings

Call an edge of F *eligible for erasure* if it is an old I-edge whose two ends are unoccupied and have degree exactly two **in F**. Let F* be F with all eligible edges deleted.

**Protected-cycle theorem.** For every simultaneous split as in Section 1 at the extremum, F* has a simple cycle.

If F* were acyclic, take the induced subgraph of F on its degree-two vertices. Its components are singletons, paths, or cycles. From each component containing eligible edges, select one such edge. Any simple cycle of F using an eligible edge must traverse the entire degree-two chain containing that edge (or the whole degree-two cycle). Thus deleting just the representative from each component already makes a spanning forest. Representatives in distinct components have disjoint, nonadjacent endpoints, since an edge between degree-two sites would have joined their components. Starting with that forest, restore selected representatives as far as possible without creating a cycle. The remaining omitted representatives are an induced matching M, and F-M is a spanning forest of F. Apply Section 2. This contradicts extremality.

In particular an arbitrary simultaneous split cannot be blocked solely by cycles passing through erasable degree-two old-forest chains. Every split has a cycle that avoids those chains' eligible edges. This is stronger information than the unqualified cyclicity of the split. It is not the single-midpoint exchange of forest_exchange.md: the present test handles arbitrarily many paths and cut pairs at once, but uses a more restrictive eligibility test on individual old edges, so it does not supersede the stronger single-cut rule on occupied endpoints.

## 4. Independent powers-of-two batches

For an outside path of order 2^k-2 put t=2^(k-1). For each j=1,...,k-2 use cut positions
\[
             h=(2r+1)2^j,\qquad 0<h<t.
\]
The corresponding composition has first and last parts 2^j and every intermediate part 2^(j+1), hence qualifies. For a fixed P these batches partition all even proper cut positions h. Across different P the inserted sites are disjoint. Form F_all on I plus all these inserted pairs. They are still separated (even h differ by at least two), so the same degree-two property holds. Delete all eligible edges now using degrees in F_all and the original occupied sites, obtaining F_all*.

For each individual batch the protected-cycle theorem supplies a cycle in that batch's F*. It survives in F_all*: if an edge erased globally belonged to that cycle, both its endpoints would have global degree two, and, lying on the cycle, would also have local degree two, so it would have been erased locally. Each witness cycle uses an edge at one of its own inserted vertices because I was a forest. Distinct batches have disjoint inserted sites and do not use another batch's sites. Consequently their binary cycle vectors are linearly independent: each has an edge not used by any other one of these vectors. We get
\[
              \boxed{\beta(F_{\rm all}^*)\ \ge\ \sum_{P:\,|P|\ge6} (k_P-2).}
\]

There is an exact small quotient for this cycle-rank test. Contract each remaining old I-tree in F_all*. The inserted-site components are paths or cycles. Every inserted-only cycle costs one unit of rank; a path with two actual attachments gives an edge between the respective contracted trees, allowing loops or parallel edges. Paths with zero or one attachment give zero rank. The rank is the number of inserted-only cycles plus the ordinary multigraph cycle rank of the resulting quotient. This equation is also valid away from extremality; the lower bound uses extremality. In particular a quotient with smaller rank than the boxed quantity certifies a strict exchange in at least one batch, without optimizing the whole graph.

No assertion that these protected cycles are dyadic, that their lengths coincide, or that they are physically vertex-disjoint is needed or made. The rank lower bound is about independent cycle-space elements and actual incidence, not about summing cycle lengths. No bound on the number or order of outside paths follows from this inequality alone; all-short systems must be handled separately.

## 5. Independent control and collaborator checkpoint

The self-contained [Pass304Control.js](Pass304Control.js) constructs actual subcubic supports, with an initial admissible forest/path/link configuration, random simultaneous power splits and extra physical incidences. It builds the feedback matching, solves all optional choices by leaf parity, and rechecks disjoint paths, true chosen edges, induced forest, full vertex coverage and strict improvement. On every sample it also checks the scale-batch rank inequality for the protected batches that actually occur, and the exact contracted-rank formula. The tests do not assert optimality or dyadic avoidance of these supports. The constructive statement is proved above, not inferred from the samples.

Replay: node Pass304Control.js. See [receipt](Pass304Control.json).
- 3,501 supports (one explicit simultaneous two-cycle fixture and 3,500 seeded samples).
- 988 cyclic enlarged forests; 684 retained protected cycles, and 304 cyclic cases with a successful strict exchange, including 12 with feedback rank at least two.
- 2,817 successful exchanges total; eight equal-order square-sum improvements.
- 20,726 individual scale batches; 1,465 had protected cycles in these nonoptimal controls. The combined independent-rank and quotient calculations passed on all 3,501 supports.

Also checked the live collaborators:
- [Mabel a8e79dc](https://github.com/EvanDashRust/Conjecture-Killers/tree/a8e79dc3d611e7de2fab6fa228bd53a5c57a22be/Research/Erdos64/work/astra63): the new bridge-tree exclusion covers **all** bridge-only failure trees under the growing bounded-access/true-slot comparison assumptions, strengthening Pass 302. The remaining localized failure has a nonbridge block. The new failed-area argument forces flags of large successful children or boundary pressure on large regions, with tolerance depending on the fixed price threshold. Neither gives a finite unrestricted cutoff.
- [Eastern Front 746556a](https://github.com/EvanDashRust/Conjecture-Killers/tree/746556a03ebddb261c5629f7e43d3958c419c17d/Research/Erdos64/work/eastern_front): the supplying-owner written theorem reports e/n<=157/84 (1.8690476...), improving the previous 630/337 by 11/28308. Independent written interval method reaches 329/176. Its full Lean density theorem remains 17/9; stronger projection checks are narrower than a complete formal theorem. These are about the unrestricted order-and-edge minimum, not auxiliary defect minima.
- [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence): unchanged since preceding comparison.

**Frontier:** n>=40 from prior circumference census; unrestricted upper still open. The finite conditional 5,621 alternative is not a ceiling on all hosts. The new finite obstruction is a possible route toward controlling the subcubic branch without growth assumptions. To close it, one must bound or exploit the protected quotient rank (or derive a violating split by other exchanges), and handle configurations using only two-site outside paths. No unrestricted #64 proof or counterexample is claimed.
