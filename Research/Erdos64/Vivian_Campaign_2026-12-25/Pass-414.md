# Pass 414 — connected remnants and the exact cost of incompatible returns

29 December 2026 UTC. Written graph-theoretic argument, with synthetic finite controls. This strengthens [Mabel's all-sides forest](https://github.com/EvanDashRust/Conjecture-Killers/blob/415d73aa246628fa1be34e729cf326726d4cf6c4/Research/Erdos64/work/astra63/private_returns.md) and [Alice's three-return bound](Pass-410-Addendum.md). It does not require a price or phase hypothesis. The maximality used is **maximum cardinality** of an actual disjoint logical cycle packing, not merely a maximal packing of bounded-length cycles.

## 1. Reserve more than one ear

Let \(G\) be a finite simple graph, and take a maximum-cardinality packing of \(q\) vertex-disjoint cycles. Choose \(s\) of its parents. At each chosen parent reserve one, two, or three genuine returns, all with distinct endpoints on that parent, with mutually disjoint open interiors off the whole packing and off all other reserved ears. No original packing edge is used as an ear. A block is a parent together with the full reserved paths.

Two reserved pairs on a parent must alternate: otherwise two disjoint cycles replace that one parent. With three, all three pairs must alternate, and the cyclic contact word, up to renaming and orientation, is \(abcabc\). This follows by cutting at the two occurrences of one label: all others occur once on either side and in the same order, or two of them fail to alternate. The blocks are thus subdivisions of the following (the branch paths include the full genuine edges):
- With one ear, a theta, with three parallel branch paths and two branch vertices.
- With two ears, \(K_4\); the rim is \(abab\).
- With three ears, \(K_{3,3}\); the rim is \(abcabc\), and the ear matching joins opposite rim sites.

For each block choose one replacement cycle as follows, preserving its one contribution to packing cardinality.

| Core | Replacement | Remnant after removing its vertices |
|---|---|---|
| Theta | Any two of the three paths | Open interior of the third path, possibly empty |
| \(K_4\) | Any of its four triangles | The omitted branch vertex and the three remaining open paths joined at it |
| \(K_{3,3}\) | Any of its nine quadrilaterals | One branch vertex of each bipartition, the path joining them, and the unused open paths attached to these two vertices |

Every listed remnant is a connected tree or is empty. This is true with arbitrary subdivisions, including unit-length paths. In the two complete cores, each unused edge has a retained branch endpoint, and the two retained vertices in the last row are joined by an unused edge. These statements refer to the block's specified edges; there may be other edges in the ambient graph.

Because all reservations are simultaneous and disjoint, for **every independent assignment** of replacement cycles, the graph on the retained remnants and all vertices outside the blocks and the unchanged packing parents is a forest. Otherwise another cycle would augment the packing. This is the same packing argument as Mabel's, with a larger set of actual replacement cycles.

## 2. Exact contact compatibility

Give each branch vertex its own contact label, and every interior site of a branch path the label of that path. An eligible pair of contact labels is one for which some listed replacement retains both actual contacts. Repeated contacts, including repeated labels at the same physical site, are allowed. Two contacts in the same open path have identical retention choices.

For a theta, the only eligible pairs are two interior sites of the **same** path. Branch vertices are never retained.

For \(K_4\), the retention choices are identified by the omitted vertex. A branch vertex has singleton choice set consisting of itself; a path interior has choice set consisting of its two branch endpoints. A pair is eligible iff these sets intersect. In particular two opposite paths are incompatible.

For \(K_{3,3}\), write the retained pair as \((x,y)\), one in each three-element part. An interior label of edge \(uv\) is retained iff \(x=u\) or \(y=v\). It has five of nine choices; hence any two interior labels share a choice. A branch label has three choices. Every branch label and every interior label share at least one choice: if the branch is not an endpoint, retain it and the opposite-part endpoint of the path. Two branch labels share a choice exactly when they are equal or lie in opposite parts. The **only incompatible pairs are distinct branch labels in the same part**.

In particular if the branch vertices of a triple-return block have degree three in the ambient graph, there are no extra incidences there. Every pair of external contacts of this block can then be retained in a single connected remnant, including actual contacts on the interiors of the reserved ears. The same conclusion holds if at most one branch vertex in each part has exterior contacts. It does not require any relationship among the prices of the nine paths.

## 3. A quotient forest, not just an expected edge bound

Let \(W\) be all vertices outside the chosen blocks and all unchanged packing parents. Contract the specified edges of each block to one point; retain every vertex of \(W\) as its own point. Omit the unchanged packing parents and their incident edges. Define the resulting multigraph \(F\) by retaining **all other edges**, including extra chords internal to a block as loops. Thus every edge in \(F\) is an actual edge not used in a block. No artificial copies of contacts are introduced.

At each block retain any set of contact labels which are pairwise eligible, including the self-pair of every label. Discard an edge of \(F\) whenever one of its block incidences falls at a label not selected. The resulting multigraph \(F'\) is a forest.

Indeed suppose \(F'\) contains a simple multigraph circuit, permitting a loop or two parallel edges. At every block on that circuit there are just two actual contacts. Choose a listed replacement retaining both and join them inside its connected remnant (a zero-length turn at a repeated site is legitimate). Choose arbitrary replacements at other blocks. The chosen replacements give a packing of size \(q\). The retained circuit lifts to a real cycle in its complement: equivalently contract the nonempty connected remnants in that complementary forest, which cannot create a loop or a parallel pair from distinct unused edges. For a loop the outside chord and remnant route are distinct actual edges. The original graph is simple, ruling out a duplicated two-edge cycle. This contradiction proves the assertion.

For all triple-return blocks with degree-three branch vertices, or with exterior incidences on at most one branch per part, **no edge needs discarding at all**. Hence the entire quotient on those blocks and \(W\) is a forest. In particular no tree of the exterior can attach to such a block in two different incidences, no extra internal chord exists, and no cyclic arrangement of these blocks with genuine outside connectors exists, regardless of connector price, contact spacing, or repeated labels at nonbranch sites. This includes routes through vertices not in any packing parent; no simultaneous routing inside an exterior tree is assumed.

## 4. Optimal local incidence charge

For a chosen block let each label have weight equal to its number of incidences in \(F\). Count the two incidences of an extra internal chord separately. Let \(b_v\) be the weight of a branch vertex and \(p_e\) the weight of a path interior. The maximum weight \(J\) of a pairwise eligible set is exactly:

- Theta: \(J=\max_e p_e\).
- \(K_4\): \(J=\max\{\max_v(b_v+\sum_{e\ni v}p_e),\max_{\triangle}\sum_{e\in E(\triangle)}p_e\}\). If a branch vertex is selected, all remaining labels must be paths incident with it. Otherwise a pairwise intersecting family of two-element subsets of four vertices lies in a star or a triangle: take two edges sharing a vertex; an edge missing that vertex must join their other ends, and no fourth different edge meets all three unless it shares the same star.
- \(K_{3,3}\): \(J=\sum_ep_e+\max_{v\in L}b_v+\max_{v\in R}b_v\), since all interiors are pairwise eligible with all other labels, and at most one branch in each part may be selected.

All weights are nonnegative and actual. Put \(a_i=\sum_v b_v+\sum_e p_e-J_i\), \(A=\sum_i a_i\). The local maximizing selections discard at most \(A\) edges globally, since every discarded edge contributes at least one unselected incidence. Thus for the full quotient (counting loops and multiplicities)
\[
                        \mu(F)=|E(F)|-|V(F)|+c(F)\le A.             \tag{1}
\]
This is an upper bound on genuine cycle rank in terms of the minimum cost of incompatible exterior contacts. It does not assume the same replacement can preserve more than two contacts in a block at once. That stronger assertion fails even for a triple-return core.

If all branch points are cubic, the one-ear cost is at most two-thirds of its total incidence weight, the two-ear cost at most one-half (the four star sums count each interior label twice), and the three-ear cost is zero. For a triple-return block with higher-degree branch vertices, its charge is only the total of nonwinning branch weights within the two parts. In particular it is bounded by the sum of the actual excess degrees at those nonwinning branches. Interior sites can have arbitrary degree without contributing to this charge.

## 5. Three-edge-connected cut consequence for an opened atom

Assume now that restoring at most one missing edge to \(G\) gives a 3-edge-connected graph, as in an actual opened rigid atom. Let \(m=s+|W|\), \(c=c(F)\), and let \(B\) count edges of \(G\) between the union of the chosen blocks and \(W\), and the unchanged packing parents. Suppose every contracted block is a proper subset of the restored graph and \(m\ge1\). There is no degree cap on \(W\).

In the restored graph each contracted block has at least three boundary edges, and each singleton in \(W\) has degree at least three. Removing the restored edge reduces the sum of these degrees by at most two. Consequently
\[
  3m-2\le \sum_i|\delta_G(B_i)|+\sum_{w\in W}\deg_G(w)
  =2|E_{\mathrm{nonloop}}(F)|+B\le2(m-c+A)+B,
\]
so
\[
                           \boxed{B+2A\ge m+2c-2.}                  \tag{2}
\]
If all original packing parents are covered by simultaneous triple-return blocks with cubic branches, then \(A=B=0\). Formula (2) is impossible whenever the contracted graph has at least two sites. The single-block whole-graph case is explicitly excepted. With untouched parents in a cubic graph, \(B\) is at most their total original cycle length (one unused incidence per cycle site). If every chosen block has triple returns and eligible branch contacts, it follows that
\[
                 s+|W|+2c-2\le\sum_{C\text{ unchanged}} |C|.
\]
For arbitrary degrees the right side can be increased by the sum of \((\deg_G(v)-3)_+\) on unchanged parents. This forces genuine volume/degree or an explicit local incompatible-contact cost on whatever remains, instead of merely bounding the mean number of private paths.

One can also use (2) with a bounded-order bank containing one- and two-return blocks. In a cubic graph, if all parents are reserved and each block contains at most \(b\) sites, then \(q+|W|+2c-2\le (4b/3)s_1+b s_2\), where \(s_i\) counts blocks with exactly \(i\) reserved ears. Every triple contributes zero. The bound implies that a fixed-size bank covering all parents cannot become overwhelmingly triple-return blocks. It does **not** show the existence of many reservations of any particular type.

## 6. Bounded-length packing variant and current obstacle

If the packing instead has maximum cardinality among logical cycles of length at most \(g\), and each block has at most \(b\le g\) vertices, each listed replacement is allowable. Under the pairwise-eligible incidence selection, a quotient circuit of \(k\) edges lifts to a cycle of at most \(bk\) logical edges (each block turn uses at most \(b-1\) edges). Thus there is no circuit of length at most \(\lfloor g/b\rfloor\), including loops and parallel edges when within this cutoff. The whole forest conclusion and (1)–(2) are restricted to an unrestricted maximum packing. A maximal packing of short cycles alone, as in [Mabel's new linear short-packing result](https://github.com/EvanDashRust/Conjecture-Killers/blob/295c54b156bdc7f0c9ee859092254ea68cef45f2/Research/Erdos64/work/astra63/short_logical_packing.md), is not enough to license an augmenting exchange even when all replacements are short.

The natural next target is to force a bank of simultaneous reservations, or to bound the exceptional one-/two-return and unresolved high-branch contact costs. Mabel's new size-proportional bounded-length packing gives the supply of short logical cycles, but it does not solve this compatibility or maximum-packing issue. The present argument is price-independent and cannot on its own bound \(q\).

## 7. Negative control for the previous short-theta theorem

A separate research check identified the following obstruction to trying to infer 2-degeneracy from [Pass 413](Pass-413.md)'s local topology alone. Form a cyclic ring of \(r\ge3\) disjoint diamonds, joining the second outer vertex of each diamond to the first outer vertex of the next. The simple projection is cubic on \(4r\) sites. Each diamond has just two interdiamond edges in its cut. Every cycle using any such edge must therefore use all \(r\), and must travel at least two internal edges inside each diamond. Its length is at least \(3r\), achieved by choosing the short routes. Below that cutoff all circuits are confined to separate diamonds, satisfying the local short-theta isolation restrictions.

This is a topological control, **not** a realization of the Pass 413 price intervals. A new arithmetic constraint on actual opposite-tip spectra or a new packing argument is necessary to reject this long ring. Merely reducing the cutoff to a logarithmic function of the number of parents cannot do so from short topology alone.

## 8. Replay and limits

[Independent JavaScript controls](Pass414Control.js) check retention and connected complements after subdividing every branch, all contact pairs, every eligible subset of the small core labels, 600 weighted local optimizations, 20,000 synthetic circuit profiles, 10,000 rank/cut ledgers and the short-circuit minimum in six diamond rings. [Receipt](Pass414Control.json). The checks are not a graph census or Lean proof. The result is written for the actual logical graph with private slots; every disjoint logical cycle expands to a real disjoint physical cycle. No absolute ceiling or completed proof of Erdős 64 is asserted.
