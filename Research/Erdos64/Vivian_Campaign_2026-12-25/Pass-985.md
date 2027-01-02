# Pass 985 — Leviathan: original-versus-shortcut choices force closed phase-dependency clusters on the defect core

Pass 984 puts every nonbare private branch of a high hub in one actual defect block C=core(H-x), at a distinct bivalent gate. We now use **all** these real branches (no capacity selection or fold assumptions) to obtain an exact two-state feasibility system that has just one allowed assignment. The system includes the full original menus, not just the power-price paths of the all-repaired graph.

## 1. Every nonempty shortcut family is strictly smaller

Let A_i be the actual private open branches at distinct gates w_i of C, let L_i denote their actual through price menus including the real terminal incidences, and let J be all the actual direct neighbours of x in C. By 984, J is disjoint from the gates. The branches have disjoint interiors, each nonempty, with one or two real incidences at the hub and one or two at its gate. All ordinary open sites are full. Assume at least one branch.

For an arbitrary subset S of the gates delete just the corresponding A_i and replace each deleted branch by the actual edge xw_i. This is simple by the distinct gate and no-direct-edge statements. The gate remains full (it has its two C incidences), every retained ordinary site outside x and the gates retains its degree, and q remains bivalent. The degree of x after any such changes is at least ceiling(deg_H(x)/2)>=4, since every former one- or two-incidence branch loses at most one incidence and all direct edges remain. Thus every nonempty S gives a strict smaller admissible graph, regardless of how large it is.

Write e_i=1 when the branch is replaced and e_i=0 when retained. In the repaired graph its available price menu is {1} if e_i=1 and L_i if e_i=0. Every direct label j in J has fixed price menu {1}.

## 2. Exact elementary pair clauses in a fixed physical core

For any pair of distinct attachment labels a,b in J union {w_i}, let M_ab be the set of all actual simple a,b path lengths in C; internal visits to other attachment labels are allowed. These prices are from the same fixed physical C, in every assignment. A forbidden cycle in the graph exists exactly when some pair has

    p + u + v = 2^k,   k>=2,
    p in M_ab, u in available menu at a, v in available menu at b.   (1)

Indeed a wholly internal cycle of any original branch or C is old and safe. Any new cycle must pass x and use either direct edges or whole proper branches at two distinct gates, since no nonempty branch can exit through its same gate without repeating a site. After removing x and these two private traversals, the remaining simple path lies in C. Conversely independent real choices at the two different branches close any such C path to a simple cycle. A cycle through only one branch and both its ports is wholly in that branch and is old. No artificial quotient path or independent choice through multiple incompatible open pieces occurs.

Since the original H is dyadic-free, a pair of retained original labels never gives a violation. Define a directed implication i->j when (1) is possible with i shortened, j retained, i!=j both private gates. This forbids (e_i,e_j)=(1,0). Define an undirected conflict ij when (1) is possible with both branches shortened, equivalently a genuine C path of length power minus two. Mark i forbidden when a pair between w_i shortened and a fixed direct label in J satisfies (1), equivalently again a C path power minus two. Each directed implication has its own actual witness p+1+v=2^k, v in L_j, not necessarily the same power as any other implication.

These constraints are **exact**: a subset S of shortened gates is dyadic-free if and only if it is forward-closed under all the arrows, avoids the forbidden marks and contains no conflict edge. The original empty set is safe. By §1 no other S is safe. Thus all original states are forced by the common-core two-literal system; this is stronger than just separately checking each replacement and permits every branch to participate with no width, ratio, degree bound or physical compatibility assumption on different witnesses.

## 3. Closed dependency clusters with wholly core-supported witnesses

In the directed implication graph split into strongly connected components. At least one exists and at least one is a sink in its condensation. Every sink component must contain either a forbidden gate or an internal conflict edge. Otherwise shortening precisely all of its gates would be a nonempty forward-closed set avoiding every conflict and every forbidden mark, contradicting §2. Conversely every original gate i must reach either a forbidden gate or both endpoints of some conflict edge: if its full forward-reachable set has neither, that set would be a safe nonempty edit. These are exact finite graph criteria for the uniqueness of the all-original assignment.

In particular if J is empty, there are no unary forbidden marks. Every sink component then has at least two labels, an internal conflict edge with a true C path of power-minus-two price, and directed routes in both directions between its two actual endpoints. For each implication on those routes the target original arm must supply a real price just below the corresponding dyadic:

    v = 2^k - p - 1,   p in the fixed core M_ij.

The source original arm L_i must simultaneously avoid

    L_i ∩ { 2^r - 2^k + 1 : r>=2 } = empty.               (2)

To check (2), use that very physical target traversal v and that actual C path, together with any original source traversal; all original cycles are forbidden to be powers. For a conflict on endpoints i,j with p=2^k-2, their original sumset must similarly miss every 2^r-2^k+2. In particular the next dyadic excludes 2^k+1 in (2) and 2^k+2 for the conflict. These constraints hold even if the implicated arms have arbitrarily high detour ratios.

Consequently the extreme branch family cannot rely only on baseline shortcut witnesses outside its own core: it has an actual closed cluster with either a direct bare-neighbour witness or a pair of reciprocal chains plus a genuine two-shortcut conflict. This conclusion does not assert that all those paths can be assembled into one cycle or that their powers align. A long directed cycle with scale changes and highly fragmented receiver menus can survive this abstraction. The next task is to exploit the geometry of C and the original missing-price restrictions to rule out the closed cluster.

No Pass 804 quantitative estimate or bounded ratio assumption enters this result. It is conditional only on the physical high-hub decomposition of 984 and genuine vertex minimum; not a series-class ceiling. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass985.js) and [receipt](check_pass985.txt) compare all literal shortcut graphs with the fixed-core clauses and all finite abstract arrow/conflict systems with the reachability criterion.
