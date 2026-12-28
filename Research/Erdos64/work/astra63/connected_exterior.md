# Many wide slots against one connected exterior

**Finite written theorem.** Let G be a finite simple 2-connected graph with at most two bivalent vertices and all other degrees at least three. Let F be a nonempty set of links. Remove their edges but retain all vertices to give \(L=G-F\). Suppose L is connected, dyadic-free and of order strictly below the [one-defect minimum](terminal_comparison.md) N. Use unit lengths on L and let h be the maximum number of edges of a simple path in L.

On each \(e\in F\) suppose an integer interval \([l_e,u_e]\) of positive lengths is available, with \(a_e=u_e-2l_e\ge1\) and width \(w_e=u_e-l_e\). Require every independent sum on a simple circuit of G to miss all powers \(4,8,16,\ldots\). Then
\[
                         \min_{e\in F}w_e < 3h .                 \tag{1}
\]
In fact write \(d_e,b_e\) for the shortest and longest path lengths between the ends of e, using **only L**, and \(d_*=\max_e d_e\). One of these conclusions holds.

1. Some e has two consecutive such return lengths differing by at least \(w_e+2\).
2. \(\min_e w_e<3d_*\).

This yields (1) even with h replaced by \(\max_e b_e\). In particular the constant is independent of the number of removed slots, their relative prices, the degrees in G and the ratio of excess to maximum price. No uniform interval assumption is made on the unit part.

For the application take a [real opened rigid atom](general_pole_geometry.md#physical-bodies-and-decomposition) and select any nonempty set of its nonbare slots whose deletion keeps the remaining logical graph connected. Expand all other edges in full and use a single edge to stand for each selected slot. This is G. It is simple since no different slot uses the same anchor pair and private interiors are disjoint. It is 2-connected since the opened atom is 2-connected, any one edge can be bypassed, and each remaining part of a real slot after a deletion reaches at least one surviving anchor. Its only possible bivalents are the two marker ends. All actual circuit choices lift to simple physical cycles, since each slot is used at most once with its own private internal vertices. The L in (1) is **physical**, including all the other slots. The condition on its order follows from a body below N. No one-defect comparison at the order of a larger logical completion is needed.

## Power arithmetic for one, two and three links

Suppose the first conclusion fails and all widths are at least \(3d_*\). For a circuit using a set I of links and y unit edges the interval of prices is between consecutive powers D and \(2D\), allowing \(D=2\). Both inequalities are strict. Thus
\[
       1\le y+\sum_{e\in I}l_e-D
                \le (y-1-\sum_{e\in I}a_e)/2 .                 \tag{2}
\]
In particular when I is nonempty the left expression is positive and strictly less than y. Also \(D\ge2+\sum_{e\in I}w_e\).

For just one link e all paths in L between its ends are applicable. The corresponding D is the same \(D_e\) for every such path since consecutive such lengths differ by less than \(w_e+2\), the smallest gap between occupied bands. Indeed the band for the return is \([D+1-l_e,2D-1-u_e]\), and the next band starts at least at \(2D+1-l_e\). Write \(r_e=D_e-l_e\). Then
\[
             1\le r_e<d_e\le b_e\le 2r_e-a_e-1,\qquad D_e>3d_* . \tag{3}
\]
If there were only one link, [site deficit](site_deficit.md) would give \(b_e\ge2d_e-2\), contradicting (3). Indeed the two link ends are terminals in that comparison and the old bivalents pay at most two charges in total.

On a circuit with \(k=|I|\ge2\) one has \(y\le\sum_{e\in I} b_e\). Indeed the unit edges used by the circuit form a forest. Extend it to a spanning tree of L. For each used unit edge, the cut on deleting it from this tree is crossed by no other unit edge of the circuit. It is therefore crossed by a link in I, so the unit edge lies on the corresponding tree route. Use (3) to get
\[
   0< y - (y+\sum_{e\in I}l_e-D) < y \le \sum_{e\in I}b_e < 2\sum_{e\in I}r_e .
\]
Consequently
\[
                   \left| D-\sum_{e\in I}D_e\right|
                        <\sum_{e\in I}r_e < k d_* .
\]

For \(k=2\) distinct powers would have sum at distance at least the smaller one from every power. Hence \(D_e=D_f\) and \(D=2D_e\). Every such circuit satisfies
\[
                y\ge r_e+r_f+1\ge (b_e+b_f)/2+3 .              \tag{4}
\]

No circuit uses three or more links. Otherwise choose one with the least such k. Delete its k links on the circuit, leaving k disjoint unit paths, including singleton sites. On these k paths put an adjacency when a path in L joins them internally off the circuit. This auxiliary graph is connected by connectedness of L, by splitting walks at successive visits. Each adjacency splits the original circuit into two simple circuits with positive link counts summing to k.

For \(k=3\), every split gives the two-link equality on the pair away from the singleton link of the split. Two distinct adjacencies give different pairs. All three powers agree, yet three times their common value is at distance at least that value from every power. This contradicts the strict \(3d_*\) bound. For \(k\ge4\), minimality requires a 2+2 split every time. Then \(k=4\) and only opposite paths can be adjacent, contradicting connectivity.

## Common block in the unit graph

Assume now there are at least two links. Every two lie on a common simple circuit by 2-connectivity of G. One can subdivide each once and take a cycle through both new sites. By the preceding proof such a circuit uses only those two links of F.

Use the incidence tree of vertices and blocks of L, including every bridge as a block. For each link take the tree path joining its two endpoints. Any two such paths intersect in a **block**. Indeed if disjoint, remove a vertex node separating them, possibly the endpoint of a bridge on their connecting path. If they meet in just one vertex node, use that vertex. In either case the two links lie on different sides, possibly with an end at the separating vertex. A circuit using those two links and only unit edges otherwise would have to revisit the separator.

These paths have a common node, by the tree intersection property. To see it, root the tree and choose a path whose nearest node to the root has greatest depth. That node lies on every other path by looking at an intersection and following its ancestors. If the common node is a vertex v, consider for each path the set of its adjacent block nodes used at v. These sets have size at most two and intersect pairwise by the block intersection just proved. Unless they have a common block, three of them are the three pairs on a triple of blocks. These correspond to links between three different components of \(L-v\), in cyclic order. Within each component connect the two ends there by a simple path, possibly trivial. This gives a forbidden circuit using three links.

Hence there is a common block B. On removing its edges, the branches \(T_v\) for \(v\in B\) are connected and mutually vertex-disjoint, each containing exactly one vertex v of B. Every link e has its two ends x,y in **different** branches. Write \(b_B(e)\) for the maximum length of a simple path in B between their roots. With the [branch notation](branch_pair_cost.md),
\[
                         b_e=b_x+b_B(e)+b_y                    \tag{5}
\]
by independent routes along the block chain.

## A short parity join

Give each endpoint of each link a red token, and each of the at most two original bivalent sites in G a grey token. Multiplicity is essential. Every site of a branch apart from its root has degree plus token count at least three there. For each branch with red tokens let t be its total number of tokens, and c be one for an odd number of red tokens and two for an even number. Join the red tokens in pairs within the branch, passing one on to its root if odd. We may achieve a total length at most
\[
            \tfrac12\sum_{x\ {\rm red}} b_x + \tfrac34(t-c).   \tag{6}
\]
Indeed [the branch estimate](branch_pair_cost.md) gives cost at most \(\sum(b_x-d_x)+3(t-c)/2\). Pairing arbitrarily by way of the root also gives cost at most \(\sum d_x\). Take the cheaper, at most their mean. Ignore branches with no red tokens.

Write \(m=|F|\ge2\). Inside B the outstanding parity at each site is precisely that of the number of projected link ends there. A collection of paths paying those parities costs at most
\[
                            \tfrac12\sum_e b_B(e).               \tag{7}
\]
Order the m links cyclically and independently orient each uniformly. Join the second projected end of each to the first projected end of the next by a shortest path in B. For a fixed next end z, the sum of the distances to z from the two projected ends of e is at most \(b_B(e)\), since there is a simple path between them visiting z. This works also when z is an end, or B is a bridge. Independence of consecutive orientations gives (7) in expectation.

Take the symmetric difference of all the unit paths in (6) and (7), and denote its edge set by J. Then **J and all links of F together form an even subgraph**. The number of unit edges used satisfies
\[
              |J|<\tfrac12\sum_e b_e+\tfrac32 m .                    \tag{8}
\]
Indeed (5)–(7) give the upper bound \(\tfrac12\sum_e b_e+\tfrac34(2m+2-\sum_v c_v)\), which suffices if the sum of c's is above two. There are at least two occupied roots. In case of equality there are exactly two, each with odd count. Then every link projects onto the same pair, m is odd and at least three, and a **single** shortest path gives their required parities at cost strictly below (7). Use that choice in (8).

Decompose the resulting even graph into edge-disjoint simple circuits. No unit edge is charged twice. Each circuit uses at most two links and if it uses any, its unit-edge length is at least one plus the sum of their r's by (3) and (4). At least \(m/2\) circuits use a link. Thus
\[
             |J|\ge\sum_e r_e+m/2\ge\tfrac12\sum_e b_e+3m/2 .
\]
This contradicts (8), proving (1). The parity construction permits shared vertices. Only the individual simple cycles from the final decomposition are lifted.

## An induced cycle or a large distance

The first alternative forces an **induced** cycle of L of length at least \(w_e+4\). To compare two simple paths with the same ends, follow the desired path just after their longest common initial segment until its next hit on the old path. Replace the intervening arc. This changes the path by a single simple cycle and advances the common initial segment. These replacements suffice to connect all such paths. Moreover each can be decomposed into replacements on induced cycles, by induction on the length of its cycle. A chord with its ends on the same arc first shortcuts that arc. A chord between the two open arcs gives an intermediate route switching at that chord. In both cases the shared tails are untouched and each shorter flip stays simple.

A flip on a cycle of length c changes the length by at most \(c-2\). Going from below a gap to above it therefore proves the claim. The cycle is induced in L, which may have omitted edges in the original graph. Thus if every induced cycle in the physical remainder has length less than \(\min w_e+4\), then the distances in L between the two ends of individual deleted links satisfy
\[
                          \max_e d_e > \tfrac13\min_e w_e.
\]

## Scope

There is no use of the fixed-slope regional theorem. The detour inequalities in the branch argument are finite written and computer-assisted inputs. The result does not bound the costs above or below a designated interval in the price set of a link. If the remaining unit graph is disconnected, the one-link comparison can disappear and the common-block argument does not apply. A bound in terms of a longest path in the physical remainder also need not be a bound in terms of the number of anchors.

For the two-link metric obstruction requiring no comparison order when the light part is 2-connected, see [the four-site inequality](four_point_linkage.md). It is independent of the parity proof. For finite checks of the latter see [the script](check_exterior_join.py) and [receipt](check_exterior_join.txt).
