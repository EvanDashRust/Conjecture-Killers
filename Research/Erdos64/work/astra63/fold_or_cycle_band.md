# A bounded terminal comparison or a fixed cycle band at arbitrary order

31 December 2026 UTC. Written consequence of [the local band calculation](local_cycle_bands.md) and [the absolute chorded quota](absolute_chord_quota.md). A one-contact obstruction can be charged here at an explicit order **before** assuming any comparison. The packing constants are not numerical.

## 1. Dichotomy

Fix \(L\ge4\) and put
\[
          P=L^2,\qquad F_L=(3P+10)^{P+3}.
\]
There are \(K_L,C_L<\infty\) with the following property. In any finite simple dyadic-free graph G, let Z include all vertices of degree below three and hit all cycles of lengths in \([L,K_L]\). No connectivity is required. Call a witness a connected simple dyadic-free graph of minimum degree at least two with at most two bivalent vertices. Allow **one** of its vertices to be missing when embedding it as a subgraph. Use only witnesses of order at most \(F_L\) with the following extra conditions.

* There is a distinguished vertex a, the one allowed to be missing. The remaining support is a subgraph of \(G-Z\), of circumference less than L.
* Each neighbor of a in the witness has an original G edge out of the support. These outside sites need not be common. The witness itself has its own single a, and must pass the dyadic exclusion after that identification.

If t is the size of any maximal family of these witnesses disjoint on their **remaining physical supports**, then
\[
                            |G|\le C_L(1+|Z|+t).
\]
There is no degree constraint on G or on the removed contacts. In particular on a growing sequence with a sublinear number of low sites, one of two families has linear size. These are the disjoint cycles in the band and the bounded folded obstructions with disjoint supports. To see this use as Z the low sites and the vertex union of a maximal disjoint packing in the band. This is an alternative to the [minimum-order band theorem](bounded_interval_packing.md). The latter gives the band alone with the comparison available there.

## 2. A finite pruning at one attachment

Here is the precise source of the witnesses. In a residual induced graph obtained by deleting a set Y of actual sites of G take a nonbare short class C near an eligible site, with the local gap geometry of [local bands §2](local_cycle_bands.md#2-the-local-incidence-tree). It is 2-connected, has circumference below L and every simple path therein has length at most P. Suppose it has at most one physical vertex with incidences to other classes, denoted x if present. Every other site has its entire residual star in C. Suppose no site here sees two Y labels. Mark each site with a Y neighbor. Suppose further that no simple path between distinct marks in C has length \(D-2\) for a dyadic D. In fact we need only \(D\le P+2\).

Use all marks other than x. When there are at least two, adjoin a single new vertex a at these marks. The resulting graph J is simple and dyadic-free. Every site other than a and the possible x has degree at least three, and those two have degree at least two. If there are three or more indicated marks, only x could be bivalent. If x is absent or of degree greater than two in C, only a could be bivalent.

If there are fewer than two indicated marks, C itself has at most two bivalents, since Y contains all original low vertices. The same conclusion holds if C has **two** ports and there is no interior mark. In these cases set \(J=C\) and designate any old vertex as a. Its own incidences in G verify the exterior-neighbor requirement on deleting it. Thus both the one-port and the unmarked two-port obstructions are included. For a 3-connected G these latter alternatives with an unmarked nonempty interior were already impossible by connectivity when Y has at least three members.

Take an undirected depth-first search tree in J rooted at a. Its height in edges is at most \(P+1\), since the rest of any root path is in C. At each site v designate any \(\min(3,\deg_J(v))\) of its incident edges. Retain a, and repeatedly include the paths in the tree to every designated neighbor of a retained vertex. Equivalently retain the ancestors too at every inclusion. Each retained vertex has its designated neighbors in the final induced subgraph. A child subtree of v can first be entered only on the demand of v or one of its ancestors, since all edges of J have comparable endpoints in this tree. Thus at most \(3(P+2)\) children per vertex are kept. The final graph is connected, is dyadic-free as a subgraph, and has order at most \(F_L\). The condition on physical exterior edges holds at every retained neighbor of a by its Y incidence, or by the original edge to a if a was a physical site. This proves the bounded obstruction, including its one-bivalent strengthening in the indicated cases. Even at large unbounded degree there was no assumption bounding the original class order.

## 3. A uniform-root argument with only bounded physical tests

If the dichotomy failed, take \(n=|G|\to\infty\) and upper cutoffs tending to infinity with \(|Z|+t=o(n)\). Put Z, the physical supports of the maximal witness family and three additional sites if needed into Y. Increasing Y by at most \(o(n)\) more vertices ensures uniformly integrable degrees of the residual induced graph \(B=G-Y\). For completeness the [Liu–Montgomery bound](https://arxiv.org/abs/2010.15802) gives a uniform linear bound on the edge count. Pass to convergent degree frequencies and take a slowly increasing threshold with the degree-weighted errors below the threshold tending to zero. Add the sites above the threshold to Y. Fixed-radius neighborhoods in B of any set of \(o(n)\) vertices now have order \(o(n)\) by iteration. In particular the orders of the B balls at a uniform surviving vertex are tight at each fixed radius. Otherwise there are fixed-radius neighborhoods of a vertex in a vanishing-proportion high tail covering positive mass. Explicitly, for a given ball radius first choose a fixed degree threshold whose violating vertices have sufficiently small neighborhood of that radius, using the uniform small-set bound at each iteration. Each remaining ball is bounded by that fixed degree and radius.

Mark sites of B seeing Y. For each fixed power D from two through \(10^6 P^2\), take a maximal family of D-edge paths between different Y labels with disjoint open interiors in B. At every tested price the number is \(O(|Y|)\), since the projection is simple by the doubled-price test and is dyadic-free by the common multiplier, so the same external linear bound applies. Let E be the union of all these open interiors. Then \(|E|=o(n)\). Off E no vertex sees two Y neighbors, so every site has degree at least two in B and every bivalent is marked. No path in \(B-E\) between two distinct marks has length \(D-2\) at any of the indicated dyadics above two. The two actual Y edges would close a physical forbidden cycle or extend a maximal family. We use E as a flag, without removing edges in forming the classes.

By the absolute chorded quota there is a fixed positive fraction of roots in B lying on cycles of length less than L. Indeed every bounded chorded cycle of that theorem missing Y must be short, once the upper cutoff reaches its absolute threshold. The union of Y and the short-cycle sites in B hits all those chorded cycles in G. Call the positive fraction \(\epsilon\).

Use \(W=10^{11}L^6\) as in [local bands §1](local_cycle_bands.md#1-local-form). By the fixed-radius tightness choose a finite M so that at least \(\epsilon n/2\) short-cycle roots have W-ball order at most M. This is **before** choosing r. Fix r arbitrarily large and require the original upper cutoff above \(K=200r\ell P\) of that note. Thus B has no cycle in \([L,K]\). For large members of the sequence at least \(\epsilon n/3\) of the indicated roots are also farther than K from E.

The proof of (2) in that note works at these roots. Here are all the checks replacing its common-apex and boundary assumptions.

* Every class used in a local incidence tree lies within K and avoids E. A bare class has two ports by the local degree-two bound. A nonbare class with at most one port gives the obstruction in §2. Its remaining support lies in B and misses all the previous witnesses, contrary to maximality.
* In a nonbare class with just two ports the nonport sites cannot all be unmarked by the second alternative of §2. Every nonport bivalent in any class is marked, and the two- and six-edge tests there hold.
* The only other marked closure in the proof is on a degree-two chain. It uses a path between two distinct marked sites of tested power price including the two appended incidences. The largest possible power there is below \(80000P^2\). It is already prohibited by E. None of these tests uses two different actual Y labels as a fictitious single vertex on an unbounded path.
* The remaining projection uses actual simple circuits in the residual B with no added vertex. It is unchanged.

Consequently \(\epsilon/(3M)\le C K^6 2^{-r}\). Since K grows only linearly with r and M was fixed independently of r, this fails at a sufficiently large fixed r. This proves the dichotomy.

### What this reduces

If a three-connected sequence has no positive-density packing in any bounded band above the fixed threshold L, a bounded-order folded obstruction of the displayed kind is therefore unavoidable with positive density, even after deleting an arbitrary \(o(n)\) set of proposed labels. The bound on its order is explicit in L, regardless of the unbounded graph orders. The argument does not prove that such a two-defect obstruction is impossible. If every such small comparison is independently excluded for that L, the same proof forces the band without an assumption on the order of G. The effect of the T3 hypothesis is to charge a **single** missing terminal direction to a real finite obstruction before interpreting the rest of the graph as an activated hierarchy.

## 4. A finite obstruction specific to the marked class

The proof actually needs to exclude only the **unpruned** class C in §2. It is 2-connected. Apart from a possible single site x, all its bivalents extend by one direct edge to the common apex without creating a dyadic cycle. It is enough that the original folded test holds, since one may ignore every spoke at a site that is not bivalent in C. The circumference restriction applies to C **before** adjoining the apex. The next independent search tests precisely this form, imposing no degree or order cap in the mathematical claim.

For clarity, fix the circumference c of C and start from any one of its longest cycles, labeled in cyclic order. At every stage keep a partial 2-connected subgraph containing that initial cycle. A frozen site is required to finish bivalent in the target C. Freeze it as a marked bivalent or spend the single exception at it. Two marked bivalents with a simple path of length \(D-2\) between them are prohibited at all times. Only real paths of the partial graph are used in this test.

At any remaining site u of current degree two, there are precisely the following possibilities to check.

1. If u still has degree two in the completed block, freeze it in one of the indicated ways.
2. Otherwise take an additional edge at u in the completion. If its other end is old this is a chord of the partial vertex set. Otherwise the component of new vertices reached by that edge has another old contact v, by 2-connectivity. Follow the given edge through this connected component to a different old vertex v with no intermediate old vertex. Add just this ear, labeling its internal sites consecutively. The target still admits the enlarged partial embedding.

No ear reaches a frozen site. Every ear has length at most \(\lfloor c/2\rfloor\), since its ends have an old path of length at least \(\lceil c/2\rceil\). To obtain that path join them disjointly to the original cycle and use the longer arc between the first contacts. Zero-length links are allowed. For any simple old u,v path of length i, a proposed length j must have \(2<i+j\le c\) with \(i+j\) not a power of two. The excluded sum two is exactly the duplicated edge case. These tests apply to every old path, including ones passing frozen sites. The partial graph stays 2-connected after adding the ear.

The [checker](check_marked_circumference.cs) recomputes every forbidden marked pair by path search, skipping just the first marked starting site since all other marked starts test it as well. For a free pivot it tests the possible mark status by the same path search. To obtain the complete ear list it runs simple-path DFS from the proposed starting site, intersecting a mask at each possible endpoint with the lengths surviving the test above. A row may stop as soon as all its masks are empty, since future intersections cannot restore any entry. It chooses a free pivot with fewest legal moves, skipping a row or stopping its count once a previous choice is at least as good. All branches at the chosen pivot are tried. A branch satisfying every degree demand aborts as a candidate, never as a negative conclusion. Storage and diagnostic node limits also abort the program. Thus a normally completed negative row is independent of an assumed bound on the order of C.

## 5. Unconditional fixed band starting at 17

**Computer-assisted corollary.** There are absolute \(K,C<\infty\) such that in every finite simple dyadic-free graph G, with d sites of degree below three, every vertex set S meeting all cycles of lengths in \([17,K]\) satisfies
\[
                              |G|\le C(d+|S|).
\]
In particular a graph of minimum degree at least three under dyadic avoidance must contain a positive linear number of vertex-disjoint physical cycles of length **at least 17** and at most K. There is no connectivity, maximum-degree or order restriction. The value of K has not been evaluated.

The [complete search rows](check_marked_circumference.txt) cover \(3\le c\le15\) with 2,663,479 visited states. Power lengths are immediate exclusions, including 16. In the one- or zero-port case of §2 this rules out the original C of circumference below 17. With two ports and no interior marks, C has at most two bivalents. Declare one as exceptional if necessary and the other as a lone mark, also ruled out by the very same test. Thus repeat §3 for \(L=17\) without removing any witnesses. It gives \(|G|\le C_0(1+d+|S|)\) for some \(C_0,K_0\). The exclusion here concerns the **original block** before pruning. It is unnecessary to exclude the whole larger witness class of §1.

Enlarge K past \(C_0,K_0\). If \(d+|S|=0\), then the whole graph has at most \(C_0\) vertices and every cycle would have length at most 15. In a nonempty component take a leaf block, or the component itself if 2-connected. A leaf bridge is impossible by minimum degree and there is a cycle. The block has at most one bivalent, a possible joint, contrary to the search. This removes the additive constant, with \(C=2C_0\). Taking S to be the vertex union of an inclusion-maximal disjoint packing proves the claim about cardinality.

## Reproduction and scope

Compile the C# source with optimization and run the resulting executable with arguments \(\texttt{3 15 8000000}\). The last argument is an abort threshold **per row**. The receipt joins separate runs through 14 and on 15. An initial run on 15 hit a diagnostic limit of one million states. It was rerun to normal completion at the higher allowance. A fresh whole-range run at the higher allowance reproduced all columns of that receipt. The columns are circumference, visited states, added ears, failures at a frozen pair, empty pivot lists, greatest depth, peak order and successful completion status. The [independent small-row comparison](check_fold_or_cycle.py) checks the exact search counters through nine by direct path enumeration using NetworkX and tests depth-first pruning on small graphs. See [its receipt](check_fold_or_cycle.txt). The search does not exhaust every larger graph beyond those forced by the partial-embedding proof. No proof-assistant verification of the computation or the asymptotic ingredients is asserted.
