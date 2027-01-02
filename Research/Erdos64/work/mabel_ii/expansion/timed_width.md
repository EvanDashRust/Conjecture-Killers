# Polynomial physical width forces a polynomial degree in the unrestricted host

2 January 2027 UTC. This eliminates a branch of [the metric bag test](expander_bag_pairs.md) as a possible way to avoid all high vertices. It uses the original host rather than any closed cell decomposition. In particular **no bound on maximum degree is assumed** for the alternative below.

## 1. Result

Let X be a simple 2-connected dyadic-free graph of order \(n\le2N\), with at most one original site below degree three and strict numerical comparison below N. Use the [linkage inputs](timed_linkage.md#1-result), [metric bag selection](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag), [balanced matching construction](expander_balanced_paths.md#1-statement) and [terminal fan proof](radial_terminal_fan.md#1-result-and-scales), including the stabilized return and bounded-divisor wave below. In particular subpower metric bisection T and full short span s follow from the indicated [fixed-power estimates](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) with [the separate crossing route](restart_unweighted.md) also available at its own inputs. No all-scale disjoint-path power is required for this implication.

Write \(w=1+\operatorname{tw}(X)\), and suppose \(w\ge n^\beta\) for some fixed \(\beta>0\). For any fixed
\[
                       0<\lambda<1/23,\qquad
                          0<\tau<\lambda/12,                    \tag{1}
\]
at least one of the following is necessary, uniformly as n grows.

1. A single site has \(\gtrsim w/\ln^6(2w)\) distinct short activated approaches in X from different sites of one subgraph of order at most \(w^{1+\lambda+o(1)}\). The approaches have subpower price and private open supports off that one common site. In particular its degree is at least this large.
2. A set of sites each receiving at least \(w^\tau\) short activated approaches receives at least \(w^{1+\lambda-o(1)}\) of them together. These approaches have different starts along a common minimum-cost linkage, with disjoint supports away from their receiving sites. No open site is used on the linkage. Thus
\[
                   \sum_{\deg_X v\ge w^\tau}\deg_X v
                                          \ge w^{1+\lambda-o(1)} . \tag{2}
\]

Here an activation is a unit choice at a bounded private two-contact network on the individual path, preserving its ends. The paths in (2) need not end at the same site. A site can receive many paths but it is never used repeatedly in any claimed simple cycle. Both alternatives imply
\[
       \boxed{\displaystyle
          w\le (1+\Delta(X))^{276} n^{o(1)} .}                  \tag{3}
\]
For the first edit proof alone use \(\tau<\lambda/48\) and 1104 in (3). A further transfer to **internal vertex expansion** of arbitrary subgraphs is in §5.

## 2. Numerical form of the linkage alternative

Suppose the two terminal sets have all cross distances \(n^{o(1)}\), and a linkage of rank p is feasible. If none of rank \(\lceil p/2\rceil\) with orders through \(w^\lambda\) is feasible, take the rank j of [the marginal calculation](timed_completion.md#5-choice-of-rank) at fraction \(1/2\). Then
\[
       H>w^\lambda,\quad j>p/2,\qquad
                      M_j\ge jH/O(\ln(2n)).
\]
Use w as the scale in [the completion argument](timed_completion.md#1-one-update); equivalently \(n^{o(1)}=w^{o(1)}\) since \(w\ge n^\beta\). For \(c_e=4\) in [unit survival](expander_surviving_units.md), or 16 for its other proof, take
\[
   \tau<t<\lambda/(3c_e),\quad
       3t+2\nu<\tau_1<\lambda/c_e,\qquad \nu>0.
\]
Use \(q=\lceil w^t\rceil,\ L=\lceil w^{t+\nu}\rceil,\ K=\lceil w^{2t+\nu}\rceil\), so \(W=KL=o(w^{\tau_1})\). All three relative errors \(W/H,\ q/L,\ q/\sqrt K\) vanish by fixed powers, hence (3)–(4) of the completion proof apply. In its §3 discard trajectories through \(w^{\lambda_1}\) for \(c_e\tau_1<\lambda_1<\lambda\) and arcs below \(w^{\lambda_2}\), with \(c_e\tau_1<\lambda_2<\lambda_1\). Apply survival between those exponents at the scale w. The edit proof only requires subpower bisection as a function of w. Alternatively on a subsequence with \(\ln w/\ln n\to b\ge\beta\), use fixed exponents in n strictly inside the margins multiplied by b.

Consequently the linkage yields \(\gtrsim M_j/r_0\) actual arms to receivers each getting at least \(q/2\ge w^\tau\), by [the final grouping](timed_completion.md#4-what-is-forced-at-large-marginal-cost). For \(p\gtrsim w\) this already proves alternative 2.

## 3. A somewhat larger allowance for a compact support

Here are the specific exponent changes needed for the first alternative. In the [terminal trial construction](expander_terminal_trials.md) use h polynomial in n, \(L=\lceil\log_2(2h)\rceil\), and a support U with h terminals retaining all but \(O(L^3(d+h^{1-\zeta}))\) after d deletions through \(c h/L^3\), with \(\zeta>0\) fixed. Suppose
\[
                |U|\le h^{1+\omega},\qquad 0<\omega<1/23.
\]
We can use \(p=h^{1+\omega}\) for its circumference bound. The geometry and arithmetic of [the exterior congruences](expander_terminal_congruence.md) and [the activated fan](radial_terminal_fan.md#1-result-and-scales) still work. We detail the budget to avoid importing the numerical range of the earlier exponents.

Choose
\[
 \omega<d_0<1/23,\qquad
       8d_0<e<(1-7d_0)/2,\qquad
       2e<b_0<b_1<1-7d_0 .
\]
Use \(r=\lceil h^e\rceil,\ K_i=\lceil h^{1-i d_0}\rceil\) for \(1\le i\le7\), \(M_i=\lceil h^{b_i}\rceil\) for \(i=0,1\), and \(D=\lceil rL^{12}\rceil\). Keep \(f,f_0\) from [the previous budgets](expander_terminal_trials.md#4-scales).

* Cleaning and the number of long paths in the endpoint laws are charged at \(|U|/r=o(K_7)\) with power slack, since \(1+\omega-e<1-7d_0\). This is the only path packing bound required. No old link opening needs order bounded by r. Its actual **simple paths** are bounded after cleaning. The short-demand proofs use \(O(\ln(2|U|))=O(L)\).
* Each buffer tree has order \(O(rL+K_i h^\omega L^7)\) by [the linked cycle calculation](expander_terminal_trials.md#3-a-fresh-cycle-and-a-short-tree-of-prescribed-capacity). This is \(o(K_{i-1})\) for \(i\ge2\) and \(o(f)\) for the first, with fixed power savings even against extra logarithms. Thus the temporary entrance tree, the two actual held trees, all new trees and the moving reset satisfy [the same avoidance estimates](expander_terminal_closing.md). The number of sites in the union bound over at most two losses is at most \(|U|^2\le h^{2+2\omega}\), so the eight-endpoint check still works.
* The ordinary modulus obeys \(H\ll h^\omega L^3=o(r)\) by the long linked cycle. Congruence costs satisfy \(D^2=o(M_0)\), \(M_0=o(M_1)\), \(M_1=o(K_7)\). The ordinary tests, the exterior offers and actual initial query through \(rL^2\) therefore fit the same proof. The \(O(L)\) stabilizations and one further trial stay within the previous explicit budgets. The removed hanging groups touch \(O(rL^5)=o(h)\) terminals.
* If the stabilized divisor stays bounded on a subsequence, start [the bounded adjustment wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached) on just this terminal block in X, with k greater than that bound. Use the original s-short generators at every round. There are only \(O_k(\ln(2n))\) rounds, costing \(n^{o(1)}\) on the designated route on top of the \(O(rL)\) initial block cycle and the bounded private change. The nonempty block has \(\gtrsim h/L^3\) sites. The growth comparison uses the ambient z at most one, the full short rank and linear edge count. This gives the required all-residue initial query below \(rL^2\), impossible. No bound on the support's degree loss is used.
* Thus the stabilized divisor tends to infinity. In the [short fan calculation](radial_terminal_fan.md#3-service-on-any-list-of-old-passages) use \(s\ln(2n)=n^{o(1)}=o(r)\), the same bounded private test, and the same \(O(h/L^7)\) explicit loss. Each current matching has order \(\gtrsim h/L^3\). All current contacts and trials meet [the additional avoidance budgets](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms) since the total tree orders are \(o(f)\) and the extra \(O(L)\) visits cost \(O(rL^3)=o(M_0)\). These are the size requirements in that argument. Its [logarithmic label count](radial_terminal_fan.md#5-a-logarithmic-number-of-labels) therefore gives at least \(c h/L^4\) different short arms to one actual site, with starts in U.

This argument uses only the indicated short fan result, not the stronger path budget for external offers through a larger cutoff. The latter would require further inequalities.

## 4. Applying the two tests at the original width

Take \(h_0\asymp w\) terminals inside [one physical metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag). For every two disjoint lists among them each of size at least \(c_0 h_0\), \(c_0=10^{-6}\), there is a linkage of size \(p=\lceil c_0h_0\rceil\): fewer than p losses leave both represented in the same giant. All cross distances are subpower in X.

If any test fails at rank \(\lceil p/2\rceil\) through order \(w^\lambda\), use §2. Otherwise apply [the balanced support construction](expander_balanced_paths.md#1-statement) to all those demands. It gives one physical graph P of order \(O(w^{1+\lambda}\ln^2(2w))\) with bag size \(\gtrsim w/\ln^2(2w)\). In P take an actual block attaining its width, selecting \(h=\lfloor w(P)/3\rfloor\) terminals by [the elementary argument](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). Use the block itself as U. For any fixed \(\lambda<\omega<1/23\), \(|U|\le h^{1+\omega}\) at large n. The loss after d small deletions is at most d, hence fits the input of §3. The fan there proves alternative 1. This is an application at a scale of the original width, irrespective of whether an integral expanding region has been found.

## 5. Measured expansion and order consequences

If (3) fails with a fixed power excess, pass to a subsequence with \(w\ge(1+\Delta)^{276} n^\eta\), \(\eta>0\). Then \(w\ge n^\eta\), and \(\Delta\le w^{(1-\eta)/276}\) since \(w\le n\). Choose \(\lambda,\tau\) from (1) with \(\tau>(1-\eta)/276\), a contradiction to either alternative. This proves (3) by fixed choices, without passing to a moving exponent in the inputs.

Every physical subgraph F of order at least two, including one with arbitrary incidence losses, has
\[
           \alpha(F)|F|\le 8 w
                      \le (1+\Delta(X))^{276} n^{o(1)} .        \tag{6}
\]
Take a centroid bag of a decomposition of F at unit vertex mass. Each remaining component has order at most half. If the bag costs less than \(|F|/4\), group remaining components to between one quarter and one half of the order and use its genuine exterior in F. Otherwise use \(\alpha(F)\le2\). All occurrences of n and of maximum degree in (6) refer to X.

In particular at \(\Delta(X)=n^{o(1)}\), the strongest possible internal expansion bill of **every** physical subgraph is subpower. On X this gives \(\alpha(X)\le n^{-1+o(1)}\), compared with the elementary lower bound \(2/\lfloor n/2\rfloor\) there. These rates are still compatible. At a minimum with an articulation, work in the two actual one-defect lobes, using treewidth as the maximum over blocks. This changes no power in the conclusions.

The implications are asymptotic and conditional on the stated comparison inputs. They give no absolute order bound without a further restriction. In particular a subpower width or a polynomial high-degree obstruction has not been eliminated. See [the tests](timed_linkage_check.py) and [receipt](timed_linkage_check.txt) for the exponent arithmetic as well as the path construction.
