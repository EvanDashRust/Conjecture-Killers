# Binary endpoint configurations for uniform paths

**Graph theorem and examples, 27 December 2026.** [Parity.lean](../Lean/Eastern/Parity.lean) checks the selection bound, multiplication of configurations and the two small binary arrays below. The examples show a strict local improvement over the two- and three-terminal label rule in [WholeComponents](../WholeComponents.md). There is no assertion here of a new global density coefficient.

## The rule

Let $G$ be an unrestricted counterexample of minimum order $n$ and size at that order. Fix a set $A$ of terminals with $1\le |A|\le n/2$ and one common length $D=2^j$, $j\ge1$. This includes all subsets of the high vertices. Introduce a finite set of coordinates for endpoint incidences, with one terminal assigned to each coordinate. Distinct coordinates may refer to the same terminal.

Choose a finite list of binary vectors, exactly one of which is the zero vector. For each other vector require a nonempty **simultaneous** realization of its active incidences by pairs of distinct terminals joined by simple paths of length $D$. The path interiors avoid $A$ and are mutually disjoint *in this realization*. Equivalently the number of selected path ends at each terminal is the number of active coordinates assigned to it. The pairing and even the paths may vary between vectors. No geometric disjointness across different vectors is required.

Suppose for every set $I$ of fewer than $k$ coordinates the number of vectors containing every coordinate of $I$ is even. In particular the list size is even if $k>0$. Then
$$
 \boxed{k\le 2|A|-2.} \tag{1}
$$

Fix any one terminal $p$. For each $v\ne p$ put
$$
 T_v=\sum_{i\to v}x_i+\sum_{\{i,j\}\to v}x_ix_j
$$
over the binary field. If a realized vector has all $T_v=0$, every nonexceptional degree is zero or at least three. Parallel pairs would form a forbidden physical $2D$-cycle. Every projected dyadic lifts simply by the factor $D$. On the active terminals one may delete a leaf at $p$ if necessary, leaving at most one bivalent. If a bivalent remains, identify it across two disjoint copies, giving order at most $2|A|-1<n$. A simple cycle stays in one copy, contradicting minimality. Thus
$$
 P=\prod_{v\ne p}(1+T_v)
$$
is zero on all realized vectors and one at zero. Its sum over the list is one. If $k>2|A|-2$, every monomial of $P$ depends on fewer than $k$ distinct coordinates and has even sum. This proves (1). It suffices even to have a state-dependent embedding of the terminals in $G$, as long as each state meets the stated conditions.

## Adding independent regions

For regions with disjoint interiors take the product of their lists and use separate coordinates, keeping terminal assignments. If the local orders are $k_i$, the product has order at least $\sum k_i$. Every monomial using fewer coordinates than this sum uses fewer than $k_i$ in some region, and its sum factors, with that factor zero. Take the union of the chosen local realizations. This is why independent regions can be added in (1).

For any fixed finite family of attainable supports containing zero, the best achievable $k$ using sublists equals the least degree of a binary polynomial separating zero from all the nonempty supports. Indeed a separator of degree below $k$ rules out the list by cancellation. Conversely, if no such polynomial exists, the vector indicating zero on the family is outside the span of evaluations of all monomials of degree below $k$. A linear functional vanishing on that span and taking value one on this vector picks out exactly such a sublist, including zero. This last finite-dimensional duality observation is written mathematics.


## Two strict gains

* A single pair and the empty state have order one. Three terminals with all pairs and the empty state give order two. These recover the usual projection labels.
* **An odd cycle of choices** also gives order two. Use zero and the consecutive pairs, one per state. Every coordinate occurs twice and the list size is even. This requires no triangle. The cycle is in the graph of available pairs. Its paths may overlap arbitrarily in the physical graph.
* **Four endpoints** give order three whenever all six individual pairs are possible and some simultaneous perfect matching is possible. Take zero, the six pairs, and one state with all four endpoints. Every single coordinate occurs four times and each pair twice. There is no need to realize the other two perfect matchings. More generally if every even subset of $r$ incidences admits a simultaneous realization, the order is at least $r-1$ by the same parity count.

Here are explicit interior graphs with one extra vertex $v=15$ for the owner. Take five consecutive zeros $10,\ldots,14$ and add the five disjoint pendant paths $(10+i,2i,2i+1)$, $0\le i<5$. Join $v$ to the indicated sites in the table. Each of the remaining sites $0,\ldots,9$ has a separate free terminal attached by one edge. Only these free terminals are used. This is a partial local arrangement, with other contacts outside the tested region unspecified.

|Owner sites|Available configuration|Best fixed disjoint label weight|Best binary order|
|---|---|---:|---:|
|$3,4$|Odd cycle $1,5,9,2,6,1$|1|2|
|$0,3,4,6$|Quartet $1,2,5,8$|2|3|

The seven vertices of a listed route are the interior of an eight-edge path between the attached free terminals. For the quartet the simultaneous state takes
$$
 (1,0,10,11,12,4,5),\qquad (2,3,15,6,13,14,8).
$$
These interiors are disjoint. The other pairs in the [receipt](check_configurations.log) are used one at a time. No forbidden cycle occurs within either pattern. All its cycles use the owner because removing that vertex leaves a tree with pendant terminals.

The [replay](check_configurations.py) enumerates every simple route by depth-first search. To bound fixed label weight it enumerates every route for each pair and every triple of such choices for a triangle, then packs their region unions disjointly. Separately it enumerates every simultaneous endpoint support, computes the least separator degree by binary row reduction, and directly verifies the stated low moments. For the upper bounds given by separators, only the specified endpoint incidences and the specified region are considered.

~~~sh
python3 -B check_configurations.py | diff -u check_configurations.log -
~~~

A limitation is that an arbitrary collection of alternative pairs need not pay two units. If the pair graph is bipartite and a state may use at most one pair, one plus the sum of coordinates on one side is a degree-one separator. On a path, pairs of sites at distance two form a bipartite graph. For any disjoint packing of at most $b$ such pairs, the sum of the elementary symmetric polynomials of degrees zero through $b$ in coordinates on one side separates the empty state. It evaluates to $2^s\bmod 2$ for $s$ selected pairs. Thus the basic bound on a single rail of ordinary consecutive triples cannot be improved just by listing more offsets with separate site coordinates.

