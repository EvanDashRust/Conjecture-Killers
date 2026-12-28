# Packing power connectors without a price cutoff

This is an extension of the physical test in [Vivian 365](https://github.com/EvanDashRust/Conjecture-Killers/blob/c65e60af7fc7f06efedf3fa3562c8aefe73bb845/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-365.md). It uses a bound on the **signed cost** of a passage interval. In the main case there is no bound on its prices, on the length of an underlying logical route, or on the number of crossed private slots. The graph test is on real paths. The projection itself is used only for counting and lifting circuits.

## Interval connectors

In a physical dyadic-free graph below the [one-defect minimum](terminal_comparison.md) N, let Z be h prescribed sites. Consider connectors, each with a family of simple paths joining two distinct sites in Z with no other Z site. Supports of different connectors can intersect just in their named endpoints. In particular different supports do not share an edge. Require a real interval \([l,u]\) on each with
\[
                 1\le l\le u,\qquad 2l-u\le B
\]
for one fixed positive integer B, containing a power of two, allowing one or two on a path. A connector in a logical application can use the true private slots of [the physical model](general_pole_geometry.md). A return to the same label that closes a physical simple circuit with this property is already impossible. The statement below assumes the named endpoints are distinct.

Let K be any fixed positive integer such that a simple graph with more than K edges per vertex has a balanced subdivision of the four-clique. Such K exists by [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2), using a sufficiently large fixed average degree and four branch sites. As usual the paths replacing all six edges have the same number of projected edges.

**Claim.** The number of connectors with \(l\ge2B\) is at most \(3Kh\), independent even of B. The number with \(l<2B\) is at most
\[
                      2h(1+\lfloor\log_2(4B)\rfloor).
\]
With \(B=2\) there are at most \(2Kh\) in the first class. For this B the requirement that the interval contain a power follows automatically. For \(l\ge3\), if l is a nonpower just above a power P, then \(u\ge2l-2\ge2P\). The smaller l are already powers.

For the low group select the first available power, at most \(4B\). At a common price p two parallel connectors give a cycle of length \(2p\), impossible, with the two-direct-edge case excluded by simplicity. A dyadic cycle of the simple projection also lifts to a dyadic by multiplication by p. The projection on Z has order below N, hence is 2-degenerate and has at most \(2h\) edges.

For the high group, take one representative per distinct endpoint pair. A balanced four-clique subdivision with t edges per branch would give lower lengths at least \(2Bt\) and signed costs at most \(Bt\) on each of the six branch paths. Every simple circuit in this subdivision is physically available with all the independent indicated intervals. Thus the [seven-interval inequality](disjoint_rails_loss.md#seven-intervals) excludes it. That proof uses just \(1\le l(C)-D_C<(2l(C)-u(C))/2\) with \(D_C\) the preceding power of the cycle interval. No cap on the separate lows is needed. Hence there are at most Kh distinct pairs.

Here is the multiplicity argument. Choose one power \(p_i\in[l_i,u_i]\) per high connector with the same two labels. Write \(z_i=2l_i-u_i\). The selected powers must be distinct by the parallel test. In increasing order of the powers, for every \(i<j\) their sum is strictly between \(p_j\) and \(2p_j\). The **whole** sum interval of the two paths lies in that band. Thus
\[
       1\le l_i+l_j-p_j<(z_i+z_j)/2\le B,\qquad z_i+z_j\ge3.     \tag{1}
\]
Four such paths would give \(|l_3-l_1|\le B-2\) by comparing both with the fourth. But \(p_3\ge4p_1,\ z_3\ge3-B\), hence
\[
           l_3-l_1\ge (4p_1+3-B)/2-p_1>B-2
\]
since \(p_1\ge2B\). For \(B=2\), every pair sum of lows must be odd by (1), impossible even for three paths. This proves the claim.

## Where this strengthens the hub test

A logical route with k bare units and any number of nonbare weak intervals of excesses \(c_i\ge1\) has a true interval with signed cost \(k-\sum c_i\). It can be counted at \(B=2\) whenever this number is at most two. For a four-slot connector with at least one nonbare edge the lower price is at least four and this signed test always holds. The wholly bare four-slot paths have price four and cost at most \(2h\) in number. Thus at most \((2K+2)h\) disjoint four-slot connectors are possible with no occurrence of a price cap. The same projection for two-slot connectors uses either the bare price two or a forest of intervals of nonnegative excess.

Consequently in the distance-two low-site test in [Pass 365, Section 5](https://github.com/EvanDashRust/Conjecture-Killers/blob/c65e60af7fc7f06efedf3fa3562c8aefe73bb845/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-365.md), with distinct low contacts and degree at most \(\Delta\) in the low graph, the number of starting contacts with a two-edge low path to another contact is at most \(3(1+\Delta^2)(2K+2)h\). Pick one witness per start. One chosen low triple conflicts only with starts in the union of three radius-two balls. Thin greedily and apply the projection. The assigned incidence to Z can have arbitrarily large actual cost. The same-label case already gives a dyadic on a four-slot circuit.

The requirement on B in the general statement is material. A power somewhere above a chosen interval does not suffice for the parallel test (1). A list of arbitrary possible power prices without any interval information is still subject only to the old price-by-price test. [The arm application](signed_arm_access.md) arranges the power in the interval itself.
