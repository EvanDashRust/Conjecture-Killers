# Pass 787 — Eliminate the sole jump-six terminal merger when the last sphere is nonsingleton

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 785](Pass-785.md) proved that the globally least cubic bipartite radius-six counterexample must have a root-free three-parent jump-six site in the terminal sphere. We now use the physical six-cycle pairs from its other terminal mergers to rule out **exactly one such site if there is any other terminal site**. The proof uses existing finite three-pole and two-defect screens as specified below, plus a small exact orientation and literal-cycle test. It leaves the genuinely singleton terminal sphere case open. No unrestricted radius-floor claim follows.

## 1. Sharpen the terminal ticket budget

Keep the actual terminal quotient K of Pass 785, on the ecc-six sphere of a globally least full minimum-degree-three counterexample that is cubic and bipartite. Each K-edge represents a distinct physical length-two path via a unique-inward parent at sphere five. Thus K is simple, subcubic and dyadic-free. Every terminal vertex is either a three-parent jump-five merger (F_5) or a root-free jump-six merger (F_6), with \(f=|F_5|\le2|S_3|\le24\). The jump-five classification gives two distinguished W parents of each such site, and a third parent that is unique-inward (single third branch) or has two inward parents (double third branch). Its K-degree is respectively three or two.

Each F_5 site sends the two directed tickets along its distinguished K-edges. The only mutual tickets are the shared W in each group of two F_5 sites with common split x. Such pairs form a matching. Let d count matched pairs, \(s=f-2d\) count single split groups, and b count double third branches. The nonmutual ticket count is \(f+s\). Tickets whose receiver is in F_5 can enter only through its single third-parent edge, giving capacity \(f-b\). **Use the actual K-degree of each F_6 site**, not the coarser bound of three. Thus
\[
           s+b\ \le\ \sum_{g\in F_6}\deg_K(g).
\]
Equivalently the total K degree deficit from three satisfies
\[
 \boxed{\ \sum_{x\in V(K)}(3-\deg_K(x))
           =b+\sum_{g\in F_6}(3-\deg_K(g))\le3|F_6|-s.\ }       \tag{1}
\]
The same deduction holds on any connected component of K: every ticket, including a mutual pair, stays within that component. In particular a component lacking F_6 would have \(s=b=0\), making that component cubic and dyadic-free, a strictly smaller full counterexample. Under the global minimality premise every K component must therefore contain an F_6 site.

Assume now \(|F_6|=1\), write g for that site, and suppose **f>0**, so K has at least two vertices. The preceding component argument makes K connected. Its order is at most 25. Equation (1) gives total deficit at most three.

## 2. Reduce to the four known three-poles

In this subsection we explicitly use Mabel's computer-assisted [two-defect circumference screen through 40](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/paid_extended.md): a nonempty graph with minimum degree two and at most two bivalent vertices, circumference at most 40, cannot be dyadic-free. The prior campaign checked its archived termination ledger and arithmetic, not an independent replay of the entire large recursive search. All applications here have order at most 25 and therefore circumference at most 25. Smaller one-defect comparisons can also be used where applicable.

Because K is connected and f>0, g cannot have degree zero. If it has degree one, (1) before rearranging gives \(b\le1\). Remove g. If its former neighbor had degree three, the remaining nonempty physical graph has minimum degree two and at most two bivalents. If its neighbor had degree two, it was the unique possible double-branch h5 site; remove this now-degree-one neighbor as well. Its remaining neighbor previously had degree three, so the residual nonempty physical graph has at most one bivalent and minimum degree two. The same screen forbids both outcomes. These deletions cannot introduce a new cycle and do not use any completion edge.

Thus K has minimum degree two. If its total deficit is at most two, the two-defect screen applies immediately. By (1) the only remaining possibility is exactly three bivalents, with
\[
                          s=0,\qquad b=\deg_K(g).
\]
Every h5 site belongs to a two-cell matching pair. Since K is connected, subcubic, dyadic-free and of order at most 25, use the archived exact connected three-pole catalogue in [three_pole_networks.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/reviewer/three_pole_networks.md): only the triangle, Seven A, Seven B and Fifteen. These are complete connected small three-pole profiles in that earlier census, not a new exhaustive whole-graph search in this pass. They have orders 3,7,7,15 and exactly three distinct bivalents. Neither this catalogue nor the two-defect screen assumes K bipartite; K need not be. The deductions in this pass are conditional on those established computer-assisted comparison inputs.

## 3. All necessary terminal orientations, not arbitrary edge guesses

Let M be the matching of mutual h5 ticket pairs in K. It covers all \(V(K)-\{g\}\), and never covers g. Every h5 vertex sends one mutual and one nonmutual ticket. A bivalent h5 site sends its nonmutual ticket and receives none; a cubic h5 site sends one and can receive one via its third parent. The equality \(b=\deg_K(g)\) in the ticket bound makes every receiver capacity tight. In particular every edge incident to g receives an incoming ticket and every cubic h5 third-parent edge receives one. Hence every edge of \(K-M\) is directed **exactly once**, from the h5 vertex issuing that outgoing nonmutual ticket. There is no unaccounted edge with neither endpoint issuing a ticket; the only mutual edges were removed in M.

On \(K-M\), every h5 vertex has outdegree one and indegree zero or one, while g has outdegree zero and all its incident edges incoming. Consequently the component containing g must consist of paths ending at g, with their other ends at bivalent h5 vertices; no cycle can pass through g because all edges at g point inward and other sites have no second incoming edge. These paths have unique orientations toward g. Every other component is a cycle with the two possible directed orientations. This gives a complete finite necessary orientation generation: choose g, choose every perfect matching of the remaining vertices in the literal K graph, reject nonmatching components incompatible with this degree law, then orient the remaining cycles each way. It does not make any assumptions about the omitted outside edges of G.

## 4. Physical enlargement of the subdivided terminal quotient

For each matching pair u,v in M, its two h5 mergers have the same distinguished split x and share exactly one actual previous-layer W site, by Pass 785. Their respective other distinguished W sites \(W_u,W_v\) are distinct but have the same inward Y parent, denoted \(Y_2\). Let \(W_*\) be the shared site, whose unique inward Y parent is \(Y_1\). Both \(Y_1,Y_2\) are actual outward neighbors of the common split x. The complete associated real theta subgraph consists of three length-three paths between \(W_*,Y_2\):
\[
  W_*-Y_1-x-Y_2,\quad
  W_*-u-W_u-Y_2,\quad
  W_*-v-W_v-Y_2 .
\]
Here \(W_u,W_v\) also have their respective second outward incidences leading to the actual outgoing ticket receivers of u and v. Those receivers must be distinct, or they and \(Y_2,W_u,W_v\) make a physical C4. This local test is exact even if the rest of the graph is unknown.

Construct J by first subdividing every K edge once at its genuine unique previous-layer split site. Then for every matching pair:
* add its three actual sites \(Y_1,x,Y_2\), joining them in that order;
* join \(Y_1\) to the middle vertex \(W_*\) of the matching edge;
* join \(Y_2\) to the middle vertices of the two actual outgoing ticket edges.

This is a literal physical subgraph of G. Matching pairs have different split x, hence their added Y sites are different because each has its unique inward neighbor x. Their X and Y layers also differ from all terminal and subdividing sites. The subdivision middle sites are distinct for distinct K edges by the construction of the terminal quotient. No outgoing nonmutual edge occurs in two such ticket sets (the orientation gives one sender, and each sender belongs to exactly one matching pair). All actual added edges were proved by the jump-five interval classification, not invented for a quotient. Thus finding a dyadic cycle in J is a genuine forbidden cycle regardless of the rest of G. In fact in the finite test below none of the unresolved longer lengths is needed.

## 5. Exact four-pole orientation replay

Use the two seven-vertex graph6 encodings FANTO and FCS~?, the fifteen-vertex encoding N???GgIcAOEAIA followed by a backtick and OGS?, and the triangle explicitly. They are the same graph encodings as the earlier catalogue. The [new replay](check_pass_787.js) decodes the actual adjacency, verifies degrees, enumerates every g and every matching of K minus g, checks the complete residual orientation rule, first rejects identical outgoing receivers of a matching pair, and then constructs J and searches actual simple cycles of length 4,8,16 or32. Every C8 witness detected in a surviving orientation is printed with all labelled matching and outgoing-neighbor data so it can be independently reconstructed. No isomorphism pruning or arbitrary orientation sampling is used. The graph order being tested is the four specified small quotient types, not an unknown original counterexample.

| Quotient | matchings across g | valid residual orientations | identical-receiver C4 | physical C8 | survivors |
|---|---:|---:|---:|---:|---:|
| Triangle | 3 | 3 | 3 | 0 | 0 |
| Seven A | 9 | 7 | 6 | 1 | 0 |
| Seven B | 10 | 8 | 0 | 8 | 0 |
| Fifteen | 60 | 51 | 36 | 15 | 0 |
| **Total** | **82** | **69** | **45** | **24** | **0** |

No cycle of a larger length is invoked. All 24 nontrivial physical C8 witnesses are in the [receipt](check_pass_787.txt). This exhausts the sole-merge case under the archived small-comparison inputs. In particular no choice of the matching, labels, orientation or physical outside attachments can repair any of the surviving quotient orientations, because each actual J already has a forbidden cycle.

## 6. Exact remaining alternative

Combining this test with Pass 785, a globally least cubic bipartite counterexample of radius six has either:
1. **at least two** root-free jump-six terminal mergers; or
2. exactly **one terminal vertex in total**, necessarily a root-free jump-six merger.

We explicitly retain the second possibility: its terminal quotient is the isolated single site, and the comparison argument above for a connected graph with other terminal vertices is not applicable. In that singleton case all three previous-layer W parents must have inward degree two, since a unique-inward W would have two distinct outward neighbors by cubicity. Thus it belongs to the \(d_Z=3\) rows of Pass 786. The singleton terminal condition forces all other previous-layer vertices outside its interval to be pure inward sinks, not merely missing outward spokes in the partial interval. The profile volume relaxations alone have not refuted this case. If the final layer has more than one vertex, both distinct jump-six mergers are a genuine new required structure, not a global order census bound.

This is another concrete narrowing of the restricted radius-six case, conditional on established finite comparison inputs. We have not proved that a general minimum is bipartite or cubic, have not excluded all radius-six candidates, and have not changed the unrestricted numerical radius floor or upper ceiling. Native Dot compute only.
