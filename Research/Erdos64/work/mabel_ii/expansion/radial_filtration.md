# Exact short-cycle ranks through nested physical openings

1 January 2027 UTC. This combines a finite cycle-space identity with [the improved basis tail](expander_basis_moment.md). The resulting moment counts entire logical cycle bases, simultaneously over all opening occurrences. Each real slot is charged with its **true minimum and the shortest circuit through it in its own opened graph**. No marker is needed in the final count. The loss of a factor two in the length threshold occurs once, independently of depth.

## 1. Setting and results

Use the binary cycle space, with \(\tau_L\) denoting the dimension left after quotienting by simple cycles of length at most L. We allow multigraphs with positive edge weights and circuits of two parallel edges. All physical inputs below are simple. A skeleton \(\Lambda\) has its edges e replaced by connected private two-terminal subgraphs \(X_e\) with different ends. The full graph obtained is X. Different slots intersect only at common end sites, every edge is in one slot, and all choices of through paths on one simple circuit lift simultaneously. Give the edge e weight \(d_e\), the true shortest through length. A single edge has weight one. Use \(\tau_L^d(\Lambda)\) with sums of these weights.

Start at any physical G and apply this operation in reverse to open a finite hierarchy. At the next level one may open any of the retained slots, with the same privacy in the whole G and with both poles retained as skeleton vertices. It is also possible to split a series slot into its blocks including unit joins and then open its blocks. No opening is required at an unused leaf. The ordinary [raw decompositions](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) qualify. At each node use the **real** skeleton with the incoming marker omitted. For every \(L\ge0\),
\[
             \boxed{\sum_v\tau_{2L}^{d}(\Lambda_v)\le \tau_L(G).}       \tag{1}
\]
The sum is over all opened nodes in the hierarchy. In particular it applies to a forest of ordinary decompositions in edge-disjoint, privately embedded bodies in G. See §4.

At an actual ordinary or one-defect minimum G of order n put \(p=1+1/(1-\delta)>2\) as in [the improved moment theorem](expander_basis_moment.md#1-statements), where p here denotes its larger exponent q, and let \(1\le q<p\). For each real skeleton choose a minimum total weight simple-circuit basis \(\mathcal B_v\). Write \(w(C)=\sum_{e\in C}d_e\) and \(s_e\) for the least w of a real circuit through e **in this skeleton**. Then
\[
 \boxed{\sum_v\sum_{e\ {\rm nonbridge}}d_e s_e^{q-1}
        \le\sum_v\sum_{C\in\mathcal B_v}w(C)^q\le C_q n .}          \tag{2}
\]
Every real slot of every ordinary opening occurs, including at parallel nodes. In particular there is no omitted largest child. Here the price is a minimum, not the maximum in the separate [trimmed maximum estimate](../../astra63/all_opening_moments.md#6-reading-the-exception). The constants in the upper estimate are unevaluated.

## 2. Restriction to a private two-terminal region

For a private X in G with poles x,y, write \(d_X\) for their distance in X, and \(b_X\) for the distance using edges outside X, allowing infinity. Use
\[
 r_X(L)=\dim\operatorname{im}\big(\mathcal C(X)
          \longrightarrow \mathcal C(G)/\mathcal U_L(G)\big),
 \qquad
 \mathcal U_L=\langle\text{simple cycles of length at most }L\rangle .
\]
When \(b_X<\infty\), take \(X^+\) to be X with one auxiliary edge xy of weight \(b_X\). This represents a real shortest exterior path R. Its open part is disjoint from X by privacy and simplicity. Let \(\lambda_X=d_X+b_X\). Then
\[
         r_X(L)=\tau_L(X^+)-{\bf1}_{L<\lambda_X};
        \qquad r_X(L)=\tau_L(X)\ \text{if }b_X=\infty.             \tag{3}
\]
We identify the auxiliary edge with all the edges of R in the cycle space.

Indeed every mixed simple cycle traverses X once between its poles. A sum of short cycles supported on X therefore contains an even number of mixed ones, by parity at x in its restriction to X. Drop every wholly exterior cycle and replace the exterior part of every mixed one by R. Each resulting cycle is simple and no longer than before, and all copies of R cancel. Thus the kernel for X is
\[
              \mathcal U_L(G)\cap\mathcal C(X)
                       =\mathcal U_L(X^+)\cap\mathcal C(X).
\]
This argument takes only the edges in X, so any vector of \(\mathcal U_L(G)\) **whose restriction to X is even** has that restriction in this same kernel. In particular the images of the cycle spaces of edge-disjoint private regions are in direct sum, even when they have common end sites. If there is no return there is no mixed cycle. Otherwise adding the auxiliary edge raises the cycle dimension by one, and a short vector using that edge exists exactly at \(L\ge\lambda_X\). This proves (3).

## 3. One opening and its true outside price

For X equal to the whole G, project a physical even set to \(\Lambda\) by the parity at one pole of its restriction to each slot. The parity is the same at the other pole. This projection maps onto the whole cycle space of the skeleton by real traversal lifts. The kernel is the direct sum of the slot cycle spaces. The image of the short span is the weighted short span of the skeleton, since a simple cycle using multiple slots projects to one simple circuit, and each weighted circuit lifts at exactly its indicated weight. The restriction lemma controls the part of the short span in the kernel. Therefore
\[
           \tau_L(G)=\tau_L^d(\Lambda)+\sum_e r_{X_e}(L).          \tag{4}
\]

For a nested private X with a finite exterior return, carry out (4) in \(X^+\), placing its auxiliary edge also in \(\Lambda^+\). The image ranks of the physical slots in this calculation are still the ranks \(r_{X_e}(L)\) in G. This follows immediately by intersecting the kernel equality of §2 with \(\mathcal C(X_e)\). Hence
\[
 r_X(L)= h_X(L)+\sum_e r_{X_e}(L),\qquad
 h_X(L)=\tau_L^d(\Lambda^+)-{\bf1}_{L<\lambda_X}.                 \tag{5}
\]
Here \(d_X\) is also the weighted terminal distance in \(\Lambda\), since paths between the named poles project and lift at the true minima. For a nested body without exterior return use the real skeleton in (5) and no subtraction. The same convention gives (4) at the top. These equalities require no assumptions on individual slot degrees.

The exterior price can be updated exactly when descending. The shortest outside path around slot e has the weighted cost of the shortest bypass of e in \(\Lambda^+-e\), or in \(\Lambda-e\) if X has no outside return. Any shortest bypass in G stays inside X or makes a single exterior traverse between the two poles of X. Keeping the cheaper exterior representative and using real slot minima preserves the endpoints and avoids repeated visits. Conversely each such weighted path lifts. In particular a virtual cap with an arbitrary unit cost would generally give the wrong rank profile.

## 4. Paying the marker loss just once

The local term \(h_X(L)\) is nonnegative. More precisely
\[
                  \tau_{2L}^{d}(\Lambda)\le h_X(L)
                             \le\tau_L^d(\Lambda).               \tag{6}
\]
For a missing return this follows from monotonicity. Otherwise \(h_X\) is the codimension in the real skeleton cycle space after intersecting with the weighted short span in \(\Lambda^+\), by the same dimension count as (3). This gives the upper inequality. For the lower one, express any real member of that intersection as a sum of short circuits in \(\Lambda^+\). Pair up the terms containing the marker, since their total marker parity is zero. Each pair sums to a real even edge set of weight at most \(2L\). Decompose it into edge-disjoint simple real circuits, each of weight at most \(2L\). Therefore the whole intersection belongs to the real \(2L\)-span. If the marker price is b, the pair cost is actually at most \(2L-2b\), so \(2L\) in (6) may locally be replaced by \(\max(L,2L-2b)\).

Iterate the **equalities** (4)–(5) with the same L throughout. The total of all \(h_X(L)\), plus all image ranks at unopened leaves, equals \(\tau_L(G)\). Apply (6) only to each individual summand. This proves (1) without iterating the factor two. For a disjoint initial collection of edge-disjoint private bodies in G use the direct-sum assertion in §2 to bound the sum of their starting image ranks by \(\tau_L(G)\). Within a slot that is a chain, either insert an explicit series node or use the direct sum of its constituent block cycle spaces. Bridges have zero rank. A zero-cost interface is an identification and introduces no dummy edge.

There is also an exact basis-length description of each \(h_X\). Process the simple circuits of \(\Lambda^+\) by nondecreasing weight, retaining each independent one. The first circuit through the marker is retained, since all earlier retained circuits avoid it. Its weight is \(\lambda_X\). The tail count above L of this greedy basis, **after removing this single circuit**, equals \(h_X(L)\) for every L. Retain all basis members at an uncapped node. When the hierarchy is expanded fully down to unit edges, multiset union of these numerical weights gives exactly the minimum-basis length multiset in G. This describes weights. A list of projected circuits with virtual markers by itself is not a list of simple physical cycles.

## 5. Payment for intrinsic bypasses and actual slots

In any weighted skeleton the number of greedy basis members above a threshold is the corresponding quotient dimension. This holds also in a minimum total weight basis, since each threshold count is minimal simultaneously for the greedy basis and their integrals give the total weight. By (1), summing over skeletons and integrating against \(q L^{q-1}\) yields, for every \(q>0\),
\[
          \sum_v\sum_{C\in\mathcal B_v}w(C)^q
            \le 2^q\sum_{C\in\mathcal B_G}|C|^q,                 \tag{7}
\]
where \(\mathcal B_G\) is any minimum total length simple-cycle basis of G. A nonbridge edge belongs to a real circuit, hence to a member of \(\mathcal B_v\). Its \(s_e\) is at most that member's price. Charge it once to such a member. For \(q\ge1\), the sum of charges \(d_e s_e^{q-1}\) at that member is at most \(w(C)^q\). This and [the physical basis estimate](expander_basis_moment.md#1-statements) prove (2). At the two minima there are also the simultaneous tails, for \(L\ge6\),
\[
 \begin{aligned}
 \sum_v\sum_{e:s_e>L} d_e &\ \le\ C n L^{1-p}\ln^{2p-1}(2L),\\
 \sum_v\#\{e:d_e>L\} &\ \le\ C n L^{-p}\ln^{2p-1}(2L) .
 \end{aligned}                                                    \tag{8}
\]
Both sums concern real nonbridge slots. Indeed charge the first to basis elements above L and use (1) on dyadic scales, or compare the ordered lists of weights by (1) directly. For the second use \(s_e\ge d_e\). All opening occurrences are counted even when nested inside the same physical region. In particular the summable choice \(q=2\) in (2) controls the sum of each minimum times its price of return. Using instead [the nearly quadratic estimate](quadratic_tail.md#1-the-rank-bound) gives (8) at \(p=2\) and (2) for \(1\le q<2\), independently of the disjoint-path power gain. The least real circuit through e has physical length \(s_e\), using exactly two contacts with that slot and a shortest exterior return **within the present opening**.

## 6. Short-scale variation of the cycle images

In a high-independent C4,C8-free G, take a private 2-connected X with two bivalent ports, all its other degrees at least three in X. Then
\[
                          r_X(5)\ge |V(X)|/54 .                   \tag{9}
\]
If \(b_X\ge4\), every mixed cycle of length at most five uses just an actual direct edge of X. Hence in the restriction argument of §2 the mixed terms have zero sum even in X. Apply [the rank estimate](radial_five.md#1-result) in X with total deficit two. If \(b_X\le3\), use X with the actual shortest exterior return adjoined. This is a simple physical graph of deficit at most two with independence of high sites. When a mixed cycle of length at most five exists use (3) without subtraction and the same estimate on this augmented graph. Otherwise the short span restricts just to the short span of X, as before.

All differences of terminal paths of X together span its cycle space. For any simple cycle in X, use two vertex-disjoint approaches from its two terminals to different sites of the cycle, trimmed at the first visits. Menger gives them since after deleting any one vertex there is still a path between the remaining terminal set and the remaining cycle sites in the connected remainder. Zero-length approaches are permitted. Substituting the two arcs gives two simple terminal paths with that cycle as their binary difference.

Consequently any collection of such sections \(X_i\) on one cycle, with independent replacement and disjoint edges, gives at least
\[
                      \prod_i(1+\lceil |V(X_i)|/54\rceil)
\]
distinct cycle images modulo the short span through five. In each term the affine hull of terminal-path images has dimension \(r_{X_i}(5)\) by the preceding paragraph. Their difference spaces are independent by §2 and the fixed exterior is unchanged. The same choice count holds modulo the short span through any smaller threshold. This explains the qualification on fixed images at small cutoffs in [the crossing packing](crossing_packing.md#1-what-is-simultaneous). These images distinguish physical routes. They need not have different lengths, so this count gives no exact cycle target by itself.

## 7. Sharpness and replay

The factor two in (1) cannot be uniformly reduced, even in dyadic-free simple graphs with independent high sites. Take three internally disjoint paths of lengths \(a,a,2\) between two sites, where \(a=2^j+1,\ j\ge2\). The only cycle lengths are \(2a,a+2\), neither dyadic. Treat the long ring as one slot beneath the top triangle whose remaining two sides are the two edges of the third path. Open the ring itself using all its real edges. At \(L=a+2\) the whole physical short span has full rank, while the real ring contributes one until \(2a\). The ratio tends to two. These examples have bivalent interiors.

[The independent checks](radial_filtration_check.py) and [receipt](radial_filtration_check.txt) recompute the global quotient by binary elimination at every integer threshold. They compare the ranks against 1,822 real openings, shortest exterior prices updated locally and the entire greedily selected weight multiset over the hierarchy. Seventy of the 24,049 local threshold comparisons require a loss if the marker is removed. These are controls of the exact identities, with no claim about the asymptotic minimum-order premises.
