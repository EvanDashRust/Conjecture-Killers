# A fixed width cannot be confined to the top of an ordinary body

2 January 2027 UTC. **Conditional theorem at arbitrary physical order.** This addresses the failure of renewal in [Vivian 991–996](https://github.com/EvanDashRust/Conjecture-Killers/tree/890005e2d1f9e6582e21fb5c9e866ebca660a859/Research/Erdos64/Vivian_Campaign_2026-12-25). The result below uses a relative physical price threshold, even when every fixed positive power of the order exceeds that price.

There is an earlier stronger conclusion in [Astra cheap_consecutive_prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/cheap_consecutive_prices.md) at its own scale. If its entire comparison and asymptotic proof tree is granted, that conclusion alone suffices here. We give a different derivation with named uniform inputs. We need neither the common logical price normalization, its polylogarithmic comparison, nor the downstream counting of paired starts. The central change is to count forced decisions **summed over all surviving prices**.

## 1. Statement and inputs

Let X be any finite, simple, 2-connected dyadic-free ordinary body with exactly two bivalent terminals, all other degrees at least three and order strictly below N. Let p be its actual maximum terminal price. For every fixed positive integer r, at sufficiently large p there is a true complete interval of r steps with
\[
                            \boxed{u\le (1-1/2000)p}           \tag{1}
\]
for its upper endpoint u. No polynomial-order condition or short exterior assumption is imposed.

Use the following ingredients, individually on the orders in their statements.

* [PriceAccess](PriceAccess.md) and its Mabel uniform logical and arbitrary-terminal inputs, the connected signed comparison and fixed marked-slot theorem. In particular the physical minimum of every ordinary body at growing maximum b is \(o(b)\).
* The true rigid and parallel [ordinary derivation and nonplain step](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/general_pole_geometry.md), including the genuine unit pairs, two-step movement, three-edge and local margin tests. A slot with k raw bodies in series has at most \(k+1\) unit joins, including its leads. Bare means one edge. All bodies are genuine smaller two-terminal tests with bivalent ports.
* [Mabel finite_private](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c4a417258809646a8dfac3f49a30de111aa7089/Research/Erdos64/work/mabel_ii/expansion/finite_private.md) at two separate fixed thresholds and [Astra linear_terminal_unbounded](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md). Thus above a fixed order every such body has an interval of any prescribed fixed width, without location control. Indeed mark both ports. Any edge entering the unmarked two-contact set lies on a through path, permitting the fixed private changes. The menu of a large body has cardinality at least a fixed positive fraction of its maximum.
* The elementary two-cap clock of [Mabel shared_advances §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c4a417258809646a8dfac3f49a30de111aa7089/Research/Erdos64/work/mabel_ii/expansion/shared_advances.md) and the [aligned column inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/mixed_aligned.md). We verify the needed bounded costs directly, without the deletion assumption of shared_advances.

## 2. A single budget through all generations

Suppose on a sequence \(p\to\infty\) that every r-step interval has lower price greater than
\[
                                Q=999p/1000 .
\]
This weaker restriction follows eventually from any denial of (1), since r is fixed. Put \(L=p-Q=p/1000\). Call a slot rich when it has an r-step interval. Fix an integer K so that an ordinary raw child of order above K has one. Nonlarge children, of order at most K, have genuine unit pairs at prices at most K. If r such children occur on one route they can be adjusted independently. Every nonrich slot has maximum at most
\[
                            J=(r-1)K+r
\]
as in V995. Take \(J\ge1\).

In an actual descent let F be the sum of the chosen reference costs outside the current raw occurrence Y. These are realized independent movements. Thus every current price t lifts to the root at \(F+t\). This F need not be the least shift to Y. Continue while \(F<15p/16\). The invariant is that the occurrence is large and
\[
                           Q-F<p_Y\le p-F.                    \tag{2}
\]
It holds at the root. Whenever a new large child is chosen with fixed true flanks, (2) follows by its r-step interval and by the price of its maximum. Constants below are fixed before taking p large. Every occurrence under the guard has maximum at least \(p/20\), so every uniform \(o(p_Y)\) assertion used there is \(o(p)\), independently of the depth.

## 3. One dominant link bounds the entire local geometry

At each such Y, a rigid opening has a link of maximum above J. Otherwise its skeleton has bounded order by the fixed marked-slot estimate in V995 §1 with the two marker ends marked. Then its through maximum is bounded. Apply PriceAccess to all links above J as the green set. A through route at actual minima of price \(o(p)\) uses at least one rich link e. With all other prices on the route fixed at minima, the interval on e gives
\[
                       p_e> Q-F-o(p) .
\]
Its spread is at least \((p_e-1)/4\) by V994 §3, since the block maxima dominate twice their respective minima, and there are at most one more unit join than blocks. In particular this spread exceeds L at large p.

Now **no other rich link can be compatible with e** on a through route. Otherwise take that other interval with e at minimum on a common route. Its upper price after lifting is at most \(F+p_Y-\operatorname{spread}(e)\le Q\). This stronger use of V994 applies even to a rich link of small spread. With the marker ends cubic in the completed rigid skeleton, the three-edge criterion makes every incompatible link f part of the cut consisting of the marker, e and f. At most one such f exists by 3-edge-connectivity and symmetric difference. Consequently there are at most two rich links. Applying the same **fixed J** estimate with their endpoints marked shows that the entire skeleton has bounded order.

For a parallel opening the two branches already supply the bounded layout, and at least one must be rich by (2). In either type, any route using a rich slot has all other slots bounded by J, and there is a constant bound on the number of links. In a rigid opening each link occurs on some through route, and in the parallel opening each alternative does. All the arguments compare actual edges and complete private slots.

## 4. A rich slot has exactly one large child

Within any rich slot A use its interval with fixed flanks of bounded cost in this opening. Then \(p_A\ge Q-F-O(1)\). Also \(p_A\le p-F\). Its minimum satisfies \(d_A\le(p_A+1)/2\), by the ordinary block bounds and the number of joins. If r or more nonlarge children occur, change r of them by genuine unit pairs, minimizing the rest. The resulting upper price in the root would be at most
\[
                    F+(p-F+1)/2+rK+O(1)<Q
\]
by the continuation guard. So there are fewer than r nonlarge children. At least one large child must occur since \(p_A>J\).

If two large children occur, hold one at its minimum and use the interval of the other. The confinement implies that the sum of the spreads of **all** children except the interval provider is below L, by fixing them all at minima. This holds for either of the two providers. Hence the total spread is below \(2L\), contrary to \(p_A-d_A\ge(p_A-1)/2>2L\). This proves uniqueness. All siblings and all ordinary joins together have bounded total cost. There is therefore one fixed integer C, depending only on the stated thresholds, bounding the **entire** movement maximum on any descent to such a child. In a rigid node every route via the chosen slot avoids the other possible rich link, so that even changing the movement route causes no unpriced large sibling.

## 5. The descent is long with few interruptions

Use these rules.

* At a rigid node take one of the rich continuations. It is nonplain.
* At a parallel node prefer a rich continuation with any extra raw term, when present. This is nonplain. If there is none, the rich branches each consist of a single child with two unit leads. These steps are plain with reference advance two. When there are two such branches toss a fair coin, and when there is only one take it deterministically.

Every nonplain step has two allowed movements differing by one or two by the stated nonplain step theorem. Prefer a unit difference whenever available. Fix the smaller as reference and keep the larger as an independent option. In particular all reference advances are positive and bounded. The child still satisfies (2), and the first F reaching \(15p/16\) exceeds it by at most C. Strict order decreases at each step and §§3–4 never run out of a large child before that threshold. Thus every realization terminates at this budget, with
\[
                    15p/16\le F_{\rm end}\le 15p/16+C .
\]
In particular \(p_Y>p/20\) still holds at the end, for large p.

There are \(o(p)\) nonplain steps on every ray. At a nonplain step use the two disjoint reference tracks from the parent ports to the chosen child, allowing a trivial one. We first separate the steps where we will not need to bound a connecting path between those tracks.

First there are fewer than r steps supplying a **unit** difference. Otherwise use r such alternative pairs, keep all other reference movements and take the final child at minimum \(o(p)\). The upper cost is at most \(15p/16+C+r+o(p)<Q\), impossible. These steps may be left as undesignated positions of the clock. At any other nonplain step with no unit pair, there is no sibling raw in the continuing slot and no compatible nonbare slot, since each supplies a unit. A parallel nonplain step therefore cannot occur in this remaining list. An incompatible nonbare slot at a rigid step would give a nonsingleton three-edge shore with a unit step, as in the ordinary step theorem. Thus after omitting the chosen slot and marker the other links are bare. In particular there is a connector of cost at most C after a fixed increase, as the remaining bounded skeleton is connected after removal of two edges.

The clock argument needs bounded caps at just the three selected comparison positions. A binary plain step need not have a short connector. We keep its reference advance but never ask it for caps.

Let the designated positions be precisely the nonplain nonunit steps. For each choose the bounded connector and the actual upper and lower caps on the two tracks. If u is the reference advance and \(a,b\) their respective prices then \(a+b-u\) is even and all costs are bounded by \(O(C)\). The two cap uses are alternatives, not simultaneous. For positions i before j, with \(F_i,F_j\) the respective reference costs before those steps, a true cycle has length
\[
                          b_i+F_j-F_i-u_i+a_j .
\]
It permits all independent increases of two at designated positions strictly between them. Among any three positions at least **one** of these pairwise cycle lengths is even, by coloring by \(F_i+a_i\bmod 2\). Only one even pair is needed.

Use the following direct density argument to prove that there are \(o(p)\) designated positions. If a fixed positive fraction of p positions are designated, choose a dyadic \(D\gtrsim p\) and three small intervals just after coordinates \(y,\ y+D,\ y+2D\), with offsets respectively \(12\theta D,6\theta D,0\), of lengths \(\theta D\), where \(y\) is common. They can be chosen with \(\gtrsim\theta D\) designated indices each and with \(\gtrsim D\) designated indices strictly between successive intervals. For precision take a dyadic parent interval of length \(4D\), starting with one covering all coordinates, and partition it into a fixed large dyadic number A of cells with \(\theta=4/A\). Pass to the densest cell as the next parent whenever its count per unit length exceeds \(1+1/(2A)\) times the parent's density. After boundedly many such passes this is impossible, since the initial density has a fixed positive floor and the distinct integer coordinates have density at most two in every fixed positive fraction of the axis at large p. At the resulting parent all cells have at least half the initial density. Take cells numbered \(12,A/4+6,A/2\), starting at zero. Use one designated step in each. Take A large in terms of the initial density before this argument.

For the same-color pair the deficit below D or \(2D\) is even, positive and at most \(14\theta D+O(C)\); the intervening steps can supply more than this by increments of two. This creates a real dyadic. This proves the required \(o(p)\) assertion with no assumption on the cost of any plain opposite branch.

## 6. Many binary decisions, counted for all surviving prices

On each uninterrupted plain stretch, a nonbinary step has an opposing alternative of maximum at most J. It is either the unit edge or supplies a power of price at least four and at most J by adding a fresh bivalent between the interior poles of that branch. The strict test fits, since at least the two parent terminals were removed and the inner chain has bivalent ends. The powered price counts the two actual leads. These are precisely the unit and even columns of the aligned count of §1. Two different such columns close by the two actual unit rails of the plain steps. Thus in **every** interval of m plain positions the number h of binary ones satisfies
\[
                            m\le14h+8S_0+6                     \tag{3}
\]
for a fixed \(S_0\ge8\) a power above J. The fact that nonbinary steps can select different powered prices is allowed.

For a realization ending at Y with \(F=F_{\rm end}\), let \(T_Y=F+\mathcal L(Y)\), a subset of \([1,p]\). For every global integer \(z\in T_Y\) count a binary ancestor u if **only one** of its two translated branches could carry z in the root coordinate system. Call the number of these ancestors \(b_z\). In fact the following exponential bound holds
\[
                           \mathbb E\sum_{z\in T_Y}2^{b_z}\le p .    \tag{4}
\]
For each fixed z assign weight one if present at the root, zero otherwise. Translated lists are nested. An absent price stays absent. At each forced fair decision weight doubles upon survival and goes to zero otherwise. When both branches keep z its weight is unchanged. Deterministic moves can only remove z or keep it at unchanged weight. Thus expected weight never increases, even if all choices and stopping depths are adaptive. Each finite tree has bounded depth. Sum over z. In particular the expected sum of the counts \(b_z\) themselves is at most \(p/2\), since \(2b\le2^b\) at every integer \(b\ge0\). This is the forced-direction argument in [Astra cheap_paired_runs §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/cheap_paired_runs.md), used in expectation rather than for a single chosen price.

## 7. The lower count needs only one downstream interval

By the actual linear terminal count and \(p_Y>p/20\), there are at least \(\beta p\) different x in \(\mathcal L(Y)\) for an absolute \(\beta>0\). Fix an integer R so large that \(R\ge1000(S_0+1)\) and \(\beta R>1000\). This is a **second** fixed width, chosen after the original r, J and their column constants. Use finite_private only at this fixed R to obtain **one** actual interval \([a,a+R]\) anywhere in the menu of Y. Here \(p_Y\le p/16\).

For each x use the same largest dyadic \(D\le p\). All integer distances t satisfying
\[
                              2t\in[D-x-a-R,\ D-x-a]             \tag{5}
\]
are strictly between \(p/6\) and \(3p/5\) for large p. There are at least \(R/2-1\) of them. Their meaning is that \(D-x-2t\) is an actual price in Y. They lie on the available reference axis since \(F\ge15p/16\).

For each nonplain step delete from consideration every x whose interval (5) meets the closed reference length of that step, in the reverse distance coordinate \(F-F_u\). There are \(O(C+R)\) such integer x per step. Thus only \(o(p)\) x are lost. Every other distance interval lies entirely within a plain stretch. Its coordinates \(t=F-F_u\) at plain steps occur with spacing two, so at least \(R/4-3\) consecutive plain positions are tested. By (3) at least \(R/100\) of them are binary.

At such a position the chosen branch contains both prices in Y translated by \(F-F_u\). If its other branch could also carry \(F+x\) in root coordinates, the two separate parallel alternatives would give a genuine simple cycle of price
\[
                           2(F-F_u)+x+(D-x-2t)=D .
\]
Thus this position is forced for \(F+x\). We are not installing two incompatible alternatives in the chosen branch. Only the second displayed Y price would be used there, the x price in the other branch. Each remaining x therefore contributes at least \(R/100\) even to the sum of counts bounded by (4) on **every** ray. The total is at least \((\beta p-o(p))R/100>p\). This contradicts (4) and proves (1).

## 8. Scope

The proof gives a fixed positive relative clearance from the maximum, uniformly in physical order under the specified inputs. The stronger \(o(p)\) location in Astra's earlier proof is not claimed by this argument. The clock needs only a vanishing fraction of nonplain positions, and the final averaging needs only one fixed interval and the linear menu count on the same final raw. The order dependence of unqualified analytic claims has not been absorbed into a coefficient. No conclusion on the existence of another full complete star in a reopened window follows automatically.
