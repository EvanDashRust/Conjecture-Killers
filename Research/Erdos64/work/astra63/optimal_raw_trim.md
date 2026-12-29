# The raw terms left by a minimum-ratio donor

29 December 2026 UTC. This refines [donor trimming](donor_trim.md) using [divergence of the physical detour ratio](physical_detour_diverges.md). All conclusions concern actual circuit menus. The sharp comparisons require the fresh graphs below to be below the one-defect minimum N, as holds automatically on a growing-order denial sequence of bodies below N. The earlier order-based version needs no such extra order check.

## Optimal raw charges

Let Y range over ordinary 2-connected dyadic-free bodies below N. Assume this class is nonempty. Charge one unit to the raw terminal menu \(L(Y)\), writing
\[
            X(Y)=1+L(Y),\quad a(Y)=\min X(Y),\quad
            b(Y)=\max X(Y),\quad
                      \rho=\inf_Y b(Y)/a(Y).
\]
The ratio is bounded away from two by [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition). The infimum is attained by a **finite set of types** up to isomorphism. Indeed fix one test body first. All bodies of no greater charge ratio have bounded maximum by the physical detour theorem and hence [bounded order](maximizing_routes.md#at-the-actual-minimum). The same conclusion holds for the threshold \(\rho+1\). Thus there is an absolute \(\theta>0\) such that
\[
             b(Y)-\rho a(Y)=0\quad\text{or}\quad
                         b(Y)-\rho a(Y)\ge\theta b(Y).          \tag{1}
\]
Call bodies in the first class optimal and choose one fixed donor among them with charged minimum a and maximum b. Use \(B_0\) to bound the maximum b of all the optimal types.

A slot need not have this dichotomy. Its many serial terms must be counted before applying (1). A repeated series of copies of an optimal body can keep the same charged ratio through arbitrarily many terms, as a statement about the isolated series.

## Deficit of a whole circuit

Take any simple logical circuit C of j genuine slots, allowing the two alternatives of a dipole. Its full physical support is dyadic-free and below N. Unpack all nonbare slots. Let k count the resulting raw bodies, with multiplicities, and u count all actual unit steps between or around them. An identification contributes zero. Writing \(w=u-k\), the true circuit prices include every sum in
\[
                              w+\sum_{i=1}^k X_i .
\]
Here \(u\le k+j\). If \(k>0\), then in fact
\[
                            2\le w\le j .                      \tag{2}
\]
For \(u\le k+1\) keep just the k bodies and distribute u units around their cyclic order with at most one two-edge join, all other joins units or identifications. At least three bodies ensure simplicity. Two bodies at zero units can have a duplicated pole edge; retain one copy and both joint degrees are still at least three. A cycle there using the common edge would already be in one body. A single body with just one exterior unit has nonadjacent poles by original simplicity, and zero units there is impossible. A single body with two exterior steps can use a fresh bivalent. The reassembled graph has all sites full except at most one bivalent, has order at most the original support, and any dyadic traverses every body, giving a forbidden genuine sum. This is [the serial comparison](serial_reassembly.md#all-smaller-shifts) with the strict support order.

In particular on a j-slot circuit there are at most \(j-2\) units of aggregate shortage below one join per raw body. Indeed each individual slot contributes at most one to w, so the negative parts of the slot contributions sum to at most \(j-2\). We do not assert that all physical joins are identities of the same kind.

## Uniform comparison on arbitrary subfamilies
For any nonempty selection S of these raw terms with \(b_i\le H\) put
\[
                  D=\sum_{i\in S}a_i,\quad U=\sum_{i\in S} b_i,
             \qquad E=2^{38}H(1+\lceil\log_2(H+1)\rceil).
\]
We claim
\[
   \boxed{\displaystyle
        \sum_{i\in S}(b_i-\rho a_i)
                   \le(\rho-1)(w-1)+(1+\rho)E+3b .}            \tag{3}
\]
Indeed the selected charged sum contains every integer in \([D+E,U-E]\) by [explicit addition](route_trim.md#an-explicit-interval-loss). Put
\[
                t=\max\{3,\lceil(D+w+E-1)/a\rceil\}.
\]
Make a fresh ring from the omitted bodies with their whole charged menus, plus t copies of the fixed donor. Every join is an edge except for one fresh two-edge join. This graph is simple and full except for one bivalent. Under the stated comparison it has a dyadic passing through all bodies. The donor and extra join contribute a price between \(1+ta\) and \(1+tb\). The lower end is at least \(D+w+E\). Thus \(U+w-E<1+tb\), since otherwise the same omitted-body choices lift in the old circuit, with a suitable actual selected sum. The upper bound \(tb\le\rho(D+w+E-1)+3b\) proves (3).

For a finite N the precise extra order test is
\[
         1+\sum_{i\notin S}|Y_i|+t|Y_{\rm donor}|<N .
\]
The assertion is not that the order of this comparison automatically fits just because the original circuit fit.

By (1) and (3), nonoptimal terms of maximum at most H contribute \(O(j+H\log(2H))\) total maximum. Thus with \(P=\max(2,\max b_i)\), omitting \(O(\log^2(2P))\) **individual nonoptimal terms** suffices to leave the other nonoptimal terms with total maximum \(O(j)\). Use (3) to height \(j/\log_2(2P)\) first, then its dyadic shells above this height. Each shell above has \(O(\log(2P))\) terms. Truncate at P as needed.

Let F be this exceptional individual list. The complete minimum bill satisfies
\[
                    w+\sum_{i=1}^k a_i
                       \le O\left(j+\sum_{i\in F}a_i\right),     \tag{4}
\]
and the same bound holds for the maximum bill with just the terms of F omitted. Indeed apply the fixed-cutoff sum calculation to the optimal terms alone, with their charged minimum total \(D_*\) and maximum total \(\rho D_*\). If X denotes w plus the true charged minima of the other terms, the interval
\([X+D_*+E_0,X+\rho D_*-E_0]\), \(E_0=E(B_0)\), cannot span a factor two. Therefore
\[
                          (\rho-2)D_*< X+3E_0 .
\]
Use the \(O(j)\) maximum bound for the retained nonoptimal terms.

## Two complementary payments on the same omitted menus

A large family of optimal terms incurs a more precise condition than (4). Take **any** such subfamily and write \(D=\sum_S a_i\). Put
\[
                \mathcal R=\{x\in\mathbb Z:
                      (x+\sum_{i\notin S}X_i)
                             \cap\{4,8,16,\ldots\}\ne\varnothing\}.
\]
All menus outside S enter as complete raw choices with their one-unit charges. At
\(D\gg 1+w\) the following statements hold with constants depending only on the fixed donor data:
\[
\begin{split}
     \mathcal R\cap [D+w+E_0,\rho D+w-E_0]&=\varnothing,\\
     \mathcal R\cap [D+(w-E_0-1)/\rho+1-a,\ D+w+E_0)&\ne\varnothing,\\
     \mathcal R\cap (\rho D+w-E_0,\ \rho(D+w+E_0-1)+1+b]&\ne\varnothing .
\end{split}                                                       \tag{5}
\]
The first test is the physical cycle itself. Repeat the same fresh comparison at
\[
                t_-=\lfloor(\rho D+w-E_0-1)/b\rfloor,\qquad
                t_+=\lceil(D+w+E_0-1)/a\rceil .
\]
Both counts are at least three for large D. The first ring produces a member of \(\mathcal R\) in \([1+t_-a,1+t_-b]\), whose upper end is at most the old upper threshold. It must lie **below** the forbidden interval. The second gives a member strictly above it, proving (5). Both extra order tests must fit when using finite N. The powers and omitted-term choices may differ between these two comparisons.

In particular, superlinear optimal cost in a circuit requires a multiplicative gap tending to the exact fixed value \(\rho\) in the complement of its omitted-price sum against powers. The end errors are only \(O(1+j)\), even when an omitted price is arbitrarily large. The result is not a bound on the number of optimal copies, and does not exclude complementary payments of the required kind. No simultaneous use of the two witnesses is implied. No formal verification is claimed.
