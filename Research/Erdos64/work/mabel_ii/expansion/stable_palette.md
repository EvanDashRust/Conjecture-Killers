# Retaining the prices of earlier tests through subsequent deletions

1 January 2027 UTC. In a working expansion argument the current graph may be missing many vertices already used for actual switches. It is useful to keep the arithmetic effect of cycles running through them. This uses a bounded number of further comparisons, without asking any later path to traverse an already occupied vertex.

## 1. A finite stabilization lemma

Suppose every state has a nonempty set \(C\subseteq\mathbb Z/M\) containing zero, \(M\ge2\), and every permitted trial leads to a subset. Trials may depend on the full history. Put \(J=\lceil 5\log_2(2M)\rceil\). Starting at the initial state, whenever possible pass to the end of a trial on which for some \(1\le j\le J\) the cardinality \(|jC|\) decreases by a factor greater than \(6/5\). Here \(jC\) is the set of j-fold sums with repetitions allowed. It is used for counting only.

After at most \(J\lceil\log_{6/5}M\rceil\) such restarts there is a state E with the following property for **every** allowed trial P starting there. There is one \(j<J\) with
\[
                         C(E)\ \subseteq\
                            jC(P)-jC(P).                          \tag{1}
\]
Indeed every counted cardinality starts at most M, decreases weakly and stays positive, proving the restart bound. At E some \(1\le j<J\) has \(|(j+1)C(E)|\le(6/5)|jC(E)|\), since otherwise even the J-th sumset would exceed M. For any trial P and \(x\in C(E)\), both \(jC(P)\) and \(x+jC(P)\) are in \((j+1)C(E)\), and each has size at least \((5/6)|jC(E)|\). They intersect, giving (1). In particular j can be chosen once for E before considering the later trials. No full stabilizer or gcd assumption is involved.

## 2. Costs for actual physical cycles

Use the [working graph and skeleton conventions](expander_finite.md#2-geometry-and-the-integer) at inverse expansion t, with \(L=\lceil\log_2(2u)\rceil=O(\log t)\). Fix \(R\ge t\) polynomial in t. Use all actual simple cycle lengths at most R visiting at least three current anchors, and zero, for the set C. The price of each cycle uses real link options. The anchor inheritance in smaller working graphs gives inclusion at each trial. No artificial edge or signed circuit is a member of C. Use for example \(M=\lceil(100R)^2\rceil\).

The [cumulative pruning](expander_finite.md#3-a-budget-depending-on-the-modulus) for the gcd of the link integer can be performed at the same time. On each restart demand either a strict increase of that integer by divisibility or a drop as in §1. There are \(O(L^2)\) restarts altogether. With explicit per-trial budget f this requires \(O(f L^2)\) explicit sites and \(O(t f L^2)\) cumulative implicit losses. In particular the station-count condition \(qL=o(u/t)\) holds when \(f L^3=o(u/t)\). All other trial budgets still have to allow those extra logarithms. This calculation never reevaluates a signed combination as a set of disjoint paths.

In a permissible trial P let V contain a positive switch for each nonzero absolute arc difference from a three-exit test on each current cycle counted in C. If the three arc lengths are \(a_1,a_2,a_3\), summing the three signed differences \(|C'|-2a_i\) gives the actual length \(|C'|\). They may use different pairs of the three disjoint exits. Each length from E is therefore a signed sum of at most \(6J\) members of V. The identity is over the integers for large t, since \(6JR+R<M\). In particular a price using an earlier, now occupied, vertex is still represented in the arithmetic. Only switches in the current graph are selected for physical use.

Here the three-exit tests are the [protected-buffer constructions](expander_two_fifths.md#3-actual-exits-and-updating-a-path). The stabilization applies at any cutoff R for which those tests are individually available. If a later argument offers changes using a new exterior vertex, one must allow for reserving this vertex and prove the individual exit test afresh. The signed expressions here feed the [online subset-sum lemma](expander_palette.md), whose conclusion uses one choice per actual step only. See [the local access calculation](theta_prices.md) for a use of (1).
