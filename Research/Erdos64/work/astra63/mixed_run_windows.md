# Many paired parity runs inside one reflected price window

31 December 2026 UTC. Written argument using [fixed terminal runs](terminal_runs.md), [marked slot loss](marked_slot_loss.md), [ordinary two tracks](ordinary_two_tracks.md), [the two-track circumference proof](two_track_circumference.md), [linear omission](linear_omission.md) and [shadow prices](shadow_prices.md). It supplies the reflected price sets needed in [costly row reflection](costly_row_reflection.md). No bound on physical order in terms of maximum price is imposed.

## 1. A pair of nearby runs

Fix a positive integer m. Call t a start for a price menu A if it contains two step-two runs, each of m steps, one of each parity, with the smaller first price t and the larger first price at most \(t+B_m\). The constant \(B_m\) below is fixed in terms of m. A translate of the whole menu preserves this property and translates every such t. We do not specify which parity has the earlier start.

All graphs are actual ordinary objects strictly below the one-defect order N. Every raw of sufficiently large maximum has a start. To see the bounded separation in this assertion, first choose \(J_0\) so a raw of maximum at least \(J_0\) has both runs, with no bound on their separation, by [terminal runs](terminal_runs.md). Descend to an arbitrary deepest raw of maximum at least \(J_0\). Every raw directly in its slots has maximum below \(J_0\). If any one slot contains \(2m+1\) or more such terms, fix the unit pair in each of \(2m+1\) terms and fix all other costs. These give an interval of width \(2m+1\), hence both runs with starts a unit apart. Every slot in an opening is usable on a terminal route. If no such slot exists, all slot maxima are bounded in terms of m by the unit-join count. The dipole case is immediate. At a rigid opening the logical order is bounded by [marked slot loss](marked_slot_loss.md) at that fixed cutoff with only the two marker ends damaged, so the whole raw maximum is bounded in terms of m. Use the initially guaranteed two runs there. This gives a finite \(B_m\) in all cases. Lift the chosen runs through the ancestors by fixing the rest of each containing passage. The same proof with the first chain split shows every whole slot of maximum at least some fixed \(J_m\) has a start.

## 2. A lower bound on movement at any large slot of a large rigid opening

Consider an actual ordinary derivation below N, with its own maximum marker-free logical circumference L tending to infinity. A family with common L also works. At a rigid opening choose the incoming marker e and any nonbare slot g. Write V for the totals of two disjoint tracks in the physical expansion with e and g deleted, joining their pairs of ends in either pairing. Use a trivial track at a common end. Thus V is precisely the menu of added costs **outside the whole g slot** on terminal routes through g. Put \(t=\max V\). We claim that when a logical circuit in this opening has at least \(\delta L\) edges, for fixed \(\delta>0\), then
\[
                            t\ge c_\delta L                       \tag{1}
\]
eventually. There is no assumption that the circuit uses g or that a maximizing terminal path uses g.

Let R be the completed rigid skeleton. The graph \(R-\{e,g\}\) is connected and has at most one bridge h. Indeed every bridge there forms a three-edge cut with e and g in R, and two such cuts would give a cut of size two by symmetric difference. If e,g share a vertex, that vertex is an original trivalent marker end and the third edge is such a bridge.

Remove this h also when present, retaining the ends of every removed slot. Let F be the graph obtained by fully expanding the remaining slots. Each component has at most six possible sites of degree below three. Its circumference is at most \(7t\), and \(|V|\gtrsim t\).

* If there is no bridge, the two marks are disjoint. All other slots are individually compatible with the two marks by the [three-edge test](two_track_circumference.md#the-three-edge-use). Apply the [physical circumference bound](two_track_circumference.md#physical-consequence) and [ordinary two-track count](ordinary_two_tracks.md#1-statement) when g is nonbare. Only this case is needed below. For a bare g the same linkage measurements and proof concern the expansion outside g, and (1) itself only needs circumference.
* If there is a bridge, deleting the three cut edges leaves two shores. Each is a singleton or 2-connected with three distinct contacts. This is the [actual cut-shore calculation](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Whole slot expansion preserves 2-connectivity of a nonsingleton shore. The movement consists of one independent e-to-g turn in each shore, with zero on a singleton. Indeed a simple circuit through e and g cannot use the third cut edge h. Every pair of these turns works. Each expanded shore thus has circumference at most twice its turn maximum by disjoint approaches to a cycle. Its maximum is at most a constant times the number of actual turn prices plus a constant by [linear terminal counting](linear_terminal_unbounded.md), since at most three sites are low. This proves the required estimates by independent addition.

Take the long marker-free logical circuit. If it misses g, it cannot use h, and its lift in F gives (1) directly. If it uses g, it also uses h whenever h exists, by the cut. On removing g and possibly h from the circuit there is one remainder path in the connected case, or one path in **each of two separate components** in the bridge case, allowing a zero path. The maxima of the corresponding full terminal menus in F sum to at least \(\delta L-2\). By [linear omission](linear_omission.md#1-statement) the sum of their best interval excesses is at least
\[
                          c(\delta L-2)-C(t+1).
\]
A zero path contributes zero. Each of the omitted whole slots g,h admits a true interval of excess at least \(-o(L)\) by [the signed slot estimate](shadow_prices.md#1-results-and-scope), **even if the current raw is the unenclosed root of this derivation**. Add all these intervals. In the connected case any simple path of the specified pair in F closes with g. In the disconnected case the two paths lie in different shores and are joined by the actual cut slots. They give one true simple cycle, also at a singleton shore. There is no two-edge accident: R is simple and the opened circuit has different edges. Thus the interval cannot have positive excess. This proves (1). In particular there is no charge for the physical maxima of the removed slots and no unverified transfer of a minimum between two different derivations.

## 3. A linear number of starts on the logical circumference scale

Let Y be an ordinary raw with maximum opened logical circumference L in its own derivation. Then for growing L,
\[
               |\{t:t\text{ is a start for }A(Y)\}|
                                        \ \ge c_m L .             \tag{2}
\]
Take a rigid opening attaining L. Some nonbare g there has maximum at least \(J_m\), or the same fixed-cutoff application of marked slot loss would bound its order. Fix the two runs in g from Section 1. Their **common translation by any one movement cost in V** gives two runs on the parent at the same bounded separation. Distinct movement costs give distinct earlier starts. Section 2 therefore supplies the claimed number at this opening. One fixed translation of the entire menu up the remaining ancestry gives (2).

For clarity, the last argument about \(|V|\) is used only for a nonbare slot g. The integer in (2) counts locations, not independent runs on one physical path. Even in a family of raw bodies with different maxima and no upper volume bound, this gives a linear count on the individual logical circumference scales.

## 4. Excluding the entire linear-depth mixed hierarchy

Assume the full mixed unary/binary tree of [the terminal shadow](plain_terminal_shadow.md#1-reduction) occurs, of height \(h=\lfloor bM\rfloor\) with fixed \(b>0\), bounded noncontinuing cap price J, and proper last-layer raws of through maximum at least \(bM\). Here M is the common scale of the **original** derivation. Use all actual binary forks. The earlier results give the following two inputs.

* On a ray chosen as in [costly row reflection §1](costly_row_reflection.md#1-whole-menus-in-a-common-frame), at depth h with node Y, for every \(a\in A(Y)\) at most \(l=O(\log M)\) binary indices \(h-r\), \(1\le r\le h\), have
\[
                    a+y+4r\text{ dyadic for some }y\in A(Y).     \tag{3}
\]
Indeed count forced directions for the one global price \(2h+a\). Whenever the reflected price is carried by the chosen child, the opposite child cannot carry that global price. The dyadic and y may vary. On **every** ray an interval of k consecutive indices contains at least \((k-8S_0-6)/14\) binary indices, for one fixed dyadic \(S_0>J,\ S_0\ge8\), by [aligned service](costly_row_reflection.md#2-a-uniform-logarithmic-bound-on-an-interval-reflected-into-the-tree).
* Write \(p=\max A(Y)\), \(L\) for the maximum marker-free logical circumference in the individual derivation of Y. Then
\[
       bM\le p\le C M\log^C(2M),\qquad
       L\ge M/(C\log^C(2M)).
\]
The upper bound is for a proper occurrence in the original derivation. The lower bound on L is [the internal-cycle calculation](exponential_plain_pressure.md#3-what-is-under-the-last-layer), valid for any actual last-layer node, independently of whether the ray was selected by expensive branch preference. In detail the opposite branch of its immediate parent with the two leads supplies an exterior of cost \(o(M)\), so linear omission forces a cycle of length \(\gtrsim M\) in Y. [Near-linear pricing](nearly_linear_prices.md) on Y's own derivation gives the lower bound on L. Also every point of \([0,p]\) lies within \(o(M)\) of an actual Y price by [the original mesh theorem](circumference_mesh.md#3-descent-and-scope), used in the original derivation where Y is proper.

Fix an integer \(m>1000(S_0+1)\). Section 3 on Y's **own** derivation gives \(\gtrsim_m M/\log^C(2M)\) distinct starts for paired runs. Partition \([0,p]\) into intervals of length \(h/10\), including a possible shorter last interval. The number of such windows is at most polylogarithmic. For some u, the window \([u,u+h/10]\) contains
\[
                         s\gg\log M
\]
different earlier starts, in fact \(\gtrsim_{m,b} M/\log^{C'}(2M)\). For each of them both runs, including their entire fixed lengths and separation, lie inside \([u,u+h/5]\) for large M.

Take the least dyadic D at least \(u+h\). Thus \(h\le D-u\le p+2h\). Choose **one** price a in Y within \(o(M)\) of \(\max(0,D-u-2h)\) using the mesh. Then \(h-o(h)\le D-u-a\le2h+o(h)\). In each of the s pairs use the run with the parity of a. If its first price is w, each integer r with
\[
                       4r\in[D-a-w-2m,\ D-a-w]                  \tag{4}
\]
is in \([1,h]\) and supplies a y in (3). There are at least \(\lfloor m/2\rfloor\) consecutive such integers. Each particular w can serve at most \(B_m+1\) different earlier starts. At a fixed r in (4) there are at most \(2m+1\) possible w. Consequently the union of these intervals of integers has order at least \(s/((B_m+1)(2m+1))\). Every connected component of the union has at least \(\lfloor m/2\rfloor\) integers, so the binary index bound pays a fixed positive fraction of the union. This contradicts (3) for the **same exact a**, because m and its constants are fixed before M grows. No assumption on the parity of the nearest mesh point was needed.

It follows that the mixed hierarchy is impossible. In particular [the terminal shadow reduction](plain_terminal_shadow.md) implies the following for every fixed H. At prices \(o(M)\), every proper raw of maximum at least \(cM\), fixed \(c>0\), contains a full coset of the subgroup generated by two modulo H. For odd H it contains all residues. The setting of [fixed expansion in a common derivation](weighted_linear_closure.md#5-a-stronger-consequence-inside-a-common-ordinary-derivation) is therefore excluded by [the two-position closing argument](exponential_plain_pressure.md#4-fixed-expansion), with no polynomial or subexponential order assumption. The order comparison remains strictly below N. The assertion does not handle an isolated finite minimum or a modulus tending to infinity.

A weaker but independent check of the needed lower bound in Section 4 is \(L\gtrsim\sqrt M/\log^C(2M)\). In the 2-connected Y the [vine bound](vine_triples.md) gives \(p\le {\rm circ}(Y)^2\), and its own actual cycles cost \(O(L\log^C(2L))\). This lower bound also supplies far more than logarithmically many paired starts after the division into price windows.

[Finite controls](check_mixed_run_windows.py) and [receipt](check_mixed_run_windows.txt) check all labeled simple 3-connected skeletons through order six with fixed trivalent marker ends, all possible second marks, the two linkage cases, the simple closing sections, and 229,600 reflected paired runs. They do not certify the asymptotics, the upstream results or their physical comparison assumptions.
