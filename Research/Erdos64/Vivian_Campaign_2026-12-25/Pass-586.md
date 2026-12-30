# Pass 586 — global signed-cycle accounting and a stabilized physical packing hierarchy

30 December 2026 UTC. Builds on [Pass 585](Pass-585.md) but removes the common-receiver or narrow-pair requirement from the collective price budget. A simple cycle-space averaging lemma charges true slot maxima to actual private internal cycles on *all* nonbridge edges. A depth-stabilized maximum physical packing then controls every node of a complete ordinary derivation simultaneously. At threshold four the inactive branches, serial flank lengths, and pure unary stretches can all be bounded; this gives an independent conditional **linear physical-order-to-packing-count reduction**. The packing count itself remains unbounded in this argument. It is not an unrestricted vertex ceiling, and it is not a claim to be the first sparse-packing exclusion in this campaign.

## 1. An elementary fractional circuit budget from even subgraphs

Let Q be any finite actual logical subgraph in an ordinary derivation, with complete physically private real slots on its edges, all real simple circuits lifting with independent terminal choices. Allow parallel digons where physically legal; no fake marker is included. For each edge e let A_e be its actual price menu and define
~~~
                    E_e=max_{[a,b] subset A_e}(b-2a).
~~~
On every simple logical circuit C, take an attaining interval on each slot. Their independent sum is an interval of genuine physical simple-cycle lengths. Its minimum is at least three because the physical expansion is simple; in a parallel digon the two slots cannot both be the same unit edge. As the whole interval misses powers of two at least four, if its lower endpoint is a and upper is b it lies strictly between consecutive powers. Hence b-2a<=-3 even when a=3. We have
~~~
                        sum_{e in C} E_e <= -3.          (1)
~~~

Let Q_nb consist of the edges of Q which are not bridges, m_nb their number, and let r be the dimension of the binary cycle space of Q. Select uniformly an even edge set F from this space. Every nonbridge edge belongs to exactly half of all such sets (toggle a fixed cycle containing that edge), and no bridge ever belongs. Each nonempty F decomposes into edge-disjoint simple circuits, including legal digons. If k(F) is the number of circuits in any such decomposition, (1) gives
~~~
                         sum_{e in F} E_e <= -3 k(F).
~~~
Taking expectations uses only these elementary facts, not an asserted integral cycle double cover. If m_nb>0,
~~~
  sum_{e in Q_nb} E_e <= -6 (1-2^(-r)),
  sum_{e in Q_nb} E_e <= -3 m_nb/M_Q,                    (2)
~~~
where M_Q is any upper bound on logical circuit length in Q. For the latter inequality use k(F)>=|F|/M_Q and E|F|=m_nb/2. The distribution is over abstract even edge sets solely to average valid **separate** physical cycle inequalities; no assertion that those circuits are simultaneously vertex-disjoint is required.

There is also a useful conditional form. For a nonbridge edge f, let S_f be the class of edges having exactly the same membership indicator as f on the binary cycle space. Two distinct nonzero binary linear functionals are independent, so conditional on f being present, members of S_f have probability one and other nonbridges probability one half. The set is nonempty in every conditional sample. Thus
~~~
            sum_{e in Q_nb} E_e + sum_{e in S_f} E_e <= -6.   (3)
~~~
The class includes f; the assertion is not that a member of a logical 2-edge-cut is a separate physical cycle. This slightly sharper signed charge can be used when the relevant series class is known. Neither inequality counts a bridge without an actual real circuit witness.

### Apply the threshold theorem to all real slots at once

For every genuine full physical slot, let p_e be its true maximum, let g_e be its largest internal physical cycle length (zero if none), and set G_e=max(4,g_e+1). By Mabel's written [terminal-omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_omission.md), with the actual private slot order strictly below N and its true terminal incidences, there are absolute unevaluated c>0,C>0 with
~~~
                         E_e >= c p_e-C G_e log(2G_e).
~~~
Bare slots are included. Thus every nonempty bridgeless real subgraph gives
~~~
        c sum p_e <= C sum G_e log(2G_e)-6(1-2^(-r)).     (4)
~~~
All sums here are on the nonbridge edges, or all edges when the graph is bridgeless. The nonzero g_e values are realized by mutually vertex-disjoint actual cycles in the private open slot interiors. This is a **global collective price bill on all ordinary slots**, independent of common receiver, maximum degree, narrow path menus or a chosen tree connector. It extends the receiver tree budget of Pass 585. If every G_e is at most a fixed G, the total maximum price is O(m_nb G log(2G)); for an opened rigid atom m_nb=m<=2n by physical minimum-order 2-degeneracy.

For instance if only a few slots have long interior cycles, the right side separates into the low-cycle price allowance C Glog(2G) per slot and the actual private large-cycle mass times its logarithmic cost. This does not bound that latter mass. The weighted average is exact even for very unequal slot prices.

## 2. All large rigid atoms have many private internal long cycles, without a narrow pair

Fix an integer G>=4. In any actual opened ordinary rigid atom R of order n, delete every slot whose open physical interior has a real cycle of length >=G. Let k be the number of deleted slots. Mark their two anchors and the two original marker ports (at most 2+2k marks). The marker remains omitted, and no other real slot is changed.

Every unmarked anchor retains its original full physical star. The original completed skeleton is 3-connected, and every removed logical edge has both ends marked, so any nonempty set of unmarked sites leaving at least three others has at least three distinct exterior neighbors in the actual partial graph. All nonanchors in kept slots retain their full stars; strict physical order below N is unchanged.

For a kept slot the actual interior circumference is below G. Terminal omission gives E_e>=c p_e-C Glog(2G). Fix
~~~
              J_G=max(1,ceil(2C Glog(2G)/c)),
              delta=c/2.
~~~
Every retained slot of price >J_G satisfies the true consecutive interval condition of Mabel's written [marked-slot-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/marked_slot_loss.md). Denote its finite constant by B_G=B(J_G,delta), increased to at least four. It follows that
~~~
                          n <= B_G(3+2k).                (5)
~~~
Units and arbitrarily small ordinary slots cause no defect in this argument. Distinct removed slots supply distinct private internal long cycles, so (5) is a **receiver-independent** lower bound on the number of rich slots in every large rigid atom. For any fixed G, there are linearly many such slots if n grows. No claim that B_G is evaluated or that a varying G has uniform constant B_G is being made. This is the all-slot form of Pass 585 §6.

## 3. Stabilize a physical maximum packing through the entire hierarchy

Let X be an actual ordinary two-port body of order strictly below N, with its complete finite physical decomposition tree as in [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md). A node is an actual raw body; its children are the separate raw bodies in its ordinary slots. Rigid atoms are simple 3-connected skeletons opened at a marker; dipoles have two real alternative slots. Series lists are recorded within slots. Distinct child interiors are private and adjacent children may share an identified serial port, but nonadjacent children cannot share a port along a real through series. Every child has distinct actual poles. Every physical cycle has a unique supporting atom: either it projects to an actual simple circuit of that opened atom (parallel alternatives give a digon), or it lies in a single serial child, and we descend until it projects. This is a finite hierarchy of actual bodies, not a renaming of the same physical cycle in different projected graphs.

Take a maximum-cardinality packing of physical vertex-disjoint cycles of length at least G in X. Among those packings maximize lexicographically the number of selected cycles with support depth >=1, then >=2, and so on through the finite depth of the derivation. A cycle's depth is that of its supporting atom. This is a legitimate finite optimization, with no dependence on numerical menu choices.

**Stabilization theorem.** For any actual slot S, let nu_open(S) be the maximum number of disjoint such cycles lying entirely in its open physical vertices (avoiding the two outer contacts). In this one chosen packing, at least nu_open(S) selected cycles are contained in the closed physical support of S. The same holds for a raw body with its two poles omitted, counting the packed cycles contained in its closed support.

Proof. Let k be the number of selected cycles contained in the closed support. Any selected cycle that intersects its open interior but is not contained must traverse from one boundary pole to the other; the interior has no other external contact and a simple cycle cannot enter/leave by the same pole while also meeting the exterior. There is at most one such crossing cycle, since it must occupy both poles. Remove these k contained cycles and the possible one crossing cycle; insert a largest actual packing lying wholly in the open support. All other old cycles are disjoint from the new cycles, since they missed the open support. If nu_open>k and no crossing cycle was removed, cardinality increases. If one was removed, cardinality still increases when nu_open>k+1. In the remaining case nu_open=k+1, cardinality is unchanged but exactly one cycle with support at a strictly shallower ancestor is replaced by an additional cycle inside the support, while all other removed and inserted cycles are within this same support. At the first depth at which the ancestor cycle was excluded and the descendants counted the new packing is strictly better; all earlier depth counts are unchanged. This contradicts the lexicographic tie-break. For a slot, its contained cycles lie in its children (or their descendants) since all joins between children are serial. For a raw body its contained cycles may project at its own node; a crossing cycle supports a strict ancestor. Thus the depth distinction used in the proof always holds. Cycles that only touched a boundary pole of the support but no open site need not be removed.

In particular every internally cycle-rich slot in (5) contains a packed long cycle in its closed support in this one global packing. The same conclusion for a raw body with an internally long cycle holds, and the count form is stronger than merely hitting nonempty slots. Across different slots of an atom the contained packed cycles are distinct; two supports sharing at most their named anchors cannot contain the same genuine cycle. Across an antichain of actual raw bodies the same distinctness holds. A packed cycle can be counted at its ancestor atoms, so no unjustified sum through arbitrary nested depths is made.

Call a raw-body node **active** if its closed support contains a selected packed cycle, and inactive otherwise. If a subtree is inactive, every descendant is inactive, and no slot in that subtree is rich. Equation (5) bounds every rigid atom there by 3B_G. The written [arbitrary-degree bounded-atoms theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_bound.md) (whose finite search has not been evaluated) then gives a finite uniform physical order J_G for **an entire inactive raw-body subtree**. This deduction uses that same fixed G throughout the hierarchy. It is stronger than bounding each individual atom and does not posit a depth cap on an assembly that contains active descendants.

If a node has d_v active children, every rich slot at that node has at least one such child. Let n_v be its logical skeleton order. From (5), including the dipole case,
~~~
                       n_v <= B_G(3+2d_v).               (6)
~~~
Thus a large individual atom is supported by many actually occupied descendant slots of this one chosen packing. This is a global physical localization of long-cycle richness, without a narrow pair or a common receiver.

## 4. At threshold four, bound the serial inactive children

For the remainder of this structural reduction fix G=4. Any ordinary full two-port raw body below N has at least one actual cycle of length >=4. It is 2-connected, and cannot be a triangle because its third vertex would not be full. Any 2-connected graph of order greater than three with a triangle has either a longer cycle already or a two-fan from an outside vertex to that triangle; closing the two approaches using the longer triangle arc gives a genuine cycle of length at least four. If it has no triangle the conclusion is immediate. Dyadic avoidance merely rules out certain such lengths, not their existence.

In a serial slot e let d_e be its number of active child bodies. We claim there are at most
~~~
                           2+2d_e                         (7)
~~~
inactive children in that slot. Indeed suppose an inactive child is neither the first nor last child of the slot and is not immediately adjacent to an active child. Its closed physical support is contained in the open slot, since serial children only share successive ports and have distinct ends. This support is disjoint from every selected cycle contained in that slot: an internal such cycle lies in one child, no packed cycle is contained in the designated inactive child, and a different child can touch it only at an immediately adjacent port. The adjacent children are also inactive. Other slots or bodies outside this one can meet it internally only via a single projecting packed cycle crossing the slot. A cycle merely touching an outer anchor of the slot misses this internal-child support. Take a cycle of length >=4 in the inactive child's support. If there is no crossing packed cycle, add it. Otherwise replace that crossing packed cycle with this internal child cycle, improving the lex-depth objective. Contradiction. Thus every inactive child is a first/last child or an immediate neighbor of one of the d_e active children.

This uses G=4 essentially (each raw child contains a genuine qualifying cycle). A slot with no active child has at most two raw children, not an arbitrary serial string. Summing over slots at an active node, its number of inactive children is at most 2m_v+2d_v, where m_v is its opened logical edge count. A rigid opened skeleton is 2-degenerate: any actual logical subgraph of minimum degree at least three would restore full stars through its real slots in a smaller physical comparison. Thus m_v<=2n_v, including the parallel dipole case. Each inactive child has physical order at most (J_4) from §3.

In particular at a node with exactly one active child and no cycle supported at the node itself, (6) gives n_v<=5B_4, and (7) gives at most four inactive serial flank children in the continuing slot and at most two in each other slot. The entire physical layer outside the active child's open interior now has size bounded by an absolute constant depending only on B_4,J_4. **This is the additional finite-layer conclusion not supplied by merely knowing a bound on inactive subtree sizes.** Both zero identifications and unit leads are respected; they do not increase the possible physical order beyond the sum of the sizes of the named pieces.

## 5. A bounded-length unary stretch even with an arbitrarily large continuing body

We next show that any consecutive chain of these pure active unary nodes has universally bounded length L_* under the fixed G=4 assumptions. In this step it is not legitimate to apply the bounded-atoms theorem directly to a unary layer with an arbitrarily large continuing tail. Instead use the actual bounded caps on that layer.

Fix a bound H of at least four exceeding the physical size of each layer in §4 (and increase by a fixed factor for charged price conventions). Its noncontinuing pieces, ordinary joins, and skeleton size are bounded; every actual advance avoiding the continuing raw child's open vertices is at most H, and the actual upper and lower caps in [general pole geometry, bounded-advance positions](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md#bounded-advance-positions-on-a-clock) have lengths at most H. The cap construction uses real exterior pieces in that layer, never the huge continuing child's interior. The bounded loopless physical layer has only finitely many edges and every cap is a simple actual path, so enlarging H as needed is harmless.

One can first omit a bounded innermost segment of at most H+1 steps whose continuing child maximum charged price is <=H. The charged maximum strictly increases up the actual raw derivation even to an unselected child: that child is available on a through route with positive advance. Once its charged maximum exceeds H, a maximizing route must use it, since every route avoiding it lives entirely in the bounded layer. Thus the remaining long chain, if any, can be taken as a genuine maximizing-child chain for the cited cap and step theorem. This justifies the use of its small-difference condition.

The following supplies a separate bound independent of the remaining starting price. If a step is plain, its advance is two, and the actual opposite alternative supplies a unit or a power >=4. Such an alternative is in the bounded layer, so every such chosen cost is <=H. Within a run of consecutive plain steps the two-rung costs have exactly the physical form
~~~
                       A_i+A_j+2(j-i)
~~~
and avoid powers of two. Choose a dyadic S>max(8,H). The written [aligned counting lemma without B columns](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/mixed_aligned.md#counting-lemma) with no unserved positions bounds this run by 8S+6. Therefore a positive fraction of the steps of any arbitrarily long candidate chain would be nonplain.

For a nonplain step use the actual lower member of a pair of through advances differing by one or two, provided by [the nonplain step theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Denote the reference advance by u_i and cumulative reference cost by F_i (all advances positive integers <=H); other steps may use any actual reference. Let a_i and b_i be the real upper and lower caps of that layer from the cited geometry. The exact closing price at i<j is
~~~
                     F_j-F_i+b_i-u_i+a_j,
~~~
and all chosen intermediate small switches are independent in that very circuit. The cited identity also gives a_i+b_i-u_i even. By finiteness of the cap/advance triples and the parity of F_i, keep a fixed positive fraction of all steps as nonplain positions with common a_i,b_i,u_i and F parity. Thus the chosen F positions form a positive-density subset of an integer segment of length O_H(n_steps), and every reference closing price between chosen positions is even with a bounded additive cap term.

We use precisely the density-subdivision arithmetic from [series area, bounded mean chain](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/series_area.md#long-chains-with-bounded-mean-weight), also used for arbitrary-degree layers in [general pole price](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_price.md). For completeness, place the selected positions in a dyadic interval of length O_H(n_steps) with density >=alpha>0. Choose a fixed dyadic R>2048/alpha. Subdivide into R equal dyadic bins. If any bin has density below alpha/2, at least one has density exceeding the current density by alpha/(2R). Descend to it; this repeats at most a constant number of times (density cannot exceed one). Along an unbounded sequence we reach a parent of length Ru with u->infinity and each bin of density >=alpha/2. Choose selected positions in bins 0 and R/4-4. Their difference lies in [D-5u,D-3u] with D=Ru/4 a power of two, and more than 6u further selected positions lie strictly between by the density bound. The reference cycle is even, has its bounded cap offset, lies below D and is short of D by at most 5u+O(H). More than 6u independent intermediate one/two switches supply every even increase up to at least 6u-1 (pair unit steps), hence supply the true dyadic D. This contradiction proves a finite bound on the entire pure unary stretch.

The argument is uniform in the arbitrarily large original terminal maximum of the continuing body. The only bounds used are fixed inactive-subtree order, bounded layer order, and the **actual** cap and small-switch identities. It is not merely the o(M) height theorem applied without its whole-derivation hypothesis. These bounds give a finite L_* in terms of B_4,J_4 and the stated comparison inputs; no numerical value is evaluated here.

## 6. Linear physical order in the stabilized number of cycles

Let m be the maximum cardinality of a packing of genuine physical cycles of length >=4 in the actual ordinary raw root X. Fix the above stabilized packing through its complete hierarchy. Every active node with no active child supports an actual packed cycle. In the active tree:
* the number of nodes supporting at least one packed cycle at that atom is at most m;
* the number of branching nodes (at least two active children) is at most m-1, since all active leaves support a packed cycle;
* all other active nodes are pure unary.

Contract the pure unary stretches; the remaining at most 2m-1 special nodes have at most 2m maximal intervening or initial unary stretches. By §5 all such stretches have bounded length L_*. Hence the number A of active nodes is at most 2m(L_*+1). (The m=0 root, if allowed, would simply be one bounded inactive subtree; genuine nontrivial ordinary bodies already have a cycle >=4.)

Summing (6), and sum of active outdegrees d_v=A-1, bounds the total logical skeleton orders of active nodes by
~~~
                      sum_active n_v <= 5 B_4 A.
~~~
The number of inactive subtree roots adjacent to these nodes is at most sum_active(4n_v+2d_v) by (7). Each has physical order <=J_4 by §3. Counting all logical anchors and these entire inactive bodies overcounts identified poles but never undercounts a physical vertex; ordinary joining edges introduce no further open vertices. Therefore
~~~
                |V(X)| <= C_* m,                         (8)
~~~
where one may take for example
~~~
             C_* = 2(L_*+1)[5B_4+J_4(20B_4+2)].
~~~
All constants are finite under the specified written Mabel theorem inputs and are unevaluated. This is a conditional proportional packing bound for **any actual proper ordinary body of unrestricted logical degree**, not only the full one-defect minimum. It achieves this without placing an absolute bound on the largest active skeleton.

As a consequence at least half the packed cycles have length <=2C_* (otherwise the disjoint cycles use more than |V(X)| sites). Thus X contains Omega(|V(X)|) mutually disjoint cycles of actual lengths in [4,2C_*]; by pigeonhole at one fixed non-dyadic length along a growing subsequence. An ordinary body cannot hide unbounded order in a sparse hierarchy of enormous slots while keeping the count of genuine qualifying cycles sublinear. The same argument in the genuine-bivalent branch of H_N, applied to the real chain of raw blocks of H_N-q, gives a linear packing bound for H_N: among alternating root-block groups at least half of their summed packings can be simultaneously retained (nonconsecutive blocks meet no physical vertices), and summing their physical orders bounds N-1: the original two neighbors of the genuine defect retain degree at least two and every other site degree at least three, so an internal site of two successive bridges or an end leaf is impossible. All sites of the chain are covered by the nonbridge blocks. The separate no-defect branch has its existing embedded-loss comparison; we make no new claim about it here.

This is an independent route to a proportional packing reduction (earlier sparse maximum-number packing work of this campaign already targets that phenomenon). It does **not** bound m absolutely, nor force a single one of these bounded-length cycles to be dyadic; all are still in a hypothetical dyadic-free graph. The next step must use the linear short physical cycle bank rather than merely count it.

## 7. Independent controls and scope

[check_pass_586.js](check_pass_586.js) and [receipt](check_pass_586.txt) contain independently authored synthetic accounting tests.

* 350 finite simple graphs, 1,310 enumerated even edge subsets, 1,949 edge-marginal checks, 1,107 constituent circuit decompositions and 295 signed assignments satisfying the literal circuit cap. All average identities and signed bounds checked.
* 75 explicit hierarchical physical series/parallel graphs with unit joins or identified poles, 423 actual qualifying cycles, and 3,424 packing search states. Their exact maximum-cardinality packings with the lexicographic shallow-depth tie-break pass all 249 local open-packing containment and 75 special-node count checks, cover all 39 rich slots, and all 14 inactive serial children obey the adjacent-active/end count. 166 active nodes, including 42 pure unary nodes, were seen. These synthetic graphs are not ordinary minimum bodies and this test does not claim their arbitrary internal degree pattern satisfies the raw-body premises.
* 1,800 finite aligned-menu and 1,800 dyadic clock span controls exercise the arithmetic form; the density subdivision and physical cap proof are the written argument, not inferred from the sample.

The elementary averaging, hierarchy stabilization and inactive-child charge are independent of the harder earlier comparison proofs. The quantitative atom bounds, terminal omission, marked-slot theorem, ordinary decomposition and cap/switch hypotheses remain their named written dependencies. Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. No unrestricted finite ceiling, independently verified counterexample, full proof or new Lean closure.
