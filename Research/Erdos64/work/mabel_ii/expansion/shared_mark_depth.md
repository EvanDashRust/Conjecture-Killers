# Sparse boundaries force arbitrarily many prescribed sites on paths

1 January 2027 UTC. This is a physical alternative to a marked-slot order estimate. It uses [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound), [expansion away from a boundary](../../astra63/physical_gap_boundary.md), and the independent [finite weak path bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md#2-uniform-weak-all-scale-path-coverage-in-arbitrary-g). It does not use marked slot loss, an all-scale power exponent or the multiplicative margin.

## 1. Statement

Let X be finite simple dyadic-free of order \(n<N\), with a numerical one-defect cutoff N. This means no nonempty simple dyadic-free graph of order strictly below N has minimum degree at least two and at most one bivalent. Mark a set Z covering every site of degree below three. Let M be any further site set such that
\[
     U\ne\varnothing,\quad U\cap(Z\cup M)=\varnothing
                   \quad\Longrightarrow\quad |\partial_X U|\ge3.       \tag{1}
\]
One may pad Z by three vertices if necessary in applications with a complement-size qualification. A set satisfying (1) is obtained by marking one interior site in every inclusion-minimal connected open shore with two exterior neighbors off Z, where only the open shore has to avoid Z. Indeed zero or one outside neighbor is impossible for a full nonempty set, by keeping the neighbor and pruning it if a leaf.

**Theorem.** For every fixed nonnegative integer k there is an absolute \(B_k\) such that
\[
 \boxed{\text{every simple path in }X-Z\text{ visits at most k sites of M}
       \quad\Longrightarrow\quad n\le B_k(1+|Z|).}                  \tag{2}
\]
Paths may be single vertices. No degree or connectivity assumption is made. The constants do not depend on a first witness order. The conclusion also holds if in each component of \(X-Z\) only paths starting at one chosen root must obey the bound. For any path, approach it from the root at first contact. At least half its M sites occur on one resulting root path, so use \(2k\) in (2).

**Deduction from a rooted statement.** We prove below that if in each connected component of X there is one root from which all simple paths in the **whole** component visit at most k sites of M, then \(n\le A_k(1+|Z|)\), with \(A_k\ge1\). To deduce (2), let U be any nonempty set with its entire closed neighborhood off Z. Put \(D=\partial_X U\). Every path of \(J=X[U\cup D]\) is a path in \(X-Z\), so the whole-graph rooted statement applies to J with D as marks. Indeed all U stars are intact, giving (1) off D and M. Every component may use an arbitrary root. We get
\[
                     |U|\le A_k(1+|D|)\le2A_k |D|,
\]
since D empty would give a nonempty full component contradicting the comparison. Thus (G) of [the physical gap theorem](../../astra63/physical_gap_boundary.md) holds on X away from Z at rate \(1/(3A_k)\), and (T) follows directly from \(n<N\). This proves (2). In particular **the number of different boundary sites is the entire cost** even if their combined degree is linear in the order.

## 2. Paths starting at a root in the whole graph

Suppose in each component of X there is a root r such that every simple path of X starting at r visits at most k sites of M. We claim
\[
                            n\le A_k(1+|Z|).                       \tag{3}
\]
Use induction on k. At zero, M is empty by connectivity in each component. Apply [embedded loss](../../astra63/embedded_loss.md) with Z. We may always take \(A_k\ge1\).

First handle the 2-connected case at k, assuming (3) at \(k-1\) for arbitrary connected graphs. If there is no such bound on 2-connected graphs, take a sequence with \(n\to\infty,\ |Z|=o(n)\). If M is empty use the base argument, so take \(m\in M\). Choose a simple cycle C through r and m, using any cycle through r at coincidence. Its order is \(o(n)\) by the finite weak path bound, opening the cycle on one edge. For each prescribed tolerance the comparison tests of [no lines](../../astra63/no_lines.md) have fixed size, hence are available as in [Pass 806 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md#1-finite-test-uniformity-used-here). A power saving is unnecessary.

Put \(Y=Z\cup V(C)\). Take any nonempty U with its whole closed neighborhood off Y and set \(D=\partial_X U\). In \(J=X[U\cup D]\), mark D as the boundary. Every vertex of U retains all its stars and (1) holds with the remaining M sites. Each connected component of J has a root from which **every** simple path in that component visits at most \(k-1\) sites of M. To see this reach the component from \(C-\{r\}\) avoiding r, possible by 2-connectivity. Start at the last cycle site x and stop at first entry into the component. Prepend the arc from r to x on C containing m. It exists because \(x\ne r\), also when \(x=m\) or \(m=r\). This fixed prefix enters the tested component only at its final site and already uses a site of M. Every path starting there in the component concatenates simply. The choices for different components are separate.

Induction now gives \(|U|\le A_{k-1}(1+|D|)\). The boundary D is nonempty since X is connected and U misses C. Thus (G) of [the physical gap theorem](../../astra63/physical_gap_boundary.md#effects-of-the-expansion-condition) holds off Y with \(\rho=1/(3A_{k-1})\). Its (T) follows directly from \(n<N\). The resulting \(n\le C_\rho |Y|=o(n)\) is a contradiction. This proves a uniform 2-connected bound at k.

**Returning to arbitrary components.** Every nonempty component has a member of Z by strict comparison. Work in the usual block-cut trees, including bridges. Append leaves for Z and the chosen root in each component, at their articulation nodes if present and otherwise at their unique block. Handle isolated sites and single-block components directly. Every original leaf block has a Z site away from its sole articulation, since a bridge leaf is low and a nonbridge leaf without such a site would itself be a one-defect graph. Hence the total degrees of branching nodes are \(O(|Z|)\). The blocks meeting Z or a root also have total number and tree degree \(O(|Z|)\). For a marked articulation this uses its degree in the tree with the appended leaf.

All other blocks except branching ones form \(O(|Z|)\) chains, breaking at marked or branching articulations and next to the excluded blocks. A nonbridge block in such a chain has two articulation sites and nonempty interior, all its internal sites with their full stars and off Z. It therefore has an internal M site by (1). One can prescribe a passage between the articulations visiting that site by a two-fan. Traversing a chain away from the root can collect one such site per nonbridge block simultaneously, extending the upstream end to the root by the preceding part of the block tree. No interior membership of more than one block is counted. There are at most k nonbridge blocks on one chain. Two consecutive bridges would give an unmarked bivalent at their joint, impossible. Thus the total number of blocks is \(O_k(1+|Z|)\).

In each nonbridge block mark its articulations and original Z sites. Condition (1) holds there, since open incidences at every unmarked site are unchanged. Take its entrance toward the component root as root of the block, or that root itself if it is in the block. Every rooted simple path there extends to the component root by one fixed preceding path. The sum of all block mark counts is \(O_k(1+|Z|)\) by the block-cut tree incidence count. Apply the 2-connected result just proved to each such block, and pay the bridges directly. This proves (3).

## 3. Quantifiers and the constants

For every requested \(\eta>0\) let \(L_\eta\) suffice to bound the order of a cycle in a 2-connected graph here by \(\eta n+L_\eta(1+|Z|)\), by the independent weak path theorem. Let \(C_\rho\ge1\) be a coefficient for [expansion away from a boundary](../../astra63/physical_gap_boundary.md). The latter can also be replaced by the coefficient and cutoff from [the boundary programs](../../astra63/boundary_certificate.md) under their degree-sum and finite-test assumptions. At strict order every subgraph has at most twice its order in edges by 2-degeneracy, as does any simple equal-power projection of smaller order. Any separately required bounded comparison holds above its own fixed threshold. Orders below a chosen threshold may be paid directly at that threshold.

The rooted reduction in §2 uses \(\rho=1/(3A_{k-1})\). With \(C=C_\rho\) take \(\eta=1/(2C)\). Then
\[
  n\le C\{|Z|+|C_{\rm cycle}|\}
      \le n/2+C(1+L_\eta)(1+|Z|).
\]
Consequently one may take \(2C(1+L_\eta)+A_0\) as a rooted 2-connected coefficient. For the extension to all graphs, the block-tree count costs a further factor at most \(1000(k+1)\). Indeed for a component with at least two blocks, at most \(|Z|+1\) marked leaves are appended. With p appended leaves the total degree of branching nodes is at most \(3p\). In the degree-two runs there are at most p further nodes supporting a mark or root leaf. The numbers of exceptional block or articulation nodes, incident run ends and degree-two runs are therefore each at most \(10p\), including a tree that is a single path. Each run has at most \(2k+1\) blocks. The block-incidence degree sum at articulations before appending leaves is at most twice the block count. The other marks on blocks are counted once each. Summing over components with a Z site absorbs their number. Thus for example one can take
\[
 A_k=1000(k+1)\{2C(1+L_{1/(2C)})+A_0+1\},
 \qquad B_k=C_{1/(3A_k)}
\]
after increasing coefficients as needed for finite thresholds. These are functions of the cited numerical inputs only. The finite weak path parameter remains unevaluated. In particular no power rate in k is claimed.

[Finite checks](shared_mark_checks.py) and [receipt](shared_mark_checks.txt) include the rooted extensions and the stronger optional check that crossing finite pendant sides at a single attachment cover their whole component. The proof above does not need a degree-truncation argument or pendant-side bound.
