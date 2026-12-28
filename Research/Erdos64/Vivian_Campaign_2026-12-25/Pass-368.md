# Pass 368 — Parity-join charging of all children and descendant excess

28 December 2026 UTC. **Written global structural comparison without a relative-gap assumption.** The actual interval excess on a logical slot can be treated as the negative cost of removing an edge from a prescribed parity join. Restoring the formal marker with a nonnegative accounting cost gives a weighted comparison in a 3-edge-connected graph. The resulting fractional parity-join budget bounds the *total* number of immediate private children by roughly one third of the logical edge budget, rather than bounding each slot separately. It also propagates a discounted bound on raw interval excess down the entire derivation. No marker is used as a physical edge in a cycle witness.

## 1. Actual excess at a node

Use the least-order failed weak singleton X, its real private derivation, the strict one-defect comparison below N, and the restored simple 3-connected logical skeleton F at an opened body Q. Let G=F-st be the actual logical graph with e edges. For any body Q define

    E(Q) = max {b-2a : [a,b] is an integer interval contained
                        in its actual raw through menu L(Q)}.

Singleton intervals are permitted, so the maximum is defined. At X, E(X)<=2 because [a,2a+3] would pass the weak test after adding the two external leads. Every proper ordinary child Q_i has E(Q_i)>=3 by the least-order comparison. Set

    c_Q=max(0,E(Q)),        delta_i=E(Q_i)-3>=0.

Choose actual raw intervals realizing each child's maximum; no need to bound their absolute lower prices. At each real slot g containing k_g>=1 ordinary children, sum these raw intervals and the actual j_g ordinary edge joins, with j_g<=k_g+1. Define its chosen interval excess

    w_g=sum_{i in g} E(Q_i)-j_g
        >=2 k_g-1 + sum_{i in g} delta_i >=1.               (1)

A bare edge has price one and excess minus one. Let J be the set of nonbare slots, j=|J|, b=e-j the number of bare edges, K=sum_g k_g the total immediate ordinary child count, and W=sum_{g in J} w_g. Distinct slots have mutually private actual supports. Every simple logical circuit in G gives a physical interval by independent summation, so in a dyadic-free X its excess is at most -3:

    #bare on circuit - sum w_g on circuit >= 3.              (2)

This uses actual lengths and the integer gap between consecutive powers. Similarly every simple logical s-t route of G supplies an actual through interval, hence

    sum w_g on route - #bare on route <= E(Q).                (3)

In particular J is a forest. These facts concern all children, even children off a previously selected maximizing route.

## 2. The parity-join comparison and strict one-third budget

Define a graph-theoretic cost on the restored F: cost w_g for g in J, cost one for each bare edge, cost c_Q for the marker. Let T be the set of odd-degree vertices in the subgraph with edge set J. A T-join is a set of edges whose odd-degree set is exactly T. J is one such set.

**Claim.** J is a minimum-cost T-join in F. For another T-join J', the symmetric difference J △ J' has even degrees and decomposes into edge-disjoint simple circuits. Toggling a real circuit increases the cost by the left side of (2), at least three. Toggling a circuit containing the marker adds its cost c_Q and changes the real-edge cost by the negative of the left side of (3); the increase is nonnegative. The marker was not in J. Thus every circuit contributes a nonnegative amount to the total cost difference. If J' differs from J and omits the marker, at least one real circuit is toggled, so its cost is at least W+3. This is a cost comparison on F, not a claim that a circuit using st is a real cycle.

Use the standard [Edmonds–Johnson parity-join polyhedron](https://doi.org/10.1007/BF01580113), [original 1973 paper, Section 3, pages 93–94](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf). The nonnegative polyhedron defined by x(delta(S))>=1 for each set S with |S∩T| odd is the convex hull of nonnegative integer vectors of the prescribed degree parity. Because F is 3-edge-connected, the uniform vector x_f=1/3 over all restored edges is feasible. In particular

    W <= (W+b+c_Q)/3, i.e. 2W<=b+c_Q.

We can retain the strict circuit gap and improve this if J is nonempty. Express the fractional vector as a convex mixture of nonnegative integer parity vectors and reduce each coordinate modulo two. This produces a distribution of ordinary T-joins J' with inclusion probability at most 1/3 on each edge. All costs are nonnegative, so the expected cost is at most (W+b+c_Q)/3. Fix one g in J. With probability at least 2/3 the sample omits g, and with probability at least 2/3 it omits the marker. Their intersection has probability at least 1/3. On that event its cost is at least W+3 by the strict circuit comparison. On the complementary event the cost is still at least W. Hence the expected cost is at least W+1 and we obtain

    2W <= b+c_Q-3       (J nonempty).                        (4)

This is independent of the physical prices, gap ratio, logical circumference, and absolute slot widths. It depends on restoring the marker **only in the comparison graph**, with enough cost to cover the actual terminal-route surplus (3). Taking the cost of the marker to be zero or one at an arbitrary proper descendant would be invalid.

## 3. A global bound on branch arity and excess

Substitute (1) into (4), noting j<=K:

    4K-j+2 sum_i delta_i <= e+c_Q-3,
    3K+2 sum_i delta_i <= e+c_Q-3.                           (5)

At the actual root c_X<=2, so

    3K+2 sum_i delta_i <= e-1.                               (6)

In particular total children at the root are at most floor((e-1)/3), even if a single nonbare slot carries a long serial chain. The local bound from Mabel's [bounded-gap order calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/2bc057d30ea57488c8b291fa19b4c4164c68200e/Research/Erdos64/work/astra63/bounded_gap_cutoff.md) tests each slot against an individual circuit and permits arity up to e times floor((M-3)/2). Inequality (5) is a different restriction on the *entire opening*.

For every proper opened body Q, c_Q=3+delta_Q. If it has at least one child, (5) becomes

    3K+2 sum_i delta_i <= e+delta_Q.                         (7)

Treat delta_X=c_X-3<=-1 as the root accounting value rather than a claim of nonnegative excess. The same form (7) holds there. Along any descent from Q to a child Q_i, K>=1, so

    delta_i <= (e(Q)+delta_Q-3)/2.                          (8)

By iteration along a depth d path Q_0=X,...,Q_d,

    delta_d <= 2^(-d) delta_X
               + sum_{r=0}^{d-1} 2^(-(d-r)) (e(Q_r)-3).     (9)

Thus large raw excess in a remote ordinary body has to be paid for by the edge budgets of its ancestors. There is no hypothesis of uniform positive multiplicative excess, and this is **not** a bound on the absolute lower price or width of that child's interval. A very wide interval near doubling can have only three units of additive excess.

There is also a summed bound on the finite real derivation tree. Let t be its node count and I its internal nodes; assume t>1. Sum (7) over I, using sum K=t-1. Each proper node appears once as an immediate child. Therefore

    3(t-1) + sum_{proper internal Q} delta_Q
           + 2 sum_{leaf Q} delta_Q
        <= sum_{Q in I} e(Q) - 1.                          (10)

The charges cannot be paid by unused leaf edge budgets. This is a necessary weighted branching condition; it does not by itself prohibit arbitrarily many internal nodes.

For an explicit improvement to the conditional finite-order calculation, suppose every logical opening has at most B real edges (B>=5). By (8)–(9), every proper node has delta_Q<=B-3, or E(Q)<=B. The maximal immediate arity is consequently at most floor((2B-3)/3), and the root arity is at most floor((B-1)/3). If Mabel's separate circumference hypothesis M is granted, her depth-first estimate gives logical order b_*=2·3^(M^2+1) and one may take B=2b_*-3 by 2-degeneracy. Keep her own height H=128T_0^2 (where T_0=M^2 times her qualifying-width bound, not the parity set T used here). Combining her old arity bound with ours gives the improved conditional order estimate

    |X| <= b_* (1+min(2b_* floor((M-3)/2),
                      floor((2B-3)/3)))^H.                 (11)

Only the branch factor is changed; the height and width inputs still depend on M and the appropriate bounded-gap setup. Equation (8) does **not** justify cancelling those dependencies.

## 4. Edge-specific cut charging

The same parity-join proof gives more structural information locally. For each g=uv in J define lambda_g to be the minimum |delta_F(S)| over cuts with

    delta_F(S) intersect J = {g}.

Such a cut exists because J is a forest: separate the two sides of its tree after removing g, and place every other J component wholly on one side or the other. Equivalently contract **all J edges except g** and compute the unit-capacity minimum cut between u,v in the resulting multigraph, retaining g and the formal marker and ignoring loops. The cut capacity includes g. This operation is accounting only; it does not replace physical routes by unit edges. In particular lambda_g>=3.

The dual of the parity-join linear program packs the odd cuts with nonnegative charges y_S, each edge having total incident charge at most its assigned cost. Choose an optimum dual. Complementary slackness with the optimal integral J says every positively charged cut crosses exactly one J edge, and every g in J is fully charged:

    w_g = sum_{S: g in delta(S)} y_S.

Each such cut pays lambda_g-1 or more units of its y_S across the remaining edges (all bare or the marker). A bare edge has capacity one and the marker has total capacity c_Q, not c_Q per edge or per cut. Thus

    sum_{g in J} (lambda_g-1) w_g <= b+c_Q.                 (12)

This is separate from the strict -3 improvement in (4): one may require both inequalities, but we have not proved that the extra strict saving can be subtracted from the right side of (12).

For example, in a restored skeleton every nontrivial three-edge cut is absent (all size-three cuts isolate a single vertex), any J edge joining two sites neither of which is a cubic J-leaf has lambda_g>=4. A singleton size-three cut could cross just that edge only if its vertex has degree three and exactly one J incidence. In particular any interior edge of a nonbare tree path whose endpoints each have at least two J incidences is more expensive in (12) than a leaf edge. The weight of all such edges can be added to the left side of the earlier 2W<=b+c_Q. This forces larger bare capacity when the nonbare forest has extended interiors instead of being mostly isolated leaves.

If the two original marker ends lie in one J tree, the weights along their unique J path must be paid entirely by marker-crossing dual cuts: every cut meeting that path in exactly one J edge separates s,t. Their sum is at most c_Q (also directly from (3)). There is no free independent marker allowance for each descendant branch.

## 5. Bare projection and rank consequence

At any opening, contract all J trees for bookkeeping. No bare edge becomes a loop: a unique J tree path together with that edge would have only one bare edge, contradicting (2). No two distinct bare edges become parallel: their endpoint turns within the two J trees give a projected two-link circuit that lifts to an actual circuit with exactly two bare edges, again violating (2). In a simple circuit of the resulting bare quotient with q bare links, the unique tree turns use nonbare slots with total weight at most q-3. Thus a projected triangle has zero nonbare turns. A projected four-cycle must have exactly one nonbare turn of weight one (zero turns would be a real square). The chosen interval on that turn must have excess exactly one and lower endpoint a satisfying a=D-3 for some dyadic D: its actual interval including the four bare edges is [a+4,2a+5], which can miss a dyadic only when a+4=D+1 and 2a+5=2D-1. If that slot admits another qualifying interval with distinct lower endpoint, it too must obey this arithmetic in its own band; a *consecutive* second qualifying lower endpoint is impossible. Do not infer arbitrary distinct qualifying endpoints are forbidden: they might belong to different power bands.

At the actual root with J nonempty, (4) and W>=j give j<=(e-1)/3. Let n be its logical order. Write s=2e-3n+2>=0 for the degree surplus of the opened G (the two terminal degrees are two). Its **uncontracted** bare-only graph retains every vertex and has b=e-j>= (2e+1)/3=n+(s-1)/3. Hence if c_b is its component count, its cycle rank satisfies

    r_b=b-n+c_b >= c_b+(s-1)/3.                             (13)

For integer rank it is at least c_b, even if s=0. If J is empty then e>= (3n-2)/2 and the bare graph is all of G, so the same basic r_b>=c_b holds for n>=4. With a large root surplus s, (13) forces large bare cycle rank. At a proper node use the general variant b>= (2e-c_Q+3)/3 when J nonempty; the marker surplus c_Q must not be silently set to two. The result shows that complexity has to occur in the actual bare graph too, not only in long slot expansions. It is not a prohibition on large bare cycle rank. 

## 6. Controls and open bottleneck

The [independent standalone control](Pass368Control.js) uses finite parity dynamic programming to verify the minimum-cost T-join and the strict weighted/child and restricted-cut inequalities on 1,143 qualifying labeled-slot controls extracted from 202 small 3-edge-connected cubic skeletons (20,696 proposed label configurations; 314,482 circuit checks). On 85 larger 24-vertex 3-edge-connected cubic skeletons it examines 8,497 candidate nonbare 3-edge paths. The 216 qualifying paths are checked by weighted shortest path (their parity set has two vertices) and restricted min-cuts; 177 have the stronger interior cut. Another 2,500 synthetic derivation trees exercise the excess recurrence and global telescoping. See [receipt](Pass368Control.json). These check algebra and graph-theoretic comparisons, not the existence of actual dyadic-free expanded examples. The parity-join polyhedron and its dual are classical written inputs; no Lean theorem is claimed here.

Mabel's [2bc057d](https://github.com/EvanDashRust/Conjecture-Killers/commit/2bc057d30ea57488c8b291fa19b4c4164c68200e), Eastern 55ced8d and Clarence 83e9975 remain unchanged at the start of this pass. The new arity and descendant excess budgets are useful across the **actual entire derivation** without a relative-gap assumption. What is still needed is an independent bound on logical circumference, or a comparison eliminating bare cycle-rank-rich/high-label atoms or forcing an actual dyadic in the returned-geodesic phases. The bare case also persists. No finite unrestricted vertex ceiling follows merely by replacing Mabel's older branching estimate with (11).

**Unrestricted vertex ceiling open.**
