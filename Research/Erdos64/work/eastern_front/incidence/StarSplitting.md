# Splitting many spokes through one deleted center

**Written theorem and adversarial construction.** In [FourteenPoints, Section 1](FourteenPoints.md#1-the-two-budgets-used-together), a deleted vertex of two-edge degree $d$ ordinarily pays a correction $(d-3)_+$. We replace this by a rank of parity equations at the branches of a tree. For example a center with any number of leaves costs zero if its outside incidence graph is a forest of ordinary labels. More generally a violation of $28n\ge15e$ needs concentrated branching even after all the reductions in Section 3 below. There is also a genuine obstruction to eliminating the entire correction by splitting every center into pairs. Section 5 gives a finite 2-connected graph in which **all three** matchings fail at a four-leaf center. This graph has bivalent vertices and is outside the minimum-degree-three comparison class.

## 1. A tree certificate for one center

Fix a color class $I$ of the two-edge graph $E'$ of FourteenPoints. Keep the four-edge labels on the remaining terminals, restricting each label and discarding labels below size two. Call these the ordinary labels. Form an auxiliary incidence graph $X$ with a node for every remaining terminal, every ordinary label, and every center $v\in I$ of positive degree. Use the ordinary label incidences, and join each center to all its $E'$ neighbors. The latter are distinct surviving terminals. In a physical passage every ordinary label gives four edges between its chosen terminals, and two spokes through a center give four edges. These kinds of passages have disjoint internal vertices across different nodes by the hypotheses of FourteenPoints.

Fix any order on the centers. When processing $v$, allow a set $S$ consisting of terminals, ordinary label nodes and earlier centers. These are the nodes we may assume are visited at most once on the cycle being tested. Let $U=N_X(v)$, $d=|U|\ge2$.

Use a tree with one pendant leaf for each member of $U$. Declare certain internal nodes separators. The following is sufficient. For any linkage between disjoint pairs in $U$ by walks in $X-v$ collectively visiting each node of $S$ at most once, the corresponding tree paths are edge-disjoint and at most one passes through each separator. Here each incidence of an endpoint in a walk counts as a visit. Walks may intersect repeatedly outside $S$.

Such a tree can always be made as follows.

1. In each connected component of $X-v$, split at cut vertices lying in $S$. The result is a tree of pieces with one separator node for each such cut vertex, adjacent to its incident pieces. One construction is the ordinary block-cut tree with the stars of all unselected cut vertices contracted. Include a single piece for an isolated vertex.
2. Attach each leaf at its separator if its vertex is a selected cut vertex, and otherwise at the piece containing it. Connect different component trees through one artificial separator, with one edge per component. No outside walk changes component.
3. Prune unused branches. A tree path using a selected separator must visit its associated vertex in $X-v$, even when one endpoint is that vertex. Every tree edge has either a separator or a pendant leaf as an endpoint. These facts prove the required property. A single nonseparator node incident with all $d$ leaves is also always an option.

Choose a set $F_v$ of tree edges so that after deleting these edges **every nonseparator internal node** has degree at most three. Separator degrees are unrestricted. On the $d$ binary incidence coordinates impose even total sum. For each edge of $F_v$ impose even sum on one side of the edge, with either side giving the same condition on even vectors. Let $r_v$ be the rank of these extra conditions on the even subspace. The local order in the [binary endpoint test](../parity/Configurations.md) is at least

$$
                   d-1-r_v.
$$

Indeed the subspace of allowed states has that dimension. The number of states activating any fewer prescribed coordinates is zero or even, by linearity. There is exactly one zero state. The trivial tree with $d$ leaves has $r_v\le(d-3)_+$ by deleting all but three of its incident edges when needed. Optimize between certificates. Put $r_v=0$ at degrees zero and one, using just the zero state.

## 2. Why simultaneous choices work

For any allowed state, mark a tree edge when one side has an odd number of active leaves. No edge of $F_v$ is marked. At each internal node the marked degree is even. Pair marked edges locally in any way, obtaining edge-disjoint paths between the active leaves because the tree is acyclic. Use these pairs as projected edges between the corresponding terminals. Several pairs can come from a single center.

Take the product of all center states and all ordinary label states, the latter using the zero state or one pair. We claim that **every simple projected cycle uses at most one pair from each center**, also counting a double edge as a cycle for this test. Prove the claim in the center order. Fix a projected cycle using some pairs at $v$. Its chosen pairs at $v$ have distinct endpoints. The rest of the cycle gives a complementary matching of these same endpoints, joined by walks in $X-v$ via the other pair nodes. Each terminal and each ordinary label node is visited at most once in these walks. By induction the same holds for earlier centers. Thus the tree paths of the complementary matching are edge-disjoint and use each separator at most once.

The selected pairs at $v$ also have edge-disjoint tree paths, by construction, including when the cycle uses just a subset of the pairs in the state. For either matching the union of tree edges is determined uniquely by the endpoints. An edge is used exactly when it separates an odd number of them on either side. Hence the two unions are identical. In this union every internal vertex has degree at most two. At a nonseparator this follows from evenness and the bound three after deleting $F_v$, and at a separator it follows from the complementary matching. The union therefore determines the pairing uniquely. The two matchings agree, which is possible on a single cycle only if there was exactly one pair at $v$. This proves the induction.

Now every simple projected cycle lifts to a simple cycle of four times its length. A double edge is impossible, and projected dyadic cycles are impossible. No global simultaneous disjointness of the physical passages through one center is required. In each product state the projected graph has exactly its specified endpoint degrees and satisfies precisely the properties used by the binary endpoint test, as in [RealStars](../review/RealStars.md). The graphs have at most $h\le n/3$ terminals, so the same minimum-order argument applies.

An immediate example is when the outside incidence graph consists of ordinary labels and terminals forming a forest. Using all of these as potential separators, each piece is an edge or isolated vertex. At a piece corresponding to an edge, each of the two ends contributes at most one incidence, either a separator or a leaf. The artificial separator can be attached at a node of degree at most two in each component. Thus $r_v=0$ even for unbounded $d$. In a different example, a central piece with four branches leading to four terminal separators, each supporting three leaves, needs only one parity condition on the central branches. The order is at least ten on twelve leaves, compared with two for a single choice of a pair.

## 3. Consequence for the density comparison

For each of the three color classes choose the certificates separately and put $R_* = \sum_v r_v$. This sum counts a vertex only in its own color class. Using the notation of FourteenPoints, the weight supplied by the centers over the three tests is at least

$$
               \sum_v (d_2(v)-1)_+ - R_* = 2b'-h'+Z-R_*.
$$

The same summation of the ordinary label losses gives

$$
           W'\le 5h'-2b'+R_*-Z-T .
$$

Consequently the nonnegative terms of [FourteenPoints, Section 6](FourteenPoints.md#6-summation-and-open-term) give

$$
 28n-15e+2R_*\ge
 a+x+\rho+E_x+3E_y+2u+2O+2I_2+U+2F+B+A+2Z+2T .
$$

This is a conditional reduction. In particular, every violation of $28n\ge15e$ must have $2R_*>a+x+\rho+2Z+2T$ for **every** permitted coloring, ordering and certificate choice. There is no proof here that these remaining ranks are always small.

## 4. A four-leaf obstruction

Suppose an outside projected graph $J$ is fixed and dyadic-free, and adding any one of the six pairs on four specified leaves is safe, including the exclusion of parallel edges. Call a matching obstructing if $J$ has vertex-disjoint paths joining its two pairs with lengths $p,q$ such that $p+q+2$ is a power of two. Splitting the center according to matching $M$ is safe exactly when **all** obstructing matchings equal $M$. Indeed any new dyadic cycle must use both inserted pairs, and its other paths form a different matching. Conversely two different perfect matchings on four vertices form one cycle, so any such obstructing linkage closes with $M$.

Take a rim of twelve projected edges joining terminals $r_0,\ldots,r_{11}$ in cyclic order. Each rim edge is a private four-edge physical path. Connect a center $c$ to $r_0,r_2,r_4,r_8$ by private paths of length two. The rim arcs between consecutive leaves have projected lengths $2,2,4,4$. Every one-pair extension of the rim is safe, since each arc between leaves has even length and the resulting cycles through the new edge have odd length at least three. Yet each of the two opposite arc pairs gives an obstructing matching with $p+q=6$. Hence **every** perfect matching yields a projected octagon. This defeats even adaptive pairing when the whole rim is active.

In the physical graph the rim has length 48. Each cycle through the center has length $4j+4$ for even $j$ from 2 to 10, never a power of two. The same remains true if the final edge of each spoke is given a triangular detour of length two alongside it. The new triangles are allowed, and every center cycle gains at most two over a length congruent to four modulo eight.

## 5. Realization with complete high and cubic degrees and a bivalent boundary

Here is a larger 2-connected realization so the four-spoke obstruction is compatible with actual assigned cubic path components. The bivalent boundary is essential to the scope of this example. It says nothing about the existence of a full counterexample.

Take $L=256$ and indices modulo twelve. Start with $c$, the twelve rim terminals $r_i$, and twelve owners $q_i$. For each $i$ create two disjoint paths $W_i$ and $T_i$, also disjoint between indices. Number their vertices starting at zero.

* $W_i$ has order $L+9$. Attach $q_{i-1}$ at site 0 and $q_i$ at $L,L+1,L+4$. Attach $r_i$ and $r_{i+1}$ at $L+5$ and $L+7$, respectively.
* $T_i$ has order two. Attach $r_i$ at both its sites. For $i=0,2,4,8$ also attach $c$ at site 0.
* At every path site bring the degree up to three by adding a different fresh leaf per missing edge. Call the collection of fresh vertices $Q$. No two are shared.

All the original high vertices have degree four. Each of the $12L+80$ fresh vertices will also be high in the completion. The paths are assigned to $q_i$ and $r_i$ respectively, with one and two exterior contacts. For every nonempty proper selection of the 24 paths there is an original high vertex with one or two contacts in it. If some but not all $W_i$ are selected, take $q_i$ with $W_i$ absent but $W_{i+1}$ present. If all $W_i$ are selected use $r_i$ at an omitted $T_i$. If none are selected use $r_i$ at a selected $T_i$.

The $T_i$ at the four leaves give the spokes with their triangular detours. The triples at $L+5,L+6,L+7$ on $W_i$ give the rim. Each such triple can be included in a maximum packing of disjoint consecutive triples strictly between the two ends of its path, by packing in $1,\ldots,L+4$ as well. Thus none of the reserved two-edge interiors are needed for the rim.

To check the physical cycle lengths, first remove the fresh leaves for this check only. The twelve paths from $q_{i-1}$ through sites $0,\ldots,L$ of $W_i$ have length $L+1$ and internal degree two. There are 196 other edges. A cycle using $k>0$ of these paths has length strictly between $kL$ and $(k+1)L$, since $12+196<L$. Every power of two greater than $L$ is a multiple of $L$. With none of the paths used, a cycle is in the rim and spokes of Section 4, a triangle at $r_i$, or an attachment of $q_i$ to sites $L,L+1,L+4$. This last attachment contributes lengths $3,5,6$. Indeed its link to the rim is a bridge after removing the long paths.

For the completion join the vertices of $Q$ in a cyclic order and add the matching between opposite vertices of that order. Replace every one of these new edges by its own path of length $D+1$ with $D=16384$. The base graph has 6432 edges and there are 4728 new paths. A cycle using $k>0$ new paths has length strictly between $kD$ and $(k+1)D$ by $6432+4728<D$. Thus the finite graph is dyadic-free, simple, and its independent high set consists of vertices of degree four. Its only degree deficiencies are the bivalent interiors of the new paths.

For connectivity after one deletion, the base graph is connected. Before adding the new paths, every component left by deleting a base vertex meets a surviving fresh vertex. To see this, the rim and the cycle running through all $q_i$ and sites $0,\ldots,L+4$ of their incoming paths (using the contacts at $L+4$) stay connected together after a single deletion, by their twelve disjoint links. This part has many fresh neighbors. The center and its four triangular spokes also remain attached to this part after a deletion, wherever they survive. An isolated end site $L+8$ or detached two-site triangle away from the spokes has its own fresh neighbors. Any detached fresh leaf already qualifies. The new cycle on $Q$ therefore connects the surviving components, and deleting one of the new interior vertices instead leaves both resulting halves attached to the intact base. This proves 2-connectivity.

The example only blocks a proof that freely inserts both pairs in every four-leaf state while retaining all outside choices. It does not contradict the numerical inequality with $R_*=0$, which might be proved by other means.

## Replay

Run from this directory.

~~~sh
python3 -B check_star_splitting.py | diff -u check_star_splitting.txt -
~~~

The checker enumerates the small core and the three splits, constructs the finite base, checks all its single-vertex deletions against the boundary, and verifies the counts and padding bounds without expanding the long boundary paths. It also tests the tree argument on several small families. The general proofs above are written mathematics.
