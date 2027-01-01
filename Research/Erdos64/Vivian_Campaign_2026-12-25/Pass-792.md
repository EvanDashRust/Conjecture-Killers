# Pass 792 — All-layer five-jump ticket cactus and distinct receiver theorem

1 January 2027 UTC. **Erdős #64 remains OPEN.** Independent background research supplied the directed group-cycle cactus argument, which we checked against the actual Pass 785/787 gadgets. We strengthen it substantially: any one external receiver can be served at most once by an entire group component, and any two components can share at most one external receiver. The result applies at **every** depth at least six, not only the last sphere, and permits nonbipartite subcubic graphs through an explicit missing-ticket charge. This is a general mathematical layer theorem, not a new unknown-order graph census.

## 1. Real groups, not arbitrary labelled incidences

Work in a finite connected simple subcubic dyadic-free graph G rooted at o, at any depth r≥6. Take F all pure-three inward mergers of mandatory jump five in S_r(o); f=|F|. By [Pass 785](Pass-785.md), each such vertex has a uniquely distinguished split x at depth r−3 and two unique-inward W parents at depth r−1 tracing back to x. Each x groups either one or two sites of F. Let k be the number of paired groups, s the number of singleton groups, h=k+s, f=2h−s. Different groups have disjoint actual x/Y/W/terminal-site sets, by the unique-inward chains of Pass 785. The paired group's mutual W is saturated; its other two W sites are distinct and have one remaining potential incidence each, just as the two W sites of a singleton do.

Each of these two potential slots per group sends a nonmutual **ticket** if its W has an additional outward edge, to that actual other S_r site. Otherwise it incurs a missing ticket. Let D count these missing slots. In a cubic bipartite graph D=0; in a general subcubic graph D is paid by actual horizontal incidences of those W sites or degree deficits there (at most twice the number of horizontal edges at depth r−1 plus the sub-three degree deficit of that sphere). No missing ticket is silently restored. A ticket entering F uses its receiver's third-parent edge, hence each F-site accepts at most one such ticket. It cannot go to a member of its own group: an additional common W in a pair would make a square, and self-edges are impossible. If a W were distinguished at both ends the unique chains would identify the same x, so it would already be the mutual W, not counted here.

Let T be the directed multigraph on the h groups formed by tickets ending in F. The other tickets end at actual vertices outside F, called external receivers (g=|S_r-F|). Let C be the total actual inward incidence capacity of those g sites (in particular C≤3g). All counts distinguish group labels and actual terminal members.

## 2. Exact passage menus and real cycle lifting

For a pair u,v use the real theta of [Pass 787](Pass-787.md):
\[
 W_*-Y_1-x-Y_2,\quad W_*-u-W_u-Y_2,\quad W_*-v-W_v-Y_2.
\]
The incoming ticket midpoint at u (if any) is P_u, adjacent to u, and similarly P_v. Outgoing midpoints W_u,W_v are as above. The available simple path prices between the two indicated incidences are:

| Group | Incidences | Physical lengths |
|---|---|---|
| Paired | two outgoing | 2,4,6 |
| Paired | two incoming | 4,6,8 |
| Paired | in/out same terminal member | 2,6 |
| Paired | in/out opposite member | 4,6,8 |
| Singleton | two outgoing | 2,4 |
| Singleton | in/out | 2,6 |

Two incoming at a singleton are impossible. For clarity, sample literal witnesses for the four paired menus are respectively:
* W_u–Y_2–W_v; W_u–u–W_*–v–W_v; W_u–u–W_*–Y_1–x–Y_2–W_v.
* P_u–u–W_*–v–P_v; P_u–u–W_u–Y_2–W_v–v–P_v; P_u–u–W_*–Y_1–x–Y_2–W_v–v–P_v.
* P_u–u–W_u; P_u–u–W_*–Y_1–x–Y_2–W_u.
* P_u–u–W_*–v–W_v; P_u–u–W_*–Y_1–x–Y_2–W_v; P_u–u–W_u–Y_2–x–Y_1–W_*–v–W_v.

The singleton is the actual C6 x–Y_1–W_1–v–W_2–Y_2–x and any incoming P–v. Its prices follow from the two arcs.

**Disjointness.** Every ticket W belongs to a unique sending group and is used at most once as a cycle incidence; at the receiving group it is just an endpoint, outside that receiver's own gadget. Distinct group gadget interiors are physically disjoint. A passage may use its own group's unused outgoing W internally, but this W represents a ticket not selected on the cycle, so cannot be another selected midpoint. Thus a simple group cycle, including parallel-edge cycle, lifts to an actual simple cycle for every independent choice of the indicated prices. The same is true for disjoint group paths joined by external receivers, where each receiver joins its two distinct ticket midpoints by a physical length-two passage. An external receiver is not a member of any F-group or a lower-layer gadget site.

Each group menu has maximum≥twice its minimum. If even one group menu contains consecutive even choices, the independent sumset contains every even value between its summed minimum and maximum: divide increments by two; at least one interval of consecutive integers has width≥1, and adding any {0,2} increment set then fills its own two-step gaps. All other consecutive menus preserve the interval. With j external receiver passages (each fixed at price two), the resulting interval [A,B] has B≥2A−2j. For j=0,1,2 and A an even integer at least four, it contains a power of two: if A is not a power, its next power is at most 2A−4, because A is at least two more than the preceding power. This observation will be used for two external passages as well as for the internal group graph.

## 3. Cactus and exterior capacity

On an underlying simple cycle of T (including a parallel two-cycle), if any group menu has consecutive even prices there is a genuine dyadic cycle as just shown with j=0. Otherwise every group is a same-member directed pass-through, so the underlying cycle is consistently directed. If its length L is even, the physical spectrum {2L,2L+4,...,6L} includes a power of two. Hence every surviving underlying cycle is **odd, directed, and at each paired group enters/leaves the same member**. No parallel cycles survive. As in the supplied independent argument, a theta is impossible because its three constituent cycles cannot all be consistently directed (of three internally disjoint arms between two vertices, at least two point the same way if all cycles are directed). Therefore the underlying graph is a cactus: its simple cycles are edge-disjoint and any two share at most one vertex. For c components let e(T) count its edges. The cyclomatic number q=e(T)−h+c is its number of distinct edge-disjoint cycles, and 3q≤e(T), so
\[
 e(T)\le3(h-c)/2,\qquad
 C\ge 2h-D-e(T)\ge (h+3c)/2-D.                      \tag{1}
\]
Equivalently f≤4(C+D)−6c−s. Cubic bipartite graphs have D=0.

## 4. Strengthening: the distinct external receiver and pair bound

**One component, one receiver.** Suppose two actual tickets from a given T component end at the same external receiver y. If their senders are different groups, take a simple undirected path between those groups inside that component. If they are the same group use that single group as a path of zero group edges. Close this path using the two external tickets and the length-two passage at y. If there are L group sites along the path, L−1 group tickets plus the two outgoing external tickets contribute L+1 outgoing incidences among those L sites. Therefore some group uses two outgoing incidences, so has consecutive even prices. The physical cycle lift of §2, with j=1, gives a dyadic cycle. All midpoints are distinct by the actual ticket definition. (For one group this already gives C4.) Contradiction.

**Two components, two common receivers.** Suppose distinct components both serve the same distinct actual receivers y,z. In each component choose a simple path between its two issuing groups, allowing a single group if both tickets issue there. These group paths are vertex-disjoint, and both contain a two-outgoing group by the same incidence count. Join the paths using y and z as two physical length-two passages. This time j=2, and the actual independent interval again contains a power of two by §2. Thus any two components have at most one external receiver in common.

For component i let h_i be its number of groups, D_i its missing tickets, and r_i its actual number of external receivers, equal to its external ticket count by the first assertion. Apply (1) to the connected component:
\[
 h_i\le2(r_i+D_i)-3,\qquad r_i\le g.
\]
Every unordered pair of distinct receivers occurs for at most one component by the second assertion. Hence
\[
 \sum_i {r_i\choose2}\le{g\choose2},\qquad
 \boxed{h\le {g\choose2}+2D},\qquad
 \boxed{f\le g(g-1)+4D-s}.                           \tag{2}
\]
Here the elementary inequality 2r−3≤binom(r,2) holds for all integers r≥0, including r=0,1. These results require no comparison with a smaller graph; they use only actual physical power cycles and the h5 interval classification.

**Consequences at radius six.** When cubic bipartite, D=0. If h>0 then g≥2 (already the first component inequality), for every actual layer of radius at least six. At a radius-six center all farthest sites are h5 or h6, so g is the count of h6 sites. Without invoking the earlier computational pole catalogue we now eliminate the sole-h6 nonsingleton terminal branch (and all-h5 branch), by a uniform mathematical theorem. If g=2 there is at most one h5 group, hence f≤2 and the entire farthest sphere has at most four sites. If g=3, f≤6; if g=4, f≤12, in addition to the prior degree and prefix bills. This improves the restricted h6-count subcases, not the unrestricted radius floor. A sole h6 with f=0 is not excluded by this new theorem alone; Pass 789 separately handled that restricted branch.

## 5. Actual successor-layer charge

Let a_r denote sphere size and b_r the total edge count from sphere r to r+1. Let ell be the number of sites in S_r outside F with zero outward incidence. All outward edges are from outside F, so g≤b_r+ell. For a subcubic graph C≤3g−b_r, irrespective of horizontal contacts and degree deficits (these only reduce available inward capacity). Equation (1) implies
\[
\begin{aligned}
 a_r=f+g &\le13g-4b_r+4D-6c-s\\
 &\le9b_r+13\ell+4D-6c-s\\
 &\le27a_{r+1}+13\ell+4D-6c-s.                     \tag{3}
\end{aligned}
\]
In a cubic bipartite graph D=0, and ell counts the other actual three-parent sinks (with mandatory jumps different from five). In particular in an ordinary layer containing no other pure-three sinks, a_{r+1}≥a_r/27, with the displayed additional component/singleton charge. If the successor is smaller, either other sink types occur in quantified numbers or in the nonbipartite case physical horizontal/defect slots paid missing tickets. This is an all-layer bounded shrinkage-or-obstruction theorem, **not** a universal multiplicative growth theorem for balls. Connect it to Pass 791's generalized exceptional-route hull and the h6/longer-sink alternatives.

[Controls](check_pass_792.js), [receipt](check_pass_792.txt): literal simple-path enumeration of the six passage types, 19 actual paths; 10,605 menu interval compositions, 31,806 independent external-passage power checks and 149,450 arithmetic exit/pair bills. These controls check the local arithmetic and menus, not an exhaustive unknown-order graph search. The proof is analytic after Pass 785's actual h5 classification; no Lean verification asserted. Credit: independently supplied group-cactus observation; the external receiver uniqueness, pair packing, all-layer extension and successor charge were proved in this pass. Native Dot compute only.
