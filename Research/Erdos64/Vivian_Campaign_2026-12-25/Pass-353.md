# Pass 353 — A quantitative near-doubling deficit budget for all-contact covers

28 December 2026 UTC. **Written extension with independent controls.** Mabel has just excluded all-contact proper pair doubling covers at any contact count, without a triangle metric or a minimal-low-cutoff choice. We extend this to intervals missing the last unit of doubling, with a sharp accounting for which pairs can fail. We also allow a larger paid offset on regions that cannot participate together in a tight two-region circuit. In particular a single remote region with three or more contacts cannot escape merely by supplying near-doubling intervals [l,2l−1] instead of [l,2l] on all pairs. The two-contact equality exception and regions missing even these truncated intervals remain open. This applies at the improved gap threshold G>=2L.

## 1. Setting

Use the general covering obstruction of [Mabel's new proper-pair trees theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/proper_pair_trees.md). The core S is an actual simple connected dyadic-free graph of order strictly below N. It has marked sites s,t, diameter at most L, circumference at most 2L, and every bridge separates s,t. There is a finite nonempty family of remote regions Y, with t_Y>=2 distinct contacts T_Y in S. Write h for the number of regions and T=sum_Y t_Y for the total number of contacts counted with multiplicity. Keep the three hypotheses of the covering test:

* Any list taking at most one proper pair from each region satisfies independent actual dyadic avoidance on all simple circuits of that list on S, including possible two parallel pairs.
* Each core site other than s,t has degree in S plus the number of regions listing it at least three.
* After deleting any core site, connecting the surviving contacts of each region by a clique yields a connected graph; this is only a topology test.

Instead of demanding an exact interval [l,2l] for all pairs, suppose each listed pair e in each region has an actual proper interval

    [l_e,2l_e-delta_e],   l_e>=2L,   delta_e in {0,1}.        (1)

We call delta_e=1 truncated, and if an exact interval exists we may choose it as delta_e=0 even if a different lower endpoint is needed. All endpoints are integral. A pair missing even an interval of the form (1) is outside this theorem. A proper path meets no other core site, so the original disjoint-open-interior rationale across regions remains valid. There is no assumption of simultaneous realization of distinct pairs in the same region.

Every ordinary full two-port body with a gap absent strictly between L and L+G, G>=2L, gives the core S and the three covering conditions by Mabel's theorem and [Pass 348](Pass-348.md). All proper pair minima are >=G. No minimal low-cutoff or other logical order condition enters our extension.

## 2. Near-doubling pairs still forbid three-region circuits

Adjacent contacts are impossible for an offered pair: adding that one real edge to (1) gives signed cost twice lower minus upper at most two, contrary to the minimum three for a dyadic-free integer cycle interval. The actual cycle minimum is at least three. Likewise duplicate contact pairs from two regions would give an independent interval with signed cost at most two, forcing a dyadic. Thus list representations are simple.

For a pair e let d_e,b_e be shortest and longest simple return lengths in S. Every return y with the pair interval occupies a band strictly between a power D_e and its double. That power is independent of y: simple core path flips change length by at most 2L−2, whereas consecutive possible bands of return prices have a gap at least w_e+2=l_e−delta_e+2>=2L+1.

Put r_e=D_e−l_e. Since d_e>=2 (no adjacency), the two endpoint tests give

    1<=r_e<d_e<=L,      b_e <= 2r_e+delta_e−1 <= 2r_e,
    D_e>=2L+1.                                           (2)

These differ by just one unit from the full-doubling comparisons. All are actual pair-and-core cycle tests.

Now use any list taking at most one pair from each region. On a simple circuit using k>=1 listed edges I and y bare core edges put R_C=D−sum_I l_e for its lower power D. Its lower and upper integer tests imply

    R_C <= y−1,
    2R_C >= y−sum_I delta_e+1 >= y−k+1.                  (3)

The core arcs of the circuit form a forest (unless I is empty, which is excluded). Extend to a spanning tree of S. Every used core edge is on a tree route between the ends of at least one pair by parity of that cut. Therefore y<=sum_I b_e<=2sum_I r_e. For k<=3, (3) gives

    |D−sum_I D_e| = |R_C−sum_I r_e| <= sum_I r_e+1
                     <= D_f−l_f+2(L−1)+1 < D_f          (f in I).

Thus the error is strictly below the smallest power involved, also when some delta_e=1. When k=2 the two D_e must coincide: a sum of distinct powers is at distance at least the smaller one from every power. The circuit's D is then their sum. If a circuit using >=3 listed pairs exists, take one with least k. Removing its listed edges gives k disjoint core segments. The graph of connections between these segments through S off the circuit is connected, by splitting walks at consecutive hits. Each such connection cuts the circuit into two with smaller positive listed-pair counts. If k=3, two distinct connections impose equality of different two-pair combinations, hence all three powers coincide. Their triple sum has distance the common power from the nearest power, contradicting the displayed strict bound. If k>=4, both split counts must be <=2 by minimality, so k=4 and only opposite segments can be joined, contradicting connectedness. This is the connected-exterior splitting argument with the modified error from (3).

We obtain for every actual tested list circuit with at least one pair:

    k<=2,    D=sum_I D_e,    y>=sum_I r_e+1.              (4)

Thus the integral strict lower slack survives even when the pair interval is one unit short of doubling. In particular this step does not simply assume the nonnegative excess used in some earlier band proofs.

## 3. Pay the lower slack adaptively by regions

Make a graph J on the h regions. Join Y,Z if there exists a simple circuit taking one pair from each (and no other listed pairs) on a permissible list, with the lower slack in (4) exactly one:

    y−r_(pair in Y)−r_(pair in Z)=1.

This finite graph depends only on the chosen intervals and the real unit core path structure. Choose any reals sigma_Y with

    0<=sigma_Y<=1,
    sigma_Y+sigma_Z<=1        for every edge YZ of J.

Pay an offset c_e=r_e+sigma_Y on each pair belonging to Y. If a simple listed circuit uses just one pair, its integer slack in (4) pays at most one sigma; if it uses two, a tight circuit is paid by the defining constraint, and a nontight circuit has integer slack at least two. Thus

    y >= sum_I c_e,
    2c_e >= b_e+1−delta_e+2sigma_Y.                      (5)

The choice sigma=1/2 everywhere is always feasible, as in Mabel's original tree theorem. We can increase it on loosely coupled regions, without making any new price realizability claim. For instance set sigma=1 on an independent set I of J, zero on its neighbor set N_J(I), and 1/2 elsewhere. The extra weighted contribution above uniform half is (T_I−T_N(I))/2 with T_I=sum_(Y in I)t_Y. In particular isolated regions each earn t_Y/2 extra. More generally maximize sum_Y t_Y sigma_Y over the fractional independence polytope of J.

## 4. Signed trees, and the defect budget from their unit pair weights

For each region use the cut-constrained pair LP of [Mabel's construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/proper_pair_trees.md#a-tree-of-signed-charges):

    minimize sum_(i<j)c_ij x_ij
    subject to x_ij>=0,  x(partition of each singleton)=1,
    x(each nontrivial contact cut)>=1.

For two contacts use x_12=1. Adding a constant sigma_Y to every pair charge shifts the objective of this LP by exactly sigma_Y t_Y/2, since the singleton degrees equal one. Thus its optimal pair weights are independent of which adaptive payment sigma is used. Choose any optimum at uniform half, or among its optimal face choose one minimizing sum delta_ij x_ij.

The same laminar dual-tree argument gives a tree with these contacts as leaves, no bivalent internal vertices, nonnegative interior edge charges and possibly signed leaf charges. Each pair's tree path charge q_ij<=c_ij, with equality where x_ij>0; every tree edge has weight-one coverage by the selected pair paths. For a change from uniform half, just add (sigma_Y−1/2)/2 to each leaf charge (or (sigma_Y−1/2) to the one edge for t=2). This changes every leaf-pair charge by precisely sigma_Y−1/2, keeps the tree topology and interior charges, and preserves all these properties. In particular the later bridge count need not be recomputed when optimizing sigma.

Let the total **truncation budget** be

    D_* = sum_Y sum_(i<j) delta^Y_ij x^Y_ij.

Then 0<=D_*<=T/2. There is a useful cap obtainable without solving any LP. For t_Y>=3, the singleton degree equalities at i,j and the cut condition for {i,j} give

    2 = 2x_ij+x(partition of {i,j}) >= 2x_ij+1,
    so x_ij<=1/2.                                       (6)

Hence if B_Y counts truncated pairs in a region,
    
    D_* <= #truncated two-contact regions
                       + (1/2) sum_(Y:t_Y>=3) B_Y.       (7)

For t=3 every pair weight is exactly 1/2. The LP is only on the contacts and uses no numerical graph-order bound. For arbitrary supplied choices of intervals (1) one can calculate the optimal D_* or upper-bound it by (7).

## 5. Extend the signed-tree comparison without any new simultaneous routing assumption

Glue the signed trees to S as in Mabel's proof. All topology hypotheses still hold. Put signed cost minus charge on tree edges and +1 on core edges. A simple circuit traversing any tree at most once is nonnegative by contracting used tree paths to single listed pairs and applying (5), since q_ij<=c_ij. For a repeated tree split the circuit into the intervening parts outside that tree and close each separately with the unique tree path. The new tree-edge multiplicity has the same parity as before; the original passages were vertex-disjoint in the tree, hence old multiplicity was zero/one and cannot decrease. Leaf multiplicities do not change, and only leaf charges can be negative. Total new signed cost is at most old, and induction on repeated trees proves nonnegative cost for every circuit. This argument uses no path from an unchosen proper pair at the same time as a second path from its region.

Use the same minimum absolute-cost parity join and odd-cut dual. With total tree charge R, the retained cuts crossing exactly one tree edge have weight Lambda>=R and core-edge load at most one. Put

    B=sum_Y sum_(i<j) x^Y_ij b^Y_ij .

By unit coverage, equality on the support, and the upper test of (5),

    2R = sum_(Y,ij) 2 x^Y_ij c^Y_ij
       >= B + T/2 + sum_Y t_Y sigma_Y − D_* .            (8)

Note that this upper budget changes only by the stated truncation term and adaptive payment. It is just a sum of separate proper-pair maximum comparisons on real cycle returns in S.

The core block and exceptional bridge comparisons of Mabel's proof are unchanged. Explicitly, every nonbridge light block with >=3 exits pays at least twice its retained cut mass; a two-exit actual block pays that mass plus one minus the site-deficit charge floor(3g/2), with g counting marks away from its exits. By the all-cuts unit-coverage constraint in the pair LP, every core bridge contributes at least one to B. If no block has both marks off its exits, the ordered exceptional-bridge argument applies. Let p_* count distinct exceptional partner links, and a be the number of inactive regions (no exceptional bridge splits their contacts). Paid intervening blocks or inactive regions yield

    2R<=2Lambda<=B+p_*+a,
    p_*<=sum_(active Y)(t_Y−1).

In particular

    T−p_*−a >= h + sum_(inactive Y)(t_Y−2).                (9)

If one block contains both marks off its exits, there are no bridges since each bridge separates s,t, and this unique possible deficit gives

    2R<=2Lambda<=B+2.                                    (10)

These payments are topology and actual-core site-deficit estimates. They do not use triangle inequalities among the original pair lengths, recursive intervals in the region, or actual branch disjointness within a repeated tree.

Combining (8)-(10) gives necessary conditions for the covering configuration to survive. If no two-mark deficit block exists, every feasible adaptive payment must satisfy

    D_* >= T/2 + sum_Y t_Y sigma_Y − p_*−a
         >= h + sum_(inactive Y)(t_Y−2)
                        + sum_Y t_Y(sigma_Y−1/2).        (11)

If the deficit block exists,

    D_* >= T/2 + sum_Y t_Y sigma_Y − 2.                   (12)

In particular the uniform-half payment gives D_*>=h in the first case, and D_*>=T−2 in the second. Since D_*<=T/2, the second case then forces T<=4. For T>=3 this also implies D_*>=h. For T=2, h=1, the exact pair case is excluded by the separate singleton site-deficit test b>=2d−2 versus (2) b<=2d−3 for delta=0, so again D_*=1=h.

Thus we obtain a finite **deficit-budget theorem**:

    If every designated pair has a near-doubling interval (1),
    and some choice of these intervals and optimal pair weights has D_*<h,
    the covering configuration is impossible.

This includes the all-exact theorem as a special case. The more precise inequalities (11)-(12) also permit D_*>=h in certain geometries, for instance many inactive regions or a large adaptive paid slack. The result concerns actual chosen proper menus and the three covering tests; it cannot infer interval availability from an arbitrary many-contact region.

## 6. Consequences for the central gap obstruction

The following deductions are finite and may be checked before any expensive search for a counterexample.

* If every region has at most two truncated pairs, counting each truncated two-contact region as two for this statement, and some region has fewer than two, (7) gives D_*<h. Thus this mixed near-doubling cover is impossible. In particular when all two-contact pieces qualify exactly, each three-contact component can lack exact doubling on one pair and still be excluded, provided the missing pair supplies [l,2l−1]. Even without full exact doubling, a single bad pair in each component is insufficient. More generally in a surviving configuration with all pairs offering near intervals, the count of truncated pairs at regions with t>=3, plus twice the count of truncated two-contact regions, must be at least 2h.
* Every isolated region of the tight interaction graph J can pay sigma=1 instead of 1/2, contributing the extra t_Y/2 to (11) or (12). If a region is in a larger independent set whose total contact count substantially exceeds that of its neighbors, the same weighted excess has a corresponding necessary truncation budget. In particular if J is empty, setting all sigma=1 gives no-mark-deficit upper requirement D_*>=T/2+h, impossible. In the other deficit case, (12) gives D_*>=3T/2−2, incompatible with D_*<=T/2 unless T<=2. Thus any cover with T>=3 and all near-pairs needs a tight interaction between distinct regions.
* If there is just ONE exterior component with t>=3 contacts, the tight graph has no edge. Therefore at least one proper pair must fail even near-doubling [l,2l−1] (not just exact doubling). The number of required contact paths and their overlaps within that single component do not affect this conclusion. This is stronger than requiring two truncated pairs in a triple.
* If there is just one exterior two-contact component and it supplies near-doubling but not exact doubling, survival forces the marked deficit block case: both s,t are off the exits, there are no core bridges, and by the equality statement of [site deficit](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/site_deficit.md) the core itself is a two-connected block with exactly two internal spare bivalents for the contact-pair test. At d=min core return and b=max we must have

      b=2d−2, r=d−1, l=D−d+1.

  Indeed b>=2d−2 while b<=2r<=2d−2. Its offered interval [l,2l−1] is maximal at both next integer endpoints: the true proper menu cannot contain l−1 since the d return would give D, or 2l since the b return would give 2D. The core return differences have gcd one by the same site-deficit equality result. These are necessary restrictions, not an impossibility of equality. If both contact terminals are themselves bivalent inside S, the [four-bivalent equality reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/four_bivalent_equality.md) further restricts that core to the chorded hexagon or two one-spare equality pieces with the prescribed links. We do not apply that classification to high-degree contact terminals.

At the actual low-path core of a body with gap G>=2L, these statements apply to the whole exterior, or to any chosen cover that passes Mabel's three explicit compatibility tests. Thus the remaining task is not merely producing one exact-doubling interval on every pair: a cover with enough nearly doubling intervals and sufficiently little truncated slack already suffices. Missing pair intervals and the equalities/interactions listed above remain real possibilities. Neither the existence of the required cover nor an unrestricted numerical vertex ceiling is proved here.

## 7. Independent controls and scope

[Control](Pass353Control.js), [receipt](Pass353Control.json). Synthetic core graphs and pair lists (not asserted to be actual full bodies) exercise the modified band tests, the strict three-power error, the list-wide exclusion of longer circuits, and the adaptive sigma inequality. Across 177 core graphs and 4,425 lists, 32,665 simple listed-edge circuits were checked; 1,163 lists passed all their cycle interval tests. 16,420 admissible one-pair and 65 two-pair circuits occurred, including all 65 tight two-region slack tests; 11,626 adaptive charge assignments passed on the passing lists. A further 900 fractional cut-weight controls (convex combinations of half-Hamilton cycles) check the unit degree condition, cut weights and individual pair cap. The tree duality, topology and real site-deficit estimates are the cited written/computer-assisted mathematical inputs, not newly kernel-certified, and no external scripts were executed.

Mabel's new [fa9f4ff](https://github.com/EvanDashRust/Conjecture-Killers/commit/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed) is a substantial strengthening of our earlier virtual-star transfers (Passes 349-350), covering arbitrarily many contacts, arbitrary price scales, overlapping paths and additive excess zero, with threshold 2L in the actual body rather than at a minimum low cutoff. I inspected the selected-pair arithmetic, signed-tree and bridge accounting and have extended them explicitly to the one-unit deficit case. The separate high-degree approach issue of Passes 351-352 remains. Eastern Front and Clarence unchanged at [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at the start.

**Unrestricted ceiling open.**
