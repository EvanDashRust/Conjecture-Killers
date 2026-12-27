# Pass 283 — Polynomial fragmentation of the actual minimum, growing strict cores, and Mabel's effective M ceiling

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This is upper-side work, no lower-bound census. Conditional on the principal written expander-path deletion theorem, a sufficiently large actual minimum admits a whole recursive separator decomposition of polynomially sublinear width and total separator cost. It also contains polynomially many polynomially growing physical strict cores, not merely bounded cores for every fixed strictness.

## 1. A reusable balanced-separator budget with inherited damage

Use [expander path deletion](https://github.com/EvanDashRust/Conjecture-Killers/blob/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3/Research/Erdos64/work/astra63/expander_path_deletion.md) as in Pass 282. Let X be finite simple dyadic-free, of order u>=2R^2000 with log_2(2u)<=R sufficiently large. Let B contain every site of degree below three. In using this as an induced region of a bigger graph also require that all stars off B are the true original stars. Assume the one-defect comparison through 2000R^2. Suppose

    b=|B| <= u/(20R^2).

There is a physical separator Y dividing the vertex set into U, Y and W with no edges U-W, such that

    2u/7 <= |U| <= 9u/14,
    |Y| <= 9u/(14R^2),
    X_1=X[U union Y], X_2=X[W union Y],
    2u/7 <= |X_i| <= 5u/7.

Both child regions have the original stars away from their new boundary sets B_i=(B intersect V(X_i)) union Y.

**Proof.** Peel a nonempty set of size at most half the remaining induced graph whenever it fails vertex expansion alpha=1/R^2, deleting that set, not its exterior neighbors. Stop at the first removed union U of order >=2u/7, or when the remainder expands. Its actual distinct exterior neighborhood costs at most alpha|U| by union counting, independent of degrees.

If expanding first, E has order >5u/7>=R^2000, and its degree-below-three sites are in B or the actual exterior neighborhood of the peeled union. Their number is <=b+alpha(2u/7)<=47u/(140R^2). Apply expander-path deletion. In the residual E after that deletion, perform DFS until floor(|E|/2) vertices have finished (possible since deletion is small). Finished sites have no neighbors among unvisited sites. Their boundary in E is contained in the deleted vertices plus the unfinished stack, a simple path with at most R^5 sites. This upper bound is

    47u/(140R^2)+R^600+R^5.

The expansion lower bound is >(50u/140-1)/R^2. Their gap is positive for u>=2R^2000 and sufficiently large R. Contradiction.

Thus peeling reaches its threshold. The last step has order <=half the then remainder, so the union size is <=(u+2u/7)/2=9u/14. Its boundary Y has the stated size. Child sizes lie between 2u/7 and 5u/7, since |X_1|<= (9/14)(1+1/R^2)u<=5u/7 for R>=4 and |X_2|=u-|U|. Keeping Y in **both** children is important: only sites of Y can have newly lost stars, even at an arbitrary-degree boundary. The proof never deletes a high site and estimates the damage by its degree.

## 2. Recursive payment: sublinear treewidth and a sparse partition at actual minima

Take a sufficiently large actual one-defect order minimum N, unrestricted minimum m, or auxiliary two-defect minimum M (comparison licenses as in ViseClosure). Write n for its order. Start with B equal to its original deficient sites, at most two. Define

    R_0 = floor((n/2)^(1/2000)),
    D = floor((9/10) log_7 R_0),
    R_j = floor(R_0/7^j), 0<=j<=D.

Use the lemma at all nodes of depths j<D with their current boundary. The original graph is the root. Every child is the physical induced region retaining its separator, not a new completion. Here is the induction that makes the recursion possible rather than just an application of the first balanced cut.

At a parent of order u and budget R=R_j, the new boundary size of either child is at most

    b+|Y| <= (1/20+9/14)u/R^2
           =97u/(140R^2).

But its allowed damage budget is at least

    (2u/7)/(20 R_{j+1}^2) >= 98u/(140R^2).

This is an exact strict margin. Initial b<=2 meets the budget for n large. Every node at depth j has

    (2/7)^j n <= u <= (5/7)^j n.

The lower bound is >=2 R_j^2000, since n>=2R_0^2000 and 7^(2000j) dominates (7/2)^j. The minimum radius parameter R_D>=R_0^(1/10)-1 grows polynomially with n; hence all R_j are above the required absolute thresholds and log_2(2u)<=R_j. The global comparison through 2000R_0^2 is strictly below N, M, or m/2, respectively; for m the two-copy cost is at most 4000R_0^2-1<n. No subregion is required to be an actual minimum. This licenses every repeated use of expander deletion.

### Sum of separators and final physical regions

Let Z be the union of the original defective sites and every separator chosen in this binary recursion. At a given depth j, the sum u_j of the region orders is increased at the next depth by exactly the sum of the separator orders, since only those labels occur in both children. Thus

    u_(j+1) <= (1 + 9/(14 R_j^2)) u_j.

Because R_i>=7^(D-i)R_D, we have sum_(i<D) R_i^-2 <=1/(48 R_D^2). Hence all u_j <=2n and the sum of separator orders over every depth is

    sum |Y| <= (9/14)(2n)/(48R_D^2) <= n/R_D^2.

The sum of the two new boundary sizes at a split is <=b+2|Y| (old shared labels are already included). In particular the total leaf boundary count is <=2+2 sum |Y|. Most importantly, this controls label multiplicities; no degree factor has been hidden in the accounting.

Every connected component of the actual G-Z is in the novel interior of a leaf. The leaf interiors (leaves minus their inherited boundary sets) are disjoint. Every vertex not in Z belongs to one of them; all exterior neighbor labels are in its own retained boundary. All leaf orders are at most

    n (5/7)^D = O(n^(1-1/15000)).

For the exponent, (7/5)^27>7^4 implies (9/10)log_7(7/5)>2/15; R_0 is comparable to n^(1/2000). And R_D^2=Omega(n^(1/10000)). Therefore

    |Z|=O(n^(1-1/10000)),
    max component order of G-Z = O(n^(1-1/15000)).

Both savings are absolute positive powers, though very small. This is stronger than a single balanced sparse separator. All estimates hold at a sufficiently large actual minimum under the stated written expander theorem. They do **not** assert that every dyadic-free graph admits this decomposition.

### Weighted balancing of the matched shores

There is also a tree decomposition. At an internal node use its bag B union Y, at a leaf its whole region. An edge has endpoints together in at least one child, and a vertex shared by children is in the parent bag and their boundary bags. Inherited labels remain in the boundary of every child containing them. By induction this gives the running-intersection property. Internal bag sizes are at most 97u/(140R_j^2) <= n/R_D^2. Leaf bags have the bound above. Thus the treewidth is O(n^(1-1/15000)).

In particular it is possible to balance a **prescribed** linear family of disjoint connected closed supports, not just the total vertex count. Assign one unit of weight for a representative of each support to one bag containing that representative, and take a weighted centroid of the decomposition tree. The corresponding bag has sublinear order. Every remaining physical component occupies a connected portion of the tree off the centroid; at most half of the representative weight lies there. At most one support per site of that bag is hit because the entire closed supports are disjoint. Any support avoiding the bag is connected and remains in one component. For a family of linear size, partition the components into two groups each retaining a positive fraction of the original supports (add until first reaching a quarter; no component has more than half). The bag therefore separates two linearly populated collections of full shores into genuine disjoint physical regions. This works with the principal's [matched two-terminal shores](https://github.com/EvanDashRust/Conjecture-Killers/blob/c98cf324a06ca7fce47a90fb1ea7193ec2ca3c22/Research/Erdos64/work/astra63/fixed_comparison_matching.md) at the actual minima.

More strongly, after deleting the entire recursion separator Z, all but O(n^(1-1/10000)) supports of any disjoint connected family lie wholly in individual leaf interiors. When the family has linear size, they occupy at least Omega(n^(1/15000)) distinct leaves. This is a quantitative localization of the independent passage menus. It is not a guarantee that an individual simple cycle visits many marked edges at high density.

## 3. Strict cores whose orders grow polynomially, without using the giant K_lambda cutoff

At every leaf X_i the safe truncated-deficit bound is b(X_i)<=3|B_i|<=3|X_i|/(20R_D^2), since every unmarked site has its full original degree at least three. There is no reliance on a bounded deficit per edge at a high site.

Set L=ceil(log_2(2n)), lambda=floor(R_D^2/L). For large n, lambda>=100 grows polynomially up to the logarithmic loss. Then every closed leaf has deficit at most f_lambda(|X_i|), with f_lambda(s)=s/(lambda log_2(2s)). Take an inclusion-minimal qualifying core inside it. Every chosen core is a true physical induced subset of the original graph. Its order is at most the leaf order, hence eventually less than N, M, or m/2 under the respective license. It must have truncated deficit at least two (otherwise it has min degree at least two with at most one bivalent and is a forbidden smaller comparison).

Consequently the core order s satisfies

    s >= 2 lambda log_2(2s) >= 2 lambda log_2(2lambda)
      = Omega(R_D^2) = Omega(n^(1/10000)).

The last estimate uses log_2(lambda)/log_2(n) bounded below by a fixed positive constant for sufficiently large n. Since the leaf regions cover G and each is O(n^(1-1/15000)), there are Omega(n^(1/15000)) of them. The chosen cores can overlap only at labels of Z because the leaf interiors are disjoint. They are not deduced by applying a fixed-lambda theorem while lambda varies.

**Bounded-degree version with genuine vertex-disjoint growing cores.** If the original graph has fixed maximum degree Delta, remove the boundary of each leaf before selecting the core. The remaining U_i=X_i-B_i have disjoint vertex sets and |U_i|>=|X_i|/2. The truncated deficit of U_i is at most (Delta+3)|B_i|, because deleting the boundary can cost at most Delta lost edges per deleted site. Thus choose

    lambda=floor(R_D^2/((Delta+3)L)).

Then every U_i qualifies for f_lambda (its deficit is <=(Delta+3)|U_i|/(10 R_D^2)), and the preceding argument gives one genuine vertex-disjoint core in each leaf of order Omega_Delta(n^(1/10000)). In particular this applies in the cubic branch. Large high-degree labels need not obey this bound; we have not represented their deletion as costing only their number in truncated-degree deficit.

This is a new scale restriction beyond the previous fixed bounded cores and beyond the logarithmically growing strictness from Pass 282. However the guaranteed minimum core order does not exceed the polynomial stable routing threshold in lambda; one cannot simply insert these a priori growing cores into that theorem to claim a contradiction. The missing implication is exactly how to close or reduce one of the actual sparse regions using its actual exterior.

## 4. New principal effective comparisons

At [c98cf32](https://github.com/EvanDashRust/Conjecture-Killers/commit/c98cf324a06ca7fce47a90fb1ea7193ec2ca3c22) (09:54 UTC), the principal supplied an important separate upper-side advance:
* [Boundary certificates](https://github.com/EvanDashRust/Conjecture-Killers/blob/c98cf324a06ca7fce47a90fb1ea7193ec2ca3c22/Research/Erdos64/work/astra63/boundary_certificate.md) extend the finite rational type method to unbounded degrees with common original-degree histograms, flags for each price, and two successive limits. This incorporates Pass 281's method and Pass 282's fixed-rate no-law step. Shared histogram and uniform integrability are crucial; a fixed-degree table without them would not suffice.
* [Effective embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/c98cf324a06ca7fce47a90fb1ea7193ec2ca3c22/Research/Erdos64/work/astra63/effective_embedded_loss.md) has a terminating finite search for a bound A_* distinguishing whether the **auxiliary two-defect minimum M** is finite: M<=3 A_* if finite. It also bounds the 3-connected no-defect branch of the one-defect minimum N. The outer search terminates conditional on the written embedded-loss theorem, and uses the new bounded full-star region extraction to verify a successful round on arbitrary size. This is a genuine computability result, not a numeric evaluated bound.
* [Fixed comparison matching](https://github.com/EvanDashRust/Conjecture-Killers/blob/c98cf324a06ca7fce47a90fb1ea7193ec2ca3c22/Research/Erdos64/work/astra63/fixed_comparison_matching.md) obtains a computable global finite threshold for the local comparisons and then the matching conclusion also at unrestricted m. It does not imply any one cycle is dense in matched edges.

I read these additions and distinguish their scope. If the finite M search eventually excludes all two-defect graphs, it resolves the original problem; if it finds a two-defect graph, that does not automatically give a one-defect graph. Likewise bounding the cubic 3-connected branch does not bound N with a genuine defect. No new exhaustive certificate search was launched; it is not practical at the displayed sizes. The combined upper route still needs the last finite obstruction for N.

## Verification

[Independent exact arithmetic controls](Pass283Control.js), [receipt](Pass283Control.log): 540 exact recursive budget checks, five geometric depth scales, strict damage margin 97/140<98/140, DFS margin 3/140, and exact exponent check (7/5)^27>7^4. These are arithmetic replays of the new deductions, not verification of expander-path deletion or a Lean proof. Clarence is unchanged at [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No collaborator code executed. Open: hard unrestricted vertex-order ceiling or decisive counterexample.
