# Pass 828 — Broken Chain: short-switch reserve and the near-top two-contact exclusion

**Status: exact progress against the physical terminal-gap receiver, especially a gap near the top of its price menu.** A shortest gap-crossing cycle has an exact budget for independent small-cycle detours on both selected paths. Ordinary compatible two-contact return bodies along its upper track pay into the actual remaining maximum-path headroom. Cross-track ordinary bodies pay an even stricter bill. At a top gap, a linear middle portion of the upper track cannot obtain full degree from ordinary compatible two-contact bodies at all; it must touch multi-contact bodies or the fixed strips. The final high-contact and fixed-strip cases remain open.

## 1. Notation and short-switch invariance

Let G be an actual receiver in a maximal series ring of the true one-defect minimum H, order N, with distinct ports s,t. Let a<b be consecutive attained simple terminal prices, g=b-a. Use the Pass 825 lexicographic minimum (M,c) crossing exchange. Its tracks U,V run from x to y, with lengths l<L; fixed common initial and final strips have total length c. Write

\[
 M=l+L,\quad \Gamma=L-l,\quad p_-=c+l\le a,\quad
 p_+=c+L\ge b,\quad P=\max\{\hbox{actual terminal-path prices in }G\}.
\]

Define two nonnegative exact budgets
\[
                 \Delta=a-p_-,\qquad T=P-p_+.
\]
T is the actual upper headroom, at most P-b. It is zero at a top gap.

Every actual elementary exchange with active cycle size strictly less than M preserves the side of the original missing interval (a,b). Otherwise it would be a smaller crossing exchange, contradicting the definition of M. The same holds for an entire sequence of such exchanges. In particular, any two simple paths between prescribed endpoints in an actual patch of circumference less than M can be transformed into each other by exchanges of size less than M: use the first-divergence/first-rejoin reconfiguration inside that patch. This statement does not assert that the prices in such a component are consecutive.

## 2. Exact independent small-patch reserve bill

Consider a family of real connected patches, each meeting the selected spine P_prefix union U union V union P_suffix exactly along a contiguous segment of **one** of the four rails, including both distinct ends of that segment. All other patch sites avoid the remaining spine. The family has mutually disjoint open interiors and nonoverlapping rail segments (sharing a segment endpoint is allowed if no open vertex is shared). Suppose every patch has circumference less than M. Denote its true shortest and longest terminal prices by d_i,p_i.

**The selected segment traverses every patch by its true shortest path.** If a patch on U or V allowed a shorter replacement, reconfigure to that route inside the patch. Each elementary swap is smaller than M, so the affected full path stays on its original side of the global gap. It still forms a genuine elementary crossing with the opposite original path: the modified track avoids the other track and the fixed strips. The active cycle is now strictly smaller than M, impossible. If the patch is on a common fixed strip, the same shorter replacement can be applied to both terminal paths; each path stays on its own side and the two tracks do not change. Thus M is unchanged but c decreases, contradicting the second coordinate of minimality. This argument applies even to a long V segment whose shorter circular arc might be the complementary arc of C.

Changing all patches on each selected path to their own longest price is a sequence of compatible short switches, and the physical paths remain simple because all private interiors are disjoint. Write I_U,I_V,I_F for patches on U, V and the fixed strips respectively. We obtain the simultaneous exact reserve inequalities

\[
 \boxed{
  \sum_{i\in I_U\cup I_F}(p_i-d_i)\le\Delta,\qquad
  \sum_{i\in I_V\cup I_F}(p_i-d_i)\le T.}                      \tag{1}
\]

The first is a no-crossing inequality. The second follows already from the true global maximum P. The bounds apply at once for the same patch bank, including common patches on both paths. No assumption that the corresponding detour menus align to a common dyadic is made, and any overshoot of the selected exchange is accounted for by Delta and T.

If a patch has ordinary full interior and two terminals of degree at least two, it is strictly sub-N because it is contained in G, so the finite [full_third comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) gives p_i-d_i≥d_i+3. For a patch with actual terminal-adjusted deficit k_i, the separate finite [site_deficit comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) instead gives

\[
 p_i-d_i\ge\max(0,d_i+1-\lfloor3k_i/2\rfloor).
\]

These are the finite additive written/computer-assisted inputs, not the disputed uniform positive proportional margin. In particular even if large actual patches have defective boundaries, their independent positive price reserves cannot be used for free on either selected path.

## 3. Ordinary compatible two-contact bodies: exact detour cost

Let C=U union V. Consider a connected component Z of H-V(C) which lies entirely in G-F (the fixed-strip set as in Pass 824), contains no original defect q, and has exactly two distinct C contacts u,v. Take its body consisting of Z, the two ports, and all edges incident to Z, leaving any direct edge between ports outside the body. Let d,p be its true minimum and maximum clean port-passage prices; since the open component is connected these prices are attained. Every interior vertex is full in the body.

**Claim.** p≥2d+1. Indeed, for either port which has degree one in the body, remove that port and its incident edge and use the actual neighbor as the new port. There are k≤2 such lead edges. If both ports have degree one, their neighbors are distinct: a common neighbor would separate the rest of Z from H (contrary to 2-connectivity), or Z would be a single ordinary vertex of degree two, impossible. Each new port has degree at least two and all other sites of the remaining connected body are full. Both terminal prices decrease by exactly k: every path between the original ports uses the lead edges, and every retained terminal path extends simply. The strict sub-N full_third comparison on the retained body gives p-k≥2(d-k)+3. Thus

\[
                         p\ge2d+3-k\ge2d+1.                  \tag{2}
\]

This argument does not require a bound on internal degree, price, order relative to M, or circumference of the component. As C is isometric in G-F, also d≥d_C(u,v).

## 4. Same-track and cross-track upper headroom restrictions

First suppose both contacts are on V (including its ends). Let j_1<j_2 be their positions along V and s_0=j_2-j_1. A true longest clean passage through Z can replace the intervening V segment, producing a simple terminal path of price p_++p-s_0. Hence p≤T+s_0. By (2) and the relative circular metric,

\[
 \boxed{T\ge 2\min(s_0,M-s_0)+1-s_0.}                         \tag{3}
\]

For s_0≤M/2 this means T≥s_0+1. For s_0>M/2 it means s_0≥(2M+1-T)/3. Thus at a top gap an ordinary compatible body along V cannot make any short-arc return; a same-V return would need to span at least two thirds of the entire active cycle.

Now take an internal U contact i and an internal V contact j, measured from x, and put delta=j-i. Use the actual maximum p in each of the two real crossed routes (U prefix, body, V suffix; or V prefix, body, U suffix). They have active prices l+delta+p and L-delta+p. Both full prices are at most P. Consequently

\[
  p\le T+\min(\delta,\Gamma-\delta).
\]

But d≥min(i+j,M-i-j)≥min(delta,Gamma-delta). Combining with (2) yields

\[
  \boxed{T\ge d+1\ge1+\min(j,L-j).}                           \tag{4}
\]

The second inequality follows because i≥0 and l-i≥0. No sign assumption about delta is used. At a top gap **no** such ordinary compatible cross-track body exists; for a near-top gap a V contact served by one must be within T-1 edges of x or y along V. This is a consequence of the minimum-cycle isometry and the actual maximum price, not the different price-first skew theorem of Pass 823.

## 5. All short same-V returns pay a single joint budget

Collect every ordinary compatible exactly-two-contact body whose two V contacts have span at most M/2. They give intervals on V. Even if many bodies attach to the same sites, select a vertex-disjoint interval subfamily greedily in nonincreasing order of span. Every rejected interval intersects an earlier selected interval of no smaller span. Thus both endpoints of every rejected interval of this kind lie in one of the selected intervals extended by its own span in each direction. An interval of span s_0 has at most 3s_0+1 sites after this extension (clipped at the real ends of V).

The selected interiors are distinct components of H-V(C), and their V segments are vertex-disjoint. Simultaneously replace each selected segment by its own actual longest body route. This full path remains simple and consumes at least s_0+1 upper headroom per interval by (2) and s_0≤M/2. It follows that

\[
 \sum_{\rm selected}(s_0+1)\le T,\qquad
 \boxed{\#\{\hbox{distinct V sites served by any short same-V body}\}
                         \le3T.}                            \tag{5}
\]

There is no assumption on how many bodies existed, maximum price, bounded span, or fixed degree in this simultaneous charge. The longest allowed span is already controlled by the tail. The contribution is counted by actual sites, not body incidences.

## 6. A linear middle portion must use high-contact or fixed-strip bodies

Let the middle of V consist of internal sites j with

\[
                    \max(j,L-j)<(2M+1-T)/3 .
\]

A long-span same-V body allowed by (3) cannot meet this middle. The number of middle sites is at least (M-2T)/3-2 when this quantity is positive: its defining open interval, clipped to (0,L), has length min(L,2(2M+1-T)/3-L), and L is between M/2 and M.

By (5) at most 3T sites of this middle are served by short same-V ordinary compatible bodies, and by (4) at most 2T can be served by ordinary compatible cross-track bodies. The two active ends are included as V sites for the same-track calculation. We have considered every possible compatible ordinary body with exactly two C contacts meeting a middle V site.

C is induced, so each full middle site needs an off-C neighbor. H is 2-connected, so each actual off-C component has at least two contacts. The sole original defect accounts for at most one middle vertex; an exceptional two-contact component containing the defect accounts for at most two more. A component leaving the receiver while missing F can meet C only at the active terminal ends, not in its middle (same physical incidence argument as Pass 826).

Consequently

\[
 \boxed{\begin{array}{l}
 \text{At least } (M-17T)/3-5\ \text{distinct middle V sites}\\
 \text{have a neighbor in a compatible component with at least three C contacts}\\
 \text{or in an actual off-cycle component meeting a common fixed strip.}
 \end{array}}                                                \tag{6}
\]

Interpret a negative lower bound as vacuous. At a top gap T=0 this is M/3-O(1); when T≤M/34 it is at least M/6-5. In the special case F is empty, every such site must be served by a genuine multi-contact body. This eliminates the entire collection of ordinary compatible two-contact reconnections as a way to supply full degree on a linear middle portion of a near-top gap cycle. It does not claim that the remaining many-contact bodies are all distinct, or that the last large gap in every receiver necessarily has T small.

## 7. Tie the reserve bill to the whole broken-chain top-cluster debt

Use the absorbed bank interval [l_bank,u_bank], signed excess E=u_bank-2l_bank, in Passes 816 and 818. For each unabsorbed receiver the last gap exceeding the absorption width has uncharged upper endpoint b_i^gap=x_i-1 and uncharged actual maximum P_i=b_i-1 (the latter b_i is the charged maximum in Pass 818). The exact global top-cluster inequality is

\[
                    \sum_i(2b_i^{\rm gap}-P_i+1)>E.
\]

Choose its minimum (M,c) crossing independently in each actual receiver. A selected bank of disjoint ordinary compatible short-circumference patches as in §2 covers a total of S_i actual edges of the upper full path (fixed strips and V). Each patch pays at least its actual traversed length in reserve by the finite additive comparison; hence S_i≤T_i. Write U_i=p_{+,i}-S_i for the uncovered actual length, with U_i≥p_{+,i}-T_i=2p_{+,i}-P_i≥2b_i^gap-P_i. Summing gives

\[
                      \boxed{\sum_i(U_i+1)>E.}                \tag{7}
\]

This holds for every admissible independent patch bank, including a bank chosen to maximize covered ordinary path length. The analogous deficit-adjusted form follows by charging the finite k_i errors from §2 rather than treating damaged patches as ordinary. If the number of remaining receivers is small compared to E, a linear total number of real upper-path edges cannot be paid for even by ordinary private patches whose internal reconfiguration cycles are all smaller than their selected active cycle. A purported long gap assembled entirely from cheap full-star serial patches must therefore fail this exact global bill. This does not reinstate the earlier disputed quantitative exponent.

## 8. Remaining target and controls

The new restrictions join Pass 826 (costly actual exposure) and Pass 827 (localized large tube volume when the fixed strips are short) with the upper headroom of the real missing terminal price. The near-top case now requires actual high-contact or strip-reaching components; using many ordinary two-contact returns, no matter how expensive individually, cannot supply the required middle degree. For the general last-large-gap case, (7) leaves an uncovered path bill instead of assuming T small. Attack the high-contact bodies with exact simultaneous signatures from Pass 826 or by finding a smaller legal replacement preserving the relevant price gap; a real absolute series-class or thin-corridor ceiling is still not proved.

[Deterministic controls](check_pass828.js) enumerate actual terminal menus, minimum-(M,c) crossings, real two-contact components, selected interval banks and short-circumference patch banks in synthetic graphs. Deliberate long cross-return bodies exercise (4); joint reserves and middle-site concentration are checked with their arithmetic hypotheses. [Receipt](check_pass828.txt). These are physical geometry controls, not a dyadic-free graph census or a Lean verification of the finite detour dependencies.
