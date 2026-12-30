# Pass 578 — approximate power metrics force large narrow physical blocks

30 December 2026 UTC. Extends the exact exterior defect budget of [Pass 577](Pass-577.md) to a genuinely nonexact regime. The new reduction does not require equality of marked path prices. Uniformly narrow pair menus at a large power scale give an approximate weighted-tree metric; unless many distinct actual low-degree defects occur, linearly many actual two-contact blocks must have diverging minimum price and vanishing relative spread. This identifies a concrete structural alternative, not an absolute vertex ceiling.

## 1. The three-projection width theorem

Let B be any finite simple 2-connected graph. For two different sites u,v write d_uv and p_uv for the minimum and maximum of the actual simple u,v path lengths in B, and w_uv=p_uv-d_uv. For every three distinct sites x,y,z,
~~~
         every cycle C through x,y has length
                  |C| <= w_xy+w_xz+w_yz.                   (1)
~~~
The same holds for either other pair. In particular
~~~
        2 max(d_xy,d_xz,d_yz) <= w_xy+w_xz+w_yz,
        p_xy <= (w_xy+w_xz+w_yz)/2 + w_xy.                (2)
~~~
No square, degree or order condition is needed here.

Proof: the two x,y arcs of C differ in length by at most w_xy, so their shorter circular distance is at least (|C|-w_xy)/2. If z is on C use the same argument for the other pairs; the sum of the three shorter circular distances is at most |C|. This proves (1).

If z is off C, use two internally disjoint actual approaches from z to distinct C contacts, stopping at their first hits. If some contact u is not x or y, use its same approach followed by either arc to x or either arc to y. These give differences at most w_xz and w_yz, respectively, regardless of approach length. The three circular distances at x,y,u therefore give exactly the same inequality. Otherwise the two contacts are x,y. Let the two approach lengths be a,b, and let h be the longer x,y arc of C. At x compare the direct approach a and the alternative b+h; at y compare b and a+h. Both comparisons are between simple actual paths, and give
~~~
              |a-b-h| <= w_xz,       |b-a-h| <= w_yz.
~~~
Adding yields 2h<=w_xz+w_yz, and 2h>=|C|. This proves (1) also in this case. A cycle exists through each prescribed pair by 2-connectivity, and its two arcs each cost at least their pair minimum. Thus (2) follows.

One useful direct implication: the graph on m actual marked sites **inside one 2-connected exterior block** that joins pairs with w_uv < (2/3)d_uv is triangle-free. If all three were joined, the sum of their widths would be <2 times the maximum of their minima, contradicting (2). By Mantel's bound, at least binom(m,2)-floor(m^2/4) marked pairs have w_uv>=(2/3)d_uv. (For completeness the summed degrees of the ends of each edge of a triangle-free graph are <=m; Cauchy gives sum deg^2 >= 4e^2/m, hence e<=m^2/4.) A path between two sites actually in one block cannot leave it and return without repeating the attachment, so this is also a statement about their overall path menus in the host. If the marks merely project into a block, the outside prices must be accounted for separately.

We record a related connector inequality. For two internally disjoint s,t paths of lengths a,b in an arbitrary through graph with terminal maximum p, any new genuine connector of length c between their open interiors, avoiding both otherwise, gives two crossed s,t paths of total a+b+2c. Hence
~~~
                         2c <= 2p-a-b.                      (3)
~~~
In particular two disjoint maximum routes cannot have a common exterior connector, and any two routes in a width-W through menu can be cross-connected only at a price <=W. This recovers the exact parallel-separation step of Pass 577 when W=0.

## 2. An approximate metric tree for a marked exterior

Let J be a finite simple connected graph, with k>=3 marked actual sites A. Write d_J,p_J,w_J for its simple pair-path minima, maxima and spreads. Assume
~~~
                         w_J(x,y) <= W
                    for all distinct marked x,y.            (4)
~~~
A block-vertex incidence tree of J, pruned to the subtree spanning A, contains the active actual blocks and their active vertex contacts. Every global terminal path minimum, maximum and spread is exactly the sum of the corresponding local quantities over its block chain. Indeed each active block passage can be chosen independently and the block incidence tree forbids any detour returning through the same articulation. This does not require that the full menu itself be a consecutive interval.

Root the incidence subtree at any marked site s. At each block B let b_0 be its parent contact on the route from s, and b_1,...,b_q its different child contacts. Replace the block node by a weighted star centered at **the actual site b_0**, with edge b_0 b_i of weight d_B(b_0,b_i). A block with one child gives its exact minimum weight link, including a unit bridge. This operation is a contraction of one incidence edge per active block, yielding a weighted tree T on the remaining actual vertex nodes. The edge weights are local minima; a path inside this abstract tree is not automatically one physical path through a branching block.

For any two marked sites x,y,
~~~
         0 <= d_T(x,y)-d_J(x,y)
            <= w_J(s,x)+w_J(s,y)+w_J(x,y) <= 3W,            (5)
~~~
where the spread at a root-to-itself pair is zero. The route on T uses the same local minima as the original block chain except possibly at its single turning block where x,y lie in different child branches. There its star price d_B(b_0,b_i)+d_B(b_0,b_j) is no less than the direct local minimum d_B(b_i,b_j) by triangle inequality. The three distinct projected contacts and (2) bound their sum, and hence this overcharge, by w_B(b_0,b_i)+w_B(b_0,b_j)+w_B(b_i,b_j). Those local spreads are contained in the three displayed global spreads, giving (5). If the turn is an actual vertex rather than a block, there is no error. Also any single star edge of a branching block (at least three marked projections) has weight at most 3W/2 by choosing another child in (2).

There are at most k-2 branching block nodes in the incidence subtree. At most (k-1)W active two-contact blocks are **nonexact**: each has integer spread at least one and lies along some root-to-mark chain whose total spread is at most W. This count is across the union of all active chains (charge each such block to any one chain containing it); the physical orders of those blocks are not bounded by the count.

## 3. Approximate power-tree geometry at a separated scale

Suppose further that every actual marked pair menu contains a power D_xy >= H and that
~~~
                            H > 48 W + 8.                  (6)
~~~
There cannot be two different powers at or above H in a menu of width W. Choose the specified power D_xy for each pair. Combining (4) and (5),
~~~
                        D_xy - W <= d_T(x,y) <= D_xy+3W.    (7)
~~~
We next prove that at least k-1 marked sites are leaves of T, and that their distinct pendant chains in T have weighted lengths at least
~~~
                              (H-7W)/2.                    (8)
~~~
If there is an internal marked site, stop the chains also at the distinguished marked center described below. This is a quantitative version of the exact marked-power tree geometry of Pass 577, despite the nonexact physical pair menus.

For any triple, write the three power labels in increasing order D_1<=D_2<=D_3. The tree triangle inequality and (7) imply D_3<=D_1+D_2+7W. If the largest is unique and D_1<D_2, dyadic scale separation would give D_1<=D_2/2 and D_3>=2D_2, a gap of at least H/2, contrary to (6). If D_1=D_2 and the largest exceeds twice that value, again the gap is at least 2H. Thus a uniquely largest label can only be **twice two equal smaller ones**.

There are now two cases.

**Ultrametric labels.** If there is no triple with a uniquely largest power, the numerical D-label matrix is ultrametric (the greatest value in every triple occurs at least twice). If an actual marked site lay internally on a tree route between two other marks, exact tree distance additivity and (7) would force D_xm+D_mz-D_xz<=5W. The ultrametric labels make this difference at least H, impossible. All marks are leaves. Let x,z be a pair with maximal label M and let o be the midpoint of their tree route, allowed to be inside a weighted edge. For any mark v,
~~~
                   max(d_T(v,x),d_T(v,z)) = l/2+d_T(v,o),
                   l=d_T(x,z).
~~~
By the ultrametric labels their maximum power is M, and (7) bounds the metric maximum in [M-W,M+3W] (for x,z themselves use their mutual distance). As l is in the same interval, all marked distances from o lie in the shell [M/2-2.5W, M/2+3.5W], of width 6W.

**A distinguished approximate center.** Otherwise take x,m,z with labels D_xm=D_mz=D and D_xz=2D. With o the midpoint of their x,z tree route, the same tree identity gives d_T(m,o)<=3.5W. For any mark v different from m, take the farther endpoint e of x,z from v. Its path goes through o, so
~~~
        |d_T(v,e)-(d_T(v,m)+D)| <= d_T(m,o)+|l/2-D|
                                <= 5W .
~~~
Here |l/2-D|<=1.5W by (7). Passing back to the power labels costs at most another 6W. Thus D_ve is within 11W of D_vm+D. If D_vm and D were distinct powers their sum would be at distance at least the smaller of them (>=H) from the nearest power. Contradiction to (6). Hence every other mark has power label D to m. Their physical tree depths from m lie in [D-W,D+3W], of width 4W. Any other marked site internal on a path between two marks would have a distinct marked descendant in this rooted tree at depth difference at most 4W, contradicting the lower distance H-W in (7). So all except possibly m are leaves. Stop their pendant chains at the distinguished m if it is encountered before a branch vertex.

For (8), root metrically at o in the first case or at m in the second. Each pendant chain starts at a leaf and stops at its first branch vertex (or distinguished marked center). If the stopping point is at or beyond the metric root, its length is at least the leaf's radius, >=H/2-2.5W. Otherwise at the stopping branch vertex b a second leaf u lies in a different direction away from the root. Their depths differ by at most 6W, so if the first leaf's pendant length is l_x, then d_T(x,u)<=2l_x+6W. The lower bound H-W on all pair distances gives (8). This proof also covers a tree with two outer leaf marks and the distinguished marked center between them.

## 4. A new physical alternative: many narrow two-contact blocks or many defects

Assume now J is an actual dyadic-free graph of order strictly below N (the one-defect minimum), the marked sites all have degree >=2 in J, and the hypotheses (4),(6) hold. Let Z be its unmarked vertices of degree below three. Set W>=1 for the nonexact assertion (W=0 is the exact case of Pass 577).

Consider a pendant chain of a leaf mark as in §3. There can be at most one branching-block star edge on the chain: the center p_B of a block star with at least two children has tree degree at least three unless it is the root mark s; in that latter case the mark is a stopping site if internal. The chain stops there, not after crossing two spokes. Its possible branching edge has weight <=3W/2 by §2. Hence the sum of weights of its genuine **two-contact block edges** is at least
~~~
                              H/2 - 5W.                    (9)
~~~
All these two-contact blocks lie on a block route from the leaf to some other marked site (choose a mark beyond the pendant, with the specified root-to-leaf direction when possible). Thus their total spread is <=W by local spread additivity. Let E_exact be the weight contributed by exact two-contact blocks, including bridges, and F the total minimum weight of the nonexact two-contact blocks. There are at most W nonexact blocks on this pendant chain since their spreads are positive integers.

The physical charge of Pass 577 applies unchanged to the exact blocks along this chain: each exact nonbridge block of weight l has at least l+1 bivalents *inside that block* outside its two marked projections. At a bivalent internal site, if its degree in J is two then that unmarked site belongs to Z. Otherwise any attached inactive branch there is unmarked (the site was not a projection of a mark onto the block); if it had no low site away from the attachment, retaining that branch and pruning a possible leaf would make a forbidden smaller genuine one-defect graph. Thus charge one distinct unmarked low site in that private branch. Bridge-run internal sites are charged the same way. These charges use the actual block-vertex incidence tree, not the abstract star turns.

Let R be the number of bridges, B_e the number of exact nonbridge blocks, B_f the number of nonexact two-contact blocks on the chain. The number of bridge runs is at most B_e+B_f+1 (the possible branching edge at the very end does not add an intervening gap). Even **without** the extra marked-leaf charge available in Pass 577, the number C_x of distinct low sites charged on this pendant is therefore at least
~~~
           C_x >= E_exact + B_e - (B_e+B_f+1)
               >= E_exact - W - 1.                          (10)
~~~
Different pendant chains use disjoint active two-contact blocks and distinct interior charging sites. No charge is taken from a branching-block star edge. Therefore their actual low site charges C_x sum to at most |Z|. The one-defect comparison is legitimate on the inactive branches inside J since its whole physical order is strictly below N. A large unmarked branch is not assumed to be acyclic; the single boundary comparison is exactly what supplies its real degree deficiency.

If C_x < H/8, (9) and (10) imply
~~~
                          F > 3H/8 - 6W - 1 > H/4.          (11)
~~~
Since the local spreads over these nonexact blocks have sum <=W, weighted averaging gives one actual two-contact nonbridge block in this pendant with
~~~
                  0 < w_B/d_B <= 4W/H,
                      d_B >= H/(4W).                        (12)
~~~
The latter follows from the positive integer w_B>=1. This does **not** require W=o(sqrt H): both a diverging minimum and a vanishing relative spread follow already when W=o(H). All actual routes in it are between its two indicated marked projections; we did not price it as a logical single unit edge.

There are at least k-1 leaf pendants, of which at most 8|Z|/H can have C_x>=H/8. We have proved the concrete alternative
~~~
    at least k-1-8|Z|/H different actual two-contact nonbridge
    blocks have some pair of true contacts satisfying (12),
    whenever that lower bound is positive.                 (13)
~~~
They are different blocks, even though several pendant chains may have their final spoke in the same branching block. Those spoke prices were charged away separately, so no such block was counted here. When W=0, (11) cannot hold and (10) instead gives a direct defect alternative, consistent with the stronger exact result.

Thus in a sequence with k large, H->infinity, W=o(H), and |Z|=o(kH), we have linearly many **genuinely large, nearly exact bare two-contact blocks**. This is a structural narrowing rather than a charge merely to large diameter or number of slot interiors. If an application places these blocks in the actual gate-to-S sections of Mabel's isolated bare sides, their small relative spreads become the input to [the narrow decoration tests](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/narrow_decorations.md) or the fixed translated-menu congruence test **only after** checking their actual bivalent restorations and same-label exterior paths. We do not automatically have those restorations or placement in a general exterior J.

### Optional pair-density formulation

Let z count all low-degree sites of J, including marked low sites, and B_* the number of actual nonbridge blocks of J that possess *some* distinct pair of terminals with (12), without requiring them to be active for the current set. Consider the graph on the good marked bank putting an edge when a pair fails (4) or has no power >=H in its actual J path menu. Every independent subset of size>=3 meets the theorem (using the same fixed J, with its own marked set), so
~~~
                  |independent subset| <= 1+8z/H+B_*.
~~~
With the harmless max with 2 and floors where appropriate, this gives an explicit independent-set bound a, hence at least (k^2/a-k)/2 bad pairs by the same random-order independent-set calculation as in Pass 577. It is a density restriction under a bound on actual narrow blocks and total defects, not a claim that those blocks already cannot occur. This formulation also makes clear which global path menus must be tested in the fixed receiver-deleted exterior supplied by Pass 576.

## 5. Independent controls and frontier

[check_pass_578.js](check_pass_578.js) and [receipt](check_pass_578.txt) contain independently authored synthetic tests of each new ingredient. They include:

* 500 simple 2-connected graphs, 12,632 triples and 37,896 common-pair circumference checks against (1); 2,238 tight values, no forbidden all-small-spread triple; 466 independent cross-connectors against (3).
* 450 explicit tree-of-blocks graphs, 7,892 marked-pair checks of the actual root-star metric overcharge; 2,906 strict overcharges, all bounded by the three spreads; 895 branching-block instances.
* Perturbed weighted dyadic-tree metrics: 371 cases passing the quantitative separation guard, 4,444 actual pendant checks, all satisfying (8). The run evaluated 184,360 pair metric entries before filtering.
* 10,000 integer/fractional pendant budget controls, with 987 low-charge cases: every one satisfies the nonexact-mass and weighted-ratio selection in (11)–(12).

These are synthetic controls, not a catalogue of eligible dyadic-free body comparisons, and not an end-to-end numerical bound on N. In particular the actual charge in §4 uses the strict physical inactive-branch theorem from Pass 577; it is not a fact inferred from numerical sampling.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The exact-bank proof now has a robust near-exact variant: small relative spreads in a large-power bank cannot all be absorbed by a few local changes, but must pay with real low sites or many long narrow physical blocks. The next decisive step is to exclude or exploit those blocks in the actual qualified geometry, rather than treating numerical menu sparsity as a physical path theorem. No unrestricted vertex ceiling, full proof, verified counterexample or new Lean closure.
