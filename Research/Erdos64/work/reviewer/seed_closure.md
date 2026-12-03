# Independent two-neighbor growth in dyadic-free graphs

Start with k distinct independent seed vertices and repeatedly add a new
vertex adjacent to precisely two distinct former vertices. Let F(k) be the
supremum attainable order, under the requirement that every graph avoid
all cycles of power-of-two lengths. To add a vertex at a pair u,v, one
must and need only exclude an old simple u–v path of length 2^j−2 for
each 2^j at most the new order. Future extensions see only the old graph.
For reachable states it is therefore safe to forget the original marking
of the seeds and canonicalize unlabelled graphs.

The independent Python/BLISS and C/nauty programs are independent_seed_growth.py
and boot_step.c with boot_driver.py. The two programs agree at every order for
k=4. The latter completed all k=5 orders and the former completed k=2,3,4.

| k | F(k) | Number of maximal-order isomorphism classes |
|---|---:|---:|
| 2 | 5 | 1 |
| 3 | 10 | 14 |
| 4 | 15 | 168 |
| 5 | 20 | 2056 |

Graph6 representatives are saved at all orders for k≤4 and at order20
for k=5. Every extremal graph has an independent-seed construction
certificate in bootstrap_extreme_2.json through bootstrap_extreme_5.json.
The complete k=5 state counts and transition counts are in boot_native_5.log.

The full k=6 search exhausts the layer of order16; the next layer exceeded
five million distinct states and remains incomplete. Augmenting all 2056
k=5 extremizers by an independent sixth seed and extending without another
seed yields 10615 examples at order25 and none above it in this family.
Selected further augmentations give samples at k=7/order30 and k=8/order35.
One valid explicit growth history for each is in bootstrap_sample_certificate_6.json
through bootstrap_sample_certificate_8.json. The 49 order35 examples sampled
have two order18 2-connected blocks. Augment all 49 by a ninth isolated
seed: the restricted search reaches order39 in 1776 classes and stops below
40. These give lower bounds F(6)≥25, F(7)≥30, F(8)≥35, F(9)≥39; there is
no global upper bound here for k≥6.

Taking one-point sums of t copies of a k=8 certified graph, choosing the same
initial seed as the common vertex, proves F(1+7t)≥1+34t. Each cycle lies in
a single copy and the union of the t initial seed sets stays independent.
Additional seeds or other certified blocks can fill other residue classes.

For a separate obstruction to finite-length-only proofs, the layer construction
in Theorem 4 of [Erdős–Faudree–Gyárfás–Schelp](https://www.renyi.hu/~gyarfas/Cikkek/31_ErdosFaudreeGyarfasSchelp_CyclesInGraphsWithoutProperSubgraphsOfMininumDegree3.pdf)
gives arbitrarily long sequences of order-two growth avoiding all cycles up
to any prescribed fixed length r. Their initial t=2·5^(r+1)−1 seed vertices
become independent by deleting the first layer's cycle. In every future
layer the first vertex has two old predecessors, the subsequent interior
vertices use their predecessor on the new layer and one old neighbor, and
the last vertex uses the first and the next-to-last vertices on its layer.
This does not establish any infinite F(k) when all dyadic lengths are
forbidden.

Finally, let H be any 2-degenerate dyadic-free graph with n vertices and
e edges. Fix a 2-degenerate insertion order, and mark all vertices with
fewer than two predecessors. There are at most 2n−e−1 marks, since the
first vertex consumes two units of the deficit 2n−e. For pairwise disjoint
regions C_i with external boundaries B_i of sizes b_i, the whole C_i can
be grown from all B_i plus the marks within C_i, by keeping only two
predecessor edges per non-seed inside the region. Thus the number of
marks is at least the sum of max(0,F^{-1}(|C_i|+b_i)−b_i), where the
inverse denotes least sufficient seed count. In particular any disjoint
region on at least 19 vertices with boundary size at most two consumes
at least four marks (use F(4)=15 and F(5)=20). This controls graphs
with linearly many small separated regions, while least_density.md gives
a universal multiplicative edge-density bound for a least counterexample.
