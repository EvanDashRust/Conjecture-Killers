# Pass 566 — a simultaneous density charge for isolated occupied tails

30 December 2026 UTC. A new necessary condition in the general arbitrary-degree ceiling reduction, not merely the narrow stopping matching. The key is to use the physical boundary theorem on the union of the private bare sides: their shared S labels must be counted **once**, not separately in every side. Written conditional reduction; no unrestricted ceiling or Lean closure.

## 1. New collaborator reduction

[Mabel's restart 37](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/ViseRestart37.md) makes the general occupied-tail obstruction the priority. It incorporates [Pass 564](Pass-564.md)'s quadratic relative core into [global fork routing](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/global_fork_routing.md) and [isolated occupied tails](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/isolated_occupied_tails.md). The alternatives are a last-slot-dominated arm, a linear bank of genuinely simultaneous rim forks, or (if the latter outcome fails on every subsequence) a common o(M) off-rim cut S and linearly many private isolated bare sides. The old arm's designated projection is preserved; incompatible alternative projections are not combined. In the latter case every prefinal step of the old arm is bare. Any simple gate-to-S path through its private side is bare; no two prices with difference one or two may reach the **same** s. A separate full fold of S and y for one side necessarily fails, providing a power-length opening to distinct actual boundary labels, of growing price after a negligible loss. The bare internal side is the latest target for the general ceiling.

Take this third alternative in its exact scope. For each retained record i let x_i be its start, y_i its occupied receiver on C, v_i its private gate, and E_i its nonempty connected side off C and S. The E_i are mutually disjoint, avoid all gates/stems, and their only outside neighbors in the logical opening are v_i, y_i and a nonempty subset of S. Every original star at each E_i site is accounted for. The whole stem and every E_i edge, gate incidence and S incidence is bare. Only logical edges from E_i to y_i can be nonbare slots. Marker poles are excluded from the sides. Write n_i=|E_i| and h_i for the number of distinct E_i sites incident to a **nonbare** slot to y_i. The original logical graph is simple, so at most one such logical y_i incidence is at any given E_i site. No cap on the physical slot order or price is used.

## 2. Simultaneous physical boundary bill

Use [embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/embedded_loss.md): under the stated comparison with the one-defect order N, any actual dyadic-free graph X with marked set Z and the three-neighbor boundary property (every nonempty U disjoint from Z with at least three X sites outside U has at least three distinct outside neighbors) has
```
                           |X| <= C (1+|Z|)                    (1)
```
for an absolute unevaluated C. In particular the property holds when all unmarked sites retain their full stars from a 3-connected completion. This is a written source dependency and is not an effective bound on N.

For **any subcollection** F of the isolated sides, form one physical subgraph X:
* include all E_i for i in F, their gates v_i and the actual sets S and Y (including unused labels harmlessly);
* retain every genuine bare edge of each side, including its bare edges into the gate, into S, and into y_i;
* omit all nonbare slots to y_i, retaining neither their inner vertices nor any artificial substitute edge; omit other edges at the gates and labels.

The actual vertices are distinct across open sides; S and Y are reused as themselves, not copied. This is a physical graph of order at most N, since all retained edges are original physical unit edges and retained logical sites are actual vertices in the qualified opening. In particular it is dyadic-free. Mark the gates, the sets S,Y, and the h_i nonbare-slot bases of each retained side. Every unmarked E_i site retains every logical neighbor as an actual bare neighbor in X. It lost neither a physical nonbare incidence nor a marker incidence. In the completed simple logical graph its full stars are present at these sites, so every U of unmarked sites has the required three outside neighbors whenever X has at least three other sites. This is precisely the boundary test of (1). No assertion that X itself is 3-connected or that a nonbare logical edge is a unit was used.

It follows that, uniformly for all subcollections,
```
sum_F n_i <= C(1+|S|+|Y|+|F|+sum_F h_i).                  (2)
```
The decisive feature of (2) is the **single** payment |S|+|Y|, regardless of all incidences on repeated labels. Counting |N(E_i) intersect S| per side before using (1) would discard this information. This also works if F is selected after seeing every attachment or path price.

Take C>=1 and L>=4C. Choose all sides with n_i>=L and h_i<=n_i/(2C). Inequality (2) then gives
```
sum_F n_i <= 2C(1+|S|+|Y|+|F|),
(L-2C)|F| <= 2C(1+|S|+|Y|).
```
Thus at most
```
                   4C(1+|S|+|Y|)/L                       (3)
```
such sides exist. This is a bound on actual sides, not their multiplicity at one label. It also gives a bound of 4C(1+|S|+|Y|) on their total open population. The last bound follows by using L>=4C to absorb the term 2C|F| into half the population.

## 3. Consequence for the compulsory bank

Let H=min_i w_i tend to infinity along the original occupied-arm bank. Use the original gate-prefix bound (6w_i^theta+2)^2 for a fixed theta<1/2. Choose L tending to infinity slowly, for example L=floor(H^theta), and eventually L>=4C.

If n_i<L, the logical length of the designated arm before its final edge is bounded by the gate-prefix bound plus n_i+1; its score there is at most the gate-prefix bound plus (b+1)(n_i+1), since those edges are bare. This is o(w_i), uniformly. Thus this small-side class belongs to the last-slot-dominated obstruction already isolated by Mabel. It meets the logical-length premise of no-rate switches, but still needs the geometric switch source.

For the remaining sides n_i>=L, (3) together with |S|+|Y|=o(M) removes only o(M) indices. Every remaining side has
```
                         h_i > n_i/(2C).                   (4)
```
In particular h_i tends uniformly to infinity. A large bare internal tail attached to y_i through only one (or only boundedly many) nonbare slots is **not** a surviving alternative. There must instead be a positive density, in each remaining actual side, of distinct bases of nonbare slots all ending at its own occupied vertex y_i. This density is in the entire connected E_i, not necessarily on the chosen old path. It holds without assuming that S incidences have bounded multiplicity, bounded physical slot orders, or a bound on the total number of logical vertices of the host. On a linear family of genuinely long sides the y-slot incidence count is superlinear in M.

This means the general remaining branch has more structure than a single expensive final connection at the end of an otherwise bare network. It has many ordinary physical menus at the **same actual receiver** in each private side. An application of any such menu may choose the corresponding actual base separately; the statement does not place all these bases on one terminal route.

## 4. Fold S alone: an additional alternative for these dense sides

For each retained side satisfying (4), restore every physical slot to y_i in full, keep its gate and all the E_i and S incidences, and fold **only its S contacts** into a single point z. Keep y_i as an actual, distinct vertex. Every internal slot vertex retains full degree; every E_i vertex retains full degree before any duplicate identification. The degree of y_i in this graph is at least h_i>=3 for sufficiently large H. Write d_S for the total number of S incidences (all bare).

If d_S>=3, this separate fold must fail. A duplicate after merging gives an actual power-two path of length **two** between distinct S labels, with open interior in E_i. Otherwise z has degree d_S>=3, y_i has degree at least three, and the only possible other low degree is at v_i. If v_i has degree one, prune it; its inner neighbor then has degree at least two, becoming the only possible bivalent. The graph is strictly below N by the same physical order license used in isolated_occupied_tails §5. The one-defect comparison forces a dyadic in the merged graph. If that cycle misses z or uses two incidences belonging to the same original S label, it lifts to a forbidden original physical cycle. Therefore it opens to a power-length path between two **distinct S labels**, otherwise in the expanded side and possibly through its own gate.

There is one important limitation compared with an S-to-S path entirely in the bare interior: this witness may traverse its actual y_i once internally, along two restored slots. If so it supplies two internally disjoint actual paths from distinct S labels to y_i whose prices sum to a power. It is not private across different sides sharing y_i, and the equal-power projection on S alone cannot be applied to it. If it avoids y_i, it is an entirely bare S-to-S power path, and the equal-power projection between sparse S labels applies at each fixed price. In both cases a simple physical cycle through z rather than a path from z back to itself using the same former label was used, so no coincident labels are silently split into independent vertices.

In particular a large side with only one actual S label has **at most two** incidences to that label: identifying that one label changes nothing, so the d_S>=3 comparison would contradict dyadic-freeness. More generally after the density reduction every remaining side has either at most two S incidences, or this actual S-pair power opening (bare or visiting its own y). This sharper degree split follows from §3, and would not follow merely from the existence of one possibly nonbare final slot.

## 5. Supplement: few y exits and a local cross-label switch test

This elementary additional observation applies independently before the density screen. Suppose a side has at most two logical y incidences and **no entirely bare** power path between distinct S contacts (including length two). Omit all y edges and identify its S contacts to z, keeping the bare graph on E_i, gate and S. No duplicates or dyadic cycles arise in this bare fold, by the absence of S-S powers and original dyadic-freeness. All its edges lie on simple gate-z paths by the actual edge coverage from isolated_occupied_tails §4: original paths end at one S label and avoid additional labels, so they lift to gate-z paths. Hence the graph is its terminal block chain. A nonterminal bare bivalent can occur only at a y base, at most two such sites. In any nonbridge block apply [fixed two-spare step](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/fixed_two_spare_step.md) to its two actual chain contacts, all other degrees full except at most two bivalents. The two paths differing by one or two extend through the rest of this chain. They must unfold to **different** S labels by the no-same-label-change property of the side. This is a cross-label change, not a unit switch with fixed physical endpoints. If all blocks are bridges, the graph is a terminal path; every internal vertex needs a y incidence to be full, so E_i has at most two vertices.

The same chain argument without the assumption of only two y incidences shows that if even cross-label changes are absent, every nonbridge block of the bare fold contains at least three internal bivalent y bases. In the single-S-label case no identification changes a path and the required absence follows directly. If its bare gate-to-S through maximum b tends to infinity with spread o(b), [narrow decorations](https://github.com/EvanDashRust/Conjecture-Killers/blob/6917de4c740791c5d099dc06b082a954f70d1b71/Research/Erdos64/work/astra63/narrow_decorations.md) then supplies Omega(b) different y slots of true maximum Omega(b), and separately Omega(b) slots containing private internal cycles of length Omega(b/log b): every internal bivalent of this bare through graph has the actual restoration to y, and the physical graph is dyadic-free. This last special case does not assume the absence of close price differences implies small spread.

## 6. Status and controls

Independent integer control: 3,133,728 finite parameter choices tested the sparse-label count (3) from the global inequality (2), retaining the per-side gate charge and the factor two in the density threshold. This is an arithmetic control of the charge, not a proof or independent replay of embedded_loss. The graph embedding and fold distinctions are the written contribution here.

The next useful target is the resulting dense single-receiver slot bank: exploit its private actual y-slot menus and two-incidence S escape, or show the S-pair witnesses (including those through y) have sufficient physical price alignment to close a dyadic. In particular an unconstrained sparse set S does not by itself bound the number of sides; the global density conclusion avoids that mistaken inference. Mabel 6917de4c740791c5d099dc06b082a954f70d1b71 (restart 37 and incorporated global routing/isolated tail proofs); Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged. Unrestricted Erdős #64 remains open.
