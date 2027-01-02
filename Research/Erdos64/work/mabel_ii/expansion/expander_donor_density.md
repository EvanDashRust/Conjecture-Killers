# Positive density of activated donor contacts anywhere on a cycle

2 January 2027 UTC. The distribution of the starts need not be uniform. At an intermediate dyadic stop, retained starts either give the [donor price comparison](expander_donor_panels.md) directly or move in large proportion to the **deleted** cycles. In the second case a new cycle has strictly larger density. The number of rounds is bounded in terms of the original positive proportion.

## 1. Result

Let X be a simple dyadic-free graph of order n with the bisection, arithmetic and pricing inputs of the donor test. Fix \(a,c>0\) and \(0<\sigma\le a/10\). There exists \(\delta>0\) such that the following configuration is impossible at all sufficiently large orders.

* A simple cycle of length \(m\ge n^a\) has at least cm different actual starts of activated arms. Each arm has two simple options of lengths \(u,u+1\le n^{o(1)}\) to a common landing.
* The landings lie on at most \(m n^{-\sigma}\) disjoint simple external donor paths of total order at most \(m n^\delta\). All open arm parts including both options are disjoint, miss the whole cycle and miss all donors. The donors are disjoint from the cycle.
* Every physical landing site receives at most \(m n^{-\sigma}\) arms.

One arm per start is counted. The comparison is for true paths in X. Additional ambient edges are permitted.

## 2. The price test at one stop

Use a cycle of current length M with \(p=M^\xi,\ 0<\xi<10^{-10}\) fixed. Suppose the donor order is at most \(Mp\), the number of donor paths at most \(M/p^{500001}\), and the number of arms per site at most \(M/p^{10^9}\). Let D be the largest dyadic through \(4M/5\), and \(G=\lceil M/p^{50}\rceil\). Make the first stop as in [the donor proof §2](expander_donor_panels.md#2-one-label-per-block). It ends at length \(D+(2G,3G]\) and costs at most \(2p^{151}\) inserted edges in total.

Partition the donors into blocks as in that proof. Drop any arm whose open support or block meets any inserted **vertex** throughout this chain, where a vertex added to a cycle is charged to an inserted edge. Such drops total \(o(M/p^3)\) by the per-block bound \(M/p^{10^8}\). If at least \(M/p^3\) other starts are still on the stop cycle, the entire argument from [the two-turn test](expander_donor_panels.md#3-a-turn-whose-price-depends-on-both-positions) through the last signed comparison applies. It uses just that set of surviving starts in their **current** order, without any hypothesis on their former distribution into windows. This would give D. Thus fewer than that many survive.

## 3. Accounting for missing starts with separately lifted cycles

At each individual edit let u be the number of old edges deleted and v the number of new ones inserted. The symmetric difference of the two simple cycles is a disjoint union on edges of simple cycles. It can have at most \(v+1\le2v\) such members since any one with no new edge would have to be the entire old cycle. Count all such members from every edit separately. The total of their lengths is at most
\[
             M-D+2\sum v\le 0.61 M
\]
eventually, by telescoping the net decreases \(u-v\). Their number is at most \(4p^{151}\).

Every start missing from the stop cycle can be assigned at its first disappearance to one of these members, since both edges at the start are lost on disappearance. The arms reserved at the beginning of §2 after deleting collisions are still independent on **any one** of the members they are assigned to. That member uses only sites of the initial cycle and the new sites already charged. For the new donor list omit each hit block entirely and retain the contiguous remaining portions of the old donor paths, joining neighboring unaffected blocks again. This adds at most one path per hit block. No connection is needed between cycles, and no arm is used in two assignments.

Discard members of length below \(M/p^{154}\), costing at most \(4M/p^3\) assignments since a site was initially used once. If the input density was \(c'\ge c\), at least \((c'-o(1))M\) starts thus lie on retained members, counted at their assignments. At least one individual member has density at least \(1.5c'\). Its length lies between \(M/p^{154}\) and M, the original maximum landing multiplicity still suffices, and the donor volume did not increase.

## 4. Parameters for the iteration

We can suppose \(0<a,c\le1\). Fix J with \(c(1.5)^J>1\). Use \(p_j=M_j^{\xi_j}\) at the successive stages, making \(\xi_j\) increase rapidly but all remain very small. For example take
\[
        \xi_J=\sigma/10^{12},\qquad
                \xi_j=(a/10^4)\xi_{j+1},\qquad
                            \delta=a\xi_0/10.
\]
The current order lies between \(m n^{-154\sum_{i<j}\xi_i}\) and m, hence exceeds \(n^{a/2}\). At every step the old donor volume is bounded by \(M_jp_j\), since
\[
          \delta+154\sum_{i<j}\xi_i
                       \le a\xi_j/2,\qquad p_j\ge n^{a\xi_j/2}.
\]

The donor count is at most \(m n^{-\sigma}+2\sum_{i<j}p_i^{151}\), smaller than \(M_j/p_j^{500001}\) for large n. The original per-site bound still fits \(M_j/p_j^{10^9}\) since \(154\sum_{i<j}\xi_i+10^9\xi_j<\sigma\). All unit prices and the bisection cost are \(p_j^{o(1)}\), since this is a finite list of fixed powers. Thus the tests of §§2–3 can always be applied. The density would exceed one at the end, proving the result.
