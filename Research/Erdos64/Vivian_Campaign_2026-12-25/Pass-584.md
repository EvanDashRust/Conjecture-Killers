# Pass 584 — a common separator core and a finite bill for expensive receiver branches

30 December 2026 UTC. Develops the independent small-cut observation after [Pass 582](Pass-582.md). We prove a physical contact-set projection bound, then a stronger **single common core** for an arbitrary finite cut. It simultaneously localizes all non-receiver pair witnesses while touching only linearly many open components. High receiver witnesses in the other components must either pay for actual long internal cycles or concentrate in a bounded hierarchy of blocker sites. The last assertion counts **all** expensive small-circumference receiver slots there, not just the chosen witnesses. The unrestricted ceiling remains open.

## 1. Physical contact folds and an arbitrary-cut projection bound

Use a genuine ordinary body P strictly below the one-defect minimum N, with simple 3-connected rigid skeleton R, incoming marker joining its two ports, full ordinary actual slots on all other real edges, and a logical receiver y. As in Pass 582, when the marker survives we require an actual enclosing exterior return avoiding y for the narrow exterior comparison in later sections. The present fold alone needs no such return.

Let K be a set of t>=2 skeleton sites of R-y such that R-(K union {y}) has at least two nonempty components. Delete from consideration at most two components containing marker ports in their open interiors. For another component D let S_D be its actual set of contact sites in K union {y}. This set has at least three different sites by 3-connectivity of R: deleting at most two such sites would separate D from another open component. In particular its set K_D of non-y contacts has size at least two. The marker is not used in this comparison. Every edge incident to an open site of D is real and we retain its complete slot, together with all real internal slots of D. Include actual contacts S_D and no slots joining two contacts directly. Open physical stars are all full, because the original deficient ports were excluded from open D.

Identify all sites of S_D to one comparison vertex. No loop results from a direct contact-contact edge, since all such slots were left out. If there is a parallel edge, it opens to an actual length-two path between two distinct original contacts via their common physical neighbor. Otherwise the comparison is simple, the merged site has at least three real incidences (one per distinct contact before merging), and all open sites retain full stars. It is strictly below N, being smaller than the original P. A forced dyadic must use the merged site; if it used the same old contact on both sides, or missed the merged site, it would already be an actual forbidden cycle in P. Hence it opens to a genuine power-length path between two different contacts, avoiding every other contact internally. Use one such witness for each D. Its power is at least two (no direct contact-contact slot).

For each power d, project these actual witnesses to edges on K union {y}. Distinct components have disjoint physical open interiors, even after slots are expanded. Two witnesses of the same d and same unordered pair would yield a true cycle of length 2d, impossible. Any dyadic cycle on the projected simple graph lifts to a simple physical dyadic cycle, since its distinct contacts are retained and all open supports are private. The projected graph is therefore 2-degenerate: any subgraph of minimum degree at least three is a smaller dyadic-free physical comparison of order at most t+1<=|P|<N. Its edge bound is 2(t+1)-3=2t-1. This strengthens the direct pair-count estimate of the independent small-cut argument (which gave binom(t+1,2) possible pairs per power).

Write lambda(X)=# powers of two from 2 through X, equal to max(0,floor(log2 X)) for X>=1 and zero for X<1. If Q is an upper bound for the actual witness path prices, the **entire** number m of open components satisfies
~~~
                     m <= 2 + (2t-1) lambda(Q).          (1)
~~~
This is linear in cut size, with a logarithmic price factor, independent of maximum degree and of the physical order of each component. In a setting with the written near-linear true-price cap Q=O(M log^C(2M)), it is O(t log M). The strict order test applies inside the proper body, not on an unrealized contraction of the full minimum.

## 2. A common 2-connected core touches at most 2t+1 cut components

Now suppose the physical receiver-deleted exterior of Pass 582 has a narrow actual simple x,z path menu, with distinct surviving logical sites x,z, minimum d_xz, maximum p_xz and width W. R-y is a simple 2-connected logical graph for this purpose. If the marker survives, each use of it is realized by a fixed genuine outside return, disjoint from the inside of P and avoiding y. This realizes the core approaches in the actual comparison; we do not use a fake marker edge as a path.

For an arbitrary finite K as above construct one common logical 2-connected core C_0 inside R-y containing all of K and x,z:
* Start with a simple cycle through x,z.
* While some K site is not yet included, take a two-fan from that site to the current core, with distinct contacts and first hits on the core. Join the approaches into an actual proper ear through the new site. Add it to the core. A simple cycle with successive proper ears is 2-connected, by the one-deletion test.

The contribution in open components of R-y-K is **linear** in t, not a separate price or support cost for every pair. If the first cycle has t_0 sites of K it meets at most max(1,t_0) such components. Each next ear has r>=1 formerly missing K sites in its open interior. Along that ear, passing from one open component to another requires one of those sites. It meets at most r+1 previously unvisited components. The sum of these r is t-t_0, and there are at most t-t_0 ears. Therefore
~~~
             # components touched by C_0 <= 2t+1.        (2)
~~~
Discard these components and the at most two marker-port components. This one common discard of at most 2t+3 pays for **all** boundary pairs simultaneously.

For any distinct p,q in K, take two vertex-disjoint approaches from {x,z} to {p,q} inside C_0, allowing trivial approaches for common sites. Existence follows from 2-connectivity and vertex Menger; trim at the first relevant hits. They may visit other K sites but no open vertex of any remaining component. Expand the approaches once with fixed actual slot choices, including a real outside marker return if used. Their combined actual price is some a_pq.

For every remaining D touching p,q, any physical proper p-q path through D extends along these **same fixed** approaches to an actual x,z path. The approaches and the path meet only at their appropriate ends and no marker-port component remains. Let T_pq be the pooled menu of all such proper transits over the remaining components (not including a direct p-q slot). Its nonempty entries thus satisfy
~~~
             T_pq + a_pq subset of the actual x,z menu,
             spread(T_pq) <= W.                           (3)
~~~
The offsets can depend on the pair, but the discarded core is the same. No assumption that all approaches across different pairs are mutually disjoint is required. In particular, putting P_0 equal to the maximum of all pooled proper non-y transit prices, we have P_0<=p_xz. If no retained components exist the subsequent bounds are vacuous; otherwise P_0>=2 since each remaining D has at least two distinct K contacts.

### Count the non-y witnesses without the full price cap

Return to the component fold witnesses of §1 on these remaining components. Those between K sites must lie in their respective T_pq. At any one unordered pair there is at most one power >W in a width-W menu; the difference between two distinct such powers exceeds W. Each selected pair and power can be used only once. For powers at most W, the same-price projection within K is 2-degenerate, with at most 2t-3 edges. Thus the total number of non-y component witnesses is at most
~~~
          binom(t,2) + (2t-3) lambda(W).                   (4)
~~~
This bound requires no upper cap on actual price Q. It also refines to (2t-3) times the number of distinct allowable powers if the actual combined approach prices a_pq lie in a short common interval: putting a_min=min a_pq, a_max=max a_pq, every allowable non-y power is in [d_xz-a_max, p_xz-a_min] intersected with [2,infinity). If d_xz-a_max> W+a_max-a_min, there is at most one power in that common interval, hence at most 2t-3 non-y witnesses.

For t=2, with K={p,q}, the exact local bound is simply the number of powers in the pooled p-q menu, at most 1+floor(log2(1+W/min T_pq)); in particular at most one if its minimum exceeds W. Equation (4) is for the arbitrary-cut generalization.

## 3. Bound every non-y prefix and the corresponding finite physical part

For a remaining open component D take its expanded physical non-y interior together with its real boundary K_D, with no slots directly between boundary sites. Add a **virtual clique** on K_D solely for the following size estimates. This augmented network is 2-connected. In the logical R-y, deletion of an open vertex leaves every surviving fragment of D attached to a surviving root, since otherwise R-y would be disconnected by that deletion. Deleting a root leaves every remaining interior connected to at least one other root; all other roots are joined by the virtual clique. Internal slot expansions preserve this one-deletion condition (every surviving slot fragment can reach at least one surviving contact). Thus the real roots with virtual edges supply a 2-connected completion, not an artificial through route in a dyadic cycle test.

Every cycle in this completion has length at most t P_0:
* A cycle visiting at least two roots decomposes into proper root-to-root paths through D and virtual unit edges, with at most |K_D| segments. Each proper transit is in one pooled menu and costs at most P_0.
* A cycle containing exactly one root can be approached by another root off the cycle using 2-connectivity, avoiding that cycle root and trimming at the last root and first cycle contact. Its longer arc gives a proper transit of length at least half the cycle. A cycle missing all roots admits two disjoint approaches from distinct roots; trim at last root and first cycle contact, and again use the longer arc. These are actual root-to-root transits without virtual edges: the approach interiors avoid all roots after trimming. Hence these cycles have length at most 2P_0<=tP_0.

The elementary vine estimate (Pass 581 §1) bounds every simple path in a 2-connected graph of circumference c by c^2: apply it here only as a combinatorial length inequality. Put
~~~
                              L_0 = (t P_0)^2.             (5)
~~~
In particular **every actual non-y prefix inside the retained D**, including any used in a fold witness from a K contact to a receiver-slot base, has length at most L_0. The same prefix bound applies inside subcomponents of D reached by later cuts, since such actual non-y paths lie within this original physical root completion.

There is also a uniform finite order bound for this non-y physical part when t and P_0 are bounded. Every open vertex of its network is either already full or bivalent with a real missing incidence to y. Indeed the logical R-y has minimum degree two, the real slots are retained in full, and original marker-port open components were excluded. At such an open bivalent restore its original y slot (one private real decoration to the common receiver). The only exceptions are the up to t boundary sites. The network with these restorations is a physical subgraph of P strictly below N. Apply the arbitrary-degree DFS order bound of [Pass 581 §1](Pass-581.md#1-a-finite-order-theorem-for-decorated-physical-bodies-of-bounded-path-length), now with height parameter L_0+1 and exception count t. It gives
~~~
      |V(non-y D including its roots)| <=
                     (4*2^L_0+t)^(L_0+1).                (6)
~~~
We do not infer that the order of the original y slots is bounded by (6). If they have bounded true terminal maximum, the separate finite physical slot-order theorem of that pass applies.

## 4. High receiver witnesses pay for actual long internal cycles

A legal folded witness from p in K to y through a remaining D must traverse one complete final y slot: its preceding part avoids all contacts internally and all y slots are private. If the power price is d, the last slot e has true maximum p_e>=d-L_0. In particular d>2 L_0 forces p_e>d/2. Witnesses in different retained components use different actual final slots. This is physical price accounting, not a choice of a numerical edge weight.

Let G>=4 be an integer physical cycle-length threshold. Call an actual y slot at a base of D **heavy-small-cycle** if its maximum p_e>=T_0 and no simple cycle of length >=G occurs in its open interior (i.e. after deleting its two poles), where
~~~
       T_0 = max(2, ceil( (2/c)(L_0+C G log(2G)) ) ).     (7)
~~~
Here c,C are the absolute positive constants of Mabel's written [terminal-omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_omission.md). The implication uses that theorem at the true full slot, strictly smaller than N, with its actual termini, all open stars full, and the stated internal cycle cap.

For every p in K_D choose an actual simple pre-slot approach from p to a heavy-small-cycle base inside D, avoiding other roots. Such a path exists because D is connected and touches p. Its price is <=L_0 by (5). The slot offers an actual consecutive interval of signed cost 2a-b<=C G log(2G)-c p_e. Append the fixed prefix. The resulting actual p-y arm has interval excess (upper minus twice lower) at least
~~~
                    c p_e-C G log(2G)-L_0 >= c p_e/2>0.  (8)
~~~
This works for every p in K_D, irrespective of which p originally occurred in a fold witness.

Two such heavy-small-cycle components cannot share **any** K contact. If both touched p, the two arms of (8) would be genuinely private except at p,y, and summing their intervals would give a simple dyadic cycle. As every retained D has at least two non-y contacts, at most floor(t/2) components can contain a heavy-small-cycle slot.

Set L=L_0+T_0. At most t lambda(L) y-witnesses can have price <=L, by the fixed-pair power rule. Any remaining y-witness has a final slot of price >T_0; unless it belongs to one of the at most floor(t/2) heavy-small-cycle components, its final slot contains a real cycle of length >=G in its open interior. These cycles are globally distinct and vertex-disjoint across components. If nu_G bounds the number of disjoint such cycles in the receiver-slot interiors, combine (2), (4), and this count:
~~~
       m <= 2t+3 + binom(t,2)+(2t-3)lambda(W)
                 + t lambda(L) + floor(t/2) + nu_G.      (9)
~~~
Unlike (1), this bound is independent of the maximum outer receiver price Q. It is conditional on the actual narrow pair and on an internal long-cycle packing budget, not on the circumference of a logical placeholder edge. If there are no long cycles in those interiors, set nu_G=0. In particular for t=2 there is at most ONE remaining high-price component whose final slot can avoid the required internal long cycle.

One can also choose G as a small absolute multiple of d/log(2d) (integer-rounded and eventually >=4), for each high witnessed power d large compared with L_0. The same proof gives all but floor(t/2) high witnesses internal cycles of that order; for a common lower scale use its common G. Constants remain unevaluated, as in the cited theorem.

## 5. A nested blocker argument counts every heavy-small-cycle slot

There is a stronger price-localization conclusion than (9). We count *all* heavy-small-cycle receiver slots of (7) in the retained components, not just those selected by the contact fold.

Fix one D with root set S=K_D, |S|=r>=2. Let H_D be the logical bases in D of its heavy-small-cycle slots. The skeleton is simple, so there is at most one such actual slot at each base. Work now with the actual non-y **logical** component; every path used in it has a true physical realization, and when it is a path in this original D with roots allowed its price is <=L_0 by (5). In particular the interval-arm argument (8) applies to any prefixes below.

For each p in S consider the graph on D with only that root adjoined (other roots excluded). There cannot be two paths from p to distinct sites of H_D with disjoint interiors, disjoint except at p, both inside this graph. Their actual physical expansions would be private, and appending the two original heavy slots would supply two genuine arms of positive interval excess by (8). They close a dyadic cycle, impossible. Thus, if the heavy set is nonempty, vertex Menger with source p retained gives a single **logical blocker** s_p in D meeting every p-to-H_D path in this rooted graph (a blocker may be a heavy base). The component is connected and touches p, so the zero-cut case is unnecessary.

Let S' be the set of these blockers, of size at most r. Pay for any heavy bases equal to a blocker. Each heavy base not paid lies in a component D' of D-S' that has no contact with any old root S: such a contact would produce a p-to-heavy path in D+p avoiding s_p. The only possible neighbors of D' in the full rigid opening are the new roots in S' or y. Hence D' is a genuine component behind its new non-y contact set S_{D'} subset S'; by 3-connectivity it has at least two distinct non-y contacts, as well as y when a heavy base is present. Different heavy-containing D' cannot share a new contact, by the two-positive-arms argument (their real prefixes and restored slots are private except the same root and y). Thus their root sets are pairwise disjoint subsets of S', of total size at most r.

Repeat at each of these actual nested components, with the **same original T_0,G,L_0** (not a new estimate at a smaller component). Every chosen prefix remains in the original non-y physical network of §3, so (8) still holds. At each step strictly remove at least the nonempty blocker set; all paid heavy sites are distinct logical vertices. This recursion terminates in the finite graph, not an infinite-descent assertion.

Organize the recursion by depth from the original D. Total sizes of the root sets at any level are at most r, because child root sets are disjoint subsets of the parent blockers, and every level pays at most the sizes of those sets. To bound depth, suppose a nonempty heavy-containing component exists after d strict descents. Along this nested chain the d blocker contact sets are disjoint physical logical sites, each strictly inside its predecessor's component and genuinely separating the deeper component from its original roots. Choose a heavy base v in the deepest component. In the original **root-completed** non-y graph, the 2-connected fan lemma gives two internally disjoint actual paths from v to two distinct original roots. Trim at first visits to the original root set to remove any virtual clique edge. Each approach must cross each of the d distinct separating sets before reaching an original root, and includes at least one further edge to that root. Joined at v the paths yield one actual proper original root-to-root transit of length at least 2d+2. This gives
~~~
                       2d+2 <= P_0.                      (10)
~~~
Thus there are at most floor(P_0/2) nonempty recursion levels. This argument avoids any assumption that arbitrary fixed endpoints are simultaneously linkable through nested separators.

We conclude that in this D the total number of heavy-small-cycle slots is at most r floor(P_0/2). The root sets of distinct initial heavy-small-cycle components are already pairwise disjoint by §4. Summing their root sizes gives at most t, and therefore
~~~
  # all heavy-small-cycle y slots in retained components
                        <= t floor(P_0/2).                (11)
~~~
In particular, for a two-cut the expensive-small-circumference branch is unique at each recursive level, and at most P_0 such slots occur altogether. More generally there are at most t root contacts to pay for at any level. This is not just a count of arbitrary folded menu labels: it concerns actual y slots at distinct physical logical gates.

Every other y slot with price >=T_0 contains an actual internal cycle of length >=G; these internal cycles across different slots are automatically private. Thus if nu'_G is a bound on packing of such cycles in the retained receiver-slot interiors,
~~~
           # y slots of price >=T_0
                       <= t floor(P_0/2)+nu'_G.           (12)
~~~
No common power is required on these large slots. In particular with fixed t,W,P_0,G and no long interior cycles, the non-y physical vertices have finite order by (6) and (9); all but at most t floor(P_0/2) y slots also have price bounded by (7), hence order bounded by Pass 581's private-slot theorem. Remaining physical volume may be unbounded only in those finitely many charged receiver slots. The common core's own physical order has not been bounded by this argument. This is a genuine localization of the expensive-slot escape, not the elimination of that escape.

## 6. Independent controls, dependency, and next target

[check_pass_584.js](check_pass_584.js) and [receipt](check_pass_584.txt) contain synthetic graph and arithmetic checks.

* 240 ear-grown rigid-receiver skeletons, 1,163 cut components and 820 actual common-core ears. All 820 intermediate core connectivity tests and linear component-discard estimates pass; 860 components survive the common-core discard. Across 1,148 actual boundary-pair approach tests, 1,302 proper transits and 619 pooled menus satisfy the physical shared-approach price-width bound.
* 860 rooted-completion connectivity tests, 3,908 cycle bound checks and 7,178 simple prefix checks pass. Fold controls include 1,092 actual length-two duplicate openings and 200 extra explicit real-contact fold hosts with 5,652 lifted hub cycles including 1,284 dyadic openings with distinct original contacts.
* 10,000 synthetic same-price 2-degenerate matrices check (4); 10,000 signed-threshold arithmetic checks pass.
* 260 multi-root nested heavy-ladder hosts exercise the new blocker recursion: 6,836 single-root blocker checks, 3,024 recursion nodes, 1,705 level capacity checks, 260 actual deepest fan/transit checks and 4,423 accounted heavy sites. The depth and contact-budget inequalities held.

The synthetic graphs may contain dyadic cycles and are not admissible minimum bodies. The controls exercise the structural transformations and arithmetic conclusions, not the written terminal-omission theorem. The geometry, folds, DFS and Menger steps are proved directly here; price consequences relying on terminal omission use its explicitly named written comparison result.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The new common-core and blocker bounds control the open-component multiplicity and heavy small-circumference price escape under actual separated geometry. The next step is to link a global upper bound on true separator transit P_0 or a real internal long-cycle packing cap to the maximizing comparison, or to descend into the few remaining genuine expensive slots. No unrestricted vertex ceiling, full proof, independently verified counterexample or new Lean closure.
