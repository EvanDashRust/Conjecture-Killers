# From a logical circumference to the two order comparisons

1 January 2027 UTC. The conditional circumference theorems concern actual openings in derivations below N. The sharp [off-cycle depth theorem](third_depth.md) improves the explicit conversion for their **logical** orders. The [weighted argument](expanded_order.md) gives another conversion from true physical circumference, including for the individual blocks of the bivalent ring. Neither computation determines an absolute value of the circumference bound.

## 1. A logical order bound before expanding any slot

Let X be one simple rigid opening below N with marker st missing. Let b be its own marker-free logical circumference. Then
\[
                             |V(X)|\le D(b):=\min\{1+3^{b-2},
              2+(b-2)((b-1)3^{\lfloor b/3\rfloor-1}-1)\}.                \tag{1}
\]
Indeed X is 2-connected, since completing the one edge makes it 3-connected. It is 2-degenerate by restoring the genuine slots of any putative logical minimum-degree-three subgraph. Such a physical subgraph would be simple, dyadic-free, of order below N and minimum degree at least three. The actual distinct incident slots at a vertex give at least that many physical incidences.

For \(|S|\ge2\) we claim
\[
                            c(X-S)\le2|S|-2 .                    \tag{2}
\]
At most two components meet the marker ends. Every other component has at least three different neighbors in S by the completed connectivity. At \(|S|=2\) this last assertion uses that the completion minus S is connected. A component avoiding the marker ends would have to be the entire remainder if it had only two neighbors. In that case (2) already holds. For \(|S|\ge3\) keep just the components avoiding the marker ends and all their incidences to S, without edges within S. If any remain, each internal site has degree at least three. Thus some site of S has degree at most two by degeneracy. Delete that site and at most two components touching it. Every surviving component still has all its original neighbors in S. Once two sites remain there can be no such component. This gives at most \(2(|S|-2)\) of them, proving (2).

By [Briański, Joret, Majewski, Micek, Seweryn and Sharma, *Treedepth vs circumference*](https://arxiv.org/abs/2211.11410), the treedepth of X is at most b. Use an elimination tree, recursively one root in each connected component of the remaining graph. Such a tree of height at most b follows from the defining forest by restricting at each root deletion to each surviving component. Write \(s_i\) for the number of vertices in the first i levels. The next level has at most \(c(X-S_i)\) sites, where \(S_i\) is their previously removed set. The first two levels cost just two sites by 2-connectivity. For \(i\ge2\), (2) gives \(s_{i+1}-1\le3(s_i-1)\). This gives the first bound in (1). The second is [slot counts (2)](slot_counts.md#1-component-accounting), splitting the 2-cuts along a real cycle through both marker sites, then using the [one-third depth bound](third_depth.md#1-a-third-of-the-circumference) on each final three-connected graph. The proof there takes (2) of this section as an input. Dipoles already have order two.

For comparison, in any 2-connected dyadic-free physical graph Y of order strictly below N with only two possible low sites, the same elimination argument with \(c(Y-S)\le2|S|+2\) gives \(|Y|\le3^{\operatorname{circ}(Y)}-1\), without a three-neighbor hypothesis. Ignore components with either low site and peel the remaining ones by degeneracy without the two-site saving. If \(Y\) is the tie-broken minimum at N and has one bivalent site, use \(c(Y-S)\le2|S|+1\), giving \(|Y|\le(3^{\operatorname{circ}(Y)}-1)/2\). Indeed this Y is itself 2-degenerate, since a 3-core would omit its bivalent site. These physical exponents refer to **true physical circumference**, which need not equal the logical one.

## 2. Conditional conversion at a genuine first failure

Suppose a dyadic-free witness exists. Use the least one-defect order N, minimizing edges next and preferring a bivalent vertex next. Write m for the actual least order of a counterexample with minimum degree three. By [terminal comparison](../astra63/terminal_comparison.md#exact-reduction),
\[
                              N\le m\le 2N-1 .                   \tag{3}
\]
This is a size bound on a least counterexample, never an upper bound on all counterexamples.

If the chosen witness has a bivalent q, delete q and take the [actual two-terminal blocks](../astra63/serial_reassembly.md#the-block-chain-at-a-bivalent-vertex), with their individual ordinary derivations. All are strictly below N. Take M over this family. For the logical ceiling use the member realizing it, with its own M. Either [the low nominal test](low_windows.md) or [the single count](one_count.md) on that opening suffices at its fixed constants. Suppose a numerical \(M\le B\) has been obtained. Put \(D=\max(4,D(B))\) at integer \(B\ge3\). By §1 all rigid orders are at most D. With the finite-height search bound \(J_D\) of [general poles](../astra63/general_pole_bound.md#a-terminating-finite-search), [the reassembly formula](../astra63/general_pole_bound.md#the-one-defect-minimum) gives
\[
                          N\le 1+J_D[3J_D(J_D+1)+4].             \tag{4}
\]
Alternatively, at a supplied R, [the true physical order theorem](expanded_order.md#4-a-computable-comparison-for-the-bivalent-ring-from-r) gives
\[
                      N\le1+3R^4\,2^{32}(R+1)^{11}3^{R/3}.                \tag{5}
\]
Its sharper asymptotic is \(O(R^7 3^{R/3})\). The bound includes every slot expansion. Also [real clipping](../astra63/clipped_routes.md#4-global-physical-consequences) gives physical circumference \(O(R)\), with \(R=O(M\ell(M)\ell_2(M)^{3/2})\) by [smooth weights](smooth_slices.md#1-result-and-scales) and \(K=O(M)\) by [minimum pricing](../astra63/cardinality_prices.md). The later [fork estimate](upper_forks.md) reduces this to \(R=O(M\ell(M)\sqrt{\ell_2(M)}\,\ell_3(M))\) and gives \(\log N=O(M\ell_2(M)\ell_3(M))\) **without exponentiating R**. The hidden constants in those forms are unevaluated.

If there is **no bivalent**, the [separate tie-break proof](../astra63/serial_reassembly.md#the-branch-without-a-bivalent-vertex) gives a simple 3-connected cubic graph. [The embedded bound](../astra63/direct_star_cutoff.md#removing-the-inner-program-from-the-m-search) applies at order **equal** to N and gives \(N\le A_*\) in this branch. It does not require a fictitious slot opening. Hence a conditional bound in the two cases together is the maximum of \(A_*\) and (4), followed by (3). These are distinct input theorems. The cubic branch does not follow from the ring argument.

## 3. Quantifiers

The new proofs do not compute B. They exclude growing derivations with the stated prices in the strictly-below-N comparison class. If N is finite that class has bounded orders for the independent reason that each is below N. Thus the asymptotic contradiction does not exclude a particular finite first failure. In (4), \(J_D\) is computable **given D** under the earlier proof inputs. Neither \(A_*\) nor a numerical \(J_D\) for a sufficient D has been computed here. There is no enumeration through the resulting finite cutoffs and no proof that every real minimum satisfies either price test.
