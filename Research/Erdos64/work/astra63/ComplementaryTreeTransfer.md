# From the full complementary forest to a packing alternative

29 December 2026 UTC. This is a written extension of [the logical parent density theorem](LogicalParentDensity.md). It uses the complement of an actual maximum packing, including all free high anchors. The argument does not need a packing minimizing the number of high anchors.

For an opened atom under Vivian 364, let S be the high excess, d the marker deficit, and U the union of the parents of a maximum-cardinality logical cycle packing. Set L=|U|. Fix a>=0 and a range [D,R] with R=ceil(D (log_2 D)^a). Let L0 and L1 be the total lengths of the parents inside and outside that range, respectively. Thus L0+L1=L. Fix 0<epsilon<=1/3 and g=epsilon/32.

**Packing alternative.** For sufficiently large D, a dyadic-free atom satisfies

    (1/3-epsilon)L0 <= S+d+2L1+9L0/D+3(2L+S+d)/(gD).          (1)

If all the in-range parents have physical low greater than (1+g) times their logical length, replace 1/3-epsilon on the left by 1-epsilon.

In particular, as D grows, a packing concentrated in this range with L1=o(L) requires S >= (1/3-o(1))L. If S=o(L), at least (1/7-o(1))L lies outside the range. This applies even with arbitrary prices and no assumptions on the lengths of individual paths in the complementary forest. In a subcubic atom the same statement holds with S=0.

## 1. Two or three possible feet per private support

We need the following extension of LogicalParentDensity.md. A support may now have two or three feet, on different parents, and offer a genuine connector for **each** pair of its feet. Require the common cost bound separately on each pair. Each pair route must avoid the third parent, including its foot, and have open interior outside all parents. Different supports are mutually private, with distinct contacts. A given support is allowed to be used only once in a physical cycle. Write u for the number of two-foot supports and v for the number of three-foot supports. At most m supports contain any particular pair of parents. Under the same hypotheses on r,D,R,g, the same respective upper bounds in that theorem hold on 2u+3v.

Here are the changes to its proof. In the auxiliary graph use each support as a set of its two or three indicated vertices. During peeling and deletions count a support still having k vertices by max(0,k-1) in the edge part of the potential. Count it once in the degree of an incident vertex if k>=2. This makes the change on deleting one vertex exactly the change required by the peeling proof. Initially the support contribution u+2v is at least (2u+3v)/2. A retained auxiliary vertex of degree t still has at least t/m distinct neighboring parent identities, by the pair bound. The same random choice of end parents and the same bounds on deficient vertices work.

For chain interiors set aside **all** supports meeting an end parent, even supports still meeting two other parents. Loss of potential per selected parent is at most 2R, so the total extra potential loss is still o(Dn). As before, end choices are recorded prior to these exclusions and before removing deficient vertices. When growing a chain avoid every support also touching a previously visited parent of that chain. This excludes at most mK incident supports at the current vertex. Count a remaining support once by its exit contact and use any one of its remaining other vertices as the next vertex. The signed shift construction only chooses one exit. No support is used twice. A support used internally meets two parents of this chain, so after deleting all its K parents the support cannot be used in any further chain.

When recording the t choices of distinct end parents on each end of an interior chain, use only one connector to each possible end parent. A candidate support may now occur in two different lists, if it has two interior feet and one end foot. In any such list that support names just one end parent, so the chance that two different lists both select it is 1/t^2. A list has at most t choices, hence the chance that its selection conflicts with a selection in any different list is at most 1/t. A support with two end feet has only one interior foot, so it cannot be used by two different lists. Each possible end parent is still listed at most 2R times, since a given incident support can appear in at most two lists. The earlier estimates for loops, repeated pairs and conflicts now discard in expectation at most

    (1/t + 4R/t^2 + 2/t) times the number of chains,

which is o(1) times their count. Keep at least half as before. All remaining connector supports are genuinely private. No change to the price or final cycle argument is necessary. In particular this proof never supposes that three pairwise disjoint routes can cross a single degree-three junction.

## 2. Clipping and partitioning the true exterior

The complement F of U is a forest by maximality. Preserve the two packing incidences at each packed high anchor. At every high anchor discard exactly its excess incidences, leaving it cubic. All these deletions are possible simultaneously because high anchors are independent. The resulting real logical subgraph has maximum degree three. Its total degree deficit from three is exactly d+S, since each deleted edge costs one at its opposite low endpoint. Write d_U and d_F for the parts of that deficit on U and the remaining forest. The forest is still induced on its surviving edges in the clipped graph.

The packed parents now have L-d_U surplus incidences. Treat a direct edge joining two packed vertices outside their packed edges as one support with two contacts. For each complementary tree T of order f_T, adjoin one formal leaf for every boundary edge, retaining the actual attachment site in T. The leaf is only a bookkeeping device for the packed contact at the other end of that boundary edge. The number of such tokens is

    k_T = f_T + 2 - d_T,

where d_T is the clipped degree deficit on T. A tree with exactly one token costs one lost contact, and then d_T>=2. The total number of contacts on trees with fewer than two tokens is at most d_F/2.

Any subcubic tree with at least two designated token leaves can partition them into groups of two or three whose minimal connecting subtrees are vertex-disjoint. Root the tree and pair tokens bottom up, passing at most one token upward through any vertex. At a nonroot with two unmatched child tokens pair them there and pass none upward. At the root pair two if possible. The resulting pair paths are disjoint, as a nonroot has at most two children and the paths never extend upward from a completed pair. If the root has three unmatched child tokens, combine those three right there. In the remaining odd case of one unmatched token, join it to a nearest completed pair path along a shortest path ending at the first used vertex. This path is disjoint from all other completed pairs. There is at least one pair since the original number of leaves in this case was at least three. One may root at a non-token if there is one. A tree consisting of a single edge between two tokens is paired directly.

Use the original logical paths, including the recorded boundary edges, for the resulting supports. The connector between any two feet of a three-foot support avoids the third contact. In a tree the minimal connecting subtree of a group uses precisely the union of its pair paths. Thus the sum of the support sizes in logical edges, including direct edges, is bounded by

    |F| + L <= 2L + d_F <= 2L + S+d.

The first inequality on the right uses sum k_T=|F|+2c(F)-d_F<=L. Even isolated vertices of the clipped forest satisfy the token identity.

## 3. Paying for discarded supports

Count in-range contact losses. Clipping and singleton trees cost at most d_U+d_F/2<=d+S. Every group touching an out-of-range parent costs at most two further in-range contacts for each out-of-range contact, hence at most 2L1 in total.

If a remaining support has two contacts on the same parent, select that pair as a return. The selected returns at any one parent have all contacts distinct and disjoint open interiors outside the original packing. By Alice's three-return bound they number at most three. To recall the proof, noninterlacing pairs close on disjoint arcs and would increase packing. Four pairwise interlacing pairs have cyclic order 12341234 up to naming. The pairs 1,2 close together on the two intervening arcs and the pairs 3,4 close together on disjoint arcs. These two real cycles replace one. The number of in-range contacts lost to groups with a same-parent pair is therefore at most 9L0/D.

Discard each support larger than gD in logical edges. The total loss is at most 3(2L+S+d)/(gD). In every surviving support, every chosen pair path has a physical integer interval with signed cost at most gD, by adding the actual slot intervals. Different supports do not use a common slot. The pair multiplicity bound holds on distinct parents by selecting their connector in each incident support. For an elementary bound m=25, any 26 such connectors have a subsequence of six monotone in the cyclic orders with fixed linear cuts, by the increasing-decreasing subsequence lemma. Pairing adjacent members gives three vertex-disjoint real cycles replacing the two parents. The sharper m=8 from Vivian's Pass 411 is optional.

There remain at least

    L0 - (d+S) - 2L1 - 9L0/D - 3(2L+S+d)/(gD)

usable contact endpoints. Applying Section 1, with the zero-in-range case trivial, proves (1) and its stronger version.

## 4. Boundary of the conclusion

The argument controls outlier **length**, not the number of outlier parents. Clipping can lose many contacts when the high surplus is large. The condition that outlier length be small is not known from the unrestricted first-failure hypotheses. The result directly excludes one large-packing regime that cannot be handled by merely replacing all three-foot supports with fixed pairs, since isolated vertices of the exterior could then occupy exactly the two-thirds threshold.
