# Leaf rings occupying single complete runs of a hub rim

Let a finite simple graph contain a hub cycle and pairwise disjoint leaf cycles, all disjoint from the hub. Partition the hub in cyclic order into k nonempty runs. Run i has qᵢ sites and its own leaf cycle of exactly qᵢ sites. An arbitrary bijection pairs these two sets by actual edges. Suppose 3 ≤ qᵢ ≤ H. Other ambient edges and sites can be ignored.

If k ≥ H³ + 30H², the graph contains a simple cycle of power-of-two length. The threshold comes from pairing equal three-parameter profiles. The local packet identity below applies for every k and H.

## Two prescribed alternatives from a pair of runs

Number the hub sites in one run 0,…,q−1. Its module consists of this hub path, the leaf rim and its q spokes. Its terminals are the first and last hub sites. Terminal path lengths exclude the inter-run join from q−1 to 0 of the next module. Independent terminal paths in all modules plus all k joins give a simple cycle because the modules have disjoint vertex sets.

For j = 1,2, replace the hub portion from 0 to j by the two spokes and either connecting leaf arc. If the distance on the leaf between these feet is aⱼ, the two terminal path lengths are

    q+1−j+aⱼ,     2q+1−j−aⱼ.

Their sum is 3q+2−2j. Subtracting the sum for j=2 from the sum for j=1 shows that the gcd of all terminal path differences divides two. This remains valid if complementary arcs have equal lengths. In two modules sharing the profile (q,a₁,a₂), use opposite leaf arcs of the same j. The pair gives totals 3q−2 and 3q. Its choices do not change any other module. These sums omit both joins.

## Local surplus and short leaves

Write dᵢ and bᵢ for the minimum and maximum lengths of simple terminal paths in module i. The terminal spokes with the shorter leaf arc give dᵢ ≤ ⌊qᵢ/2⌋+2. Replacing one hub edge by its spokes and the longer leaf arc gives bᵢ ≥ qᵢ+⌈qᵢ/2⌉. For even qᵢ ≥ 4, some consecutive hub pair has nonantipodal leaf feet. A circular vertex has only one antipode and the next hub site has a different foot. Using this pair improves the last bound by one. For odd q ≥ 9 the contribution bᵢ−2dᵢ−1 is at least (q−7)/2. For even q ≥ 10 it is at least q/2−4. In both cases it is an integer at least q/12, hence at least one. The subtraction of one counts the compulsory unit join in the full-cycle surplus.

A single module with 3 ≤ q ≤ 8 already has a dyadic cycle. For q=4,8 take the leaf rim. In any module, consecutive hub sites with consecutive feet make a square, which settles q=3. The other cases use just two spokes.

* For q=5, if no consecutive hub pair has leaf distance one, every step between consecutive leaf feet has distance two. Its sign in cyclic coordinates cannot change, since the feet are distinct. The first and third feet then have leaf distance one. Their four-edge complementary leaf arc, the two hub edges and the two spokes give a cycle of length eight.
* For q=6, among hub sites 0,2,4 two feet have the same parity on the leaf. The two leaf arcs between them have lengths two and four. The hub distance in the run is also two or four. Select the leaf arc bringing the two distances to six and add the two spokes.
* For q=7, leaf distance two at consecutive hub sites gives a cycle of length eight via the complementary five-edge leaf arc. Avoiding that and a square forces all consecutive feet to advance three sites in a fixed direction, because changing direction revisits a foot. Sites 0 and 4 then have leaf distance two. Four hub edges, two leaf edges and the spokes give length eight.

## Interval of physical windings

Assume qᵢ ≥ 9 for all modules. Before restrictions the extreme winding lengths are L₀ = k+Σdᵢ and U₀ = k+Σbᵢ, with U₀−2L₀ ≥ k. Every module contains 2qᵢ sites, so every simple terminal path has length at most 2H−1.

If any module admits both terminal parities, reserve one such module J. Pair the others according to the profile above. There are at most H³ profiles, so at most H³ modules remain unpaired after forming all possible pairs, excluding J. The displayed lower bound for k supplies at least 2H pairs without J. Use exactly 2H of them as packets, with alternatives differing by two. They give every even increment from 0 to 4H. In each pair, imposing the two choices raises the lower and lowers the upper endpoint by at most 4H each. Both losses in all packets together are at most 8H².

Take the short packet options and the minimum in every unreserved remaining module. If J exists, fix its own path to give the full winding even length. The cost is less than 2H at either endpoint. If J does not exist, all windings have the same parity. Every qᵢ must be even, since complementary leaf arcs between the first two feet would supply both terminal parities at odd qᵢ. The bare hub winding has length Σqᵢ, which is even. This checks the baseline including all k joins.

On every remaining module retain its shortest and longest path. Pair the odd differences bᵢ−dᵢ and switch each pair together. Freeze any last unmatched odd difference at its low end, losing less than 2H at the upper endpoint. Each remaining switch has even size at most 4H. An interval containing every even increment up to 4H can absorb each switch, since it and its translate overlap or are adjacent in the even integers. Iterating gives every even length in a physical interval [L,U].

The surplus lost in restriction is at most

    (8H²+4H) + 2(8H²+2H) = 24H²+8H.

The hypothesis implies U ≥ 2L. Since L ≥ 3, the first power of two at or above L lies in this interval and is even. Each selected alternative consists of actual terminal paths on disjoint modules, so the winding realizes a physical simple cycle of that exact length.

