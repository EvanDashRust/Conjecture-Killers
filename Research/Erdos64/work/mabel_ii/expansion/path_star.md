# The private-arm obstruction at arbitrary relative core price

2 January 2027 UTC. Combine [the marked-vertex localization](path_marks.md) at one scale and [the nested spread bound](path_spread.md) at the other. This removes the bound on \(m/D\) in [the earlier star theorem](path_receiver.md). It still requires the physical **complete star** with the stated small spreads on its other pairs. Disjoint expensive pairs and the triangle of [Vivian 967](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-967.md) remain distinct alternatives.

## 1. A two-terminal core with restorations

Take F and its arms to a common x as in [the narrow-core lemma](path_spread.md#1-finite-scale-statement). Write d,b for the minimum and maximum length in F, and let k count the internal bivalents not giving a private interval of signed excess at least \(\lambda D\). We need only the selected arms. It is permitted to ignore arbitrary other incidences that F originally had at its other internal bivalents. Assume \(b-d\le K D,\ b\ge D/3,\ D\to\infty\), with \(K,\lambda>0\) fixed, and assume
\[
                        b\le (2+\delta_*/2)d,                    \tag{1}
\]
where \(\delta_*\) is the positive slope improvement of [the damaged margin](shared_margin_damage.md#1-statement). Under the inputs of those results and [the separating estimate](path_marks.md#3-a-separating-estimate-for-attached-arms), there is \(\xi>0\) such that
\[
                                k\ge \xi b .                     \tag{2}
\]
All constants are independent of b and D. In (1) one may use any smaller slope improvement.

Indeed along any denial sequence with \(k=o(b)\), (1) forces a linear number of internal bivalents by the damaged margin. The possible two endpoint deficits cost at most two, since each has positive degree. Therefore there are at least two good sites. By [the spread bound](path_spread.md), \(b\le C(1+b-d+k)\), whence \(b=O(D)\). This uses just (1) of the spread bound with the prescribed K, or its stronger last section. Every cycle of F costs at most \(2b\) by the two-approach proof in [the branch calculation](path_receiver.md#2-linear-loss-even-at-the-one-third-boundary). Apply the separating estimate to the good sites and use \(z\le k+2\) there. It gives \(1+k\gtrsim D\), a contradiction. This proves (2).

## 2. Uniformly many original arms at every branch

Use the actual complete-star input of [the receiver theorem](path_receiver.md#1-statement), dropping \(m\le R_0D\). Thus \(D=m-a\to\infty\), L consists of at least two old labels other than x, and \(B=\max_{y,z\in L,\ y\ne z}H_{yz}\le(D-6)/3\). In the actual graph of the return core with x and the private x-arms removed let \(\mathcal B\) be all the private branches of [Vivian 969](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-969.md). Use instead its one entire two-label core if \(|L|=2\). For \(A\in\mathcal B\) write \(b_A\) for its maximum at its own two true ends, keeping just its incidences at these ends.

The proof of [the open deficit and contact conditions](path_receiver.md#2-linear-loss-even-at-the-one-third-boundary) did not use an upper bound on \(m/D\). We have
\[
       b_A\ge d_A\ge D/3,\qquad
       b_A-d_A\le B\le D/3,\qquad b_A\le2d_A .
\]
The ordinary part has all its edges on true through passages, as in that proof. There are multiple original x-arms, since a sole one could not pay the linear charge (2) there. Thus each joint lies at its own physical site, bivalent in the core, with at most the original defect additionally low. Use just the arms at the internal bivalents of A. They are ordinary q-free tests. They meet A only at their own bases and one another only at x. The folded comparisons of [the free split](path_spread.md#2-a-linear-number-of-free-decisions-on-one-path) in fact use x itself, as the same actual x occurs on these arms. The whole graph used is a subgraph of the strict original owner with its contacts.

Take \(\lambda\) as in [the uniform family test](path_receiver.md#4-a-single-family-for-all-the-ratio-and-volume-tests), chosen before any upper price ratio. By (2), omitting the possible defect, at least \(\xi' b_A\) distinct actual x-arms at that branch have
\[
             d_i>D/3,\qquad E_i<\lambda D,                    \tag{3}
\]
where \(E_i\) is their greatest signed interval excess and \(d_i\) their actual minimum price. The guard on \(d_i\) is the private-leaf bound, kept with its true poles. The open branches have disjoint interiors. Therefore for the **one fixed list** in (3) there are at least
\[
                    \boxed{\,\xi'\sum_{A\in\mathcal B} b_A
                                    \ \gtrsim\ |L|D\,}           \tag{4}
\]
distinct arms. The implicit constants include \(\lambda\) and the absolute proof inputs only. Each is incident with one distinct genuine joint, regardless of repetition of a boundary site elsewhere. A branch whose through maximum is much larger than D has to pay at its own maximum in (4).

## 3. The cycles and the order losses are private too

As in [the bounded-scale deduction](path_receiver.md#4-a-single-family-for-all-the-ratio-and-volume-tests), (3) gives \(P_i/d_i\to\infty\) uniformly over the list, and therefore
\[
                      \min_{y\in L} H_{xy}/D\longrightarrow\infty .
\]
For the latter use \(P_i-d_i\le H_{xy}\) separately at every y by the actual continuation of [Pass 967 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-967.md). At the extra [fixed-power inputs](path_signed_scale.md) each private order exceeds \(d_i^A\) for every fixed exponent A at sufficiently large D, with the additional quantitative version on its own inputs.

One can strengthen the cycle conclusion to miss **both** terminals. Indeed in the graph of an arm, its two terminals have degree at most two by the strict comparison with leaf pruning. Remove the terminals and keep the two inward sites of a maximizing traversal. They are different for large D. The connected open component has at most four low sites and maximum between these inward sites exactly \(P_i-2\), since we can restore the two edges to any such route. Use (2) of [the proper interval proof](path_proper.md#2-a-long-link-paid-at-its-own-maximum) at circumference \(c_i\) of the open graph, raised to at least three. This gives
\[
                   E_i\ge a_0(P_i-2)-C_0(c_i+5)-2 .
\]
The final two is the loss on restoring the terminal edges. Since \(E_i<\lambda D=o(P_i)\), there is a simple cycle of length \(\gtrsim P_i\) wholly in each open arm. These cycles are vertex-disjoint. This uses no sum of cycle lengths as one physical price, and no assertion involving all the external banks in [974](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-974.md) at once.

Thus unbounded detour ratios in the core continuations cannot alone explain the complete star. The individual arms in (4) each have a large internal physical cycle, an obstruction at their own distance and a large order. This leaves the possibility of many very large receivers and does not bound the access deficit or the least counterexample order.

[Controls](path_spread_check.py) and [receipt](path_spread_check.txt) include the arithmetic of (1)–(4).
