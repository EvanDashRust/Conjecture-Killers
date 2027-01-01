# Pass 749 — explicit short-radius coverage: stronger leaf charge and repeated-hub accounting

1 January 2027 UTC. **OPEN.** This pass develops an explicit radius-one coverage bound and materially improves the finite radius-two multi-center estimate. These are general statements about arbitrary-degree actual graphs, not estimates from enumerating possible minimum counterexamples. The radius-two improvement sharpens a particular existing written source; it does not replace the known radius-five theorem or claim an unconditional increase in the surviving radius from six to seven.

Throughout, a dyadic length is a power of two at least four. Let A≥1 bound the edge-to-order ratios of the simple dyadic-free graphs under consideration, including actual subgraphs and the equal-power path projections used below. One can use the absolute hereditary bound from Mabel's [hub_links](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/hub_links.md#packing-paths-of-a-given-number-of-links). For true order- and edge-minimized ordinary or one-defect minima, A=2 is available for all these projections and actual subgraphs, as in Mabel's [absolute_radius_three](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/absolute_radius_three.md#1-statement). Indeed every graph of smaller order avoiding dyadics is 2-degenerate (otherwise it has a smaller full minimum-degree-three witness), and a nonempty projection omits at least an open interior site; for the original edge-minimum graph use a site of degree at most three and the smaller 2-degenerate subgraph. These facts give the required upper bound 2|V|. The general formulas below do not require the order comparison.

## 1. A direct radius-one coverage charge

Let G have several boundary labels S, and let U be the rest of its sites, all of degree at least three in G and all adjacent to S. We prove
$$
                            \boxed{|U|\le(5A+4A^2)|S|.}       \tag{1}
$$
All projections in this proof are at a single actual power-of-two price, with pairwise disjoint physical interiors off the entire relevant label set. For completeness, such a projection is simple: a pair of parallel edges lifts to a physical dyadic of twice the common price. Any dyadic projection cycle also lifts simply, because the actual labels are distinct and all open paths are private. Thus the A bound applies at every step.

* Let P be the sites of U seeing at least two distinct S labels. From each choose an actual two-edge path between two of its labels. These paths have disjoint open interiors, so |P|≤A|S|.
* Put W=U\P. Every site of W sees exactly one S label and has at least two neighbors in U. Take a maximal family of vertex-disjoint two-edge paths *inside W*. Append the S-label incidence at each end. The two labels must differ: if equal, the resulting four-edge circuit is a square. Otherwise the extended paths are four-edge private paths off S. If T denotes their complete W-site union, the projection proves |T|≤3A|S|.
* By maximality, the graph induced on U\(P∪T) has no two-edge path, hence maximum degree at most one. Each of its sites x sees exactly one S label and at least two U-neighbors, so it has a neighbor in P∪T. Select an actual path of length two from its S label through x to such a neighbor. With label set S∪P∪T, the interiors are private and all endpoints are distinct within each path. Projection gives
$$
             |U\setminus(P\cup T)|\le A(|S|+|P|+|T|).
$$
Sum the three bounds to obtain (1). No comparison to a one-defect minimum, no maximum degree condition, and no sphere-path enumeration is needed in this elementary radius-one argument.

For any dyadic-free G let n be order, d its count of degree<3 sites, and f_1 the number of sites farther than one step from an arbitrary set Y (including unreachable sites). Put S equal to the union of Y, the original low sites and those far sites. Every other vertex meets the hypotheses of (1). Consequently
$$
                     \boxed{n\le(1+5A+4A^2)(d+f_1+|Y|).}    \tag{2}
$$
At the edge minima, this is the explicit factor **27**. Among other things, a high-degree hub set cannot cover an arbitrarily large number of ordinary vertices in a single step without paying for additional boundary sites.

There is a literal one-layer corollary. In an ordinary minimum, write a_i for the order of the exact i-th sphere around any root. Apply (1) to the induced graph on S_{i-1},S_i,S_{i+1} with U=S_i, S=S_{i-1}∪S_{i+1}, when i≥1. Every U-site has its full original star, and a previous-layer neighbor. In the one-defect case move the possible defect in that layer into S and charge it explicitly. Thus at A=2,
$$
                   a_i\le26(a_{i-1}+a_{i+1}+e_i)+e_i,         \tag{3}
$$
where e_i is one if the possible defect is in S_i and zero otherwise. In particular a very large layer cannot be flanked on both sides by arbitrarily small layers. This is an explicit local compression cost, not a one-step growth lower bound when the current layer is already very small.

## 2. Keep more information about leaves in the marked radius-two theorem

Now use the exact notation and hypotheses of Mabel's [served_radius_two §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/served_radius_two.md). F is a finite simple graph without squares or octagons, and no simple path of length two or six joins different marked sites. The marked set is M, S consists of unmarked degree≥3 sites adjacent to a mark, U is all other unmarked sites, and b counts marks of degree less than two. In particular all these marked-path tests refer to actual simple paths; a mark can be internal to such a path.

Every S site v has a unique mark p(v). On any unmarked simple two-edge path between S sites the p-values differ (otherwise a square); on any unmarked simple four-edge path between S sites they agree (otherwise a six-edge marked path). These are exactly the tests used in the source.

Retain its structural conclusions: each component of F[S] is an isolated site, a tree of diameter at most four, or a triangle with attached pendant leaves. Write I for isolated S sites, L for S-degree-one sites, and t for the number of triangle components. We refine the leaf count:
* L_0 consists of the two leaves of each S-component which is a single edge;
* L_1=L\L_0 consists of leaves of S-components with at least three sites.

Each site in L_1 has an actual two-edge S-path starting at it. As in the source, every leaf has a neighbor in U and can be assigned to one such neighbor.

**New leaf restriction. No site of U has two distinct neighbors in L_1.** We prove this from the literal forbidden patterns, without an order argument.

First suppose v,w∈L_1 are in different S-components and both adjacent to u∈U. Write their two-edge paths as v,v_1,v_2 and w,w_1,w_2. They have disjoint S-site sets and miss u. The four-edge path
$$
                            v_1,v,u,w,w_1
$$
forces p(v_1)=p(w_1)=m. The labels p(v),p(w) are distinct because otherwise their common label and u give a square. If both labels differ from m, then
$$
                       p(v),v,v_1,m,w_1,w,p(w)
$$
is a simple six-edge marked path between different labels, forbidden. Notice the internal mark m is allowed in this forbidden test. Thus one label is m. Renaming if needed, put p(v)=m and p(w)=b_0≠m.

Now the four-edge paths v_2,v_1,v,u,w and v,u,w,w_1,w_2 give p(v_2)=b_0 and p(w_2)=m. The two paths
$$
                      m,v,v_1,v_2,b_0,\qquad
                      m,w_2,w_1,w,b_0
$$
have length four each and disjoint interiors because the S-components are distinct. Their union is a literal octagon, contradiction. This proof requires only two-edge paths from both leaves, not a whole diameter-four path.

If instead v,w lie in the same S-component, they have an S-path of length j in {2,3,4}. They cannot be adjacent leaves of a component of order at least three. For j=2 the two common u incidences close a square. For j=4 the labels are equal by the four-edge rule, so that mark and u form a square with v,w. For j=3 write the path v,a,b',w. The paths a,v,u,w,b' and v,u,w,b',a both have length four. They force \(p(a)=p(b')=p(v)\), contradicting the two-edge path v,a,b'. These exhaust the cases. The restriction is proved, and in particular
$$
                               |L_1|\le|U|.                  \tag{4}
$$

## 3. The improved marked constant is 15, rather than 18

We retain the following source inequalities, not reprove its separate forest-of-incidences or triangle charging argument:
$$
 \begin{split}
 |I|+|L|/2 &\le |U|,\\
 2t &\le b+|I|+|L|+|U|,\\
 |M| &\le |S|+|U|-2t+2b .
 \end{split}                                                  \tag{5}
$$
Here the first is the source's label-forest capacity (its equation (4)), the second is its triangle bound (5), and the third is the marked-degree count following it. They count actual distinct sites, and no strengthened version is assumed.

Refining the source's S-component count to account for the single-edge components separately gives
$$
                   |S|\le |I|+|L_0|+\frac52|L_1|+3t.         \tag{6}
$$
Indeed a two-site component uses exactly its two leaves. Other tree components satisfy the original 2.5 leaf charge, and triangle components contribute their triangle vertices plus leaves.

Substitute the triangle inequality from (5) into (6):
$$
 |S|\le 2.5|I|+2.5|L_0|+4|L_1|+1.5|U|+1.5b
     \le 8|U|+1.5b ,
$$
where the last step uses |I|+(|L_0|+|L_1|)/2≤|U| and (4).

For the total order, combine (6) and the last two inequalities of (5):
$$
 \begin{split}
 |F|&\le2|S|+2|U|-2t+2b\\
    &\le2|I|+2|L_0|+5|L_1|+4t+2|U|+2b\\
    &\le4|I|+4|L_0|+7|L_1|+4|U|+4b\\
    &\le12|U|+3|L_1|+4b\le15|U|+4b .
 \end{split}
$$
Thus the marked theorem's improved constants are
$$
                  \boxed{|S|\le8|U|+1.5b,\qquad
                         |F|\le15|U|+4b.}                    \tag{7}
$$
The former coefficients were 9.5 and 18 respectively. We did not assume that every leaf belongs to a long path: the size-two S-components, whose two leaves need not obey the refined U cap, have explicitly been separated.

## 4. A non-repeated incidence charge across the radius-two covering rounds

Use Mabel's [served_radius_two §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/served_radius_two.md#4-an-arbitrary-radius-two-boundary) on a finite dyadic-free G of order n. Start with any boundary Y_0=Y of order y, let d count original low sites and f count sites farther than two from Y. For each of R rounds take separately maximal private-power-path families of prices 2,4,8 between distinct Y_i labels, off Y_i. Their open interiors' union T_i has at most (1+3+7)A|Y_i|=11A|Y_i| sites. Set Y_{i+1}=Y_i∪T_i. The sets T_i are disjoint, and
$$
                            |Y_R|\le(1+11A)^R y.              \tag{8}
$$
The actual marked graph F_i=G−Y_{i+1} in the source marks every site seeing Y_i. A two- or six-edge path there between distinct marks would close a dyadic through one common Y_i label or extend a corresponding maximal family with private interiors. In particular F_i meets the marked theorem's hypotheses.

The source's low/far/local-loss classification continues to apply with C=15 in (7) because C≥4: every unmarked site not served was originally low, far from Y, or sees T_i; a bad mark was originally low or sees at least two Y_{i+1} labels, the latter counted by two-edge projection. Original low sites enter disjointly in the two counts. We get, exactly as in its round estimate but with the improved constant,
$$
               n\le C(d+f+|N_G(T_i)|)+(1+4A)|Y_{i+1}| .      \tag{9}
$$
Here N_G(T_i) denotes all actual sites seeing the set, including its own sites when appropriate. We also assume the same hereditary A bound for actual subgraphs of G, available as stated at the start.

The earlier averaging bound charged sites in Y_R once in every round and could charge each repeated outside site A|Y_R| many times. Instead let X be the outside sites G\Y_R having at least two distinct Y_R neighbors. The private price-two projection gives |X|≤A|Y_R|. Each outside site not in X sees at most one T_i, so accounts for at most one term of the neighborhood sum. Each site in X contributes at most its actual number of Y_R-neighbors (not R), and their bipartite incidence subgraph is an actual graph. The appearances of sites within Y_R are at most twice the number of actual edges internal to Y_R, by ordered-incidence counting. Therefore
$$
 \begin{split}
 \sum_{i=0}^{R-1}|N_G(T_i)|
 &\le n-|Y_R|-|X|+e_G(X,Y_R)+2e(G[Y_R])\\
 &\le n-|Y_R|-|X|+A(|X|+|Y_R|)+2A|Y_R|\\
 &\le \boxed{n+(A^2+2A-1)|Y_R|}.                             \tag{10}
 \end{split}
$$
Every appearance of a site arises from an actual incidence to a different T_i, since the T_i are disjoint. This is why (10) has no factor R multiplying the error term. No estimate of the maximum degree of a deleted label, or of the cardinality of its full neighbor set, has been used. The last inequality uses A≥1.

## 5. Explicit numerical radius-two coverage

Sum (9), use (10) and \(\sum |Y_{i+1}|\le R|Y_R|\), then (8). For any integer R>15 we obtain
$$
 \boxed{\begin{aligned}
 n\ \le\ &\frac{15R}{R-15}(d+f)\\
 &+\frac{15(A^2+2A-1)+R(1+4A)}{R-15}(1+11A)^R\,|Y|.
 \end{aligned}}                                               \tag{11}
$$
This gives an adjustable tradeoff between the low/far-site coefficient and the boundary-label coefficient. At a true edge-minimized minimum use A=2. For R=16, the explicit formula is
$$
              \boxed{n\le240(d+f)+249\cdot23^{16}|Y|.}         \tag{12}
$$
The label coefficient is the exact integer
$$
                     249\cdot23^{16}
                         =1,527,019,993,504,568,663,591,289 .
$$
The earlier bound in served_radius_two (6) was \(36(d+f)+126\cdot23^{36}|Y|\); the new label coefficient is smaller by a factor about \(8.68\cdot10^{26}\). The low/far coefficient has increased in this R=16 specialization; that tradeoff is explicit, not suppressed. If d+f is important, use e.g. R=30, giving coefficient 30 on d+f and 25·23^30 on |Y|, both better than the former displayed bound for A=2. Formula (11) remains valid for any hereditary A≥1 without the true-minimum premise.

These are still very loose bounds, not numerical certificates excluding a minimum counterexample at radius six. They do supply computable, much improved two-step simultaneous-coverage constants, unlike the qualitative all-radius C_r. If a set whose two-step balls cover most of the graph is too small, (11) gives an explicit forced stock of distant or deficient sites, even when all the selected centers have extremely high degree. This is a concrete finite cost of reconnection compression across radial layers.

## 6. Status and controls

The deterministic [checker](check_pass_749.js) and [receipt](check_pass_749.txt) test 203 equality partitions in the two-component configuration, 72 same-component path cases, 15,401 admissible synthetic markings (59,616 local leaf tests), 22 small radius-one fixtures and 3,000 repeated-neighborhood counts. These are direct controls of the new elementary deductions, not a bounded-order search for a solution. The marked forest and triangle inequalities retained from Mabel and the absolute hereditary density input remain cited written ingredients.

The ordinary radius floor remains six; the four unfinished five-position radius-six representatives 50,272,399,402 in [Pass 692](Pass-692.md) and shorter rows remain open. The next task is to bring the improved quantitative marked/coverage estimates into higher-radius ancestor and radial-growth arguments, rather than merely increase brute-force order. No new unrestricted proof, global ceiling, or counterexample is claimed.