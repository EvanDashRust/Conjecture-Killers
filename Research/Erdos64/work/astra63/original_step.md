# Many equal steps retaining an original price

31 December 2026 UTC. An alternative to [the differencing in Vivian 677 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/607e1d73/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-677.md#5-turn-arbitrary-integer-savings-into-an-exact-arithmetic-progression). The step is chosen among the **original** positive integers. This matters if they are all large and we need a progression of large total span.

## 1. Finite lemma

Let \(a_1,\ldots,a_k\) be positive integers with sum at most n. Use
\[
                       L=1+\lfloor\log_2(n+1)\rfloor .
\]
A representation of a positive d uses at most L **different indices**, with coefficients in \(\{1,-1\}\), summing to d.

For any \(B>0\), fewer than \(L^2 B\) indices have values d admitting fewer than B pairwise disjoint representations in the full list. In particular if k is positive, some actual \(a_i\) admits at least \(k/L^2\) such representations. If all values are in \([a,2a]\), the resulting equal-step progression has span at least \(ka/L^2\).

**Proof.** While any bad index remains, choose one as a pivot. In the current list take a maximal disjoint family of representations of its value, starting with the singleton pivot itself. Erase their union, fewer than LB indices. In the remainder the pivot value has no representation of the specified kind, by maximality.

If we reached L pivots, their \(2^L\) subset sums would be distinct. Otherwise cancel common indices and take the earliest pivot in the remaining relation. It is a signed sum of at most \(L-1\) later pivots, all present after that pivot's erasure. This contradicts maximality. But there are at most \(n+1<2^L\) integer sums. Thus fewer than L rounds suffice. This proves the claim counting bad indices with multiplicity.

In fact the bound works also if the list extends outside a specified set of k candidate pivots, using the total n for all terms. If the last assertion is needed only once, take pivots until either the first sufficiently large family occurs or the list is exhausted.

## 2. Physical meaning and several desired steps

Suppose k independent binary changes on one physical configuration give savings \(a_i\) relative to a common state. In a representation of d turn on precisely its negative terms for the first state, and precisely its positive terms for the second. The second state saves d relative to the first. Disjoint index sets make the new choices independent, always using actual configurations in the old family. Other changes may be held in either state. If all old choices preserve an external pairing, so do all new choices, including the recentered starting state.

If several specified values each admit B disjoint representations, repetitions allowed in the specification, any list of at most \(\lceil B/L\rceil\) such requests can be realized simultaneously with disjoint index sets. Indeed each previously used representation blocks at most L members of a disjoint family for the next value. This gives genuine rectangular sums on the prescribed steps. There is no assertion that the smallest obtainable step is one. For example every input value might be an even multiple of a large integer.

[Checks](check_original_step.txt) compare maximum disjoint representations with the pivot assertion and verify the actual two-state lifts on small inputs. No search for all representations is part of the proof.
