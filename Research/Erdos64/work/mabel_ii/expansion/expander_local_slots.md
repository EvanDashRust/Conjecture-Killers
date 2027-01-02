# Local scale obstruction after dropping the largest physical slots

2 January 2027 UTC. We apply [subpower single-block paths](shared_damaged_paths.md#5-connected-closures-and-a-local-scale-test) in the order of a *smaller physical graph*. The new statement concerns prices that can be much smaller than the cost of the full graph. The original order is never used to classify a price as polynomial.

## 1. A support test in a marked logical graph

Let an ambient simple graph X be dyadic-free of order at most \(2N\). Use the hypotheses of [the damaged path theorem](shared_damaged_paths.md#1-statement) in all the genuine smaller graphs invoked below. They include the strict one-defect test below N. As in that theorem the implications here are assertions on those inputs.

Take a simple logical graph T with distinct anchors realized in X. Some are marked, with mark set Z. Every nonempty set of unmarked anchors leaving at least three others has at least three distinct exterior neighbors in T. For example one can use a 3-connected graph with a possible marker edge removed and its two ends marked. Each logical edge has a genuine two-terminal expansion meeting the rest only at its own poles, with different interiors disjoint, and at least one genuine through path. Assume that in their union every open vertex and every unmarked anchor has degree at least three. Logical and physical lengths count edges in their respective graphs.

Take a set R of anchors. Let
\[
     B_R=(Z\cap R)\ \cup\ \{x\in R:N_T(x)\not\subseteq R\}.
\]
A physical subgraph F on R with private expansions is obtained by **any** deletion of edges of \(T[R]\), discarding their open material. Put \(B=B_R\cup\{\text{ends of the deleted edges}\}\). All undeleted expansions are kept intact. Include isolated anchors. Then F has at most \(|B|\) actual sites below degree three. No count of exterior incidences at one such site is needed.

Let m tend to infinity and \(A\ge1\) be fixed. If \(|F|\le m^A\) and \(1+|B|=m^{o(1)}\), then **every** logical path in the original \(T[R]\), even one using edges dropped from F, has length \(m^{o(1)}\).

Indeed the surviving logical graph G satisfies the same three-neighbor condition away from B. Use [the block count](../../astra63/nonisolated_layer.md#4-the-block-count-in-a-prefix) after padding B to three if necessary. For completeness take the forest on vertices and block centers, with edges given by membership, bridges included as blocks. Every center is in the minimal tree spanning the marks of its component. Otherwise a first omitted center would cut off a nonempty unmarked part with at most one neighbor. At a degree-two center of that subtree any further sites of its block are unmarked and can only exit through the two retained neighbors, impossible. So the center represents one edge. An unmarked vertex of degree two in the subtree cannot have two such adjacent centers, as it would have logical degree two. Thus on suppressing degree-two runs, each unsplit run contains boundedly many centers. Split also at marks. As the leaves are marked, in total there are \(O(1+|B|)\) centers.

Each nonbridge G block lifts simultaneously at any fixed genuine through path per edge to a subdivision in F, lying in one physical block. Thus every logical path *within* that block lifts to a physical single-block path. This length is subpower in m uniformly, since a violating block would have order polynomial in m and the physical graph F would qualify for [the local-scale test](shared_damaged_paths.md#5-connected-closures-and-a-local-scale-test). A bridge costs only one logical step. A simple G path passes through each logical block at most once in a contiguous section, so all G paths have length \(m^{o(1)}\). In the old \(T[R]\) split any simple path at its lost edges. At most \(|B|\) such edges occur, since their starts in this orientation are distinct sites of B. Concatenation of the surviving path bounds gives the result.

## 2. A power of genuinely expensive comparison requirements

There is a stronger version using **substitute** graphs. For each edge e let \(A_e\) be the true terminal prices of its original expansion. Define \(v_e\) as the minimum number of open sites in any finite simple dyadic-free graph with those two different poles, having a simple through path, having full internal stars in that graph, and having every through price in \(A_e\). A single edge is allowed. This is a number defined using real graphs and true integer containment, not a new synthetic edge with a price assigned to it. The given expansion supplies a candidate.

For fixed \(a,b\ge1\) and any fixed \(\epsilon>0\), there is an \(\eta>0\) giving the following implication for sufficiently large m:
\[
 \begin{split}
    |R|\le m^a,\qquad \text{a simple path of at least }m^\epsilon
                 \text{ edges in }T[R]\\
    \Longrightarrow\qquad
    |B_R|+\left|\{x\in R:\ \exists\,xy\in E(T[R]),\ v_{xy}>m^b\}\right|
                          \ \ge\ m^\eta .                     \tag{1}
 \end{split}
\]
The same inequality holds for a family of true closed expansions of polynomial total order replacing **any subset** of the retained slots with the same price-containment property. It is immaterial how the large excluded slots are distributed among price scales. The count is of distinct actual anchors.

To prove (1), a failure at exponents tending to zero would supply a sequence on which the left-hand count is subpower in m. Omit the edges with \(v_e>m^b\) and choose disjoint copies of the minimum real substitutes on all the other edges. The order of the resulting F satisfies both
\[
                  |F|\le |X|\le2N,\qquad |F|\le m^a+m^{2a+b}.
\]
The first bound holds because each substitute individually costs no more than the original open part. All unmarked anchors away from the dropped edges still have at least three different logical neighbors. Each gets at least one real incidence for each of these, with different neighbors in the physical graph. Low sites of F are thus covered by B.

The graph is simple since the logical graph is simple and interiors are private. A cycle either lies inside a substitute or uses a single logical circuit, by splitting at visits to the anchors. In the latter case select the same price on each corresponding original edge. These selections are simultaneously available, giving a simple cycle of the same length in X. Thus F is dyadic-free. Applying the proof of §1 with this F gives a contradiction. When a specified substitute under an order cap is more expensive than the original one may retain the given graph instead. This convention justifies the first order bound without an assumption about an asymptotic N.

In particular when \(B_R\) is subpower, for any fixed b at least \(m^\eta/3\) different slots in \(T[R]\) require more than \(m^b\) internal sites in **every** full-star comparison graph whose true price set is contained in theirs. The conclusion also controls any candidate compression that might avoid physically modeling the long through options by discarding them. For example if \(1\in A_e\) then \(v_e=0\). If \(A_e\) contains all prices of a genuine elementary chain of j copies of a fixed ordinary donor of order d, separated by single edges and having two unit leads, then \(v_e\le jd\). The [interval comparison](../../astra63/relative_interval_slots.md#2-the-comparison) provides one sufficient condition. In (1) no proportional interval or cost-to-width ratio is assumed.

## 3. Regional consequences

Suppose a real opening with two marker ends marked has at most \(m^a\) anchors and contains a simple logical path of m edges. It suffices also to open a circuit through its marker and take \(m-1\) real links. For any fixed \(b\ge1\) a polynomial number of different anchors are incident to slots requiring more than \(m^b\) actual sites. More locally take **any** set of anchors of polynomial order in a larger skeleton with an internal path of length m. If it has subpower many anchor sites facing outside and subpower many original marks, the same conclusion holds entirely inside the set. In a disjoint family of such sets all these counts add, since no endpoint in one set lies in another. All uses of the uniform exponent keep the same fixed parameters.

### Allowing dyadic multipliers and changing them between blocks

In (1), suppose \(m^a+m^{2a+b}\le 2N\). This holds eventually whenever m is subpower in an ambient physical order of at most \(2N\). For any integer j a candidate substitute may now use true price set \(A'_e\) with
\[
                                  2^j A'_e\subseteq A_e.
\]
Use minimum open order at this multiplier in (1), assigning infinity if no candidate exists. The exponent is uniform in the integer j. More generally, after deleting a set of edges with both ends in a common subset \(B'\subseteq R\), one can prescribe a different integer j in each surviving block. If \(|B_R|+|B'|=m^{o(1)}\), there cannot be candidates of orders through \(m^b\) openly for all retained edges. These are simultaneous ordinary selections at each multiplier. A direct edge suffices whenever \(2^j\in A_e\).

Indeed for any putative dyadic crossing cycle in the new graph, all its traversed logical edges lie in a single surviving block. Restoring the original passages there multiplies its length by the common \(2^j\), giving a true dyadic cycle. Even if \(j<0\), the original lift is simple and has length at least three, so no loss through a price below the first dyadic can occur. The order inequality now follows from the stated premise. The rest of §§1–2 is unchanged.

This obstruction does not bound a family of slots of superpolynomial order from its largest *price*, and says nothing about a region that needs superpolynomially many anchors before it sees only a subpower boundary. It is a local necessary condition for a minimum, not the assertion that such a small clean region always occurs.

[The checks](expander_light_check.py) include a finite control on block counts after edge omissions. [Receipt](expander_light_check.txt).
