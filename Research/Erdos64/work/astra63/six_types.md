# Eliminating all six nonisolated-triangle overlap types together

30 December 2026 UTC. A finite descent addressing [Vivian 523 §§4–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-523.md). The only small cluster excluded from this list is the isolated triangle T. A triangle inside one of the permitted pieces is allowed. The proof preserves degree by a Hall matching, with two physical detours for parallel edges.

## 1. Physical setting and conclusion

Let G be finite simple and dyadic-free. Use disjoint copies of P, X, R2, R4, R5, R6 from [Vivian 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md). For reference the internal edges and the available ports in the original numbering are as follows.

| Piece | Edges | Ports |
|---|---|---|
| P | 01 12 23 34 40 | 01234 |
| X | 01 12 23 34 40 25 56 60 | 13456 |
| R2 | 01 12 20 13 34 45 50 | 2345 |
| R4 | 01 12 20 13 34 45 50 46 63 | 256 |
| R5 | 01 12 20 13 34 45 50 26 64 | 356 |
| R6 | 01 12 20 13 34 45 50 56 67 73 | 2467 |

A seam is a true unit edge between different pieces using one port of each. A port takes at most one seam. Other incidences can be ignored. Require a nonempty collection. Let b count all ports without a seam in this collection.

**Theorem.** For \(0\le b\le2\), G contains such an assembly only if there is a dyadic-free simple graph of order at most the number of pieces, of minimum degree at least two, with at most b bivalents. With b zero this means minimum degree at least three. Thus the assembly is impossible within the corresponding minimum order, using the unrestricted minimum for zero, the [one-defect minimum N](terminal_comparison.md) for one, and the [two-defect minimum](two_defect_hubs.md) for two. These are separate comparisons.

We argue by assuming there is no such smaller graph. In particular every nonempty simple graph of minimum degree three with at most as many sites as pieces must have a dyadic. Use the multigraph Q on the pieces with the selected seams. One visit to a piece in a simple circuit gives a *turn*. Its augmented prices count a simple internal path plus one outgoing seam. They add independently around the circuit, since the pieces are disjoint and no piece is visited twice. The only later expansions outside this convention will be explicit.

## 2. The only dangerous simple cycles

Use the following submenus of augmented prices, verified by [direct enumeration](check_six_types.py). Extra options in a class can be ignored except where used explicitly.

| Name | Prices | Locations |
|---|---|---|
| G | 2,5 | P adjacent |
| A | 2,5,6 | X 34 or 56, R2 34 or 45, R6 67 |
| C | 3,5,6 | X 35 or 46 |
| D | 4,5 | X 36 or 45, R2 24, R6 24 |
| N | 3,4 or 4,5,6 | every other turn |

In this table N as a turn name is unrelated to the order minimum. A D turn is always a possible price four, and R6 at 24 also has price eight. We call C and D *vulnerable*. At X these are just the pairs from opposite sides of \(\{3,4\}\mid\{5,6\}\).

For a dyadic k of at least four, every simple k-cycle in Q forces a physical dyadic unless it has one of these forms:
\[
 \begin{array}{ll}
        k\equiv 1\pmod3,& \text{exactly one C, all others G},\\
        k\equiv 2\pmod3,& \text{exactly one D, all others G}.
 \end{array}                                                     \tag{1}
\]
Thus, in particular, it needs **exactly one non-P piece** to escape that lift.

Here is the calculation in full. Treat A initially as G. If only G occurs, take 2 at every visit. Otherwise aim for \(4k\), subtracting four per choice to work in deviations. Each of the a G positions offers \(-2,1\), with possible total \(a-3u\) for \(0\le u\le a\). Each C offers \(-1,1,2\). All other positions supply zero and one of the two unit signs.

* Two or more C's can supply 0,1,2 in total. These occur for two, and another C preserves them by addition. Round \(a/3\) up for the G part and use zeros elsewhere.
* For one C with at least one D or N position, take the G contribution \(1\) or \(-1\) when its residue permits and cancel with C. At residue zero use the other position's unit change and its opposite at C.
* With no C but at least two D or N positions, equal unit signs can supply the three deviations \(0,\pm1,\pm2\) of that sign, including zero. Round \(a/3\) on the appropriate side. With opposite signs use a nearest representative of the G residue in \(\{-1,0,1\}\).

It remains that \(a=k-1\), which is zero or one modulo three. With one N and residue one, use price three to offset \(+1\), or price six to offset \(-2\). Residue zero needs only four. A single C can cancel residue one, and a single D can cancel zero. These are precisely the reductions in Pass 523. Finally if there is any A among the a positions, even the two remaining cases close. Use price six there. For C take price three, requiring the other \(k-2\) G positions to supply deviation \(-1\), possible at \(k\equiv1\) with \(k\ge4\). For D take price five, requiring \(-3\), possible at \(k\equiv2\) with \(k\ge8\). This proves (1).

Two parallel seams can occur only when one end uses G or A and the other D. Indeed adding any other two submenus gives four or eight, as can also be checked directly. Three parallel seams would require a triangle in the graph of G, A and D pairs at each end. At X the eligible pairs lie in the two matchings 34,56 and 36,45, whose union has no triangle. In R2 the eligible pairs are 34,45,24 on a star. In P they form the pentagon. In R6 they are 67,24. There are no such pairs at R4 or R5. Thus parallelism stops at two.

## 3. Detours left available in the host

Call a pair of parallel seams a double. The following three physical facts let us reserve degree for the later matching.

1. **No R6 has two doubles.** Otherwise one pair is 24 and the other is 67, with distinct partner pieces. The first partner has G or A and hence price 5, the second D and hence price 4. On R6 take the vertex-disjoint paths \(2,0,5,6\) and \(4,3,7\). They connect the two 24 ends to the two 67 ends. Together with the two partners and all four seams this is **one** cycle of length \(5+4+2+5=16\), counting the two partners' augmented prices, the two extra seams and five internal R6 edges.
2. **An R6 with a double at 67 need not guard its 24 turn.** In a cycle of (1) using 24 the opposite end of the double is a non-P piece, absent from the cycle. Take \(2,1,0,5,6,7,3,4\) in R6. Replace edge 67 by the two extra seams and a three-edge internal passage of that partner. The price increases by four, giving 12 augmented. Here \(k\equiv2\bmod3\) and \(k\ge8\). Use price two at all other pieces and raise \((2k-10)/3\) of them to five. This gives \(4k\). There are enough since \(0\le2k-10\le3(k-1)\).
3. **A P with a double can absorb an exception at a different partner.** If the double partner is absent from a cycle of (1), the two cycle sockets on this P are consecutive and different from the doubled sockets. Its long arc contains the edge between the doubled sockets. Use the other piece as in item 2, raising the augmented P price from five to nine. In the C case take price three at C and price two at the remaining \(k-2\) sites, raising \((2k-8)/3\) of these to five. In the D case take price five at D and instead raise \((2k-10)/3\) of the remaining sites. Each count is integral in its stated residue class and lies between zero and \(k-2\). Both totals are \(4k\).

All detours keep the same two external seams of the original visit. The bypasses are made one at a time with a partner otherwise unused. A seam removed in the comparison below remains a physical edge of the host.

## 4. Optional choices and the Hall condition

The following non-P pieces will make one binary choice.

* At X unless it has a double in an A pair, choose one side \(\{3,4\}\) or \(\{5,6\}\) to mark.
* At R2 or R6 unless it has a double in an A pair, mark just 2 or just 4.

At every double delete exactly the seam marked by its D-end. In fact that end makes a choice. At X a double on an A pair would consume an entire side, excluding any double on D. At R2 the A and D pairs all use 4. The R6 conflict was excluded in §3. Each D pair has one seam on each side of the choice. The G or A end of a double makes no deletion at that pair independently.

For **single** seams delete only those satisfying all the following tests on the original data.

* One end is a marked socket of a choosing non-P piece.
* The other end is on a P having no double.
* Its P socket is adjacent around that pentagon to a socket with a seam to another P.

The deletion budget at X is two. When it makes a choice all its losses are at the marked side. Without a choice it loses only one per double, at most two. At R2 and R6 the corresponding budget is one, by exactly the same count and the double restrictions. There are no deletions at R4 or R5. A P with any doubles loses one per double, at most two. It remains to limit the single losses at a P with no double.

There can be at most three possible single losses there. Indeed if it has at most one P neighbor, only the two positions adjacent to that seam could be lost. If at least three, at most two positions remain. For two P neighbors the three losses are possible only with their sockets diagonal. List as constrained those P having three possibilities, before making any binary choices. Each has three **distinct** choosing neighbors on these seams.

These triples admit a matching assigning a different neighbor to each constrained P. To prove Hall's condition suppose u such P have only \(v<u\) choosing neighbors in total. Regard these v neighbors as branches, and the u pentagons as independent triple middles. In the binary space using zero or two incidences at each middle there are \(2u\) free bits. Multiply over all v branches, using their own incident bits, the polynomials
\[
                          1+\sum_i z_i+\sum_{i<j}z_i z_j .
\]
The product after linear substitution has degree at most \(2v<2u\). Every monomial misses a bit and sums to zero over the binary field. The zero selection contributes one, hence some nonzero selection also contributes one. The branch polynomial vanishes at weights one and two.

Each used middle now pairs two different branches. On the used branches the resulting graph has minimum degree at least three. A parallel pair would give a quotient four-cycle with two non-P positions, excluded by (1). Thus the graph is simple. It has at most the number of original pieces as sites. By the initial comparison it has a dyadic. Each of its edges uses a separate middle, so the lift is a simple quotient cycle of twice that length with at least two non-P positions, again impossible by (1). This proves Hall's condition.

For each assigned neighbor make the choice **saving** the assigned P seam. The assignments are distinct, so this can be done simultaneously. Choose arbitrarily elsewhere. No P loses more than two seams.

## 5. The comparison closes

The surviving quotient is simple. The budgets leave degree at least three at a fully occupied piece. Thus its total deficit below three is at most b. There is no isolate. If a leaf exists then \(b=2\); remove the leaf, leaving a nonempty graph of minimum degree at least two with at most one bivalent. Otherwise no pruning is needed. The assumed absence of a smaller witness therefore gives a dyadic k-cycle in the surviving quotient.

By (1) its unique non-P piece v must use a vulnerable pair. If v has a double at an A pair, then the following cases exhaust the possibilities.
* at X that double goes to a non-P partner and leaves just one side available for P neighbors, excluding a vulnerable turn,
* at R2 the same fact occupies socket 4 with a non-P neighbor,
* at R6 use the first detour of §3 that gives price 12.

Otherwise v made a choice and one of the used incidences there was marked. That seam survived, so it is single. Its P endpoint has an adjacent seam to another P by the form of the cycle. Consequently this P has a double, or the single seam would have been deleted. Its partner is a non-P piece **different from v**, since the seam to v is single. It is therefore absent from the cycle. Item 3 of §3 now gives the physical dyadic. This is the final contradiction.

## 6. Scope, missing seams and exterior consequences

The six-piece **full** case already has a stronger unconditional proof by [the earlier path argument](six_clusters.md). With one missing seam incidence one may also join two copies at the missing ports by a bridge and use that proof. The present method resolves the two exceptional price patterns from Pass 523 by a different descent. It applies with **two** missing incidences under the corresponding order license, and more generally permits many missing incidences if the filtered quotient has enough degree left.

Indeed do not impose any bound b at first. If the Hall condition fails we still obtain a smaller minimum-degree-three graph from the failing subfamily. Otherwise after making all the deletions the resulting simple graph has no dyadic cycle, by the detours of §5. This gives actual necessary inequalities on the *local* losses after filtering. Under the two-defect comparison, every nonempty subgraph of the filtered quotient has total deficit at least three. Under the one-defect comparison the corresponding lower bound is two. Use the total deficit \(\sum(3-d)_+\), pruning a leaf if necessary in the two-defect version. For example an assembly using just P pieces loses no seam to the filter, and any number of pieces can have two missing ports each if enough actual degree survives. The test rules out minimum surviving degree three within the unrestricted minimum. These assertions treat the quotient as another graph for a minimum-order comparison. They do not require it to have another six-piece partition.

For a subcubic packing of the six types at order at most \(N_2\), there is also a linear uncovered fraction. Let F be the graph on the selected vertices using every actual edge between them. No further edge within a piece is possible by the pair distances and square or triangle test when using the complete short-cycle partition of [Pass 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md). For arbitrary prescribed copies one may instead omit extra internal edges, but for the following uncovered fraction require every edge within each packed vertex set to be included in its piece.

Every nonempty induced subgraph of F has total deficit at least three. For a union of whole pieces use the theorem. Each partially present piece costs at least two boundary edges by 2-connectivity. Thus a violation has just one partial piece and no other loss. If no whole piece occurs, no included site can be a port, since an unused port incidence would cost a further unit. The nonsockets in any of the six types induce at most a forest or a triangle with an isolated vertex, by the table. Every nonempty subset there has deficit at least three. Otherwise the remaining whole pieces send at least three seams to the partial piece by the theorem on their own union. Fill that piece out. Since it has at most five sockets the new union now has at most two missing incidences, impossible.

Apply the [boundary-three argument](mixed_factor_holes.md#every-subgraph-and-the-linear-consequence) and [linear loss](linear_loss.md). For clarity, let Z be the deficient sites of F. A nonempty U avoiding Z cannot have at most two outside neighbors. Keeping U and every such neighbor having at least two incidences into U costs at most one unit per neighbor whether retained or omitted, contradicting the induced-subgraph bound. Pad Z to at least three sites if necessary and complete it to a clique for the host comparison, which gives a 3-connected graph for order at least four. Linear loss gives \(|F|=O(1+|Z|)\), equivalently \(O(\sum_{v\in F}(3-d_F(v)))\) for nonempty F. Thus for subcubic graphs of order at most \(N_2\), the number of uncovered sites plus original degree deficit is at least a fixed positive fraction of the order. A site outside this packing may be on an isolated triangle T. No conclusion excluding all mixtures with T follows here.

[Checks](check_six_types.py) and [receipt](check_six_types.txt) cover the menus, residue cases, detour costs, loss budgets and finite matching examples. They do not constitute a formal proof.
