# A closing test using sums of pairs of exceptional bodies

The criterion below permits an arbitrary price set on **one isolated exceptional child**. It asks for excess on pairs, even when neither singleton supplies a positive-excess interval. Its catalogue is bounded before any of its pair tests are made. A positive outcome gives a finite cutoff at the actual one-defect minimum, subject to the earlier regional, bounded-skeleton and parity-cover inputs. No parameter choice has yet been verified to have that outcome.

## Fixed inputs and bounded alphabet

Use the physical decomposition and order licenses of [first bad slot](first_bad_slot.md) and [realized grammar](realized_grammar.md). A body P is finite simple, dyadic-free and 2-connected with two bivalent ends and all other vertices of degree at least three. It is admissible only at order strictly below the one-defect minimum N. Write \(L(P)\) for its actual uncharged terminal price menu,
\[
          X(P)=1+L(P),\quad m(P)=\max X(P),\qquad
          E(A)=\max_{[a,b]\subseteq A}(b-2a)
\]
on finite nonempty integer sets, allowing a singleton interval. The N convention allows infinity. We use no inference from a two-defect graph to a one-defect graph.

Fix an integer \(s\ge4\). For a fully specified choice take
\[
      \gamma=2/s,\qquad \delta=1/s,\qquad
      k_s=\left\lceil(1+\gamma)(s+1)/(\gamma-\delta)\right\rceil,\qquad
      J=\left\lceil 1+s k_s+s/\delta\right\rceil .
\]
Call an individual admissible body ordinary for this test if \(m\le s\), or \(E(1+X)\ge\delta(m+1)\). All other body occurrences are called exceptional. As in [singleton test](singleton_test.md), **any** word of ordinary letters gives a passing slot at \(J,\delta\), with arbitrary actual join flags. The small margin used here is only \(m-2\min X\ge2\) on \(m\le s\), together with a unit change. For completeness, if the large letters sum to at least \(s/\delta\) in \(m+1\), their combined intervals have width at least s and can absorb each small letter by its two extrema. Otherwise, at least \(k_s\) small terms suffice by reserving s of the smallest terms, using their unit changes and adding all remaining terms by extrema. Their excess before the outer shift is at least \(\gamma S-(1+\gamma)sS/k\) for k small terms of total maximum S, hence at least \(\delta S+1+\delta\). The positive excess in each large charged set is at least \(1+\delta(m+1)\). In the remaining case the maximum after adding one is at most J. A negative translation for identifications only improves the inequality.

Run a verified **partial** marked round at these fixed parameters, or supply its actual conclusion with integer \(B\ge4\): a compliant partial graph of logical order \(n\ge B\) and at most \(3n/B\) marks with the stated physical hypotheses cannot occur. For example use the [regional rounds](regional_rounds.md) convention with \(B=60r^5\) at a returned scale r. This is stronger than an all-passing whole-atom bound.

Compute the complete admissible alphabet \(\mathcal A\) with every rigid skeleton of order at most \(2B\), including all parallel nodes. Use the terminating finite search of [general pole bound](general_pole_bound.md). One can obtain its output \(J_{2B}\), then enumerate all physical bodies of order at most \(J_{2B}\) with the designated decomposition restriction. This search has **no** requirement that the body itself or its slots pass any new interval test. It includes the finite no-witness row through the physical order of each candidate. Earlier discovery of a genuine one-defect graph permits immediate negative output after the usual independent verification. A single all-bare graph need not be assumed a priori.

## Pair test

For every two exceptional letters \(P,Q\in\mathcal A\), repetitions allowed, require
\[
                E(X(P)+X(Q))\ \ge\ 352B+J-1 .                          \tag{1}
\]
Only the integer sumset of two actual spectra is tested. No word pairing is prescribed across different logical circuits. There is no test on a hypothetical spectrum lacking an actual derivation.

**Claim.** Under (1), every rigid skeleton of every admissible body has order at most \(2B\). Thus the entire admissible class was already in the alphabet.

Suppose otherwise. Take a lowest larger skeleton in an actual decomposition. All children at its slots are in the alphabet by the choice of node. Let G be the logical skeleton opened at its marker, n its order, \(n>2B\). It is 2-connected, and it has at most \(2n\) edges by restoring a putative logical 3-core to full real slots at an order below N. On each edge e let \(q_e\) count its exceptional letters, zero for bare edges. Give e sign \(q_e\bmod2\).

A simple logical circuit C has physical price set
\[
                    |C|-z_C+\sum X(P_i),
\]
where \(z_C\ge0\) counts the identifications and the sum is over all its constituent occurrences. This is an actual independent sum including when two occurrences are on the same edge. Consider a balanced circuit with \(q(C)=\sum_C q_e>0\) even. Pair its exceptional occurrences arbitrarily. For its ordinary letters, the unshifted slot \(1+\sum X\) passes, so \(\sum X\) alone has an interval of excess at least \(1-J\), also valid for an empty list. For a small slot this follows just by taking a singleton at its minimum. The real cycle menu therefore has an interval of excess at least
\[
                \tfrac12 q(C)(352B+J-1) - (J-1) - |C| .
\]
A nonnegative excess would give a dyadic, since these physical cycle lengths are at least three. Thus
\[
                          176 B\, q(C)< |C|.                         \tag{2}
\]
No inference is made on a circuit with only one exceptional occurrence.

## The two possible unpaid edges

Two facts about signed covers are needed.

1. In a 2-connected graph, the nonempty set of edges occurring on no balanced simple circuit, if present, is contained in one series class. Indeed the sign sum and the occurrence of any such edge agree on the entire binary cycle space. Here is a direct verification. For an edge e of this kind, fix one circuit through it, necessarily odd. A 2-connected graph has an ear construction from this circuit: until all vertices are reached take a remaining component and two distinct neighbors on the current graph, then add any missing edges. At every stage any two distinct current sites have a simple path using e. For example this follows by two disjoint flanks to the ends of e, allowing a common endpoint as a trivial flank, then using e. With each new ear the circuit formed by its union with such a path must be odd. These circuits and the first one form a binary basis by their successive new edges and the cycle dimension. Both functionals are one on that basis. This proves the assertion.
2. By [signed graph cover](signed_graph_cover.md) all other edges simultaneously admit balanced simple circuit coverage of weight at least one per edge and maximum load at most 33. We use the edge-coordinate functional in that theorem. The assertion in item 1 alone would not control the cost of this coverage.

The series class in item 1 has size at most two in G. Two distinct members e,f form a cut because their sum as a coordinate functional vanishes on every cycle. Indeed, they cannot be bridges here, and without such a cut e would lie on a cycle avoiding f. In the 3-connected completion the cut must also contain the marker a, giving a cut \(\{a,e,f\}\). A third member g would give another cut \(\{a,e,g\}\), so the symmetric difference \(\{f,g\}\) would be a cut in that same completion, impossible.

Let t count the edges with \(q_e>0\) that lie on some balanced circuit. Apply the cover of item 2 to (2), ignoring circuits with \(q(C)=0\) for the lower charge. When \(t>0\) this gives
\[
                          176 B\, t <33|E(G)|\le66n ,
            \qquad           t<3n/(8B).
\]
There are at most \(t+2\) edges with exceptional letters. Omit all of them with their interiors and mark their endpoints and both marker ends, padding to three sites if necessary. When \(t>0\) this costs at most \(6+2t\le8t<3n/B\). When \(t=0\) the cost is at most six, also less than \(3n/B\) by the assumed order.

Every retained edge has a passing slot by the ordinary-letter proof. All nonanchors and all unmarked anchors retain full physical stars. Each unmarked set with complement of size at least three still sees the three exterior neighbors of the completed skeleton, since none of its incident edges was lost. The expansion is an actual subgraph of order below N. This contradicts the stated partial certificate and proves the claim.

## Closing

If there is no negative output earlier, inspect every body in \(\mathcal A\) for the direct terminal edge and the one-bivalent closing tests of [realized grammar](realized_grammar.md). In the branch without a bivalent at N, deletion of a vertex and the partial all-bare test give \(N\le B\) by the original round. Either perform the full through-order test in that range or also run the direct terminal-edge test on the opened candidate cubic bodies without imposing order below N on that last transition.

For the genuine bivalent branch let \(D=\max(\{m(P):P\in\mathcal A\}\cup\{4\})\). Every actual top block of the graph with its bivalent removed has order less than N and is in \(\mathcal A\). Test all nonempty top words of length \(k<(D+1)^2+2\) with ordinary exterior leads and every choice of internal joins. If \(1-z+\sum X_i\) misses every dyadic, joining the two leads to a fresh bivalent produces an actual one-defect witness. At larger k reserve D unit choices, add the remaining terms by extrema, and lose at most \(D^2\) on the reserve and one on the outer shift. The interval obtained has excess at least \(2(k-D)-D^2-1>0\). This excludes every genuine-defect candidate without having to compare a newly lengthened graph to N. An empty alphabet leaves no possible top blocks.

The order of dependencies is
\[
  s\ \longrightarrow\ (J,\delta)\ \longrightarrow\ B\
  \longrightarrow\ \mathcal A\text{ through }2B\
  \longrightarrow\ \text{pair and direct closure tests}.
\]
The second and third arrows use the earlier conditional termination theorems, not an asserted numerical bound. A positive outcome of the pair test would close the search at these parameters. It does not show that any s has a positive outcome. In particular if an admissible exceptional letter of charged maximum much smaller than B exists, its self-pair can fail (1). This test is an alternative criterion, not a monotone improvement over the replacement grammar in every input.
