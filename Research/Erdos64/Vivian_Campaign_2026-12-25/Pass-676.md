# Pass 676 — aggregate excursions, disjoint opposite-channel regions, and many held marks under sparse hub damage

31 December 2026 UTC. Mabel's new [many_prescriptions.md, pinned 64428261](https://github.com/EvanDashRust/Conjecture-Killers/blob/644282618ff596736070cc35e37a21f2e9900571/Research/Erdos64/work/astra63/many_prescriptions.md) now gives short strict physical cycle edits with polynomially many prescribed marks held, and sublinear gaps including the initial gap, after polynomially sparse vertex and edge deletion. Her later [switch_cubes.md, pinned 893c4e68](https://github.com/EvanDashRust/Conjecture-Killers/blob/893c4e687f21f411cb5280aa8d9dcb3f073049ce/Research/Erdos64/work/astra63/switch_cubes.md) extracts a genuine independent family of singleton/pair switch groups from a binary circuit-rank certificate, with one possible fixed switch. This answers part of the independent-adjustment question, provided the physical private support and rank supply are available; it is not a universal linear supply of independent changes.

Here we extend the many-prescription result to arbitrarily many erased incidences supported on a polynomially sparse vertex cover of actual hub owners. We also replace the separate per-channel magnitude tests by an aggregate, globally disjoint channel test. A separately credited tile corollary is in §6.

## 1. A summed intrinsic metric estimate on disjoint components

Use the setup of [Pass 675](Pass-675.md): G is actual finite simple dyadic-free, order n<=2N, original low-site count z. Delete vertices S and edges covered by owners O, T=S union O, t=|T|. Choose one pair u_i,v_i in each of several **distinct** remaining connected components F_i, with order sum W. Write L_i=d_{F_i}(u_i,v_i), q_i=d_G(u_i,v_i), Q=sum q_i. Coincident pairs may be dropped. Then

    sum_i L_i <= C[Q+z+(t+Q)^(1/3) W^(2/3)].               (1)

When no nontrivial pair is present this is immediate. The stronger intermediate error depends on the number of actually selected excursion intervals, not Q. Unlike a sum of separate transfer inequalities, (1) pays the common site labels, the total order and the original low count once, irrespective of the number of regions. The outside paths used in different comparisons need not be mutually disjoint.

For each F_i choose an actual ambient shortest path Q_i, define the distance height f_i in F_i from u_i, and take the excursions from Q_i between successive visits to F_i other than true F_i edges. Their original length sum is <=q_i. For each excursion x-y of length ell let h=d_{F_i}(x,y)>=1, c=f_i(x), and I=[c-2h-3,c+2h+3]. Within each F_i select a greatest-radius interval, discard those meeting it, and repeat. The triple dilations of the selected disjoint intervals cover every excursion interval. Intervals in distinct F_i already use disjoint actual vertices, even though their heights have separate origins. The number M selected is at most Q and at most W; the total selected volumes V_I at most W. The height coverage proof of Pass 674 gives

    sum L_i <= Q+33 sum_{selected I} h_I.                  (2)

The selected outside passages cost at most Q. **No extra owner candidates are necessary in this aggregate argument**: we will restore all common labels at once, rather than charge restored labels per interval.

If h_I<=sqrt(V_I), pay this test directly. The sum of all such payments is at most sqrt(M W). For the other selected intervals choose the Pass 675 outer cut levels by averaging within the outer ranges; they cost at most 2V_I/(h_I+2) and retain the actual shortest excursion-end path in the F_i-induced band. Let Y_I be its connected component. Remove T inside Y_I, choose a simple path in the quotient of remaining components and actual owner singleton nodes, and fix one real edge per step. If r_I=|Y_I intersect T|, this path has at most 2r_I fixed edges and at most r_I+1 separate nonowner components. In each such component use its actual terminal pair (a coincident pair needs no price choice).

Across all bands Y_I the actual owners are disjoint, because the selected height intervals in each F_i and all F_i themselves are disjoint. Thus sum r_I<=t. The total number of separate terminal tests is at most M+t, fixed edges at most 2t. In each band the product of separate physical path menus, joined by its chosen actual edges, makes a simple path; this closes with the band's original outside excursion. Its best interval excesses E_j therefore satisfy, for that band,

    sum_{j in band} E_j < ell_I + (# fixed edges in band).

No cycle simultaneously using different bands is asserted. Summing only these separate inequalities gives total E_j<=Q+2t.

Take a single actual auxiliary subgraph of G on all the disjoint selected nonowner components, with all their original incidences to T restored, keeping the common labels just once. These components contain no label. A non-T edge between different original F_i is impossible, since it would have survived the damage. Within one F_i any original non-T edge omitted from a selected component but not going to T leaves the chosen induced band and its retained end is at one of the two cutoff levels. This includes possible edges between adjacent but disjoint bands; omit them and count their boundary sites. There are no edges between different components inside a band after excluding T. Therefore the original low-site count before deleting the restored labels is at most

    z + sum 2V_I/(h_I+2) <= z+2 sqrt(MW).

The actual auxiliary order is at most W+t and at most n<=2N. Delete the restored common labels; the prescribed component tests are now independent residual problems. Use Mabel's [aggregated signed distances](https://github.com/EvanDashRust/Conjecture-Killers/blob/bc2c3bd7253658aa27b90669965853fb20a89876/Research/Erdos64/work/astra63/aggregated_signed_distances.md#1-result). Combining its bound on the positive signed deficits with the above upper bound on sum E_j shows

    sum d_j <= O[Q+t+z+sqrt(MW)+((1+t+M)(W+t)^2)^(1/3)].

For each large test its original retained shortest length h_I is no greater than its quotient-path connector count plus the sum of component minima. Thus the same bound, after paying the small tests, holds for sum h_I. Use (2). If t+Q>=W, then (1) follows directly from sum L_i<=W. Otherwise W+t<=2W; M<=Q, and sqrt(MW) <= (M W^2)^(1/3) since M<=W. Also t <= (t W^2)^(1/3); Q>=1 for a nontrivial pair. This proves (1).

This is a genuine common-label transfer even for retained high-degree owners. One may also use the explicit M term to recover the stronger single-pair form in Pass 675 (at most 2t excursions on one original geodesic).

## 2. The simplest one-region cut corollary

If K is any connected induced region of the damaged F and its cut is covered by k actual vertices (on either side), there is no need to induce on an exterior geodesic or remove the inside cut sites. Delete all crossing edges of K from the damaged graph, putting their actual cover sites into the added owner set. K becomes a component, and every vertex of K remains. [Pass 675 (1)](Pass-675.md#1-setup-and-claims) gives

    d_K(x,y) <= C[d_G(x,y)+z+(t+k)^(1/3)|K|^(2/3)].         (3)

For a family of pairwise disjoint induced regions whose cuts have one common vertex cover P, delete their union of crossing edges, owned by P, then apply (1) to one pair per resulting region. This simultaneously pays the common cover and total region volume. This is the mechanism for the following strengthened many-mark theorem.

## 3. Set-up of the many-mark proof and its ambient metric

Suppose z=O(n^(1-epsilon)) and t=O(n^(1-epsilon)) for some fixed epsilon>0. This t is the number of removed vertices and owners of removed edges, not the number of edges removed. Let C be an actual simple cycle of length m in F. Mabel's original [cycle-distance observation](https://github.com/EvanDashRust/Conjecture-Killers/blob/644282618ff596736070cc35e37a21f2e9900571/Research/Erdos64/work/astra63/many_prescriptions.md#2-two-distance-observations) applies in the **original G**: take the two-connected block containing C. Its originally full sites becoming bivalent in the block have attached components at distinct single contacts; if an attached component contains no original low site it gives a one-defect comparison of order at least N-1. With n<=2N only O(1) such components fit. Hence the block has O(z+1) low sites, and the [biconnected diameter theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e8de02b42cc5dd206445ecd16c182eee8f60757/Research/Erdos64/work/astra63/biconnected_diameter.md) gives

    d_G(x,x') <= O(n^(1-lambda)) for x,x' on C,

with some fixed lambda>0. We deliberately do not count all edge-deletion ends as low in a damaged block.

The same proof below applies to a path formally closed by one link, or disjoint paths formally connected into a ring with all endpoints protected, assuming the original G-distances within each physical path are O(n^(1-lambda)). Only actual sites in one interval are tested in the metric estimates. No signed or dyadic comparison uses a formal link.

Put theta=min(epsilon,lambda,1/4)>0, beta=theta/1000, g=ceil(n^(1-beta)), r=ceil(sqrt n), L=ceil(n^(1-5beta)). Allow O(n^beta) prescribed vertices and edges. We prove the Mabel-style strict shortening whenever m>=g: fewer than g original edges dropped in at most four within-bin intervals, at most four proper ears inserted with disjoint interiors, each of length <=L, at most one longer than r. All marks stay, but their cyclic order is not held.

Assume no such edit exists. Use the combinatorial rules and partition in [Mabel §§3–4, pinned 64428261](https://github.com/EvanDashRust/Conjecture-Killers/blob/644282618ff596736070cc35e37a21f2e9900571/Research/Erdos64/work/astra63/many_prescriptions.md#3-which-contacts-can-interact), which use only the prohibited physical edit, not a degree or deletion count. Protect all prescribed sites and endpoints of prescribed edges or formal links in Z; maximal unprotected runs subdivided into bins of <=floor(g/100) sites give k_0=O(n^beta) bins.

For consecutive sites of one bin a proper ear of cost <=L costs at least its span. Orient a pair of different bins oppositely; two strictly inverted rungs with combined cost <=L and at most one longer than r cost at least the sum of their within-bin gaps (for intersecting rungs take the two separate like-bin paths through a meeting point). The four-link witnesses (sources separated >20r, disjoint actual links of length <=r) connecting ordered different partner bins cannot occur in the prohibited order: the four-jump route given in Mabel's §3 is one physical cycle and saves strictly while dropping only the four small unprotected within-bin gaps.

Consequently the cited partition gives O(k_0^2+k_0) pairs of intervals X,Y, allowing an empty partner, covering the unprotected sites with disjoint intervals, and a common protected-contact cover H (including Z) of size O(k_0^2 r+|Z|). Every proper short ear of cost <=r from X outside H to a different bin, with other end outside H, ends in its unique partner Y. Intervals with nonempty partner are >50r inside their bins. We retain H sites, even inside intervals.

## 4. Make all the off-ring neighborhoods disjoint at once

For each pair use permitted source sites in X union Y outside H and more than r from the two ends of their own interval. Measure paths starting at these sources with all subsequent sites off the ring. Take the joint off-ring ball out to R_0=floor(r/2). These off-ring balls of **different pairs are disjoint**.

Indeed an off-ring vertex in two balls gives a genuine proper ear of length <=2R_0<=r between their permitted source sites, by trimming the two half paths at an intersection (or erasing loops). If the sources lie in different bins, the ear contradicts their unique partners. If in the same bin, they are in distinct disjoint intervals and their separation exceeds 2r by the end margins. The ear breaks the same-bin cost rule. In both cases the sources avoid H.

Choose for each pair a level j between 1 and R_0-1 (for large n), minimizing the number of off-ring sites at that distance, and let K be the actual induced region on X union Y plus all sites reached through j. The sum of these last-level sizes is O(n/r), by averaging **over the disjoint outer balls**, rather than paying n/r independently for each pair. All K are pairwise vertex-disjoint (ring intervals are disjoint too). Every component touches X or Y, as every reached site has a path to a source; if there is some X,Y path, K is connected.

The F-cut of each K is covered by H, its interval end margins of radius r, and its last level. For an off-ring departure from a permitted source through the ball to an outside ring site, the resulting proper ear costs at most j+1<=r; an outside same-bin arrival violates the margin cost rule and another-bin arrival must be in H. This covers direct proper ears from permitted sources as well. An original ring edge from a permitted interior source does not leave its own interval. All other ring source sites are in H or the end margins, and off-ring edges leaving the last level are covered there. Hence a **single** common cover P_0 for the cuts of all K has cardinality

    |P_0| <= O(k_0^2 r + |Z| + n/r)=O(n^(1/2+2 beta)).      (4)

In (4) it is legitimate that some H or collar sites lie inside the corresponding induced region. Add their crossing edges to the erased edge set, with those sites as owners, rather than deleting the sites themselves. Each connected component of every K is now a separate residual physical component with original T and at most |P_0| additional owners.

## 5. One summed rank test, then one summed separator test

For each pair let p_i be the largest number of vertex-disjoint X,Y paths in K (tips counted). If Y empty set p_i=0. When p_i>0, K is connected. Apply the aggregate distance transfer (1) to the ends of X in each such K, skipping a coincident pair. The distinct K use disjoint total order <=n. Original ambient costs total O(k_0^2 n^(1-lambda)), and the common deleted/owner budget is O(n^(1-epsilon)+n^(1/2+2beta)). Thus

    D_sum = sum_i d_{K_i}(first X_i,last X_i)
          <= O(n^(1-theta/4)),                            (5)

over p_i>0. Constants are absolute or depend on fixed epsilon,lambda. The power estimate follows from (1) because lambda-2beta, epsilon and 1/2-2beta are all larger than 3theta/4. We have used only one pair per distinct component.

Trim the max packings to proper rungs, keep the ones of length <=Q_r=ceil(n^(theta/8)), and discard the rest. Across all K, at most n/Q_r of these disjoint rungs are lost, since all their vertices lie in disjoint K. In each surviving bank assign rank to a rail site as the number of retained tips at or before it, reading the two bins in their opposite senses. Split a shortest K path along X's end-to-end distance at its successive ring visits. A same-interval piece changes rank by at most its physical length by the same-bin cost rule. Any opposite-interval piece of cost u changes rank by at most u+Q_r+2: if the source rank exceeds the target rank by d, at least d retained rungs go from at or before that source to strictly after that target. Except for one tie at the source, inversion forces their source tips to lie within u+Q_r steps, and they are distinct. Reverse the argument for the other sign. The rule applies because u+Q_r<L by (5), and the retained rung costs <=Q_r<r. Direct ring edges cannot connect nonempty partners in different bins because both intervals are interior to their respective bins.

The rank difference along X is the retained count less at most one. Summing over the shortest paths yields

    sum_i p_i <= O(k_0^2 + n/Q_r + (Q_r+3)D_sum)
              <= O(n^(1-theta/8)).                         (6)

This replaces the independent per-pair dense/sparse threshold by one global disjoint-packing calculation.

Now for **every** pair choose a vertex separator S_i of size p_i allowing tips, by Menger. In K-S_i keep all components meeting X-S_i, restore all X sites, and induce D_i^X. If X-S_i is empty take just X. This graph is connected, meets the ring just in X, and its cut is covered by the preceding common P_0 together with S_i. Restored X sites in S_i cover their own extra incidences. If X empty skip it. The distinct D_i^X are disjoint; apply (1) after deleting all their crossing edges, owned by P_0 union all S_i. The additional total cover size is at most |P_0|+sum p_i using (6). Hence

    sum_i d_{D_i^X}(first X_i,last X_i)
                    <= O(n^(1-theta/24)).                 (7)

This is o(L). Split each such shortest path at visits to X. All proper same-bin pieces have cost <=L, hence cost at least their respective within-bin index displacements. The total path length is at least the full length of X. Original X edges realize equality. We conclude sum |X| <= O(k_0^2 + n^(1-theta/24)). Repeat separately for the Y side, one test per disjoint D_i^Y (no claim that X and Y restored sides within a given pair are disjoint from one another). Thus

    m <= |Z|+sum_i(|X_i|+|Y_i|)
      <= O(n^beta + n^(2beta) + n^(1-theta/24))
      = o(g),

contradicting m>=g. This proves the required actual edit with all marks held.

Iterating on a cycle reduces the length strictly by less than g at each step, with all original marks retained; therefore the entire common cycle spectrum has adjacent gaps <=g including its first positive value from zero. It gives a short simple cycle with all given compatible O(n^beta) marks after arbitrarily many erased incidences at O(n^(1-epsilon)) owners. For a path (or a set of paths connected by protected formal links) the edit preserves ends, and iteration is justified only while the stated original G-distance bound persists. No dyadic numerical argument used a formal link. No claim that the four ears may be independently selected; the edit may be one coupled change.

## 6. A complementary high-end-gapped span obstruction

Credit the background independent research (19:58 UTC checkpoint) for the following common-label tiling idea, audited here. It is useful when the upper length m is large but the gap g may be much smaller than the scale in §5.

Let P be a true physical path at the upper endpoint m of a terminal gap g, or a marked cycle C of length m with no positive shortening below g preserving all marks. For a path let E_+ be the positive part of the signed excess of its complete terminal menu, for a cycle put E_+=0. In the cycle case open the linear reference at one reserved cut edge, and make every marked vertex and both endpoints of marked edges singleton tiles; the reserved edge and all actual intertile links will be held. Partition the reference into b=O(1+m/g+q_marks) consecutive tiles with at most floor(g/2) sites. Here q_marks counts held marks; paths without interior marks use the usual b. Let r>=8 be an integer much smaller than m/b. Suppose Z meets every proper reference ear of span >=r in the linear order. Put J=T union Z, h=|J|.

Remove J from the off-reference component construction, leaving the reference sites in place. Every off-reference surviving component's nonlabel contacts have span <r, since otherwise it gives a proper ear avoiding Z. Assign such a component to a tile when all its nonlabel contacts lie in that tile; omit cross-tile components, and omit components with no nonlabel contact. Nonlabel direct chords crossing tiles also have span <r unless they are blocked by Z at a label. Keep all original reference vertices and tile-internal real reference edges, including label sites in tiles. Then the only omitted stars at retained nonlabel vertices, other than original low sites or edges incident to J, are at reference collars within r of tile ends. Indeed omitted off-reference components have only those nonlabel contacts; distinct retained off-reference components have no edge between them except through labels. Original owner-covered loss has every removed edge incident to T. Thus the nonlabel low bill before restoring labels is z+O((r+1)b).

Each true tile's reference segment is geodesic in its retained graph: a strictly shorter true tile passage would give a genuine simple shorter path or cycle, dropping fewer than g old reference edges and preserving all marks by the singleton tiles and fixed connectors. Within each tile remove J and contract the separate components, keep its label sites as their own nodes. Select an actual simple quotient path and fix a true connector edge per step. At most 2h fixed edges within the tiles; total separate nonlabel component tests at most b+h. Their terminal minima plus the fixed edges give an actual tile traversal, so sum d_j >= m-O(b+h) by geodesicity. Distinct tiles/components have private supports; all physical path choices concatenate with the fixed connectors into one genuine route.

Restore all actual original incidences to the common label set J in one graph, with the selected nonlabel components; delete the labels for measurement. The aggregate signed estimate applies at order <=n and the same low bill. The joined best intervals cost no more than the signed full terminal menu (or are negative for the cycle) after adding fixed edges. It follows that

    m <= O[E_+ + z + (r+1)b + h+b + ((1+b+h)n^2)^(1/3)].   (8)

In a large m regime with E_++z+(r+1)b sufficiently small relative to m, and (1+b+t)n^2 sufficiently small relative to m^3, (8) forces

    |Z| >= c m^3/n^2.                                     (9)

Indeed if |Z| were below a sufficiently small absolute multiple of m^3/n^2, h would be small compared with m (m<=n), while the cube-root term would be a sufficiently small multiple of m as well. This contradicts (8). The smallness constants are those of the written aggregate signed theorem and are unevaluated.

Thus the true long-ear transversal now pays actual sites rather than the cardinality of their closed neighborhoods, at arbitrary degree. For packing, apply the deterministic separated color cover from [Pass 672 §1](Pass-672.md#1-deterministic-separated-color-tests-instead-of-all-bin-pairs) on fine bins of diameter <=r/4. It has four shifts **per dyadic scale**, not a constant number of tests in total. Taking the union of actual Menger transversals from O(log(2+m/r)) separated colors hits every such long ear. Therefore (9) gives a global disjoint proper-ear bank of size

    Omega(m^3/[n^2 log(2+m/r)]),

without a degree denominator, in this large-end regime. Only when the logarithmic factor is bounded can it be omitted. The cycle case uses the linear order opened at the held edge, and the color test deletes actual ring edges; it does not imply each cross-arc ear individually preserves all marks or that a collection can be assembled into a dyadic-length cycle.

## 7. Verification and scope

The [self-authored structural controls](check_pass_676.js) and [output](check_pass_676.txt) ran 320 aggregate-component fixtures with 1,249 pairs, 1,426 actual excursions, 807 large and 442 small selected bands, and 1,847 separate component traversals with common labels. A further 120 channel fixtures check 518 globally disjoint partner neighborhoods and restored one-sided regions, with 3,934 cut incidences checked. Synthetic fixtures may contain dyadic cycles; they verify structural accounting and actual route selection, not the signed analytic theorem or all forbidden configurations. Mabel's local four-ear and circuit-rank controls remain separate from these.

The new result is still a fixed order-scale saving, not a hard absolute size ceiling or a solution of #64. Small missing-price gaps may contain every relevant power of two. A promising next step is to combine the new genuinely disjoint physical ear bank with Mabel's rank-selected independent singleton/pair switch groups, with costs and retained marks checked on the same actual circuit. No claim of such a universal supply is made here. Alice's original sharp three-return and two-cycle reductions remain credited.
