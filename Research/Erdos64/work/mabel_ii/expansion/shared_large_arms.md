# A positive fraction of the near arms must reach growing price

1 January 2027 UTC. Work with [the near-arm construction](radial_near_arms.md), including its physical inputs. On a subsequence we obtain a positive lower bound on the **proportion** of large arms, without a uniform upper bound on the lengths of the approaches used to get them. There is an application to a longest cycle in [the rail proof](shared_longest_rail.md).

## 1. Conclusion

Let H be a simple 2-connected dyadic-free graph of order \(n\le2N\) under the numerical one-defect convention. Take a cycle S of order \(m\to\infty\) with original low count \(z=o(m)\) in H, and \(L=\ln(2+n/m)\). Suppose the maximum number of disjoint marked S-paths of [the one-switch proof §2](radial_near_arms.md#2-marking-one-switch-interiors-and-taking-the-cut) is \(o(m/L)\). Use the genuine transversal Q, return core R, retained attachments D and losses E of §§2–4 there. In particular \(|Q|+|E|=o(m)\). Write \(b_v\) for the maximum price of the true arm at \(v\in D\), which is also the maximum in its successful single-label fold.

After passing to a subsequence there are \(\Omega(m)\) disjoint paths in R from \(S-Q\) to **distinct** sites v of D with \(b_v\to\infty\) uniformly. A zero-length path is allowed. Trim every approach to its last S site, keeping the D endpoint. Appending the private arms gives \(\Omega(m)\) adjustable S-to-Q paths, still disjoint except for final labels, each with two prices differing by one. As usual we can retain at least two per used label. This conclusion about growing prices does not assert that the approaches are short relative to \(b_v\). One should not substitute these approaches in the logarithmic-price estimate without checking their lengths.

## 2. A local size bound after excluding large arms

For fixed B put \(D_B=\{v\in D:b_v>B\}\). Suppose \(U\subseteq R-D_B\) and write \(T=\partial_R U\). Then for all sufficiently large instances at fixed B
\[
                        |U|\ll_B m+|T|+|Q|+|E|+z .             \tag{1}
\]
Use the graph \(H_0\) on R, Q and all the chosen successful hanging components \(V_v\), \(v\in D\), with the actual H edges on those sites. A hanging component meets R only at its own base. Each successful group has at most two edges into that base. Each group for \(v\in D-D_B\) has order at most a constant \(K_B\), by the [bounded folded order check](shared_tree_joints.md#3-one-real-arm-at-each-private-low-joint). These conclusions use order strictly below N, since the earlier construction discarded groups failing the size guard. A site of R outside E and the original low set has degree at least three in \(H_0\). Indeed if it loses some hanging incidence, it retains the chosen one, and off E a hanging attachment already has two distinct other incidences in R except possibly at an end in \(S-Q\). Interior sites of R off S are internal to paths between surviving S sites. At a site of S the two original cycle neighbors are present in \(R\cup Q\).

Induce J in \(H_0\) on U, T, Q, and just the groups at \(U\cap D\). Mark
\[
       Z=T\cup Q\cup ((S\cup E\cup\{\text{original low sites}\})\cap V(J)).
\]
Every unmarked J site has degree at least three. The chosen groups and their bases lie within \(K_B+2\) of Q in J. A group reaches Q by 2-connectivity and its only other attachment is the base. Farther than \(K_B+2\) from all marks every site has its **whole H star**: it is in U away from D and E. In particular such a site has not lost incidences to unchosen hanging parts.

For every nonempty A with its closed J neighborhood farther than \(K_B+2\) from Z, we have
\[
                            |A|\le C|\partial_J A| .            \tag{2}
\]
Indeed use the [extraction in the near-arm proof](radial_near_arms.md#4-expansion-away-from-the-successful-attachments) on A with its actual exterior. Only the exterior needs marking. Interior stars are full and all interior sites are off S, in R and away from the minimal two-contact interiors. Any unmarked two-contact set in the bounded extraction would contain one of those interiors. As there, finite extraction followed by embedded loss therefore bounds the order by a constant times the marked count. The possible additive one is absorbed since A is a proper full-star set in connected H. This is the local version of that calculation, without marking an additional copy of S inside the comparison.

For clarity, remove the fixed-radius restriction in (2) as follows. A graph with a marked set covering all low sites, and with (2) for all sets whose closed neighborhood is at distance greater than j from its marks, has order at most \(C_j\) times its number of marks. At \(j=0\) this is the [boundary certificate](../../astra63/boundary_certificate.md#result) with any rational rate below \(1/C\). For \(j>0\) take any open set W with its closed neighborhood off the marks. In the induced closure of W mark its exterior. Now (2) holds with \(j-1\): an interior site at distance at most j from the old marks would reach a new exterior site strictly sooner. The tested stars off the new exterior are unchanged. Induction bounds \(|W|\) by \(C_{j-1}|\partial W|\). Use the boundary certificate at a rate below \(1/C_{j-1}\) in the original graph. This needs only finitely many fixed-order one-defect tests for each fixed B, licensed since \(N\to\infty\). The edge and projection hypotheses follow from the hereditary linear edge bound there. This proves (1).

## 3. A single coefficient at every cap on a subsequence

First pass to a subsequence where at every fixed positive integer B the ratio of maximum disjoint path count for \(D_B\) to m has a limit. A positive infimum of these limits over B gives the conclusion by a slow diagonal choice of caps. Suppose the infimum is zero. For every positive integer j choose one fixed \(B_j\) such that, eventually, a separator \(T_j\subseteq V(R)\) of order at most \(2^{-j}m\) separates \(S-Q\) from \(D_{B_j}\). This uses ordinary vertex Menger with deletion permitted also at the endpoints.

Let \(U_j\) consist of the components in \(R-T_j\) meeting surviving S sites. They miss \(D_{B_j}\) and their R exterior is in \(T_j\). By (1) they have order \(O_j(m)\). In \(H_0\) add to \(U_j\) all chosen groups based there. This set still has order \(O_j(m)\), misses at most \(|Q|+2^{-j}m\) sites of S, and has exterior contained in \(Q\cup T_j\).

Open S at an edge and apply [local tightness at uniform path sites](../../astra63/line_tight.md) in \(H_0\) with these sets for the successive tolerances. Include Q, E and the original low sites in the negligible deletion and keep the marks at sites with a deleted neighbor. For this step we need all other \(H_0\) sites full, which follows from the degree check in §2 **including** the two cycle edges at a site of S. The limiting root lies on a line. The finite comparisons through bounded order and the hereditary edge and projection conditions are as in §2. Local tightness therefore gives the at-most-two-end law and the one-apex condition required by [private marked pieces with line-site transport](../../astra63/decorated_line_root.md). Thus almost surely no mark is visible.

We show that a mark has positive probability of being visible. Fix j with \(2^{-j}<\epsilon/8\) for the constant of (5) of [the near-arm proof](radial_near_arms.md#4-expansion-away-from-the-successful-attachments). Inside \(R[U_j]\) there are at least \(\epsilon m/4\) disjoint paths from the surviving S sites to D. Otherwise a further separator of at most this size would leave a reachable set missing D, containing all but at most \(\epsilon m\) sites of \(S-Q\), and with R exterior of size below \(\epsilon m\), contrary to that estimate. By the order bound at this **one fixed j**, at least half the paths have bounded length. Their final groups have order at most \(K_{B_j}\), so each reaches a true Q site at bounded extra cost. The paths with the open groups appended are disjoint off Q, with distinct starts on S. All but \(o(m)\) avoid the other sites of the negligible deletion, and every surviving one brings its start within bounded distance of a mark. This is the required contradiction.

The conclusion applies on a further subsequence of every given subsequence. The coefficient may depend on that further subsequence. This suffices for a subsequential contradiction, and gives no numerical lower rate for the prices.

[Finite controls](shared_longest_check.py) and [receipt](shared_longest_check.txt) check 1,344 physical rail routes, the reversed-middle price identities, cluster payments, disjoint pair selection, interval extension and the decrease of the distance cutoff. They do not certify the compactness or Fourier arguments.
