# Pass 295 — Linear order through both quotients; a power-sized hub in the saturated strip

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass removes a different escape from the upper-side analysis: arbitrarily large doubled-tree contractions hiding an arbitrarily large original torso behind a small simple quotient. At fixed ordinary child order h, the original number of anchors is bounded by an explicit linear function of the second quotient order and the price of a genuine exterior return. This does not assume saturation, bounded quotient degree, or individual slot-size bounds. In the saturated simple quotient, combining it with Mabel's new logical polynomial theorem forces a power-sized hub in every growing family, even with arbitrary contracted components. It is not a universal order bound.

## 1. A physical surplus budget on every circuit

Use the same actual opened simple 3-connected logical torso G=R-st, real slots, genuine one-defect minimum N and integer signed data as [Pass 292](Pass-292.md): l_e ordinary pieces and t_e paid unit joins per slot, lambda_e=t_e-l_e<=1. Child order is at most h, and each child has a consecutive pair of terminal prices and third margin at least 3. Put

    w_e = 3l_e-t_e = 2l_e-lambda_e,
    C = 3h².

A positive slot (lambda=1) has w>=-1, and a nonpositive slot has w>=2 because it must contain at least one child. The raw maximum minus twice minimum of a serial menu is at least w_e, with no assumption of consecutive full slot menus.

For a simple logical circuit, sum the menus of its whole real slots. If their total child count is at least h, seed a width-h integer interval by selecting a consecutive pair in each of h children. The selected lower and upper endpoints lose at most h² each compared with those full child extremes. Absorb all remaining children using their extremes, whose jumps are at most h. The result is a whole actual interval with surplus at least sum w_e-3h². A nonnegative surplus would give a dyadic in an actual simple physical cycle. If the total child count is less than h, sum w_e<=3(h-1)<C already. Consequently

    sum_(e in circuit) w_e < C.                             (1)

If a fixed real exterior s,t return of length rho is internally disjoint from the opened body, adjoin the marker as a logical edge of price rho and weight -rho. An actual circuit using this marker lifts to a real cycle using that return. The same inequality (1) holds for every circuit in the restored logical graph with the assigned marker weight. In particular for the genuine deleted one-defect vertex rho=2. This strengthened raw-weight bound is an all-slot version of the interval accounting; it is not the assertion that the weight of an arbitrary even edge set is the length of one cycle.

## 2. Restoring the marker in the simple quotient

Write F for the forest of nonpositive real slots; Q=G/F for the first multigraph quotient; D_V for the doubled-tree component corresponding to a vertex V of the second simple quotient Q2. Use the properties of [Pass 292](Pass-292.md):

* Q and Q2 exclude every nonempty subgraph of minimum degree at least two with at most one bivalent (property P).
* Except the separate marker components, Q2 (if nontrivial) has all degrees at least three; its two marker components have degree exactly two.
* At a Q vertex with u original anchors and j marker ends in its F-tree, degree in Q is at least u+2-j. Its contracted tree is induced. Only the marker Q vertices are bivalent, and each is a singleton original F-component.
* All doubled edges of Q form forest components, and the single edges join distinct such components. Each corresponds to one separate real positive slot.

Let d=|Q2|>1, and restore its marker as a distinguished additional edge between the marker components, calling the resulting multigraph Q2+. Allow the marker to be parallel to a real single edge; retain them separately. Denote its edge count M. Since the unmarked simple Q2 is 2-degenerate,

    M <= 2d-2.                                             (2)

**Claim: Q2+ is 2-connected in the vertex sense.** If Q2 is already 2-connected nothing is needed. Otherwise consider an end block in its block-cut tree. It cannot be a bridge with a noncut leaf endpoint, since Q2 has minimum degree two. Within this end block every vertex except its one cutvertex retains its full Q2 degree. The block has minimum degree two and by P must contain at least two bivalent vertices (in the block). Therefore at least one is a private marker vertex, not its cutvertex. Different end blocks have disjoint private sets, so there are at most two end blocks. A nontrivial block-cut tree has at least two leaves, all of them block nodes. It is therefore a path, its two end blocks containing the distinct marker vertices privately. Restoring the marker joins the ends of this block chain: deleting any cutvertex of Q2 leaves exactly two sides and the new edge connects them; deleting any noncut vertex leaves Q2 connected. Hence Q2+ has no cutvertex and at least three vertices. The statement includes intermediate bridge blocks. It does not require Q2 itself to be 2-connected.

In particular every edge of Q2+ is on a circuit. At a site V, any partition of its incident edges into two nonempty sets is crossed by some circuit: take an edge in each set and connect their other endpoints in Q2+-V, which is connected (take a trivial path if the endpoints coincide). This observation will ensure a nonzero parity functional even for a long doubled corridor.

## 3. Ordinary corridors are genuinely adjustable except at one site

Within D_V, call a Q node special if its doubled-tree degree is not two, or it carries any external single incidence, or it contains one of the actual marker anchors. For bookkeeping regard the restored marker as another external incidence, at the Q node containing its specified endpoint. A singleton D_V is special. Every leaf of a nontrivial D_V carries at least one external incidence including the marker, because a degree-one doubled-tree node without single incidence has degree two in Q and therefore is one of the original marker nodes. Thus if b_V is the degree of V in Q2+, there are at most b_V leaves, at most b_V-2 tree branch vertices, and at most b_V nodes carrying external incidences. Summing (also for singleton components), the number S of special Q nodes and number K of corridors satisfy

    S <= 3 sum_V b_V = 6M,
    K = S-d.

Here a corridor is one path between successive special nodes, with only nonspecial ordinary nodes in its open interior; a direct doubled-tree edge is allowed as a corridor with zero interior. Every such corridor separates the external incidences of its tree into two nonempty groups: otherwise one resulting side would contain no original leaf carrying an incidence or any marked site. Equivalently the tree is the minimal tree spanned by all external contacts, including the marker.

At any ordinary Q node its Q degree is four (two doubled-tree neighbors and no exterior incidence, no marker). The F component has at most two original anchors by Pass 292. If there are two, they are joined by one nonpositive rung and both original logical degrees are exactly three. Each has two positive incidences. The two left incidences either split one at each anchor, in which case the two right incidences also split, or they attach both at one anchor, in which case the right ones both attach at the other. **Whichever left slot is chosen, one can traverse the rung and then choose a right slot from the other anchor.** This uses a genuine nonpositive slot, contributing w>=2.

If an ordinary Q node has one original anchor, its two positive incidences in each direction attach there. Two such singleton ordinary nodes cannot be neighbors on the doubled path: that would be two distinct real logical edges joining the same pair of original anchors, contrary to simplicity. Also, a corridor cannot contain two singleton ordinary nodes even at positive separation. Deleting their original anchors from the original R would isolate the nonempty intervening Q corridor segment, since it has no external singles, no doubled-tree side branch, and no marker. The rest of R still contains the special ends of the corridor. This contradicts 3-vertex-connectivity of R. This argument uses the original R, not vertex-connectivity of a contracted graph.

Therefore there is at most **one** singleton ordinary node per corridor. A corridor with r ordinary nodes can be traversed by choosing one copy of each of its r+1 doubled steps, going across the rung at every two-anchor ordinary node. The choices proceed from either end without specifying the final incidence. This real logical path has raw weight at least

    2(r-1)-(r+1)=r-3.                                    (3)

For r=0 the actual positive slot costs at worst one unit of negative weight, so (3) holds there as well. At special nodes any needed connecting F-tree path has nonnegative raw weight. We will avoid needing prescribed terminal choices through these special components by using parity.

This also clarifies a local observation from the independent review of Pass 294: in a saturated Q2 triangle strip, if an internal non-marker vertex occurs in exactly two triangles and its introducing/retiring triangles are not boundary triangles, the two terminal-pair comparisons of Pass 294 §5 overlap at a single incidence. Thus all three single incidences meet the same Q node. All leaves in its doubled tree would have to carry them, so that tree is a singleton, with Q degree three; the F-component bound then makes it a single literal original anchor. If it occurs in exactly three such triangles, the two pairs cover the four singles, so its doubled component is a singleton or a path between the two paired contact nodes; every Q site in that component has degree four and at most two anchors. Formula (3) handles long width-two portions without pretending the block terminal anchors coincide. Credit to the independent observation.

## 4. A second cycle-space average, now through the real corridor routes

Select a uniformly random even edge subset E' of Q2+ (all multiedges individually distinguished). At each V, mark the nodes of D_V by the parity of the number of selected external incidences at that node. Their total parity is even. Inside the tree D_V take the unique subset of doubled-tree edges whose degree parity equals these marks. Explicitly a tree edge is chosen iff the total number of marked incidences on one side of that edge is odd. Ordinary corridor nodes carry no external incidence, so either every edge of that corridor is chosen or none is.

**Lift this even subset at the original logical level.**

* For each selected single edge use its original positive logical slot. For the marker use its distinguished original marker edge, with its genuine physical return when a cycle is realized.
* For each selected corridor choose one actual copy of each doubled step and traverse all two-anchor ordinary rungs as in §3. These choices can be independent for different corridors; a special node has not prescribed an exit copy.
* At each special Q node the number of selected incidences (external singles, marker, and selected corridor edges) is even by the D-tree parity construction. They attach at actual original sites in its F-tree. Take the F-tree parity join connecting these incidences: include a tree edge exactly when one side has odd total selected incidences. This restores even logical degree at every actual anchor. At an ordinary two-anchor node the chosen rung already does the required job, and at a singleton there is nothing to add.

The result is an **even edge subset in the original logical graph with its restored genuine marker**, not a contracted approximation to physical cycle lengths. Each selected doubled step used only one copy, each selected F edge only once. Inside an individual D_V the lifted subset is a forest: F-components are trees and the connections between them use only one copy of edges of the tree D_V. Therefore every simple circuit in an edge-disjoint decomposition of the lifted even subset contains at least two selected external edges of Q2+ (since d>1 and there are no external loops). The number of circuits is at most |E'|/2. Apply (1) to each circuit separately, with the real marker return in the sole circuit that uses it if selected.

Write k(E') for the number of selected corridors, r(E') for their total ordinary interior Q nodes and I for the marker selection indicator. Equations (1),(3) give the exact budget

    r(E')-3k(E')-|E'|-(rho-1)I <= sum_(lifted subset) w_e
                                  <= (C/2)|E'|,

and hence

    r(E') <= 3k(E')+(C/2+1)|E'|+(rho-1)I.                (4)

The first inequality pays each real single step at worst one unit and the marker its actual price rho. All special-node F-tree edges have nonnegative weight. This is not a comparison whose negative pieces are omitted.

Each single or marker edge has probability 1/2 of selection, by toggling any circuit containing it. **Each corridor also has probability 1/2 of selection.** Its partition of the exterior incidences of V has two nonempty sides. By §2 a circuit of Q2+ meets V using one edge on each side, so toggling it changes the corridor's parity. This is an involution on the uniform cycle-space sample, hence the exact marginal. No independence of different corridor indicators is needed.

Let r_total be the number of ordinary Q nodes in all corridors. Average (4), including the marker of marginal 1/2. We obtain the global estimate

    r_total <= 3K +(C/2+1)M +rho-1.

In particular c=|Q|=S+r_total obeys

    c <= 4S-3d+(C/2+1)M+rho-1
      <= (25+C/2)M-3d+rho-1
      <= (C+47)d+rho.                                    (5)

This is the promised bound independent of quotient degrees, of the sizes of the individual doubled trees, and of saturation. The minor d=1 case was already treated by the exact ladder argument of Pass 292 (also one could average over its lone distinguished marker loop and use a one-circuit bill instead).

From Pass 292 a=|V(R)|<=2c-2. Thus

    a <= (6h²+94)d+2rho.                                 (6)

Combining with Pass 286's global linear physical volume |X|<=C0 a gives at the actual root rho=2

    |H_min| <= C0[(6h²+94)d+4]+1.                         (7)

A small second quotient can no longer hide an arbitrarily large opened rigid body at fixed h. The original unweighted vertex count, not just a maximum route or average child count, is controlled. In an interior torso a long actual return can pay for a larger contraction; (6) explicitly retains this term. This structural estimate uses the actual original 3-connectivity and the fixed child margins; it does not replace them with 3-connectivity of Q2.

## 5. Consequence in the full saturated strip with arbitrary contractions

If Q2 is saturated it is a triangle strip by [Pass 293](Pass-293.md). Let Delta denote its greatest degree, D the logical s,t distance in the **original opened R**, and b the greatest physical s,t path price. Give each quotient vertex its triangle introduction index (the first three sites share index 1). Every vertex occurs in a contiguous list of triangles; each subsequent triangle containing it introduces one more neighbor. Consequently the introduction index difference of the ends of every quotient edge is at most Delta. The two end marker components have introduction indices 1 and d-2. Any original logical path projects to a quotient walk (including possibly repeated sites), so

    D >= (d-3)/Delta.

Equation (7) bounds b by the total physical order. At fixed h,A and root rho=2 there is therefore a constant K_h, explicit from C0 and (6), for which

    a <= K_h Delta D,       b <= K_h Delta D.             (8)

In particular the entire saturated branch, with arbitrary contractions and any bounded Delta, has bounded b/D. This would contradict Mabel's [logical saturation theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/75d5a849d9f67e4fe4a742a94b730ad6064f8a14/Research/Erdos64/work/astra63/logical_saturation.md) on any growing such family. The fixed true-slot constants are available from the earlier h-bound: set T=3h²+1, J0=hT+1. A slot with p>J0 has l>=T and a true interval of excess at least l>=p/(h+1), by Pass 285. The original opened R loses only its two marker incidences. Both original and physical lengths in (8) are in the required distinct units.

There is a stronger conclusion using Mabel's subsequent [logical polynomial interval theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd7f4de8e7aad1758f031ca18044f4772fb/Research/Erdos64/work/astra63/logical_polynomial_interval.md). With the fixed damage exponent and gamma=min(10^(-8),epsilon/100)>0, for growing D if b<=D^(1+gamma) the theorem gives an actual interval with surplus/D tending to infinity, closing against the genuine two-edge return. Thus such a family must eventually have b>D^(1+gamma). By (8),

    Delta > D^gamma/K_h.

Substituting D < (K_h Delta)^(1/gamma) in the first inequality of (8), or handling bounded D directly in that inequality, yields in any growing family

    Delta = Omega_h( a^(gamma/(1+gamma)) ).

By Pass 286 the physical order is comparable to a, so the same positive power lower bound applies there. This is a **power-sized quotient hub**, not just unbounded degree. It requires the principal written asymptotic hypotheses, with growing comparison slack. It is not an evaluated numerical threshold at a particular finite actual N. The proof leaves a clear remaining escape in this branch: large hub degree in Q2 (and the general nonsaturated case). The newly bounded contraction factor cannot by itself rule out that hub.

## 6. New principal developments and verification scope

Mabel's head first advanced to [048d3dd](https://github.com/EvanDashRust/Conjecture-Killers/commit/048d3dd7f4de8e7aad1758f031ca18044f4772fb), the polynomial logical interval result used above, including a fixed power saving on individual nonbridge slot prices under growing circuit-price and damage bounds. The more recent [f02d1e9](https://github.com/EvanDashRust/Conjecture-Killers/commit/f02d1e95db5b54674128083d358506517ec00349) provides the [successive-power sweep](https://github.com/EvanDashRust/Conjecture-Killers/blob/f02d1e95db5b54674128083d358506517ec00349/Research/Erdos64/work/astra63/dyadic_sweep.md), a finite midpoint/radius test that tolerates unordered return contacts. Under growing fixed-slot hypotheses it bounds the **total** price of a sufficiently short logical path on a circuit, not merely each of its slots. The [arbitrary-return theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f02d1e95db5b54674128083d358506517ec00349/Research/Erdos64/work/astra63/logical_arbitrary_return.md) obtains a fixed power saving on logical terminal distance relative to the growing physical circuit-maximum bound with a genuine return of arbitrary length, and a smaller total maximum on a shortest logical route. It does not bound the full terminal maximum by that smaller threshold or resolve exact high-price gaps. Those written asymptotic results are substantial advances toward the upper vise; no universal ceiling, finite numerical threshold, or independently reconstructed entire proof is claimed.

Independent [controls](Pass295Control.js) and [receipt](Pass295Control.log) checked 58,080 permitted ordinary corridors through six interior nodes in both entry choices (116,160 routes), rejected 74,277 duplicate-edge configurations and verified the separating pair in 4,900 multiple-singleton configurations. All 1,441 labeled trees through six sites passed 85,787 attachment hull tests. All 1,596 legal small simple quotients through six sites with exactly two bivalents passed restoration and the even-set marginal tests (15,006 edge marginals, 71,904 incidence partition marginals); two explicit diamond-block cut chains including a bridge were also tested. These are combinatorial controls for the ingredients, not a Lean verification or dyadic counterexample census. No collaborator script was executed. Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

The next work is to exploit the forced polynomial hub in the saturated strip (in a long fan, most internal degree-three rim sites are now literal original anchors), or more generally force a numerical order ceiling from the simple quotient's structure. The contraction factor bound (6) is already finite and explicit at fixed h, including for nonsaturated quotients. The unrestricted problem remains open.
