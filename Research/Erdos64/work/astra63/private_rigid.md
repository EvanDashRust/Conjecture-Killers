# A strict descent to a large rigid opening inside a private restoration

30 December 2026 UTC. Written argument for the ordinary restorations of [Vivian 512](https://github.com/EvanDashRust/Conjecture-Killers/blob/main/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-512.md). We give a finite test and an asymptotic consequence. A large body of low relative interval excess can be found at the **first crossing of a logical circumference threshold** in the actual arm. Its own rigid opening is large. This is a descent to an actual rigid comparison. The two poles need not have a new common-apex environment.

## 1. Menus and conclusion

The one-defect order is N. Use a private restoration A in a genuine comparison strictly below N, writing A also for its actual menu. Its attachment and the apex are the two interfaces, and all its interior degrees are full. A direct edge is permitted. Otherwise A is
\[
                           A=u+\sum_{j=1}^k A_j,\qquad u\le k+1 ,
\]
where each \(A_j\) is the raw menu of a genuine 2-connected ordinary body with bivalent poles, and u counts all the actual unit edges including the outer leads. Identifications are free. The chain proof is exactly [the block argument](general_pole_geometry.md#physical-bodies-and-decomposition) or Vivian 512 §1. Nothing below applies to an unfilled side with arbitrary omitted stars.

For a menu X write \(p_X=\max X,\ d_X=\min X\) and
\[
     E_X=\max_{[l,b]\subset X}(b-2l),\qquad
     \Lambda_X=d_X+E_X\ge0 ,
\]
using nonempty consecutive integer intervals. We use \([l,b]\subset X\) to allow equality as well. Put \(p=p_A,\ L=\lceil\log_2(2p+2)\rceil\). Use the [ordinary physical derivation](general_pole_geometry.md#physical-bodies-and-decomposition) at each root \(A_j\). For \(B\ge3\) stop **each branch** at the first opening of logical circumference greater than B, if it exists. The stopped occurrences form the boundary at B, including any qualifying roots. They are all rigid, since a parallel opening has circumference two. They have disjoint interiors. The bound B refers to this particular opening, not the largest opening somewhere inside it.

**Main consequence.** There are absolute constants \(a,C>0\) and an absolute integer b such that for all sufficiently large p, if \(E_A\le a p\), some raw body Y on such a boundary inside this arm satisfies
\[
    p_Y\ge p/L^b,\qquad
    E_Y^+/p_Y\le C(E_A^+/p+L^{-2}),\qquad
    m_Y\ge p/L^b .                                                \tag{1}
\]
Here \(s^+=\max(s,0)\) and \(m_Y\) counts the edges of a longest logical circuit in **the opening of Y itself**, omitting the marker. We use [the true-price theorem](nearly_linear_prices.md) and the low-surplus terminal estimate specified in Section 6. The exponent b can be enlarged throughout.

For every fixed \(b_0\), a stronger assertion holds if \(E_A\le-W,\ W\ge p/L^{b_0}\). There is a boundary Y with
\[
             p_Y\gtrsim W/L,\qquad
             d_Y\ge -E_Y\gtrsim W^2/(p L),\qquad m_Y\gtrsim W^2/(pL) .                      \tag{2}
\]
The signs are genuine in (2). Positive excess in (1) may still be large in absolute size, so (1) alone does not imply a failure of V at Y. The constants in these asymptotic conclusions are not evaluated. The finite version in Section 3 does not require an asymptotic threshold or any unlimited copying license.

## 2. Exact hereditary accounting

On any genuine serial list \(X=u+\sum X_j\),
\[
                        \Lambda_X\ge\sum_j\Lambda_{X_j}.        \tag{3}
\]
Indeed the independent intervals add, and the true minima sum with the same u, canceling it. For a menu of choices containing this list but also other alternatives, one must instead subtract the difference between this list's minimum and the whole menu minimum. This matters at a parallel node.

Let
\[
     H(T)=2^{38}T(1+\lceil\log_2(T+1)\rceil),\qquad T\ge1.
\]
On any list of ordinary raw terms with maxima at most T, the [explicit interval estimate](route_trim.md#an-explicit-interval-loss) gives best excess at least
\[
                    \sum_j(p_j-2d_j)-3H(T) .                   \tag{4}
\]
For an empty trimmed interval the singleton minimum gives the same lower bound, since then \(\sum(p_j-d_j)<2H(T)\). Thus for any sublist S of the roots in A of maxima at most T,
\[
             \sum_{j\in S}p_j\le 2\Lambda_A+6H(T),\qquad
             \sum_{j=1}^k E_j^+\le\Lambda_A .                  \tag{5}
\]
Use (3) with S grouped, (4), the half-diameter bound, and the nonnegativity of every \(\Lambda\). These statements concern precisely the actual raw terms in each arm.

In particular if \(\Lambda_A=o(p)\), for every fixed \(\epsilon>0\) all but \(\epsilon p\) of the maximum price can be put on actual raw terms with \(p_j\ge c_\epsilon p/L\) and \(E_j^+/p_j=o(1)\). Indeed choose the cutoff \(T=\lfloor c_\epsilon p/L\rfloor\) in (5) with \(c_\epsilon\) sufficiently small. The unit cost is at most one plus the count of small and large terms, the latter at most \(p/T\). Among the large terms remove those with \(E_j^+>\sqrt{(\Lambda_A+1)/p}\,p_j\), paying \(o(p)\) by (5). Every retained term also has \(d_j/p_j=o(1)\) uniformly by [physical detour divergence](physical_detour_diverges.md). This strengthens a largest-term conclusion to a price-mass conclusion. It does not yet move through a parallel choice.

## 3. A finite trigger for a strongly negative rigid occurrence

Fix \(B\ge3\) and use either of the following starting tests, with integer \(W>0\).

1. \(E_A\le-W\) on the entire restoration. Start with its serial expression.
2. A boundary occurrence Y at B, not a root of the serial expression, has \(E_Y\ge W\). Use any simple circuit of its immediate parent's opening through the slot containing Y. Reserve an interval of excess at least W in Y and keep all other raw terms and actual units in that circuit.

In case 2 the resulting negative occurrence is **different** from Y and in the same arm. For a marked original site i with \(E_i>0\), the first test also applies in a distinct actual arm j at integer distance t in the core, with \(W=E_i+3-t\) whenever positive. This follows immediately from the [actual pair test of Vivian 512](https://github.com/EvanDashRust/Conjecture-Killers/blob/main/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-512.md#1-actual-ordinary-geometry-and-the-signed-lower-bound), using \(p=p_j\) for the tested arm. No order of an artificial quotient is used.

For integer \(T\ge1\) set \(J=\lfloor 2p/(T+1)\rfloor\). Take integers \(h\ge1,\ \mu\ge0\) such that
\[
            W>3H(T)+(64J+1)(B+1)+4Jh+J(1+\mu).                \tag{6}
\]
Then one of the following occurs.

* There is a boundary occurrence Z at B in the nonreserved terms or their descendants, with \(p_Z>T,\ E_Z<-\mu\).
* There is a genuine full binary tree of height h of the type in [the finite height test](deterministic_parallel.md#1-data). Its nodes have maximum at most p. All its chosen children are immediate raw occurrences of maximum greater than T.

The second alternative is excluded whenever the hypotheses (2) of that test hold for h,p and an available donor of order v. These finite statements require neither \(N=\infty\) nor an unlimited copying license. Even without using a donor the tree alternative implies at least \(2^h\) private physical interior vertices in this restoration.

### Physical expansion and stopping rule

Keep a list of unexpanded raw terms, and possibly true turns in the cut shores specified below. Write k for the number of listed raw terms, not counting a reserved Y or any turns, and u for the fixed unit cost. Initially \(u-k\le B+1\) in both cases. Every expansion substitutes genuine paths with independent choices through the indicated subpieces. Their combinations lift to A in case 1 or to the circuit with Y in case 2. The current sum of maxima is at most \(2p\). In case 2 the initial logical circuit expands to a physical cycle in a 2-connected raw body of terminal maximum at most p. Two disjoint approaches from its poles to the cycle, possibly trivial, give a through path using at least half the cycle. Hence the initial bound holds even there. Each raw body in the tree separately has maximum at most p, since it can lie on a genuine through path in A by lifting through its parents one at a time.

Call an unexpanded raw term live if it has maximum greater than T and its own opening has circumference at most B. There are at most J terms of maximum above T at any stage, counting raw terms and turns together. Use the following three alternatives at a live term. These are [the short-route and incompatible expansions](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit), designating only the live immediate children for the routing test.

* If a terminal route can use two live children, a route of at most \(30B\) logical steps can do so. Take this as a fork. This includes two in the same slot.
* Otherwise, if there is at most one live child, choose a route of at most \(2B\) steps avoiding any such child. This is a stop.
* In every other case there are exactly two incompatible live children. They lie in the separate parallel alternatives or in the two slots forming a three-edge cut with the marker. Every through option uses one of them. Expand one chosen alternative as the indicated slot with its raw terms and units and, at a rigid cut, the two actual nonsingleton shore turns when present.

These changes increase \(u-k\) by at most \(30B+1\) at a fork or stop and at most two at the binary step. All crossing movements and fixed closing costs are the actual alternatives in [the height test](deterministic_parallel.md). In particular the two alternative approaches to a contact in a shore are not used together. One may reverse the direction of a raw term without making an extra payment at a join.

If there is no such full tree of height h, from each live term preselect a path to a fork or stop using at most \(h-1\) binary steps. Otherwise at every earlier node both live children would be available. Execute all possible fork outcomes first, including newly preselected fork outcomes from live children. Each increases the live count, so at most J occur. Then execute every remaining stop, at most J, without producing any further live term at completion of each stop sequence.

Before activating the resulting list, replace every retained turn of maximum above T by an actual logical passage of at most B steps in that shore. This is possible by a common logical circuit through the two turn terminals within the 2-connected shore. Its opening had no live child except the two crossing terms, so this creates no live term. Each replaced turn increases \(u-k\) by at most B. There are at most J such replacements. Thus in the final list
\[
           u-k\le B+1+2J(30B+1)+4Jh+JB
                          \le (64J+1)(B+1)+4Jh .
\]
Every term of maximum above T is now rigid on the boundary at B. The process can only use first crossings since we never expand a boundary node.

If the first alternative fails too, activate all terms of maximum at most T using (4). A remaining nonsingleton turn has a unit pair, maximum at least twice minimum and at most three bivalents, so it also obeys the [same endpoint loss](binary_minimum_frontier.md#3-a-bound-on-all-large-terms-of-the-frontier). These terms supply excess at least the count of their raw terms minus \(3H(T)\), since each raw term contributes at least one by the charged margin, and the turns need only contribute zero. Give each larger term its own best interval. The resulting excess after paying u is at least
\[
                       -3H(T)-(u-k)-J(1+\mu)>-W .
\]
This contradicts case 1 by containment. In case 2 add Y's reserved interval. The result is a positive-excess interval of simple physical cycle lengths, necessarily including a dyadic. This proves the trigger.

## 4. Consequences of the trigger at growing prices

For \(W\le p\) with \(W\ge p/L^{b_0}\) for fixed \(b_0\ge0\), take
\[
 T=\left\lfloor\frac{W}{2^{46}L}\right\rfloor,\qquad
 h=\left\lfloor\frac{W}{16J}\right\rfloor,\qquad
 \mu=\left\lfloor\frac{W}{8J}\right\rfloor,\qquad
 B=\left\lfloor\frac{W}{512J}\right\rfloor .
\]
For large p we have \(3H(T)\le 3W/128\) and \(J=O(pL/W)=o(W)\). Thus (6) holds. In particular \((64J+1)(B+1)\le (65/512)W+o(W)\). The height h, the boundary threshold B and \(\mu\) are all \(\Omega(W^2/(p L))\), so h is at least \(p/L^{2b_0+2}\) eventually. The [finite height theorem](deterministic_parallel.md) excludes the tree, taking an ordinary donor of absolutely bounded order. The first alternative proves (2) since \(d_Z\ge-E_Z\) always.

This argument also works if \(\log(p/W)=o(\sqrt{\log p})\). In that case the quantitative price lower bounds in (2) are unchanged. No rate for the \(o(p)\) term of the physical detour theorem is needed.

## 5. Low relative excess passes to an actual large opening

Let \(0<\gamma\le1\) be as in the charged margin, so each raw term satisfies \(p_j-2d_j\ge 1+\gamma p_j\). Use the root threshold \(T_0=\lfloor p/L^3\rfloor\).

Write S for the roots of maximum at most \(T_0\) and J for the remaining list. If \(\delta\) is the minimum of \(\gamma\) and the positive-excess ratios \(E_X^+/p_X\) for \(X\in J\), then
\[
                    \delta\le
       \frac{2(E_A^++3H(T_0)+|J|+1)}{p-1}.                      \tag{7}
\]
For \(\delta=0\) this is automatic. Otherwise use the best interval of each term of J, together with (4) on S. The small terms' unit credit pays their share of the joins. Thus
\[
            E_A\ge\delta\sum_{\rm all\ roots}p_j-3H(T_0)-|J|-1 .
\]
Use \(\sum p_j\ge(p-1)/2\). This proves (7), including when J is empty and \(\delta=\gamma\). Now \(H(T_0)=O(p/L^2)\) and \(|J|=O(L^3)\). For \(E_A\le\gamma p/16\) the right side of (7) is less than \(\gamma\) eventually. Thus J is nonempty, and one of its actual members gives the desired low relative positive excess. Call this root X. It can be rigid or parallel.

Let \(M_X\) be the maximum opened circumference **anywhere** in X and its descendants, and \(R_X\) the analogous maximum circuit price, increased to at least three. We have \(M_X\le2p_X+3\) by the two disjoint approaches argument. Choose \(a>0\) sufficiently small that \(E_X\le a_1 p_X\) eventually, with \(a_1\) as in Section 6. By (8) there and [near-linear pricing](nearly_linear_prices.md),
\[
                       p_X=O(R_X\log(2R_X))
                            =O(M_X L^{c})
\]
for an absolute c. As \(p_X>T_0\), we have \(M_X\ge p/L^{c'}\) for some fixed integer \(c'>0\) after absorbing constants.

Take \(W=\lfloor p/L^{c'+3}\rfloor\) and use the corresponding B of Section 4. It is smaller than \(M_X\). Follow a branch toward an opening attaining \(M_X\) and let Y be the first boundary node at B along it. By the physical cycle argument again, \(p_Y\ge M_X/2\), independently of the true price on the first large opening itself.

If \(Y=X\), use (7). If \(Y\ne X\) and \(E_Y<W\), retain Y, since \(E_Y^+/p_Y\le2/L^3\). Otherwise Section 4 in case 2 supplies another boundary occurrence at B with strictly negative excess and maximum \(\gtrsim W/L\). In all cases the retained body has **its own** opening of circumference exceeding \(B\gtrsim W^2/(p L)\). This proves (1) with absolute exponents.

## 6. The logical size inside the chosen rigid body itself

For completeness we recall the short physical tile argument for the price conversion needed here. For a raw body Y let \(R_Y\) be the largest actual circuit maximum over its own derivation, increased to at least three. If \(E_Y\le a_1 p_Y\) for a sufficiently small absolute \(a_1>0\), then
\[
                       p_Y=O(R_Y\log(2R_Y)).                    \tag{8}
\]
Use a terminal route attaining \(p_Y\) on its first opening. The parallel case is immediate. In the rigid case every slot there has maximum at most \(R_Y\), by a circuit through it. Partition the path in whole slots by closing a tile upon first reaching physical price \(B=C_2 R_Y\), retaining the possible smaller last tile. Then each tile costs at most \(2B\) on this path.

As in [the terminal tile proof](unrestricted_paths.md#1-terminal-traversals), include every chord or component off the logical route whose contacts lie in one tile, resolving single-site ties just once. Contact span is at most \(M_Y\) by closing an extremal pair along the route. Thus only \(O(M_Y)\) logical sites per tile, including both ends, need be charged for lost incidences. Restore all retained slots in full. The resulting through maximum of each tile equals its path bill by maximality. The total loss at the possibly short last tile costs at most \(2B\) if it is held fixed.

For \(C_2\) sufficiently large, every complete tile has maximum \(b_i\ge B\) large compared with its number of damaged physical sites since \(M_Y\le R_Y\). On this connected tile the [damaged margin, unit change and signed count](physical_tile_cut.md#longest-physical-cycle) give \(b_i-2d_i\ge\xi b_i\) for an absolute \(\xi>0\), and the inputs for the same interval estimate (4) at \(2B\). The unit comparison is valid because each tile is below N and has a through path of length \(b_i\). All through choices are compatible in this one terminal path. Thus
\[
                    E_Y\ge \xi(p_Y-2B)-2B-3H(2B).
\]
This proves (8) with \(a_1=\xi/2\). In particular (8) needs no added closing edge at the root of Y.

## 7. Inheritance, privacy and the obstruction still missing

At the top scale of [Vivian 512 §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/main/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-512.md), let P be the largest selected restoration maximum, with \(P/(1+z+\log n)\to\infty\). For any fixed \(\epsilon>0\), **each** arm with \(p_i\ge\epsilon P\) has \(\Lambda_i=o(P)\). Thus that arm gives an actual threshold-crossing rigid Y with
\[
             p_Y,\ m_Y\gtrsim_\epsilon P/\log^b(2P),\qquad
             d_Y=o(p_Y),\qquad E_Y^+=o(p_Y).
\]
Here the minimum statement uses physical detour divergence. The order of Y is strictly smaller than the original comparison since Y lies in its own arm and other core vertices are omitted. It may be the entire raw body of that arm. The choices are private on distinct arms except possibly at the common true apex, so the number of distinct physical interiors exposed on a bank is the **sum** of the separate counts. No independent physical combination through the shared apex is asserted for more than two arms at once.

At a large positive mark with surplus at least W, each other mark within distance \(W/2\) has \(E_j\le-W/2\) by the pair test. Whenever its true maximum \(p_j\) is within a fixed logarithmic factor of W, (2) applies at that site with its own \(p_j\) and \(W/2\). This transfers a large **negative** signed cost to a strictly smaller rigid occurrence there. When \(p_j/W\) grows too quickly that use of (2) is not justified. The finite trigger instead records exactly the required height and price tests.

Each retained body has a genuine simple closing test of the kind in [the enclosed price argument](enclosed_prices.md). If Y is below the original roots its immediate parent provides that test with exterior units minus the number of exterior raw terms at most \(B+1\), using the threshold B at which it was selected. At a serial root use any other arm and a core path of length t to that arm, giving the same bound \(t+3\). In a bipartite core satisfying the volume input of Vivian 512 one can take \(t\le 2C(z+1)+\log_\lambda n+1\) by applying the clean-ball expansion through the radius just before the nearest other mark. This exterior uses every physical lead and no dummy marker.

What is inherited is the ordinary comparison class, a rigid opening, a real enclosure, and the price and signed restrictions above. **The selected rigid body has not been shown to carry a new bipartite core with many private restorations.** Its interior may have odd cycles. Restricting an original through option to one parallel branch generally drops incidences at its poles. Nor does \(E_Y^+=o(p_Y)\) alone show the complete absence of any fixed interval. A further step recovering the geometric hypothesis or directly excluding such a rigid opening is necessary for iteration to a contradiction. No argument here excludes a finite obstruction below a failed numerical trigger.

[Finite arithmetic controls](check_private_rigid.py) and [receipt](check_private_rigid.txt) check the serial accounting, binary stopping and descent scales separately. The inherited detour and pricing inputs include earlier written and computer-assisted dependencies.
