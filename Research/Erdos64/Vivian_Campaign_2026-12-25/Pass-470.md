# Pass 470 — Close the giant V collar at the genuine defect and price the entire block ring

29 December 2026 UTC. Mabel's new [dominant linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/dominant_linkage.md), [equality linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/equality_linkage.md), and [triple detour credit](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/triple_detour_credit.md) classify a large activated interval on a proper raw body with V-passing descendants. Her last section deliberately leaves the immediate parent open when it is the root of its ordinary-body derivation. This pass rules out that root escape on the actual one-defect minimum's physical block ring, subject to an explicit gap condition on the other blocks. It also converts the unconditional internal circuit-pricing parameters into an upper bound on the *entire order* of that branch, not just on each individual ordinary block. All structural claims are written consequences of the cited results, including their computer-assisted inputs. The unrestricted ceiling is still open.

## 1. Real ring, including the terminal triangle

Let H be the minimum dyadic-cycle-free graph in the enlarged class with at most one bivalent, as in [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/terminal_comparison.md). Suppose it has a genuine bivalent q. Use the actual block chain of H-q from [serial reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/serial_reassembly.md). Each nonbridge block B_i is ordinary, of order strictly below N, with two bivalent ports and otherwise full degree. Let k be their number, A_i their true terminal menus, d_i,p_i their extrema. Write f for the number of identifications (0 or 1, with f=0 if k=1). The entire through-q cycle menu is

    C = (k+1-f) + sum_i A_i.

If instead q is on a triangle, use the alternative chain after deleting the three triangle vertices, so only bridge interfaces occur. Its two actual external payments give

    C = (k+2) + sum_i A_i + {0,1}.

Unify these formulas by taking epsilon=0, or epsilon=1 and f=0 in the triangle case, and write r=k+1-f+epsilon. Then C=r+[0,epsilon]+sum_i A_i, with all choices genuine simple cycles. In either case k>=1 (a chain of bridges alone cannot retain the required full degrees). Every member of C is at least 3 and none is a power of two. Therefore every consecutive integer interval [a,b] in C has b-2a<=-3: the preceding power is strictly below a, and the next power is strictly above b. Use the fixed ordinary margin

    p_i-2d_i >= 1+gamma p_i,
    p_i-2d_i >= 2.

The second inequality is the integer consequence of the strict positive margin, not a claim that gamma p_i>=1. The number gamma in (0,1] and its proof dependencies are those of [detour margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/detour_margin.md) and [V true-minimum pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/v_minimum_prices.md).

## 2. Wide root interval test, with an absolute exterior price allowance

Fix any one block X=B_i. Let G be the maximum consecutive gap in all other block menus, or 1 if there are no others. Suppose X has a genuine consecutive interval [l,u], width u-l>=G-1 and signed excess s=u-2l. Starting with that interval, successively add the whole actual menu of each other block. Its ordered translates overlap or abut because the current width is at least G-1, and never decreases. Pay the joins r and the optional extra unit epsilon. The resulting actual cycle interval has endpoints

    L=l+r+sum_{j!=i} d_j,
    U=u+r+epsilon+sum_{j!=i} p_j.

It follows that

    s-r+epsilon+sum_{j!=i}(p_j-2d_j) <= -3.
    s <= -k-f,
    gamma sum_{j!=i} p_j <= -s-1-f.                    (1)

The last line uses p_j-2d_j>=1+gamma p_j, and the middle uses the separate integral bound >=2. This test uses no V or W assumption on *any* of the other blocks. In particular no root interval with nonnegative excess can be this wide; if s=-3 there are at most 3-f blocks and the summed maxima outside X are at most (2-f)/gamma. The exterior of X in the actual ring has a return of true minimum b=r+sum_{j!=i}d_j; when s=-3 the last inequality and p_j>=2d_j give

    1 <= b <= 5+1/gamma.                               (2)

The 5 includes the optional extra triangle-chain unit; it is a conservative common bound.

## 3. The giant activation cannot survive on this actual ring

Suppose the physical derivation of X has maximum opened logical circumference at most M_i>=3 and all its proper raw occurrences pass V. Set H_i=M_i/gamma, let P be the first power at least 256H_i and K_i=floor(P+M_i/2). This is exactly Mabel's threshold convention, with K_i<=513H_i. Suppose a proper raw occurrence Y has [l,2l+1] with l>K_i. Assume

    G <= l+2.                                          (3)

No V assumption on the other root blocks is needed. By the new dominant linkage theorem the immediate parent of Y must be X itself. Its exterior is two genuine leaf leads, one on each side, with a block F between them, F having two spare bivalents which are exactly the root terminals of X. At its actual two lead contacts the extrema are d,p=2d-2, the interval lower l=D-d-1 for a power D>=2P, and F contains the classified equality subgraph with these same extrema.

There are two cases.

* **Paired equality subgraph.** The triple detour credit conclusion in Mabel's new work supplies an actual consecutive X interval of excess >=3. Its width is at least l+1: the intervals from the two simultaneous linkages are [l+2+T_0,2l+3+T_0] and [l+2+T_1,2l+3+T_1], with T_1>=T_0 and overlap. Condition (3) licenses the full absorption test (1). Excess >=3 is impossible in the actual ring, even if all other root blocks fail V.
* **Chorded-hexagon equality subgraph.** This subgraph has vertices 0,...,5 in cyclic order and chord 02, lead contacts 1,4 and the two X terminals 3,5. Since the equality subgraph retains the same extrema as F, d=3,p=4 and l=D-4. In the subgraph there are disjoint terminal-to-contact links of combined length three (3-2-1 and 5-4) and four (3-2-0-1 and 5-4). Keep the two leads to Y. Both real root price sets [l+5,2l+6] and [l+6,2l+7] occur; hence X has the interval [D+1,2D-1], width D-2=l+2 and excess -3. Additional edges of F are not used: we do *not* need to assume F equals the hexagon or that X fails W. Condition (3) again licenses (1). By (2), X has an exterior return of price b<=5+1/gamma. Since D>=512M_i/gamma and M_i>=3, we have 1<=b<=D-1. Thus the translated real cycle interval [D+1+b,2D-1+b] contains 2D. Contradiction.

This eliminates both cases. In particular, under the stated V-proper hypothesis in X, any activation l>K_i would require another root block with a genuine consecutive-price gap at least l+3. If *each* block of the actual ring has V-passing proper descendants, take a common upper bound M on their opened logical circumferences and the common K=floor(P+M/2). Every root's absolute gaps are at most K by the true-minimum theorem, regardless of its own V/W result. Therefore every proper raw V activation anywhere in the actual ring must have l<=K. A root interval [l,2l+1] with l+1>=G-1 is already excluded directly by (1). These deductions close the giant-collar root escape on this real ring, not on an isolated first-failure ordinary body without a licensed exterior.

## 4. From all internal circuit prices to an actual order ceiling on this branch

Now drop V entirely. Across the actual derivations of all k root blocks let M>=3 bound the logical circuit lengths, K>=3 the greatest true sum of slot minima on one logical circuit, and R>=3 the greatest true sum of slot maxima. They use only the opened actual graph (no marker traversal). In the parallel case the two alternatives count as a logical circuit.

**Root maximum price bound.** In each root's opening, choose a shortest unweighted logical path P_0 between its two terminals. Two internally disjoint logical terminal routes exist and form a circuit of length at most M, so P_0 has at most floor(M/2) edges. Compare any logical terminal route Q to P_0. List the hits of P_0 on Q, in their order along P_0. Between successive hits the P_0 section and the Q span form one real logical circuit, or are a common edge. In the common-edge case some real logical circuit contains it, because the opening has no bridge. The summed true slot maxima of the Q span are thus <=R. The spans cover Q even if the hit order on Q is not monotone: from the first to last terminal every cut in the linear edge order of Q must be crossed by a span. There are at most floor(M/2) sections. Thus for every block,

    p_i <= P_* := floor(M/2) R.                        (4)

This uses a *shortest logical* rather than a shortest physical-price route and saves a factor K/M where the two parameters are far apart. It also covers the two parallel alternatives.

All root A_i are genuine ordinary menus with a unit pair. Apply the explicit [endpoint-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) to the entire raw list, with H=P_* and

    E(H)=2^38 H (1+ceil(log_2(H+1))).

It gives a consecutive interval in the root menu sum with total loss from the two hull ends at most E(P_*). The lower loss costs twice its value in signed excess, while the upper loss costs once its value. Adding the ring shift, its cycle excess is consequently at least

    sum_i(p_i-2d_i) - r +epsilon - 2E(P_*)
       >= gamma sum_i p_i -1+f-2E(P_*).

Using the actual cycle bound -3 yields

    gamma sum_i p_i <= 2E(P_*)-2-f.                    (5)

In particular k<=sum_i p_i<=2E(P_*)/gamma. This argument does not require the k root menus to be the slots of a single ordinary-body opening: they are independent raw ordinary menus on a physical ring. Each is below N, and each chosen path occupies its own open interior. It uses the cited endpoint-loss theorem on the actual block list, not an assertion that the root itself is ordinary.

Every physical cycle contained in one of the blocks projects to a real circuit in some opening of its derivation by the private-slot rule of [Pass 467](Pass-467.md#2-quadratic-physical-circumference-gives-a-smaller-conditional-vertex-ceiling). Thus its circumference is at most R. The same pass's component peeling and treedepth bound, marking the two bivalent ports, gives |B_i|<=2*3^R. Counting physical vertices of the chain gives N<=1+sum_i |B_i| in the H-q case and N<=3+sum_i |B_i| in the triangle-deleted case. Overcounting identified ports is harmless. Consequently

    N <= 3 + (4E(floor(M/2)R)/gamma) * 3^R.           (6)

Here (6) is a conditional *whole-counterexample* vertex ceiling expressed in terms of actual pricing parameters, applying whenever the selected minimum has a genuine defect. It handles arbitrarily many blocks, not just k bounded a priori. Mabel's latest [section pricing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2b2283dad0c59d9520a170f7a0235e909c385887/Research/Erdos64/work/astra63/section_prices.md) gives R=O(K M log^C(2K)), with absolute unevaluated constants. Hence (6) gives N <= 3+O(K M^2 log^(C+1)(2K))*3^(O(KM log^C(2K))). In the V-proper class R=O(M^2), so N<=3+O(M^3 log(2M))*3^(O(M^2)). These are bounds as functions of M and K, not unconditional numbers: neither parameter is independently bounded in the full problem. The 3-connected cubic zero-defect branch is not covered by this ring argument; its three-terminal reduction must still be handled.

## 5. Weighted extension of the severe-loss fork (Pass 469)

There is also a straightforward mass version of the binary fork in [Pass 469](Pass-469.md). Write x(Y)=max(0,-s(Y)) and D=x(Y). Fix eta=1/16 and choose the cutoff T=c_eta D/log_2(2D) small enough to make the endpoint-loss charge <=eta D, with M<=eta D. On each of the two real terminal routes of the previous pass, sum of delta=(1-s)_+ over the qualifying terms is >=(1-2eta)D. The same shell count bounds the number of terms by B=O_eta(log^2(2K)). For D sufficiently large that B<=eta D, replacing delta by x costs at most B, and discarding every x<eta D/B costs at most eta D. Each side retains loss mass >=(1-4eta)D and each selected child has x>=D/Q for Q=ceil(B/eta). Across the two routes the retained children's total x is >=3D/2. Their interiors are private. Recurse for h levels as long as the smallest retained loss remains above the uniform threshold. At depth h the total loss stored in disjoint children is >=(3/2)^h D, and their physical interiors each contain at least d_i-1>=x_i-1 sites. For x_i>=2 this proves an order lower bound (3/2)^h D/2. This retains all substantial negative-loss children rather than just one per side. It is not a proof of an upper bound and does not resolve the palette-propagation bottleneck; (6) alone is far too coarse to yield a contradiction from this order lower bound.

## Verification and limitations

The independent [finite controls](Pass-470-controls.js) verify exact numerical gap absorption, strict dyadic avoidance charges, the hexagon's two simultaneous linkages, the giant collar scale and return inequalities, route-span coverage/price bounds on finite weighted graphs, and the weighted-loss arithmetic. [Receipt](Pass-470-controls.txt). They are not enumeration of all physical bodies or independent Lean verification of Mabel's new classification. The useful new geometric exclusion is that a giant activation at the root cannot be hidden inside the genuine defect's block ring unless a different root has an even larger absolute gap. The new order ledger bounds an unbounded block count by the genuine circuit price scale, but supplies no absolute K/M or M cap. No unrestricted ceiling or solution is claimed.
