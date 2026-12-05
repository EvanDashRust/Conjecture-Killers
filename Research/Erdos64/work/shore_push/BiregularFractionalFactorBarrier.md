# A bipartite obstruction to the degree-four union-base test

## The regular benchmark

Let `Q` be a loopless `r`-regular `r`-edge-connected multigraph on `n>=2`, where `r>=4`. Write `x_e=4(n-1)/(rn)` and `y=x/2`. Then `x_e<=1`, `y(E)=n-1` and for every nonempty proper vertex set `U`,

```
y(E(U)) <= (n-1)(|U|-1)/n <= |U|-1.
```

The first inequality follows by subtracting its cut, of size at least `r`, from `r|U|` and dividing by two. Thus `y` belongs to the graphic base polytope. Explicitly, for every edge set `X` one has `x(X)<=2r_graphic(X)`, by splitting it into its nontrivial connected components. For every `Y` contained in `X`, the edgewise unit bound gives `x(X)<=2r_graphic(Y)+|X-Y|`. The minimum of this expression is the rank of `X` in the union of two graphic matroids. Since `x(E)=2(n-1)`, `x` belongs to the union base polytope. Its vertex degrees are `4(n-1)/n<=4`. One-sided degree-bounded matroid rounding, applied to the incidence sets (each link belongs to two), gives an integral union base of maximum degree at most five. This uses the relaxation guarantee from the proof of Theorem 2, equivalently its specialization to packing spanning trees. Each of the two forests in a decomposition is a spanning tree by cardinality. Fix one tree and add the parity-correcting subset of the other. The result is connected spanning with all degrees two or four, hence physically lifts using ordinary rim switches. [Király, Lau and Singh, Degree Bounded Matroids and Submodular Flows](https://real.mtak.hu/19505/1/kiraly_lau_singh_final.pdf)

## A necessary cut condition for the relaxation

Now let `Q` be any connected loopless multigraph and suppose `x` is a union base with every vertex degree at most four. For a nonempty proper vertex set `S` put `c=c(Q-S)`. Partition the vertices into the singleton sites of `S` and the `c` components outside. Each spanning tree takes at least `|S|+c-1` edges between the parts. Averaging over integral union bases gives the same inequality twice for `x`. Degree-summing over `S` counts all partition-crossing weights once, with one additional charge for each edge interior to `S`. Thus

```
2(|S|+c-1) + x(E(S)) <= 4|S|.
```

In particular `c<=|S|+1`. This obstruction concerns the fractional two-tree base. The desired connected even factor can survive it because it need not have the rank of two spanning trees. For example, in `K_{5,7}`, the quotient Euler tour

```
r0 c0 r1 c1 r2 c2 r3 c3 r4 c4 r0 c5 r2 c6 r0
```

uses distinct links and has degree at most four at every site. The fractional condition fails on deleting all five `r` sites.

In fact all five-edge-connected `(5,7)`-biregular quotients have the desired physical routing. Use Hasanvand's Theorem 5.2 with `m=2`, `k=5` and the independent set of degree-seven sites. It gives a two-tree factor with degree at most `ceil(2*7/5)+2=5` there. Degrees on the opposite side are already at most five. The tree parity correction gives a connected even factor of maximum degree four. The 5/7 examples obstruct the uniform fractional degree-four base and still admit these integral two-tree degree-five factors. [Hasanvand, Theorem 5.2](https://arxiv.org/pdf/2205.05044)

## An explicit square- and octagon-free host

Expand each `r_i` of `K_{5,7}` into a 7-rim on the labels `j=0,...,6` with cyclic step `1,2,1,2,3`, respectively, modulo seven. Expand each `c_j` to a 5-rim in cyclic `i` order. Join each pair of corresponding physical sockets by one ordinary matching edge. The 70-vertex host is simple cubic and has the nonplanar `K_{5,7}` minor. Any non-rim physical cycle projects to a nonempty closed trail using no quotient link twice. Separating consecutive links requires at least one rim edge. Thus a square is impossible and an octagon would have to project to a rectangle of `K_{5,7}` which makes a unit turn at every corner. Adjacent `i` in the 5-rims have different cyclic steps, and the three step cycles on `Z/7` are edge-disjoint. No such rectangle exists. The cut proof in the next section also gives cyclic 4-edge-connectivity here.

The explicit host contains two edge-disjoint physical 16-cycles, so it does not qualify as an obstruction marked at any single edge. Replay `python work/shore_push/biregular_rim_fractional_control.py` (standard library). The actual output was

```
70 vertices, 105 edges, cubic; no C4 or C8
edge-disjoint C16: c00 c10 c20 c30 c40 r40 r43 c43 c03 c13 r13 r11 c11 c01 r01 r00 | c02 c12 c22 c32 c42 r42 r45 c45 c35 c25 c15 c05 r05 r04 r03 r02
```

## The obstruction survives any fixed lower dyadic cutoff

For each fixed `L` one can take the quotient graph to be a finite simple connected edge-transitive bipartite graph of degrees five and seven and girth greater than `L`. Here are full construction details. Take `C5*C7`, whose two finite factors inject in a finite quotient `Γ` in which every nontrivial reduced alternating word with at most `max(L,4)` syllables stays nontrivial. This follows by residual finiteness and taking a product of finitely many finite quotients. Form vertices from the left cosets of the two factor images; every `g` gives an edge from its `C5` coset to its `C7` coset. The factors have trivial intersection, so the bipartite graph is simple. Generation gives connectivity, and left translation acts transitively on edges. A simple cycle of length at most `L` yields a product of the nonidentity consecutive edge quotients in alternating factors, giving a forbidden reduced relation. The orders can be made arbitrarily large by increasing the excluded length. [Primary proof of residual finiteness for free products, Cambridge](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/packings-free-products-and-residually-finite-groups/DDC0B07E45F0D891D81A95BF50059769)

Its edge connectivity is at least five. Indeed, take a shore of minimum possible cardinality amongst minimum cuts; its size is at most half the graph. Distinct translates have disjoint interiors by submodularity and minimality (overlapping translates of this size have proper union). If the shore contains an edge, every edge would be internal to one of its disjoint translates by edge transitivity, contrary to connectedness and the nontrivial cut. An independent shore has at least five boundary edges. Deleting the five-side or the seven-side leaves the other side independent. The part having vertex degree seven is smaller, and the part sizes are in ratio `7:5`. For more than one unit of imbalance it witnesses the fractional obstruction.

Expand every quotient site into a bare rim of its true degree, with arbitrary cyclic orders. If a cut splits at least two rims it has at least four rim edges. With just one split rim `v` and nonempty groups `A,B` of intact rims on either side, the number `m` of quotient links between the groups satisfies `2m+d(v)>=10` by applying five-edge connectivity to each group, so `m>=2`. If all remaining rims are on one side, a nonempty proper subset of the split rim on the other side contributes at least two rim edges plus its own size in matching edges. If no rim splits, use edge connectivity of the quotient. Every cut of at most three links therefore isolates a vertex; as in `SixRimEulerRepair.md` the physical graph is also 3-connected.

Any simple cycle that stays in a physical rim has length five or seven. Every other one traverses a closed edge-trail in the quotient and has at least `2*girth(Q)` physical edges. Thus the host avoids every dyadic through `L`, with a genuine cyclically 4-edge-connected cubic geometry and canonically specified 2-factor violating the linear-programming condition. This supplies a finite-prefix control for every fixed cutoff. It does not establish avoidance up to the order of the expanded graph. It also leaves open choosing a different 2-factor in the same host. The graph-theoretic deductions here are written arguments; the 70-vertex example also has the computational witness above. No Lean verification was run.

## A genuine lower bound on visits, independent of the two-tree relaxation

Make the same coset construction with `C5*C11`. In the finite graph the eleven-valent class `S` and the five-valent class `T` satisfy `|T|=11|S|/5`. A connected spanning even subgraph must use at least `2|T|` matching links; all end on `S`, so its degree sum on `S` exceeds `4|S|` by at least `2|S|/5`. Since even selected degrees at eleven-valent sites are at most ten, at least `|S|/15` high-valence sites necessarily receive at least six links. This is a lower bound on visits in **every** connected spanning even factor on this fixed quotient. It does not obstruct a physical cycle that visits these sites three or more times using private routes.

Here the high degree exceeds the numerical cut bound used above, so check directly that `Q-v` is connected and bridgeless for each `v`. The cyclic stabilizer of `v` acts transitively on its incident edges, and their number is prime (five or eleven). Were `Q-v` disconnected, its components would partition the neighbors into equal-sized nontrivial blocks. Primality forces every such component to have a single spoke to `v`, contradicting edge connectivity five. If `Q-v` has a bridge, contract its bridgeless components to form a bridge tree. Every leaf of this tree has at least four spokes to `v`, by five-edge connectivity of `Q`. Some neighbor of `v` belongs to a leaf component and hence all neighbors do by symmetry. Their equally sized groups in the leaves now have size at least four, and there are at least two leaves, contrary to primality. Thus a one-rim split with intact groups on both sides always pays at least two further edges. The earlier proof gives cyclic 4-edge-connectivity of the expanded cubic graph. All rim lengths five and eleven are nondyadic; arbitrary finite-prefix avoidance follows from the quotient girth as above.
