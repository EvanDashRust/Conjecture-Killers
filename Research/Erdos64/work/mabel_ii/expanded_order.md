# Paying for expansion in the order bound

1 January 2027 UTC. Here is a physical comparison with an explicit one-third exponent. It uses [counts of expensive slots](slot_counts.md), including the separate treatment of stars and the terminal three-edge test. No asymptotic pricing theorem is needed to evaluate the comparison at a **given true circumference**.

## 1. Physical statement

For a genuine ordinary body Y of order strictly below N let P denote its longest terminal path in **actual edges**. Let \(b\ge3\) be any integer upper bound on its physical circumference. Then
\[
                 |Y|\le4P^6 2^P,\qquad
                 |Y|\le U(b):=2^{32}(b+1)^{11}3^{b/3}.                    \tag{1}
\]
One may round the final exponential up. These are separate bounds. In particular P need not be bounded by b. The inputs here are the [physical decomposition](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), strict comparison for 2-degeneracy, and the graph estimates just cited. The comparison itself makes no density assumption at any scale.

At a node let \(p_e\) be the true maximum of a real slot, and \(P_i\) the maximum of a child raw in it. The true maxima of all children in that slot sum to at most \(p_e\), since the extra charges are actual unit edges or identifications. The order of Y is at most the order of the opened skeleton plus the sum of orders of all children. The only other physical interfaces are edges or identifications. Every real position can be used on a simple terminal path, by 2-connectivity with the marker, and on a simple real cycle, by 2-connectivity of the opening. The choices on that one path or cycle are simultaneous. Thus
\[
                    P_i\le P-2,\qquad p_e\le P,\qquad p_e\le b.
\]
For the first inequality a nonterminal position in a rigid skeleton has at least one further step on each side of the route. If the position is incident to a terminal, there is at least one other step and the lead at that terminal is a genuine unit by its bivalence. The rigid skeleton has no real edge between the two terminals. At a parallel node each nontrivial alternative has two real leads.

## 2. Induction on the longest terminal price

For small P use the [path lemma](third_depth.md#1-a-third-of-the-circumference) in Y at the ports to get treedepth at most \(P-1\) after deleting both. For any previous set S of removed vertices containing both ports, \(c(Y-S)\le2|S|\) by the peeling orientation since all other sites have degree at least three. The orientation exists since Y is below N. Thus \(|Y|\le 2\cdot3^{P-1}\). In particular for \(1\le P\le64\), \(|Y|\le4P^6 2^P\). For example \((3/2)^P/P^6\) has its maximum in that interval at an endpoint by convexity of its logarithm.

Take \(P>64\) and assume the first estimate of (1) for smaller prices. For each integer \(1\le j\le P/2\), at most
\[
                            256(P+1)^2 2^{P-2j}                             \tag{2}
\]
children have \(P_i=j\). Indeed the at most two positions above \(P/2\) contribute at most \(2P\) children. For the other positions, at height k there are at most \(k/j\) such children per position. Summing the tail counts (5) of [slot counts](slot_counts.md#4-layer-counts) gives at most
\[
                128(P+1)^2 2^{P-2j}\sum_{i\ge0}(1+i/j)4^{-i}.
\]
The sum is at most \(16/9\), leaving room for the \(2P\) charge.

Each position holds at most one child above \(P/2\). There are at most two such children in all by the terminal three-edge argument. Their orders together use at most half of \(4P^6 2^P\), since each has \(P_i\le P-2\). By (2) the other children use a fraction at most
\[
                  256\frac{(P+1)^2}{P^6}\sum_{j\ge1}j^6 2^{-j}
               = 256\cdot9366\,\frac{(P+1)^2}{P^6}<1/4 .
\]
The skeleton has at most \(1+P\,3^{\lfloor P/2\rfloor-1}\) sites by [the line count](slot_counts.md#1-component-accounting), also below a quarter of the proposed bound. The dipole is smaller. This proves the induction.

## 3. The physical circumference estimate

Keep the original b through the entire comparison. At any node there is at most one child with \(P_i>b/2\), by [the real-cycle charge](slot_counts.md#4-layer-counts) and the sum within its position. Follow that child whenever present. After the first step the terminal maximum is at most b, and it decreases strictly thereafter. There are at most \(b+1\) nodes visited. All children off this chain are paid in full by §2, with no double charge for a nested node on the chain.

At one visited node the skeleton costs at most \(2b^2 3^{b/3}\) by [slot counts (2)](slot_counts.md#1-component-accounting). In the possible single position above \(b/2\), all children outside the continuing chain cost at most \(4 b^6 2^{b/2}\) combined, since \(\sum P_i^6\le(\sum P_i)^6\). In each remaining position of integer price j the order charge is at most \(4 j^6 2^j\) by the same inequality. Sum using [slot counts (6)](slot_counts.md#4-layer-counts), bounding exact layer sizes by the upper tails. The total for those remaining positions is at most
\[
  324 b^2\left(2 b^6 2^{b/2}
                   +3^{b/3}\sum_{j\ge1} j^6 (2/3)^j\right)
                         +32 b^{10} 2^{b/2}.
\]
Here \(3^{\max(0,b/3-j)}\le1+3^{b/3-j}\). Both series in the proof are evaluations of \((z\,d/dz)^6(1-z)^{-1}\), giving 399630 at \(2/3\). Since \(2^{b/2}\le3^{b/3}\), adding the skeleton and the possible exceptional position and multiplying by \(b+1\) gives the second inequality of (1). In fact the displayed bounds give
\[
                    |Y|=O(b^3 3^{b/3}+b^{11} 2^{b/2})
                        =O(b^3 3^{b/3}).
\]
The larger polynomial in U keeps the numerical coefficient simple.

## 4. A computable comparison for the bivalent ring from R

Suppose the tie-broken witness at N has a bivalent site q. Delete q and take [the real ring decomposition](../astra63/serial_reassembly.md#the-block-chain-at-a-bivalent-vertex). Let R be the largest sum of slot maxima on any real logical circuit in any of the ring blocks' derivations. Then each raw block of the ring has physical circumference at most R. Indeed a simple cycle either uses a real circuit at the current node or is confined to one constituent body, since the slots are chains. The blocks are strictly below N. Put \(J=R^2\). A terminal path in any such block has length at most J by [the elementary path comparison](../astra63/exceptional_price_bound.md#a-low-realization-on-every-slot).

There are at most \(3J^2\) blocks. For this additional step use the [two-unit raw margin](../astra63/bare_count_prices.md#1-statement-and-charging-convention) and [unit difference](../astra63/cardinality_prices.md#2-uniform-data-including-at-a-turn) with their prior proof dependencies. If there are \(k\ge J\) blocks, use a unit pair in each of J blocks. The resulting consecutive interval has diameter J, so it absorbs the other menus in turn by overlapping translates, since each has gaps at most J. Relative to the two extreme totals the losses are at most \(J^2\) at each end. The fixed joins cost at most \(k+1\) actual edges. Thus the final interval of true cycle lengths has upper endpoint minus twice lower endpoint at least
\[
                              2k-(k+1)-3J^2 .
\]
This must be negative by dyadic avoidance. Each length tested comes from a single traverse of the ring. This yields the explicit comparison
\[
                         \boxed{\quad N\le 1+3R^4 U(R).\quad}              \tag{3}
\]
In particular \(N=O(R^7 3^{R/3})\) by the sharper asymptotic in §3. No estimate on the sum of all root maxima is required. This is a bound at a supplied value of R. It does not turn an asymptotic price bound with unspecified constants into a numerical cutoff. It is only for the genuine bivalent branch. See [transfer](transfer.md#2-conditional-conversion-at-a-genuine-first-failure) for the other branch and the separate first-failure question.

[Checks](check_depth.py) and [receipt](check_depth.txt) enumerate marked path problems on 2-connected atlas graphs, off-curve tests with three prescribed labels and many choices of subdivisions, and all marker deletions in the 3-connected atlas graphs. The tests compute the best line and perimeter budgets directly from the six orientations of the three contact pairs. They also check the split rule recursively, the two exceptional counts and the series constants. A negative control in the diamond shows that a path left by erasing the marker does not suffice for the separator proof. The numerical tests do not check every possible physical expansion.
