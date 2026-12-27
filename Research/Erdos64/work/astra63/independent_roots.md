# Prescribed paths behind independent roots in arbitrary degree

This is a finite use of [vertex-word weights](colored_forests.md) that retains **arbitrary actual root paths simultaneously**. It does not split high sites or assume that two trails sharing a high site concatenate simply. It is effective in particular at a least one-defect graph, where the even-degree sites are independent. No growing-order assumption enters.

## Statement

Let G be a finite simple graph without dyadic cycles. Fix an independent set R of sites, in any chosen total order. They will be the roots. They need not all have the same degree. Suppose \(\mathcal Q\) is any family of edge-disjoint simple paths between distinct roots, using each site as a path endpoint at most once. Paths may pass through other roots and may share sites internally. The empty family is allowed.

There exists a choice of edges D with complement F and the following properties.

1. F is a spanning forest with at most one root in each tree. Each tree without a root contains an even number of sites of odd degree in G. If R consists of all the even sites, this means its rootless trees have even order.
2. D is partitioned into open trails, with the ends of all trails distinct. Each prescribed path in \(\mathcal Q\) occurs whole and consecutively in one of these trails, up to reversal. Several can occur in the same trail.
3. There are at most \(\max(0,|R|-1)\) exceptional trails. Every nonexceptional trail is a **simple path** of edge length \(2^j-1\), \(j\ge1\). One can instead require the nonexceptional lengths \(2^j-2,\ j\ge2\).
4. Every exceptional trail has at least one marked end in R. Starting at that end it reaches a strictly earlier root on a nonempty marked segment. There can be one such segment at each end, disjoint in the sequence of vertex positions. Thus no marked end is the first root, and the marked ends at different trails are distinct.

The choice is made for the entire prescribed family. A different choice can be needed for a different order of R or a different length convention. In arbitrary degree a marked trail may itself repeat vertices. No price on a nonsimple trajectory has been certified as a simple cycle. The original prescribed paths are literal simple subpaths.

An additional price description controls the exceptional segments. Use the first length convention in item 3. Each such segment splits in order into nonempty blocks of vertex positions. A block is either exactly a prescribed path word or has order \(1,3,7,15,\ldots\). The whole trail apart from its marked segments has order a power of two or zero. Count each ordinary connecting edge between consecutive blocks or segments in the original order; no contraction is used. If b ends in total are marked, the total number of blocks inside their marked segments is at most
\[
                    \sum_{x\in R}\left\lceil d_G(x)/2\right\rceil-b .    \tag{1}
\]
This bounds the number of pieces and not their lengths. For the second length convention interchange the two lists of vertex orders.

## A transformation on words

Use concatenation of word weights with unit constant. For a circular word the cyclic transform sums over nonempty cut sets, multiplying the values on the resulting blocks. It adds on products of weight series, by [the block calculation](colored_forests.md#the-word-calculation). Inversion is by geometric series in the part of positive order. All coefficients below are in characteristic two. A star on a word weight denotes reversal, and \(\mathbf v(P)\) denotes the ordered vertex word of an oriented path or trail.

Start with
\[
                 A_0=1+T,\qquad B_0=A_0^{-1}=T/z,\qquad
                 T=z+z^2+z^4+z^8+\cdots
\]
as scalar series by word order. Interchanging \(A_0,B_0\) gives the other length convention. Both have cyclic transform the power indicator on **every** circular word. Both have value one on singletons.

Assign any desired reversal-symmetric values \(\xi(w)\) to the words w of nonempty open physical trails whose two distinct ends are in R, including nonsimple trails. There are finitely many actual trail words. We will construct
\[
                       B=M B_0 M^*,\qquad A=B^{-1}                \tag{2}
\]
so that
\[
             B(w)=\xi(w)\quad\text{for every such word}.           \tag{3}
\]
The only permitted nonempty coefficients of the unit series M are on words starting at an earlier root and ending at a later one. One can take M zero on all nonempty words other than actual oriented trail words of this kind.

To see (3), run through words of increasing order in the indicated orientation. A target word w has just one yet undetermined term, \(M(w)\), in the first equation of (2). Its reversed coefficient is absent by orientation. Every other term uses only shorter words of M. Define \(M(w)\) to give (3). Reversal symmetry gives the other reading of w. This is an identity using no division.

No nonempty coefficient of M can occur in a circular segmentation with nonzero product on a physical closed trail. Every joining edge between the blocks, including the edge closing a single block, would need both ends in the independent set R. Thus the cyclic transforms of M and \(M^*\) are zero on even the nonsimple physical closed trails. By the product formula the transform of A there is still the power indicator. A has singleton value one. Also on every actual nonempty trail word the series \(M^{-1}\) agrees with M, since two nonempty M blocks cannot be consecutive on that word. Both facts depend on the actual adjacency test, not on any assumption that formal vertex words never repeat a site.

## The forest and the rooted trail sum

The weighted objects on the forest side are the choices in items 1 and 2 without the prescriptions, assigning to each open trail P the weight \(A(\mathbf v(P))\). At any site of D the transitions pair its D incidences, leaving a single loose incidence just when its D degree is odd. Thus no two loose ends can coincide at a site. On the other side take all edge-disjoint collections of nonempty open trails with distinct ends among R and give each trail its B weight. Then
\[
       \sum_{D,\ {\rm pairings}}\prod_P A(\mathbf v(P))
               =\sum_{\text{rooted trail families}}\prod_Q B(\mathbf v(Q)).
                                                                    \tag{4}
\]

Here are the details in high degree. Start with unmarked edges D and any complementary edges F. Instead of the forest requirement sum over selections \(Y\subseteq F\) such that \(\partial(D\cup Y)\subseteq R\), using the odd-degree boundary. The number is odd precisely at the forest requirement. A cycle of F permits a toggle. On a tree the target vertices among its roots must have cardinality of the same parity as the original odd sites in the tree. This follows by summing the incidences of F within the component. Two or more roots give an even number of choices, and one or none gives the stated rule. Each feasible boundary has a unique Y in the forest.

Fix \(S=D\cup Y\). Pair its incidences at each site, leaving one loose at the sites of \(\partial S\). Mark the edges of Y. Consecutive unmarked runs receive the weights of their vertex words. A singleton vertex between consecutive marks has weight one. No wholly unmarked closed trail is permitted. For fixed unmarked-to-unmarked turns, at a site let a be the number of remaining D incidences and b the number of available marked incidences, counting one dummy for a prescribed loose end of S. The number of completions is \((b)_a(b-a-1)!!\), zero when impossible. As a and b have the same parity, this count is odd precisely for \(a=0,1\). Hence these sums agree with the required loose-incidence convention on D. The unmarked runs, including their actual vertex words up to reversal, are unchanged by the choices of turns across the cuts.

Now fix the full pairing on S before summing over the marks. An open trail has all cuts into vertex words available; its sum is \(A^{-1}=B\) on its actual word. A closed trail contributes only its power indicator by (2). Group the closed trails by their own edge sets, keeping all open trajectories fixed. A nonsimple closed trail cancels: at a site of degree \(2d\ge4\) in its edge set, the other pairings fixed, the number of completions to one tour is zero or \(2^{d-1}(d-1)!\). The length, hence the weight after summing all cuts, is independent of this choice. Simple closed trails at a power are excluded by hypothesis. Only the rooted open families remain, proving (4). This cancellation does **not** replace a nonuniform open weight by a function of the length alone.

## Isolating an arbitrary prescribed family

Give a different variable \(x_Q\) to each member of \(\mathcal Q\). In (3) assign this variable just to the exact two readings of that path, and assign zero to all other rooted open trails, including nonsimple ones. The right side of (4) is
\[
                         \prod_{Q\in\mathcal Q}(1+x_Q).
\]
This uses the actual edge disjointness and distinct endpoint roles of the input family. Hence the joint coefficient is one, also for the empty prescription. The same device isolates arbitrary finite lists of candidate paths with conflicts: in that case the nonzero monomials count precisely the sublists with no shared edge and no repeated end. Terms with common internal sites are permitted.

Expand the left side by the two possible end factors in
\[
                       A=(M^*)^{-1} A_0 M^{-1}.
\]
Each nonempty such factor marks one end, and reads from that end inward as the reversal of an M word. Thus its outer site is a later root and its last site is an earlier root. The middle scalar word of each trail, after the zero, one or two marked segments have been removed, is either empty or of power order. All marked ends are distinct among the trail endpoints, and the first root is not one of them. Thus at most \(\max(0,|R|-1)\) ends get marked.

In evaluating an M coefficient by (2), a contributing term is either its designated value \(\xi\) or a split into smaller M words (possibly reversed) and a \(B_0\) middle. This recursion terminates. A variable \(x_Q\) occurs only by selecting the actual path word Q. Hence the joint coefficient requires every Q to be present literally as a consecutive subtrail. No new routes are manufactured by a rearrangement of prices.

For the additional bound (1), in any nonempty marked word with s root occurrences, counting vertex positions with multiplicity, the recursion gives at most \(s-1\) nonempty blocks. For a single target or scalar block this holds since both ends of the word are roots. With one proper M subword the remaining part contains at least one more root, at the other end. With two M subwords their bounds sum to at most \(s-2\), so the intervening scalar word fits as well. The orders of the latter blocks are from \(B_0=T/z\). The argument also covers an empty intervening word, though two nonempty root blocks cannot be adjacent in the graph. Across all trails a root occurs internally once per pair of its paired incidences, with at most one further loose occurrence. The total is at most \(\lceil d_G(x)/2\rceil\) at that site.

Finally every unmarked trail has weight given just by \(A_0\) on its whole word. Keeping the marked trails and all choices inside them fixed, a nonsimple unmarked one cancels by edge set and endpoints. Add the artificial closing edge in that count only, and use the same even completion argument as for closed trails. No cancellation is claimed on a marked segment of arbitrary weight. Consequently at least one contributing choice has every unmarked trail simple. This proves all the assertions, including occurrence of all input paths in the same edge system.

## Exact scope at a finite minimum

At the actual [one-defect minimum](terminal_comparison.md#exact-reduction), minimized by order and then edges, the even sites are independent. Distinct high sites cannot be adjacent, by deleting their edge. If a bivalent is present both its neighbors are cubic, by deleting the bivalent otherwise. Thus we may use **all** even sites as R. With \(\sigma=\sum_x (d_G(x)-3)_+\) and \(\epsilon\in\{0,1\}\) the number of bivalents, (1) is at most
\[
                                2\sigma+\epsilon-b ,
\]
since \(d/2\le2(d-3)\) for every even \(d\ge4\). If \(R\ne\varnothing\), then \( |D|\ge |E(G)|-|V(G)|+|R|\), counting edges on the left, since the complementary forest separates every root. These charges concern actual sites and still allow long exceptional segments. The theorem also applies to any other independent set, without a degree requirement at the roots.

There is an exact terminal test in arbitrary degree. In the dyadic-free graph obtained by removing the actual bivalent, take the two nonadjacent terminals as R. Assign zero to all nonsimple trails, and assign a separate variable to each simple path between the terminals of length \(2^j-2\), \(j\ge2\), zero to the rest. The right side of (4) is one plus the sum of those variables, since only one pair of roots is available. If the terminals are adjacent, one can instead append a single leaf at one and test the paths between that leaf and the other terminal at lengths one higher. This does not add any cycle and is only a counting argument. No order comparison on the augmented graph is made. In the cubic branch one may use a pair of nonadjacent neighbors of a removed vertex in the same calculation.

Thus the open coefficients distinguish the individual physical paths even at arbitrary branching. The formula states an exact transfer, not a reason that the target family has a member. A further argument must exploit full degree or the minimality comparisons to force one of these coefficients, or to contradict an actual simultaneous forest witness.

## Verification

Run `python -B check_independent_roots.py`. The [checker](check_independent_roots.py) computes the ordered trail coefficients recursively, builds the actual forests and local transitions independently, and compares their binary sums with the target on small dyadic-free graph systems. It includes shared internal sites, nontrivial free pairings and labels above degree three. The [receipt](check_independent_roots.txt) is separate from the proof.
