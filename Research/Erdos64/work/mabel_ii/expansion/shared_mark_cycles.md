# Linear physical cycle packing in the bounded two-contact case

1 January 2027 UTC. This complements [the unrestricted path packing](shared_mark_paths.md). In the presence of a fixed true two-contact bound it gives a **vertex-disjoint packing of genuine cycles**, including every selectable alternative in the disjointness. The coefficients are computable relative to [the effective path bound](shared_mark_effective.md), [the finite path search](shared_mark_finite.md) and their written inputs.

## 1. Bounding the order if all cycles have few designated sites

Take a finite simple dyadic-free graph X of order \(n<N\). A set Z covers all sites below degree three. Assume every nonempty connected set missing Z with at most two exterior neighbors has order at most B. Here B is fixed. Suppose M meets every such set. For any fixed k, if **every** simple cycle in X visits at most k sites of M, then
\[
                             n\le C_{B,k}(1+|Z|).                 \tag{1}
\]

To see this first use the [bounded chain count](shared_mark_finite.md#2-a-terminating-finite-search). All blocks together number \(O_B(|Z|)\), counting bridges, and isolated sites are marked. In each nonbridge block H mark its original Z sites and all its articulations in X, and pad these marks by the two ends x,y of an actual edge of H. The sum of these counts is \(O_B(|Z|)\) by the block-incidence tree. Call the resulting sets S. Each \(x,y\) path in H avoiding \(xy\) has at most k M sites by closing with this edge. Each unmarked set retains its actual exterior. Apply [the torso lemma](shared_mark_torso.md) in H with \(M-S\) as the prescribed set. This gives a subgraph D through S with at most \(20(k+B+1)\) marked visits on every simple path of \(H-V(D)\).

The union of the selected subgraphs D, all bridges and original marks is covered by \(O_B(|Z|)\) disjoint physical paths. Indeed split the path covers of D at all articulation sites to prevent any overlap, paying at most one split per articulation occurrence. Keep omitted endpoints and articulation sites separately as singletons. Every bridge endpoint is marked or an articulation, or is paid as a singleton. A coefficient \(10^4(B+2)\) suffices by the tree count in [the rooted proof](shared_mark_depth.md#3-quantifiers-and-the-constants), using B+1 for the maximum length of a nonspecial chain.

Put \(A=B_{20(k+B+1)}\) from [the prescribed-site estimate](shared_mark_effective.md#3-recurrence-and-growing-count). Apply [the finite path search](shared_mark_finite.md) on X with tolerance \(1/(4A)\). Either \(n=O_{B,k}(1+|Z|)\) directly at its returned threshold or the entire cover has order at most \(n/(4A)\). Add all its sites to Z. Each remaining path lies in one block, and the remaining unmarked sets still satisfy the three-neighbor condition off M. Thus \(n\le A(1+|Z|+n/(4A))\), proving (1). The construction uses simple paths for the cover and only closes the initial single \(x,y\) path at one time.

## 2. Allowing the cycles to meet the old marks

Now assume only that every simple cycle **avoiding** Z visits at most k sites of M. For any nonempty U with its whole closed neighborhood off Z take the induced graph on that neighborhood and mark \(\partial_X U\). The interior stars are genuine. All cycles of the test miss Z and its unmarked two-contact sets are covered by the same B and M. Applying (1) gives
\[
                        |U|\le 2 C_{B,k} |\partial_X U| .
\]
The boundary is nonempty by the comparison. Apply [the boundary certificate](../../astra63/boundary_certificate.md) at \(1/(3 C_{B,k})\), increasing the coefficient to include its returned order threshold. Order strictly below N licenses the sparsity tests with parameter two. Thus there is a computable \(C'_{B,k}\) with \(n\le C'_{B,k}(1+|Z|)\) also under this weaker hypothesis.

## 3. Packing the actual cycles

Fix \(r\ge1\), and take J and \(D_*\) from [the short path argument](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative). Let \(k=3rJ+3\). At any enlarged mark set Y take M to consist of one site in each inclusion-minimal actual shore off Y. A cycle off Y visiting at least k M sites must cross every indicated shore it visits between its two distinct contacts. It cannot stay inside one shore since the selected sites belong to pairwise disjoint interiors. Orient the cycle. At least \(3r\) traversals have the same ordered body type. Select r of those pairwise nonconsecutive in cyclic order, so they are disjoint on their ports as well as their interiors. Every tuple of through prices gives one simple cycle using the same exterior. Each body has order at most \(D_*\), with both ports and the full interior off Y. This is the [actual minimal-shore geometry](shared_mark_groups.md#3-placing-one-site-in-each-minimal-shore).

Take a maximal family of cycles with r such identical adjustable sections, disjoint including the full selected bodies and avoiding Z. No upper bound on cycle lengths is needed for maximality. If there are t cycles, use the finite path estimate on the opened cycles with tolerance \(1/(4 C'_{B,k})\). Either \(n=O_{B,k}(1+|Z|+t)\) directly or their total order is at most \(n/(4C'_{B,k})\). Mark those sites, Z and all unused alternatives, at cost at most \(|Z|+n/(4C'_{B,k})+rD_*t\). Recompute the minimal shores only now. The bounded-contact premise survives because the mark set grew. Every remaining cycle misses the required mark count by maximality, so §2 proves
\[
                              n=O_{B,r}(1+|Z|+t).
\]
In particular when the old marked fraction is sufficiently small, a linear number of the **disjoint entire supports** have bounded order by averaging their total order at most n. Each permits a unit change at every chosen body, independently on that one cycle.

This deduction assumes fixed B. For example a fixed upper score on every open shore gives B by [the score recurrence](shared_mark_scores.md#3-actual-open-shores), as does exclusion of a prescribed fixed modulus on each such shore. No inference of that premise at arbitrary orders in the minimum is made.
