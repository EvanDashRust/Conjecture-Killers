# An induced forest with a prescribed system of outside paths

This is a second exact parity reduction of [the complementary forest count](forest_turns.md). It handles **all** subcubic graphs. The complementary forest in that note is spanning, while the forest here is induced on a chosen proper set. In the cubic case existence comes with a further restriction on the actual midpoint contacts. These are finite comparisons without any growing-order license or slot cost bound.

## The formula

Let G be a finite simple graph of maximum degree at most three. Let A be empty or an even set of vertices of degrees at most two. Use the circuit and path count of [the general identity](forest_turns.md#the-general-identity), with that set A. It has the same parity as the following count.

1. Choose \(I\subseteq V(G)\) inducing a forest, and put \(U=V(G)-I\).
2. Cover U by vertex-disjoint simple paths on
\[
                          2,\ 6,\ 14,\ 30,\ \ldots
\]
vertices apiece. These are **orders**, not edge lengths. Ignore extra edges between their sites. Every terminal in \(A\cap U\) must be an end.
3. At every path end outside A choose one actual edge to I. The terminal ends send none. In each component K of \(G[I]\), require the number of chosen links to K plus \(|A\cap V(K)|\) to be even. Count the actual choices of links and of the paths, with no orientations.

When A is empty, a chosen path with its two chosen links has length \(2^k-1\), \(k\ge2\), between its contacts in I. The contacts can coincide. For paths between distinct contacts there is no conclusion about their distances inside the forest.

Thus **every nonempty subcubic graph without dyadic cycles has an odd number of these configurations for empty A**. If G contains a cycle, both I and U must be nonempty. Indeed the outside paths cannot have their required links when \(I=\varnothing\), and taking \(I=V(G)\) would require the whole graph to be a forest. For cubic G the order of I is even and at least two. If G has exactly two bivalent terminals s,t and is otherwise cubic and dyadic-free, taking \(A=\{s,t\}\) counts modulo two the target \(s,t\) paths of lengths \(2^k-2\). This formula applies with the same A after arbitrary edge erasures in that graph.

## First separate the matching on the active sites

Write \(X=\partial E(G)\triangle A\). In a contributing complementary forest F the path part D consists of disjoint nontrivial paths of even order and isolates. Indeed no site of degree three can be isolated in F because it belongs to X. Every nontrivial path has a unique perfect matching, using alternate edges from either end. Let P be their union and use \(U=V(P)\), so the isolates of D form I. The order of each D path in **matched pairs** is a power of two.

Replace the requirement on F by summing over all \(Q\subseteq F\) with \(\partial Q=X\), allowing F to be cyclic temporarily. For fixed D the number of choices of Q has the desired parity by the same forest boundary calculation as before. Keep the path requirement in D. It is enough to sum over D which are unions of paths and isolates, since the additional D with higher degrees could never have contributed to the original count. For fixed P and Q put
\[
                  T=E(G)-(P\cup Q),\qquad
                  \partial T=U\triangle A .
\]
Here P and Q are disjoint. At sites of U the available degree after P is at most two. Thus T has degree one there except at \(A\cap U\), where the remaining degree was at most one and T has degree zero. Write \(T_0\) for the edges of T inside U. This is a matching. Every D under consideration is P plus some subset of \(T_0\), and every such subset giving the required paths is permitted.

A component of \(P\cup T_0\) on U is an alternating path or an alternating cycle. All contributions having an alternating cycle cancel. Fix the first such cycle by its vertex set, using any total order on the sites. Interchange the roles of P and \(T_0\) along it. This is a different valid choice, with the same U and Q. There are equally many choices of the subset to be retained in the two cases since alternating choices on a circle are related by a cyclic shift. The shift is a bijection of positions in this counting argument, not an automorphism of the physical graph. Terms in the two systems therefore cancel modulo two.

In an alternating path having m edges of P, the choices partition the m pairs into consecutive groups of power size. Each partition gives exactly one retained subset of \(T_0\). Its count has parity \([m+1\text{ a power of two}]\) by the ordinary composition calculation of [the first reduction](forest_turns.md#why-the-two-prices-differ-by-one). Thus the whole alternating path has order \(2m=2^{j+1}-2\) in a surviving contribution. This also shows that in the closed count **all complementary forests with no isolates in D cancel** on nonempty graphs.

## Reassemble the unused sites

Once these alternating paths and their ends are chosen, P is fixed on them and \(T_0\) is the complementary matching of the paths. Each nonterminal endpoint requires exactly one further T edge to I. All other U sites already have their prescribed T degrees. On I the remaining T edges must have boundary
\[
       (A\cap I)\ \triangle\
         \{\text{sites of I with an odd number of chosen links}\}.
\]
The only edges from which to choose these are in the **whole induced graph** \(G[I]\). Their number of choices is odd exactly at the forest and component condition in the statement. Then Q is determined as the remaining complement. This proves the formula in both directions by parity, not by an assertion of a bijection.

For fixed I and a fixed choice of the paths one can also sum out the links. Every sending endpoint has at most two choices. A missing choice kills the contribution. Keep the forced links. For each endpoint with two choices draw one edge between the corresponding components of \(G[I]\), allowing a loop. Choosing the endpoint of this auxiliary edge specifies the physical link. Starting with any assignment, a reversal toggles its two endpoints. The parity of feasible assignments is therefore zero unless this auxiliary graph is a forest. In the forest case there is one assignment if and only if the mismatch from the starting assignment is even in each component of the auxiliary forest. In particular two options into the same component cancel, including alternatives of different physical positions.

## Actual constraints on a maximal choice of I

Here use the closed count with no dyadic cycles, on a subcubic graph with a cycle. Choose one configuration maximizing \(|I|\) among all configurations of the three stated steps. This need not be a choice surviving the optional summation of link alternatives. We do not assume both requirements hold in one choice.

In every outside path of order \(2^k-2\) its two middle sites a,b have the property that adding them to I creates a cycle in the induced graph. Indeed otherwise put the two sites in I. For \(k\ge3\) the two remaining paths each have order \(2^{k-1}-2\). Use their new end links to a and b and retain all old links. The addition joins the sites a,b in the same new component and adds exactly two arrivals there. All merged components previously had even arrivals. For \(k=2\) simply remove the whole two-site path. Its two previous arrivals are in a single merged component because both of their incident sites have just been added along with the edge ab. Their removal preserves evenness. This would contradict maximality.

For \(k\ge3\), the two middle sites were internal in the path and have at most one possible neighbor each in the old I. **Both must have such a neighbor and these neighbors are in the same old tree.** Call them x,y, allowing equality. Otherwise the addition does not create a cycle. If x and y are distinct, their tree distance plus three cannot be a dyadic, by the cycle through x,a,b,y.

Name the end contacts in I of this outside path l,r, with a nearer l. The following two real paths have the same power length:
\[
                   l\ \cdots\ a,x\qquad\text{and}\qquad
                   r\ \cdots\ b,y\,,\qquad
                        \text{price }2^{k-1}.
\]
Indeed a is the \((2^{k-1}-1)\)-st outside site. Neither path can close at its own start by dyadic exclusion. Their open interiors are disjoint, and are also disjoint from those obtained at the other outside paths. In the short case \(k=2\), each outside endpoint having two neighbors in I supplies an analogous real two-edge arm between them, using that endpoint as its private middle.

At each fixed price these projected pairs on I are distinct, because repetition gives a doubled power cycle. A simple dyadic cycle in the graph on these pairs would likewise lift. Thus at an actual one-defect minimum H, when \(G=H\) in the subcubic branch, no one of these projected simple graphs can contain a nonempty one-defect subgraph. It has order below N. No lengths involving different powers have been identified here.

There is a separate cancellation at a fixed I in the cubic case. If **every** outside path in a configuration has order two and every outside site has exactly one neighbor in I, then \(G[U]\) is a union of cycles. Each path system amounts to a perfect matching in that graph. The links are forced independently of the matching. Every nonempty component permitting a perfect matching has two choices. Thus this entire class cancels. Consequently the odd count in a cubic graph forces at least one long path or a two-choice endpoint, though it need not be present in the particular maximizing configuration.

These facts do not imply that the constructed pairs at any one power are dense enough for an order reduction. The maximal choice and the parity-surviving choice have different guarantees.

## Checks

Run `python -B check_induced_forest.py`. The [checker](check_induced_forest.py) compares the new count against the physical circuit/path count and tests the maximal midpoint condition, using only the Python standard library. See [the receipt](check_induced_forest.txt).
