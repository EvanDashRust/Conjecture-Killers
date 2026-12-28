# Pass 336 — A geodesic nonbare forest in the first failing atom

28 December 2026 UTC. **Written structural theorem with independent exact controls.** This pass takes Mabel's latest [finite first-failure window](https://github.com/EvanDashRust/Conjecture-Killers/blob/056544bb13f2ef0d25ee8d8ef5b8cc63a09ba195/Research/Erdos64/work/astra63/finite_window.md) in a different direction. At the fixed lower threshold J=1 there are no nonbare small terms, so a singleton test suffices without a numerical universal multiplicative detour margin. More importantly, all passing outgoing nonbare slots of a first bad body form a strictly geodesic forest in its logical skeleton. Local coloring then gives a genuinely new restriction: **every 2-connected logical subgraph has a site with no nonbare incidence in that subgraph**. The contracted blocks also obey a quantitative bare-only-site budget. The fixed-data regional theorem is still a named conditional input; neither a successful singleton window nor an unrestricted ceiling has been evaluated.

## 1. The lower threshold can be exactly one

Use the one-defect order minimum N and genuine full bodies of order <N. Write X=1+L for the charged spectrum, m=max X, Y=1+X. Fix any positive rational δ, and require a slot to pass at J=1 if it is bare unit or contains an integer interval of excess u−2l≥δ times its maximum. This is the very same true-slot predicate of the regional theorem at J=1. There is no small nonbare alphabet: a full body has positive terminal length and 1+X has maximum at least three. No claim that an arbitrarily chosen δ actually passes is made.

If each singleton Y_i passes, its interval translated back into X_i has integer excess at least 1+δ(m_i+1). In any nonempty serial word with k children, z identifications (including outer contacts), the actual menu is 1−z+sum X_i. Combining the k intervals gives an interval of excess at least

    δ sum m_i +(1+δ)k−1+z
         ≥ δ(1−z+sum m_i).

Thus the word passes automatically, including every identification pattern. The bare edge is separate. This direct special case of [Mabel's singleton reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/056544bb13f2ef0d25ee8d8ef5b8cc63a09ba195/Research/Erdos64/work/astra63/singleton_test.md) needs neither a bound on a small alphabet nor a positive numerical margin γ on arbitrary full-body extrema. If there is any bad singleton, choose one of least physical order: all proper children already pass, so every actual outgoing slot passes at these same fixed J=1,δ.

Suppose a verified regional empty round at J=1,δ has returned B≥4. This gives a bound on the immediate rigid skeleton of a first bad body. We will sharpen what passing slots imply on that actual skeleton, without assuming that an arbitrary numerical menu can be realized.

## 2. Exact signed circuit inequality and a uniform count bound

Let R be the opened immediate logical simple rigid skeleton, a anchors, its virtual marker omitted. The unopened skeleton is 3-connected, so R is 2-connected. Every real slot has an actual maximum price p_e. For a nonbare slot choose a passing interval with integer excess a_e>=ceil(δ p_e)>=1. For a bare edge put a_e=−1, from the interval [1,1]. Define heavy edges F to be precisely the nonbare slots.

For every genuine simple logical circuit C, independent interval choices lift to an actual simple cycle. Its minimum physical length is at least three. If the sum of interval excesses were nonnegative, the integer interval would span a dyadic >=4. Therefore

    sum_(e in C∩F) a_e < |C\F|.                    (1)

This strict integer inequality applies to every logical subgraph, not just the entire atom or the cycles through a chosen marker. In particular F is a forest. In a parallel immediate atom, the two real alternatives form a genuine circuit. A nonbare alternative would contribute at least +1 and the other contributes at least −1, contradicting (1). Two bare alternatives duplicate an edge. Hence no first failing body can have a parallel immediate atom at this J.

A stronger accounting uses the actual children in each slot. Put m_i=max X_i and λ_i=1+ceil(δ(m_i+1)), and let z_e be its number of identifications. The combined actual interval excess of that slot plus one is at least sum_(children i in e) λ_i + z_e. One may use this actual constructed interval for a_e, or a better one. Bare edges contribute a_e+1=0. There is no charge on a virtual marker. For the entire real opened skeleton, with E edges and binary cycle rank β=E−a+1, average (1) over a uniform even edge subset. Each real edge occurs with probability one half because R is bridgeless and one may toggle a circuit containing that edge. Each nonempty even subset decomposes into real simple circuits, giving integer signed charge at most −1. Thus

    sum_(e in F)(a_e+1) <= E−2+2^(1−β).

For β>=2 the integer right hand bound is E−2 (for β=1 it is E−1). In a simple opened rigid skeleton β>=2 because the unopened skeleton has minimum degree at least three and at least four anchors. Consequently, summing over all its child occurrences (not just a maximizing path),

    δ sum_i m_i +(1+δ) k + sum_e z_e <= E−2.          (2)

Here k counts all children and bare slots contribute zero. In particular a huge child eats the same finite budget as many smaller children. The restored logical graph is 2-degenerate below N: a nonempty logical min-degree-three subgraph could be restored with all its full private slots, yielding a smaller dyadic-free min-degree-three graph. Hence E<=2a−3.

For a maximizing terminal route of l<=a−1 logical edges, its outer-charge price is p=2+l−z_route+sum_route m_i. Equations (1)–(2) give, with the convention m=p−1,

    m <= a+(2a−5)/δ <= B+(2B−5)/δ.                 (3)

If there are no child occurrences the direct m<=a bound suffices. This improves the looser 1+2(1+1/δ)B price cap at J=1 and keeps the exact per-child charge when using an actual atom. It is a numerical cap on the first failure if the regional round returns; no actual B is reported.

**Finite conditional ceiling.** Run the regional test at this pair J=1,δ. Test all actual full bodies with charged m up to ceil[B+(2B−5)/δ] for a singleton failure, or use a certified overapproximation of the price grammar with all actual children passing, as in Pass 332. The physical-order cutoff and no-witness comparison are as in Mabel's first-failure theorem. If that test succeeds no first bad singleton exists, and every word passes. At a genuine-defect minimum, the exact serial chain through q is a word of actual bodies with actual joins and the two q edges. It must pass, but cannot be a bare slot; its passing interval forces a dyadic. Thus **this branch would be excluded outright**, not merely bounded by J. In the no-defect branch delete one vertex of the actual cubic 3-connected minimum, mark its three neighbors, and apply the same bare-slot regional round to its strictly smaller physical region; N<=B (as in Mabel's first-failure argument). Hence this pair of successful tests would give the unconditional unrestricted bound m_min<=2B−1 if a counterexample exists (indeed the no-defect branch has a sharper order comparison). Neither test has been evaluated at a successful pair. The point is removing the auxiliary bottom alphabet/word step and then obtaining the new structural constraint below.

## 3. The heavy forest is a unique geodesic system

The conclusions of this section apply to any finite simple graph carrying a partition into heavy edges with positive integral weights a_e and light edges of weight −1, and satisfying (1) on every simple cycle. In the actual first body light edges are precisely bare unit slots.

Give each light edge metric weight one and each heavy edge weight a_e. The path in a heavy tree between any two of its vertices is the **unique** shortest weighted path. More strongly, every subset D of heavy edges is the unique minimum-weight edge set having the same odd-degree boundary as D. To prove the latter, take any other edge set D' with that boundary. Their symmetric difference decomposes into nonempty edge-disjoint simple cycles, so (1) gives

    |(D' triangle D)\F| >
              sum_(e in F∩(D' triangle D)) a_e.

The difference in metric weight between D' and D is the bare count plus the weight of added heavy edges minus the weight of removed heavy edges, which is strictly positive by at least twice the weight of added heavy edges. Taking D to be the unique heavy-tree path proves the claim for paths. This is not an assertion that a virtual path projects to a physical cycle without repetition; the even-subgraph argument only sums the already proven inequalities on actual simple logical circuits.

There are useful local consequences.

* No bare edge can have both ends in one heavy tree.
* A vertex outside a heavy tree has at most two bare neighbors in that tree. If there are two, their heavy-tree path has weight exactly one (a single heavy edge of excess one), because the two exterior bare links cost two and (1) is strict. Three neighbors would have to be pairwise adjacent in a tree, impossible.
* Between two different heavy trees (including singleton components) at most two bare edges occur. For any pair of bare edges between them, join their ends by the two internal tree paths, allowing either path to be empty when its ends coincide. This is a real simple logical circuit. Its heavy weight must be less than two. Hence the pair shares an endpoint and the other two endpoints are linked by one excess-one heavy edge. Three pairwise intersecting edges between two distinct components must share an endpoint, and would require three pairwise adjacent vertices in the other tree.
* If a heavy edge has weight a_e, every circuit containing it has more than a_e bare edges. In particular a heavy edge of excess at least two cannot participate in a triangle, and two heavy edges cannot coexist on a square. The girth statement concerns the logical circuit, not the exact expanded physical cycle lengths.

Thus high-price slots cannot be placed as a general weighted network. They form geodesic trees with very specific restrictions on how real bare edges can attach.

## 4. A local-coloring decomposition that applies to every first bad skeleton

Contract each heavy tree to one vertex of a loopless multigraph Q. Singleton trees correspond exactly to logical sites with no heavy incidence. Retain the identity of every bare edge. At each incidence of a quotient edge, assign its local color to be its actual old attachment vertex in the corresponding heavy tree. Local colors at the two ends of the same edge may differ.

For a simple quotient circuit, even including two parallel links, the unique paths within its successive heavy trees give one simple cycle in the original logical graph. A turn between different colors uses a nonempty heavy path of weight at least one. A same-color turn simply meets the same actual anchor and uses no heavy edges. If the quotient circuit were locally properly colored (all its turns between different colors), heavy weight would be at least its number of bare edges, contradicting (1). This works only for simple quotient circuits; a repeated component in a trail could force intersecting tree traversals.

Apply the published **local version of Yeo's theorem**, Rémi Di Guardia, Olivier Laurent, Lorenzo Tortora de Falco and Lionel Vaux Auclair, *Yeo's Theorem for Locally Colored Graphs: the Path to Sequentialization in Linear Logic*, FSCD 2025, Theorem 16 and Section 6.1, [authors' paper](https://doi.org/10.4230/LIPIcs.FSCD.2025.16). It applies to loopless multigraphs with colors on half-edges: in the absence of a locally proper simple cycle there is a splitting vertex, meaning the attachments to each connected component after removing it all share one local color.

Any splitting quotient vertex representing a nontrivial heavy tree in a 2-connected original logical graph is impossible. Pick a component after removing that quotient vertex (there is one, as the original graph cannot consist of a single heavy tree). All its attachments to the heavy tree are at one actual old anchor u by the splitting property. Deleting u from the old graph separates that nonempty exterior component from the remaining nonempty part of the tree. This contradicts 2-connectivity. Therefore **a bare-only logical vertex exists**. In particular:

> Every 2-connected subgraph of the opened skeleton has a vertex incident to no nonbare edge of that subgraph.

Indeed restrict all signed weights and repeat this proof; 2-connectivity of the restricted graph is all that is needed. This rules out every 2-connected arrangement in which actual successful nonbare slots meet every logical site. It does not claim that every site of the original graph is bare.

There is a stronger blockwise version. Q is connected and bridgeless because X=R is 2-connected: any bridge of Q would correspond to a bridge of X. In every cyclic 2-connected block of Q (including a two-parallel-edge block), a nontrivial heavy component cannot have all its block incidences at the same old anchor u. Otherwise the component of Q-T containing the rest of that block attaches to T only via u; other blocks at T lead to different components. This would again make u an actual cutvertex of X. By local Yeo inside the block, each quotient block must contain a singleton heavy component. Moreover such a singleton cannot be an articulation in Q, since its single old vertex would then be an articulation of X. Hence the singleton witnesses in different blocks are distinct:

    number of quotient cyclic blocks <= number of bare-only sites.

This is a genuine topology and attachment restriction, not an average-price estimate. It allows a further quantified game inside each block.

## 5. Cusp budget and high-price components

Within any cyclic block B_q of Q, recolor the edges at its singleton components to be pairwise distinct there only. Keep the true old local colors at all nontrivial heavy components. In the recoloring no vertex is splitting: at a singleton the at least two incidences have distinct colors, and at a nontrivial component its block colors are not all equal by the preceding argument. Since a 2-connected block has connected complement at each vertex (parallel two-vertex blocks also qualify), local Yeo now supplies a locally proper cycle in this recolored block.

On lifting it, every nontrivial heavy component visited contributes at least one heavy edge; every singleton visit contributes zero. Let l be the quotient cycle length, z the number of singleton visits, and r=l−z the number of nontrivial visits. Let t>=1 be a lower bound for every heavy edge weight in that block's lifted trees (in particular the uniform lower bound among all actual heavy edges suffices). Then

    t r < l,     equivalently   sum_(visited tree paths) a(P) − r <= z−1.      (4)

The first inequality gives, if g is the girth of the quotient block and z_B is its total number of singleton sites,

    z_B > (1−1/t)g.

In particular if every heavy edge has excess at least two, each block contains **at least two distinct bare-only logical sites**. For the actual J=1 heavy intervals, a_e>=ceil(δ p_e), hence price >1/δ on every heavy slot implies that stronger conclusion. If the recolored cycle visits any nontrivial heavy tree, each heavy edge on its chosen internal tree path has a_e<=z, by (4); when z is one all internal paths use exactly one weight-one edge (and no other positive weight), a severe structural constraint. If the total block singleton count is one or two, a cycle wholly on singleton vertices is impossible in this simple original graph, so such a witness must indeed traverse a nontrivial tree. With more singletons the recolored cycle could lie entirely on them, and that would not bound any nonbare price.

These deductions give genuinely different handles on the first-failure case with long logical route: any region lacking bare-only contacts cannot be a 2-connected subgraph with all vertices carrying nonbare incidences; large-excess heavy trees require many bare singleton contacts in each block. The number of such singleton sites is not yet bounded in terms of the actual terminal pairs or the size of the small alphabet, and the argument does not make price means uniform as δ varies. It therefore stops short of eliminating the first bad atom.

## 6. Controls and scope

[Pass336Control.js](Pass336Control.js) ([receipt](Pass336Control.json)) generates 6,000 two-connected small logical graphs with varied heavy weights. Exactly 1,878 satisfy all strict cycle-sign inequalities, including 996 with heavy edges and 648 where every heavy weight is at least two. Independent tests check 2,492 weighted unique geodesics; 58,707 vertex–tree contact cases; 88 double intercomponent links; explicit cycle enumeration in the contracted colored graphs; 1,913 cyclic blocks; recolored proper cycles (6,622 total) and each girth/cusp bound. The exact total even-space integer bound is tested for all valid graphs. Another 3,000 synthetic arithmetic words test the singleton-shift identity. These controls exercise the graph deductions, not a verification of the published local-color theorem or an enumeration of actual full minimum bodies.

Start main 60751a5; Mabel 056544b, Eastern 55ced8d, Clarence 83e9975. The proof uses the new external local-color theorem and actual slot intervals from the first-failure setup, with no use of arbitrary slot prices to assert physical full degree. It gives a new finite ceiling test at J=1 and a geodesic/local-color decomposition obstruction, not an unrestricted hard ceiling by itself. No Lean certification.

**Late collaborator update.** Mabel's [dbc18fb](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbc18fb4da5c9ccbe407be6566281bd4144f1a61/Research/Erdos64/work/astra63/realized_grammar.md) develops a fully realized grammar with least-order representatives and actual subset-menu passing replacements, plus direct closing tests for both defect branches. Unlike a numerical overapproximation, a failed closing test can output a true physical counterexample; successful coverage would also close the finite search stage. The requisite fixed-data regional bound and coverage have not been evaluated. This complements the structural restriction above. Eastern and Clarence unchanged.
