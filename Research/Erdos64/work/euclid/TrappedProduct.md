# A large Cartesian product with long intervals that admit no return in the entire graph

2 January 2027 UTC. This updates the obstruction in [Vivian 1013](https://github.com/EvanDashRust/Conjecture-Killers/blob/946ca64db78b28046847ee7af143e0e316980edb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-1013.md). For one very large choice of the targets, the missing compatible return is impossible even if one can change the realization of **every** price after seeing the proposed return. The localization lemma is finite. The volume and price consequences use the uniform inputs below.

## 1. Statement

Use the hypotheses of [TypicalPairs](TypicalPairs.md). In the physical graph X let S be any nonempty set of s sites containing all low sites, L a cap on all simple paths off S, and put
\[
                        t=n/s,\qquad H=\sqrt L.
\]
Assume \(\ln t\ge\lambda H\) for fixed \(\lambda>0\), \(L\to\infty\). For **any** function \(K=K(L)\to\infty\) with \(K=o(H)\), there are two disjoint sets of actual vertices \(A,B\subset V(X)-S\), each of size at least \(t^{1-o(1)}\), and one interval I of integers such that

1. For **every** \(x\in A,\ y\in B\), every price in I is available on a simple physical x,y path in \(X-S\). One may take
\[
             I=[b,\lfloor(2+\epsilon)\log_2^2 t\rfloor],
             \qquad b=o(L),\quad b>2KH                          \tag{1}
\]
for some fixed \(\epsilon>0\). At each pair all prices can be witnessed on at most \(22L+2\) sites. In particular I contains dyadics.
2. **Every cycle in X through x and y has length at most \(2KH\)**. This holds for all choices of the two sites in the product. In particular no simple path of any of the prices (1) between these sites, however obtained, admits an internally disjoint return making a simple cycle in X. There do exist cycles through each such pair. This is a sharp distinction between two actual path questions on exactly the same endpoints.
3. Under the additional inputs of [CutBalls §3](CutBalls.md#3-what-may-interrupt-a-priced-line), we may also require that every such pair has X-distance at least \((2+\epsilon')\log_2 t\) for some fixed \(\epsilon'>0\).
4. The entire family, including all the selected supporting paths and all cycles through any of these pairs, can be kept outside the closed X-neighborhood of S of any prescribed radius \(o(H)\). This last assertion uses only CutBalls (1).

The sets may depend on K, S and the prescribed radius. No assertion is made for two arbitrary previously specified sets of targets. Even for bounded s these \(n^{2-o(1)}\) pairs could have vanishing proportion among all pairs. No positive constant density is implicit.

## 2. A finite containment test at an incompatible fork

Let Y be a real 2-connected two-terminal body at ports a,b. Suppose all nonport incidences of X are present in Y. Take two genuine child bodies in its ordinary opening, each with two poles, retaining all its open X stars. Assume each has terminal maximum more than half the terminal maximum P of Y. The children are in distinct slots and no terminal path of Y uses both, by simultaneous substitution. Indeed a terminal path using any interior vertex of such a child has to pass through it from one pole to the other. Both maximum choices could then be installed, giving a price above P. The children meet at most at a pole. The marker is not an available edge of the opened body.

Choose x,y in the respective open child interiors. Any simple cycle through x and y that uses an edge outside Y must enter and leave at its two different ports. There are no other exits. Opening at its exterior gives a single terminal passage of Y containing both x and y, impossible. A cycle cannot use two nonempty outside arcs and also these internal vertices without repeating a port. Therefore
\[
                      C\ni x,y\quad\Longrightarrow\quad
                             C\subseteq Y,\quad |C|\le2P .       \tag{2}
\]
The length bound follows from disjoint first approaches from a,b to a cycle and taking its longer arc, with trivial approaches permitted. Every pair x,y lies on a cycle in Y by 2-connectivity. This proves more than a failure of disjointness for one chosen construction of long paths.

The same test applies to the level-d bodies of [CommonArmIntervals](CommonArmIntervals.md). For two distinct branches use their **first differing** good fork. At that fork no ordinary traversal can use both parallel alternatives, and the deeper designated bodies lie strictly inside the two alternatives by the actual unit leads. Hence in that construction the ambient cycle bound through any of the prescribed cross pairs is already \(O(\sqrt L)\). In particular a disjoint return to the long end of that specific interval cannot be obtained by going outside its entire supporting body. The rest of this note obtains much larger target sets and the longer width (1) at a slowly growing factor in (2).

## 3. Two large incompatible children at the same parent

First enlarge S by the required ball of radius \(o(H)\). By CutBalls (1), this replaces t by at least \(t\,2^{-o(H)}=t^{1-o(1)}\). L remains a valid upper bound. We keep the original t for reporting sizes. By [OrdinaryVolume](OrdinaryVolume.md) there is a strict ordinary body of order at least \(t^{1-o(1)}\). Its largest first-generation raw child is still that large and lies wholly off the enlarged S by TwoBranchLength §2. Work in that child, with every true path through L. The following two counts explain why incompatible choices survive with both orders nearly as large in exponent.

**First truncate at through price \(KH\).** Above this price at most \(2L/(KH)=2H/K=o(H)\) binary bits are necessary on any line using the half-price code. Each step choosing one of two children of more than half the current price can pay the other's maximum on one actual free path starting at a fixed pole. Use [ForkVolume §3](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line). Positions and indices for the half drops cost \(o(H)\) further bits by OrdinaryVolume (4) and geometric summation. The stopping depth is at most L. This counts all the earlier nodes and all first stops by \(2^{o(H)}\), with the earlier skeleton sizes also through \(2^{o(H)}\). Therefore some first stop, possibly the root itself, has order
\[
                              V\ge t^{1-o(1)}.
\]
Otherwise even taking the largest stop and multiplying by the count could not cover the sites. Formally the construction gives \(V\ge (t^{1-o(1)}-2^{o(H)})/2^{o(H)}\). There must be a stop since \(\ln t\ge\lambda H\).

**Now force two choices by order.** In the stop's ordinary derivation let M be the maximum over forks of the smaller order of two children each above half the parent price, taking M equal to two if there is no such pair. Retain the root and descend only through children of order **greater than M**. At any occurrence at most one such retained child can be above half the parent price. Thus the half-drop index and depth instructions alone describe every retained occurrence. Their number is \(2^{o(H)}\) by the identical estimate. Including all their immediate children and the sites of their skeletons preserves that bound, since each such list has size \(2^{o(H)}\). Every omitted subtree on this frontier has order at most M. Consequently
\[
                        V\le (M+1)2^{o(H)},\qquad
                            M\ge t^{1-o(1)}.                    \tag{3}
\]
A maximizing pair therefore exists. Denote its two actual child bodies by U and V' and their common parent by Y. Both are large as claimed. The price of Y is through \(KH\). It is irrelevant whether the split is rigid or parallel. Its full nonport stars survive up to X, so (2) applies there.

## 4. Fill all cross pairs without a loss of density at either side

Fix \(\alpha>0\) sufficiently small in terms of \(\lambda\). Then \(\log_2^2 t\ge\alpha L\), and \(L\ge(2+\eta)\log_2^2 t\) eventually by TwoBranchLength. Choose \(0<\xi<1/2\) fixed with \((1-\nu_\alpha)\sqrt{1+\xi}<1\), using TypicalPairs §1. Apply that theorem **separately to each of U and V'**, taking its two terminals as its own initial cut, at width
\[
                            D=\lceil(1+\xi)\log_2^2 t\rceil .
\]
Every possible low site is included and the cap L holds throughout. The total number of lost choices per body is at most
\[
                        2+2\,2^{(1-\nu_\alpha)\sqrt D}
                              \le t^{1-\sigma}
\]
for some fixed \(\sigma>0\) eventually. The loss is negligible by (3). Each surviving x or y has one body entirely off its own two old poles, with (2) of TypicalPairs from **either** entrance to it. The two new bodies are disjoint even if U and V' share an old pole.

Connect these new bodies by a shortest path within Y. Every pair of sites in Y is at distance through \(2KH\) there by 2-connectivity and the circumference bound. This approach stops at the two new ports used, by full open stars. The two intervals concatenate with this single path, giving width \(2D\), with bottom bounded uniformly by \(2KH+2\rho(L)L=o(L)\). The storage bound follows from the two individual bounds of \(10L\) and the length of the connector. Take the largest bottom rounded up, raised to at least \(\lfloor2KH\rfloor+1\), and use any fixed \(0<\epsilon<\xi\) in (1). All these supports lie in Y. This proves the first two assertions.

For §1 item 3 use CutBalls (2) in U and V', each with its two poles as cut. Since \(\log_2 t\gtrsim_\lambda\sqrt L\), at radius \(\lceil(1+\epsilon'')\log_2 t\rceil\) with a sufficiently small fixed \(\epsilon''>0\), the two ball counts are at most \(t^{1-\sigma'}\) for some fixed \(\sigma'>0\). Delete them from their respective lists. A path in X connecting the remaining sites must reach a pole of U and enter by a pole of V'. Its initial and final costs are therefore at least the indicated radii, even when the two poles used coincide. All estimates survive this further deletion. Because of (2) and the choice of the initial body, the metric buffer applies to the ambient cycles as well as to the price witnesses.

## 5. Remaining route to a contradiction

To force a cycle price by joining complementary arms one has to find compatible sites or configurations outside this obstruction, or charge the incidence cost of the many nested two-vertex cuts directly. For instance in the product just obtained, if a pair has two internally disjoint x,y paths, **each** price is at most \(2KH\). The existence of high prices on a different set of paths at those exact same sites cannot be used in their place. This is consistent with a large compatible product at another pair in the sense of Archimedes PairAllocation. The containment statement is independent of how many marked vertices either side carries.
