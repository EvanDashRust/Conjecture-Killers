# Exclusion of all linear-order expanding minors in a qualified opening

31 December 2026 UTC. Candidate written theorem for adversarial review, downstream of [the compact exterior result](compact_exterior.md) and [the subdivision argument](subdivision_expansion.md). This extension concerns dense minor models and permits arbitrary high degrees in both graphs. It does not resolve the finite first obstruction.

## 1. Statement and dependencies

Let G be the logical graph of a qualified rigid opening of an ordinary derivation below the one-defect minimum N, with the incoming marker unavailable. Take the common maximum opened logical circumference M tending to infinity. For every fixed \(c,\alpha>0\) there is no simple **ordinary minor** on at least \(cM\) vertices with vertex expansion at least \(\alpha\) on all sets up to half the order, eventually.

Here is the dependency chain. Assume such a minor of order n. Then \(n=\Theta(M)\) by a DFS stack and lifting through branch trees.

1. [Bounded-radius model](bounded_minor_model.md). Retain a fixed-rate expanding minor of comparable order with disjoint branch trees of bounded logical radius and private connectors of bounded logical length. A long connector or long tree leg in a large matching would make a long turn on an actual simple path in the original qualified opening. Its path-length bound is \(O(M)\).
2. [Visibility and price cap](minor_price_cap.md). Prune at the original expansion rate of the branch graph to cap the prices of all logical slots on relevant transits by a polylogarithm. The transit between two incident edges in the same branch uses its direct tree path. The pruning tests take place only along true simple lifts.
3. [Sparse selection and parity](minor_apertures.md). Choose a sparse comparison inside the dense graph, keeping anchor certificates at nearly all old branches. The compact exterior proof, at polylogarithmic losses, obtains a linear number of separate records at a bounded stable modulus h. There is a sparse short-routing graph E and a dense long-routing model D. For even h their costs have consistent parities at all possible transfer sites. An actual label at a merged endpoint is restored only when choosing the individual price. At most two final labels are available for each record of interest.
4. [Long return](minor_long_connector.md). At any suitable pair of the records, from their initial anchors x,y there is a return disjoint from the arm interiors with prices
   \[
       b+jh\quad(0\le j\le R^8),\qquad
       m-R^6\le b\le m-R^6+O(R^4),                               \tag{1}
   \]
   for every integer \(m\in[\xi n,c_0 n]\) with sufficiently small fixed \(c_0>0\) and any fixed positive lower fraction \(\xi<c_0\). Here R is a sufficiently large fixed power of \(\lceil\log_2(2n)\rceil\). For even h, b has the parity of the two E endpoint colors added. This uses no higher residue rule on the long part.

We verify the final selection and arithmetic. In each record let \(U_i=l_i+A_i\) be its prices from the anchor a of that record to a label in Y. The initial cost \(l_i\) is polylogarithmic and the maximum in the full final-arm menu \(A_i\) tends to infinity. All records are disjoint off Y. The possible forbidden partners for (1) cost only the [two-link bound](minor_apertures.md#4-include-the-local-connections-at-intersections) from the compact proof. With \(Z=\lceil\log_2(2n)\rceil^{10^8}\) we have \(|Y|=O(n/Z^{89})\) and \(O(Z^{.1})\) forbidden partners per fixed record. The additional deletions in D for that pair cost at most polylogarithmically many branch sites after the common omissions, so they require no extra restriction on the partner.

## 2. Varying the choice without changing the label

Suppose each of a linear number of records has an interval
\[
                       [s_i,s_i+h-1]\subseteq U_i.
\]
At each of its h prices record one actual last label. Choose a majority label and retain those prices. They meet at least half the residue classes modulo h. Partition by this actual label, by the retained residue set \(S\subseteq\mathbb Z/h\), and for even h by the initial anchor color. An additional \(O(\log n)\) classes per such type is harmless. There are at most \(O_h(|Y|\log n)\) classes, so some class contains a permitted pair.

If h is odd, \(S+S\) is the entire group because \(|S|>h/2\). If h is even, \(S+S\) contains every even residue. Indeed for even e the involution \(r\mapsto e-r\) has two fixed points. Avoiding e in the sum excludes both fixed points and permits at most one element in each other pair, fewer than \(h/2\). Thus for a power P at least four, if
\[
                            m=P-s_i-s_j
\]
is in the linear range of (1), take that return. For even h its b is even by the matched anchor colors. Choose actual prices at the retained common label giving sum congruent to \(P-b\) modulo h. Their sum lies within \(2h-2\) above \(s_i+s_j\). The remaining deficit above b is therefore nonnegative, at most \(R^6\), and divisible by h. Apply (1). This closes a true simple cycle of price P. There is a single visit to the shared actual label, and both spoke choices are independent of the long return.

## 3. Two applications

First the positive interval excess in \(U_i\) is \(o(n)\) except for a vanishing fraction. Otherwise, on linearly many records there is an integer interval \([d_i,f_i]\) in \(U_i\) with \(f_i\ge2d_i+\epsilon n\). Fix \(\delta>0\) with \(4\delta<\min(c_0,\epsilon)\). Let \(Q_i\) be the first dyadic at least \(d_i+2\delta n\). Then \(Q_i\le2d_i+4\delta n\). Use
\[
                          s_i=Q_i-\lfloor\delta n\rfloor .
\]
These h consecutive costs fit in the indicated interval eventually. Add the common Q as the extra class, possible with \(O(\log n)\) values by the original polynomial price bound on a simple logical passage. Take \(P=2Q\) so \(m=2\lfloor\delta n\rfloor\). This is in (1), giving the contradiction of §2.

Consequently we can retain linearly many records with \(E(A_i)\le o(M)\) since \(l_i=o(M)\). Apply the full arm calculation of [compact exterior §8](compact_exterior.md#8-unbounded-last-arms-and-the-old-linear-scale) through the last menu conclusion. Its proof uses only that these are true folded arms with at most one merged label, original logical slots and the original qualified-opening path bounds. Thus \(d(A_i)=o(M)\) and h consecutive prices in \(U_i\) occur at \(o(M)=o(n)\). Use them in §2 with a power P in \([c_0n/4,c_0n/2]\). This places \(m=P-s_i-s_j\) in the linear range again. The resulting contradiction proves §1.

## 4. Consequences and distinction

Every ordinary minor of order \(O(M)\) has pathwidth \(o(M)\). In detail every subgraph of order at least \(\epsilon M\) is also a minor and has expansion tending uniformly to zero. The [bounded-depth separator argument](subdivision_expansion.md#8-sparse-ordinary-minors-and-bounded-orientation-models) applies without the sparsity qualifier, and then one lets \(\epsilon\) decrease. This is a statement about the minor. It does not bound the number of distinct sites needed to cut an arbitrary branch set in the original graph.

The [cube control](cube_terminal_barrier.md) has linear treewidth at bounded longest-path ratio and excludes fixed expansion on every linear topological model, yet admits a linear expanding ordinary minor. The preceding theorem would therefore rule out this mechanism at a genuine qualified opening. Whether the combination of linear treewidth and bounded path ratio alone supplies the required expanding **ordinary** minor is a separate question. No assertion of an absolute circumference bound or of an unrestricted proof follows here.

[Finite checks](check_all_expansion_minors.py) and [output](check_all_expansion_minors.txt) test the median, tree-turn parity, rooting loads and arithmetic of choosing a majority label. These do not certify the asymptotic results or the existence and compatibility of the required paths in the two routing graphs.
