# Exact edge flexibility with two genuine defects

**Finite written theorem, 27 December UTC.** This addresses the tight cuts left by [Vivian 269](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f4c297ef7faba512cc59a69519ac4105adb4d9c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-269.md). It combines the mixed directed test from that pass with the two-free-column incidence argument. The elementary assignment used here is proved below. I reproduced the 6,636-declaration standalone Lean replay of Pass 269. The [principal fractional replay](half_factor.md) checks the unprescribed degree theorem. The new classification below is separate from both replays.

Let W be a finite simple dyadic-free graph with exactly two bivalents s,t and all other vertices of degree at least three. Assume **strict deficit minimality**, so every proper nonempty induced subset has deficit at least three. Use the general two-defect order M from [the comparison](tight_two.md). Suppose
\[
              |W|<M+\left\lceil(3M-2)/2\right\rceil.                       \tag{1}
\]
This includes a graph attaining M with edges minimized second. No equality of M with the one-defect or unrestricted minimum is used. One can instead assume just the incidence bounds in the next section. A failure of those bounds on a larger W requires a physical two-edge subdivision of another two-defect graph, with at least M branches, by [the projection test](clarence_review.md#two-free-vertices-down-to-five).

Assign weights \(0,1/2,1\) to the edges, summing to two at every vertex. Define a graph J by the following rule.

* With no common neighbor of s,t, set \(J=W-\{s,t\}\).
* With a common neighbor x, its third neighbor is z. Set \(J=W-\{s,t,x,z\}\).

Then a weight assignment exists, with the following **exact** individual choices.

1. Every edge incident to s or t has weight one. In the common case xz has weight zero and the other two edges at z have weight one.
2. These are all the forced edges. Every edge of J can take at least two different values.
3. An edge can receive weight **one half if and only if it belongs to a cycle of J**. A bridge of J can take both zero and one.
4. Every edge of J not in a triangle of W can take weight one. Every edge of J whose ends are not both cubic in W, or which lies in neither a triangle nor a pentagon of W, can take weight zero. Even on these short cycles, a failure to reach one requires each endpoint to be within distance three of **each** defect. Failure to reach zero requires both endpoints within distance four of a common defect. The last section gives a test including all short-cycle cases.

Each prescription has its own solution. A single simultaneous realization of all choices is not asserted.

## Incidence reserve on disjoint sets

For disjoint S,T let \(s_0=|S|\), let \(e(X,Y)\) count ordered adjacencies from X to Y even for overlapping sets, and define
\[
 R(S,T)=2|S|-2|T|+e(T,V\setminus S),\qquad
 w(S,T)=\sum_{v\in T}\min(2,(d_S(v)-1)_+).
\]
Here V is the vertex set of W. The incidences at T give
\[
 w(S,T)\le
 \begin{cases}
 0 & s_0\le1,\\
 2s_0-3 & 2\le s_0\le4,\\
 2s_0-4 & s_0\ge5 .
 \end{cases}                                                        \tag{2}
\]
The last case follows by (1) and the two-free test. For the middle case trim every middle to at most three. Each pair of branches occurs in at most one retained row. For two sites or three sites this gives the bound immediately. On four sites two triples are impossible. With one triple there are at most three additional pairs. With none, even five pairs would contain a square of distinct pairs, a physical eight-cycle. Importantly, **at equality in the middle case every pair of S has a common neighbor in T**. The three-site equality requires three pairs. Four-site equality requires a triple and all three other pairs.

Write \(b_T=|T\cap\{s,t\}|\). As in [the cut proof](half_factor.md#cut-proof), each row contributes a nonnegative amount
\[
      d_{V\setminus S}(v)+(3-d(v))_++\min(2,(d_S(v)-1)_+)-2.
\]
Equality requires at least one neighbor in S, and a vertex of degree above three must have all its neighbors in S. Hence \(R\ge 2s_0-b_T-w\). We obtain the complete low-slack possibilities needed below.

* For \(s_0\ge5\), \(R\ge2\).
* For \(2\le s_0\le4\), \(R\ge1\). At one, both bivalents are in T, every row has equality and all pairs in S are covered.
* For a singleton \(S=\{x\}\),
\[
        R=2-b_T+\sum_{v\in T}(d(v)-3)_+
                         +|\{v\in T:v\not\sim x\}| .
\]
Zero requires x to be the common neighbor and T to consist of the two bivalents with possibly its third neighbor z. If \(R=1\) and T has a nonneighbor of x, then both bivalents belong to T. In this case at least one of the bivalents lies next to x.
* For \(S=\varnothing\), \(R=\sum_{v\in T}(d(v)-2)\). It vanishes precisely for \(T\subseteq\{s,t\}\).

## Actual residual graph

Use [the strict cap lemma](minimal_cap.md). The two bivalents are nonadjacent, their neighbors are cubic, and adding st gives a 3-connected graph. Thus \(W-\{s,t\}\) is connected, and any common neighbor x is unique by square exclusion. Removing either s or t alone leaves a graph with exactly three bivalents and the same strict proper-subset test. It is 2-connected by the same lemma.

In the common case write a,b for the other neighbors of s,t. They are distinct by square exclusion. Remove s,t,x, leaving U. Only the incidences into a,b,z were lost, giving deficit at most three, necessarily three by strictness. Thus z was cubic in W. It cannot coincide with a or b. Otherwise U has a leaf and deleting it leaves a nonempty graph of deficit at most two. There is room for this deletion since a,b are distinct. Thus U has three bivalents a,b,z and is 2-connected by the cap lemma. The two remaining neighbors of z differ from a,b by square exclusion. In particular J is connected. The fixed assignments in item 1 follow directly by summing weights first at s,t, then at x,z.

## Prescribing ordered adjacencies

For each undirected edge use both directed arcs, each with capacity one. Request two incoming and two outgoing arcs at each vertex. Let P be the required arcs and F the forbidden ones, disjoint with at most two arcs in total. Assume the local degrees after deleting F are at least two in both directions. A solution is equivalent to the following inequalities on all X,Y:
\[
 |P\cap((V\setminus X)\times Y)|+
 |F\cap(X\times(V\setminus Y))|
 \le 2|Y|-2|X|+e(X,V\setminus Y).                                 \tag{3}
\]
Indeed first remove P and F and subtract the incoming and outgoing counts of P from the requests. Assign outgoing claims and incoming rejections to different remaining arcs as in [the Hall proof](half_factor.md#a-single-hall-assignment-realizes-all-requests). The available rejection counts are nonnegative by the local assumption. Hall on all slots at origins X and targets Y gives (3) after cancellation. Conversely any subset of slots sees the whole union of the arc sets for its origins and targets. These full-group inequalities therefore suffice. The two kinds of slot counts sum to the number of remaining arcs, so all are allocated. Symmetrize by taking half the number of selected directions. Conversely, given any such weight assignment, select both directions for unit edges and orient the half-weight edges along Euler tours of their components. They have even degrees. This realizes the weights by actual arcs.

Let \(T=X\setminus Y,\ S=Y\setminus X,\ I=X\cap Y,\ Z=V\setminus(X\cup Y)\). By symmetry the right hand side of (3) is exactly
\[
                              R(S,T)+ e(I,Z).                    \tag{4}
\]
This proves existence without prescriptions.

For one required or forbidden arc on any edge of J a failed cut needs \(R=0\) and \(e(I,Z)=0\). In the empty S case a required arc cannot be charged, and a forbidden one could only touch T and hence a defect. For the singleton S case a charged required arc must touch x and a charged forbidden arc must touch T, contained in \(\{s,t,z\}\). All are outside J. Thus each direction of an edge in J can be selected or omitted in some solution. If the undirected weight were forced it would have to be one half. The next step and the exact extremal test will address that possibility.

## Half weight and the two extremes

To get weight one half on uv require the arc from u to v and forbid its reverse. Both arc costs in (3) occur only when \(u\in Z,\ v\in I\), so \(e(I,Z)\ge1\). The individual tests already passed. Failure requires \(R=0,\ e(I,Z)=1\), with uv the unique edge across. In every zero-reserve case J is a subgraph of \(W[I\cup Z]\), by the description of S and T. Thus a cycle of J through uv precludes this failure. Conversely the edges of weight one half form an even subgraph wholly within J, so any such edge lies on a cycle of J. In particular a bridge can take both zero and one by the individual arc tests.

For a unit weight require both directions. For zero forbid both. Again either individual prescription is feasible. To incur both costs the two endpoints must both lie in S for the first test, or both in T for the second. The zero-reserve descriptions preclude this for an edge in J. A failure requires \(R=1,\ e(I,Z)=0\). Conversely, any disjoint S,T with \(R=1\) containing both endpoints in the indicated set certifies failure, by taking \(X=T,\ Y=S\). These are exact tests.

For a failed unit prescription we have \(2\le |S|\le4\), so the endpoints share a neighbor in T. This gives a triangle. Every member of S is within two steps of every other by the pair coverage. Each defect belongs to T and touches S, giving the stated distance bound.

For a failed zero prescription the endpoints lie in T. With empty S, the two ordinary endpoints alone would cost two, impossible. When \(2\le|S|\le4\), each endpoint is cubic since it has a neighbor in T and must have row equality. If the endpoints share an S neighbor we have a triangle. Otherwise choose an S neighbor for each endpoint. They are distinct, and a common T neighbor of the two chosen sites exists by pair coverage. It differs from both endpoints because their sets of S neighbors are disjoint. This gives a simple pentagon. Both endpoints are at distance at most four from each of the two defects.

In the remaining singleton case let S be \(\{x\}\). If one of the endpoints in T did not touch x, both defects would touch x and the other endpoint would have to be its third neighbor z. This is impossible for an edge of J. Thus both endpoints touch x and lie on a triangle. At least one defect must also touch x by the singleton formula. As x is then cubic, the three neighbors just listed exhaust its degree. If the other defect also lay in T it would cost the remaining noncontact unit. In every case both endpoints are cubic by the same formula, and both are within distance two of a common defect. This proves the exceptions in item 4.

## No edge is trapped at one half

Average solutions witnessing the two possible statuses of each individual directed arc of J, then symmetrize. This gives a fractional assignment w strictly between zero and one on every edge of J. For any disjoint S,T the identity
\[
 R(S,T)=
   \sum_{u\in T,\ v\notin S,\ uv\in E}(1-w_{uv})
   +\sum_{u\notin T,\ v\in S,\ uv\in E} w_{uv}
\]
follows by cancelling the contributions from T to S. The sums use ordered pairs. Thus the two failure certificates for the *same* edge, if both existed, would force \(2(1-w_{uv})\le1\) and \(2w_{uv}\le1\) for every fractional assignment, even allowing arbitrary real weights in the unit interval.

Take a nonbridge uv in J. We have an actual solution with half weight on uv. There must be an odd-length walk from u to v in J-uv. If J-uv is nonbipartite, connectedness gives this by detouring to an odd cycle and returning if necessary. If J-uv is bipartite and its endpoints are in opposite parts, any path works. In the only remaining case they are in the same part. Subtract the required incident weight in one part from that in the other after accounting for all edges outside J. The remaining total over **both** parts is even, since the original requests are all two, all outside assignments are integral and each outside edge uses twice its weight in total. Thus the difference of the two integer demands is even. Yet every edge of J except uv cancels from the difference, which must have absolute value \(2w_{uv}=1\) in our half solution. This is impossible.

Append uv to the odd walk. Alternately add and subtract the same sufficiently small positive amount along the even closed walk, accumulating all occurrences of an edge. All incident sums are preserved. Every changed weight stays in the unit interval since the finitely many affected J edges had strict room in the averaged assignment. The value on uv changes because the walk uses it exactly once, contradicting the proposed simultaneous failure. This proves item 2. The walk in this argument is used only to perturb a real solution. It is never counted as a simple cycle in the original problem.

There is also a stronger structural conclusion under (2). For a nonbridge uv in J, the connected graph J-uv is nonbipartite. J has deficit at most four. In the first case removal of the two bivalents costs at most four exterior incidences. In the common case removing z from the three-defect graph U costs at most one net unit. Thus J-uv has deficit at most six. Its order is at least 20 by the earlier computer-assisted [bound \(M\ge24\)](extended_terminals.md#statements). Under a bipartition, say with orders a and c and respective deficits \(b_A,b_C\), applying (2) to the two sides gives at least the weaker inequalities
\[
              2c-b_C\le 2a-2,\qquad 2a-b_A\le2c-2 .
\]
Both sides are nonempty since the graph has edges. The charge of an isolated middle is zero, still at least \(2-(3-d)_+\). The same inequalities apply in the edge-deleted graph by monotonicity of incidence charge. Thus \(|a-c|\le2\), making both sides large enough for the last line of (2). Adding its two applications gives \(b_A+b_C\ge8\), a contradiction. This extra observation is not needed for the flexibility claims.

## A larger subcubic scope

Items 1 to 3 need only \(w(S,T)\le2|S|-3\) for \(|S|\ge2\), with no characterization of the equality cases. This suffices for positive reserve at every such set. The remaining proof of those items uses only the zero-reserve cases, the exact test by R for failure of each extreme (without the size cutoff on S), and the even total in the perturbation argument. Consequently the first three items hold for any **subcubic** W with the strict proper-subset premise above whenever its order is no greater than the least unrestricted counterexample order. This follows from [the three projections](capacity_rainbow.md) or independently [Vivian 270](https://github.com/EvanDashRust/Conjecture-Killers/blob/2f0004a2f62425bb509d94999bb13ae4af46f6da/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-270.md). I reproduced the 6,680-declaration kernel replay there. It takes the strict capacity premise in its prescription theorem. No bound like (1) is needed for this subcubic extension. Item 4 and the short local test still use (2).

## A local decision procedure

For an edge in J, to test for a unit weight try all sets S containing both endpoints of sizes two to four. To test for zero try all sets S of sizes one to four avoiding both endpoints. In the latter test put the endpoints in T. In either case complete T by taking all other vertices outside S with \(d_{V\setminus S}(v)<2\). This minimizes R for the given restrictions since the contribution of an added vertex is exactly \(d_{V\setminus S}(v)-2\). Equality to one on any trial forbids the requested weight. Otherwise it is attainable. Half weight requires just the cycle test in J.

These are statements about fractional 2-factors. They do not give an integral cycle packing in the presence of the [odd-component obstruction](factor_barrier.md). Every application to a smaller induced piece must check strict deficit minimality and the order or incidence hypothesis afresh.

## Synthetic check

[Checker](check_defect_flexibility.py) · [receipt](check_defect_flexibility.txt). The seven controls use triangle expansions of three cubic graphs with one edge removed and a separate graph with a residual bridge. They have short dyadics. For these tests strict deficit, square exclusion, every incidence bound in (2) and the small equality coverage are checked directly. The checker compares each predicted set of edge weights against a literal enumeration of all integer assignments of twice the weights. Output gives the order, number of assignments, number of residual bridges and a histogram of allowed doubled-weight sets. The bridge example has both values 0 and 2 on its bridge. A short control replaces the order-based extra nonbipartiteness conclusion with a direct test. These fixtures do not certify the absence of any actual graph at M.
