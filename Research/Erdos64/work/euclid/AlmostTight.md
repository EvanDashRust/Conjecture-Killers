# The total outside incidence of extra sites

2 January 2027 UTC. This extends [SplitCut](SplitCut.md) to a cut below equality. The threshold is on how many **incidences** of the unassigned high sites lie off their best components. In particular it implies a strict polynomial loss in the number of cut components in the subpower degree regime.

## 1. Result

Take [HighCut](HighCut.md) with n the order of H. Use its finest assignment and call the other sites of S extra. Place every extra site in a component it sees most often. Let
\[
                 W=\sum_{v\ \mathrm{extra}}
                       \big(\deg_H(v)-\max_i b_i(v)\big).
\]
The initial assignment can be chosen to minimize W. Extras which only see a single component cost zero. Make the same assumptions as SplitCut on the comparison inputs and the sufficiently large **fixed** lower degree \(D_0\) of the separator.

For every fixed \(\sigma>0\) there is \(\eta>0\) such that if \(k\ge n^\sigma\), at all large n,
\[
                            \boxed{\quad W+\Delta(H)\ge n^\eta.\quad}   \tag{1}
\]
More precisely if \(W<n^\eta\), there are at least \(n^\eta\) disjoint regular pieces with a polynomial jump as in SplitCut (1), now using exponent \(\eta\). On the additional metric input the home vertex of each has \(\gtrsim n^\eta\) internal cubic neighbors. The power in the boxed degree consequence may be decreased once to absorb that constant. The same statement at equality is proved in SplitCut without counting any extra labels.

In particular for \(\Delta(H)=n^{o(1)}\) there must be \(s-k-2\ge n^{\eta/2}\) extra sites eventually in such a polynomial cut. This is a comparison in the **original order** n. It does not exclude a cut of subpower size. In this statement k counts the nonroot components.

## 2. The new D and T

Form one connected graph per ordinary component with all the high sites placed there, retaining their incidences in that component. An extra with no outside incidence can be viewed as ordinary here, since the high sites are independent. Put one directed edge from its source group to the receiving group for **every** remaining incidence. The arrow total at the root and at the at most W other groups with a positive-cost extra site is at most \(4+3W\), counting outgoing arrows only. Call these groups the initial exceptional list.

Elsewhere \(u_i\ge2,\ v_i\le2\), since each of the two weak sites toward a nonroot component has to be outside it when it has no positive-cost extras. The sum of \((u_i-2)+(2-v_i)\) here equals the outgoing minus incoming total at the exceptional list, hence is at most \(4+3W\). Add all nonregular indices to the exceptional list. Both their number and the **sum of the degrees** of all exceptional indices are \(O(1+W)\). All other groups have the exact two-pole graph of HighCut §3, including possible full internal sites of S with zero outside cost.

The undirected D is 3-edge-connected by the two-part version of HighCut (2). Each crossing high label must pay at least one actual arrow across the partition even if its home is chosen by a tie. The same reasoning proves 3-edge-connectivity of T after splitting the regular vertices. Indeed put each ordinary component on the side of its minus half if split, and put each high site on the side of its plus half, or use the unsplit group for both. If ordinary components occur on both sides, there are at least three different high sites seeing components on both sides. For such a site in an unsplit group use one crossing arrow. For \(x_i\) of a regular group either use such an arrow or, when the halves are separated, its crossing split edge. Zero-cost extra sites stay with the ordinary part. Different charges use different edges. If all ordinary components are on one side, the other contains only isolated plus halves, each of degree three. This proof works at exact equality as well.

## 3. Check the powers in the argument

Use \(R=n^{o(1)}\) for the original cheap turn cap on **regular** sites. The generator argument gives cheap transits at exceptional sites of cost \(O((1+W)n^{o(1)})\), and the sum for single visits to any set of them is \(O((1+W)n^{o(1)})\). For that argument the number of named sockets in the auxiliary incidence graph is its current degree. A visit through a particular exceptional group uses two of its sockets. Reachability by the original short generators is unchanged. Regular minima use at most four local incidences in this argument and are still subpower. The internal block of \(x_i\) has only its two block ends and \(x_i\) possibly missing H stars.

Let \(M=1+W\). It follows from the same independent unit reserve in SplitCut §4 that every simple D circuit has at most \(M n^{o(1)}\) arrows. Indeed the number of nontrivial regular turns is at least half the circuit length minus \(O(M)\) and the extra costs are \(M n^{o(1)}+O(R^2)\). Articulations in D must have degree at least six, hence are exceptional. The number of blocks is \(O(M)\) by the total exceptional degree bound. Consequently the longest D path has at most \(M^3 n^{o(1)}\) edges by the blockwise vine estimate. We can use \(L\le M^3 n^{o(1)}\), increased to at least ten, for the induced-path calculation.

In T every articulation is also exceptional. Its largest block has order \(\gtrsim k/M\), and replacement by cycles at its noncubic sites costs \(O(M)\) sites in total. Write \(\rho\in(0,1]\) for the absolute exponent used in SplitCut §2. The cubic theorem gives length \(\gtrsim(k/M)^\rho\). If this quantity dominates M by a diverging factor, some old simple path has length \(\gtrsim(k/M)^\rho/M\). Thus T has a cycle of length at least a constant times
\[
                           k^{\rho/2}/M^{(\rho+1)/2}.
\]

Take \(\eta_0=\sigma\rho/100\). Suppose \(W<n^{\eta_0}\) and fewer than \(n^{\eta_0}\) regular indices have internal avoidance distance at least \(n^{\eta_0}\). The preceding dominance guard holds. Removing the bad halves and all exceptional vertices leaves an arc of length at least \(n^{\sigma\rho/2-2\eta_0-o(1)}\). Its shortcut version has length at least \(n^{\sigma\rho/2-5\eta_0-o(1)}\). The return scan uses cost cap \(B=n^{\eta_0+o(1)}\), allowing also the new exceptional costs, and \(L\le n^{3\eta_0+o(1)}\). This length dominates \(B^2 L^2\). Thus exactly the same prefix-to-dyadic calculation gives a contradiction, proving the jump claim. The degree consequence follows by SplitCut §6 at a smaller exponent, for instance \(\eta=\eta_0/2\) in (1). Finally \(W\le(s-k-2)\Delta(H)\) gives the asserted extra-site count.

The criterion is not a bound on the degree alone. Even one extra site can carry polynomial outside cost, and that site need not have an actual nonbare arm.

## 4. The new short-deletion input excludes the jump

The [short-deletion result at Mabel 1c4a417258809646a8dfac3f49a30de111aa7089](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c4a417258809646a8dfac3f49a30de111aa7089/Research/Erdos64/work/mabel_ii/expansion/ap_turn.md) now eliminates alternative (1) of **SplitCut** on its stated additional hypotheses. These include the signed, activation, visibility and order tests in that note. The application must be to a genuine block, not directly to the damaged group \(A_i\).

Suppose a regular group has \(d_{A_i}(a_i,b_i)\ge n^{\eta_0}\). In the actual chain of \(K_i\) let B be its nonbridge block containing the nonarticulation \(x_i\), and let u,v be its two chain ports. They are distinct and different from \(x_i\). The port-to-port distance in B is at most \(8s_0=n^{o(1)}\), where \(s_0\) is the original generator length of H (SplitCut §3). The total through minimum on the rest of the chain is also at most \(8s_0\). It follows that
\[
            d_{B-x_i}(u,v)\ge n^{\eta_0}-8s_0 ,
\]
and this distance is finite by 2-connectivity. In particular \(n^{\eta_0}/2\le |B|\le n\) at large n. The old distance is subpower even relative to \(|B|\). The low count in B is exactly two, and B is physical, simple and strictly below N. Apply ap_turn §1 to B with the one deleted site \(x_i\). Its resulting finite distance is subpower in \(|B|\), a contradiction. A short bypass in H outside the chain would not prove this.

Hence, on the combined guarded inputs, for every \(\sigma>0\) and all sufficiently large n,
\[
      \boxed{\quad k\ge n^\sigma
                   \quad\Longrightarrow\quad
           \min_{\text{finest assignments}} W
                        \ge n^{\sigma\rho/100}.\quad}           \tag{4}
\]
No maximum degree hypothesis remains. In particular the equality case of HighCut has \(k=n^{o(1)}\). In the general case, every finest assignment leaves a polynomial number of real incidences off the best components of the extra sites. Labels confined to a single component cannot pay for this. A single high site of unbounded degree could still pay for many such incidences.

The proof of (4) uses neither a diameter bound at ordinary sites inside arbitrary deleted components nor any claim that H has subpower order or bounded circumference.
