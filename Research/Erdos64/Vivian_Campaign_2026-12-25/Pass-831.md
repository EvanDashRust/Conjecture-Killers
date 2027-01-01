# Pass 831 — Broken Chain: quadratic headroom accounting and local powered projections

**Status: quantitative refinement of Pass 830's effective terminal-price bound, with the same scope.** The contact bound becomes quadratic in the total upper price tail, rather than quartic, by using alternating independent returns instead of separate connector colors. The noncrossing powered-ear bound per scale also becomes quadratic by projecting onto a bounded local set of actual endpoint labels. Neither requires a degree bound, a uniform detour ratio, or a disputed quantitative path estimate.

Use all notation of [Pass 830](Pass-830.md): a<b adjacent physical terminal prices, g=b-a, P actual maximum, Q chosen upper path of length B, S=B-b, T=P-B, W=S+T=P-b. The minimum crossing size M gives h=ceil((M+B-a)/2). For all clean body passages between Q contacts of span s<h, their prices r obey s-S≤r≤s+T. We retain the powered-ear folding, crossing zones and chord budget of Pass 830.

## 1. Replace separate connector colors by an alternating reserve bill

In a short contact window, take the first and last contacts of a single off-Q component and any actual clean return path R between them, as in Pass 830 §2. Let j be an intermediate contact, r_j the length of its chosen connector from j to the first R contact, z_j its actual coordinate along R from the first extreme i_0. Define o_j=z_j-(j-i_0), R_0=floor(T+S/2). We have

\[
 1\le r_j\le R_0,\qquad -S-r_j\le o_j\le T-r_j .
\]

If R_0=0 there are no intermediate contacts. Otherwise take an increasing greedy list of contacts at separation strictly greater than \(2R_0+S\). Two such connectors cannot meet before R: an intersection would give a clean passage of length at most 2R_0, smaller than their lower span bound. Their R ends are strictly ordered as their Q contacts, because the total possible offset variation is at most W+R_0-1 and

\[
               2R_0+S\ge W+R_0-1
\]
(using R_0≥T). Thus all chosen connectors are mutually disjoint in their open interiors, and the chosen ends on R are distinct and in order.

Let m be the selected number. Between consecutive selected contacts the actual replacement using their connectors and the intervening R segment has gain

\[
                  \gamma_j=r_j+r_{j+1}+o_{j+1}-o_j .
\]

Among odd j, simultaneously use just the positive-gain replacements. Their Q intervals and their ordered R sections are disjoint; their connectors have private open interiors. Consequently these choices give a simple actual terminal path and their gains sum to at most T. The same holds for even j. Hence the sum of all gains, including negative ones, satisfies

\[
 \begin{split}
 2T&\ge \sum_{j=1}^{m-1}\gamma_j\\
   &= r_1+r_m+2\sum_{j=2}^{m-1}r_j+o_m-o_1\\
   &\ge 2(m-1)-(W+R_0-1).
 \end{split}
\]

For m≤1 the count below also holds. Thus m≤1+floor((2T+W+R_0-1)/2). Each greedy selected site accounts for at most 2R_0+S+1 possible intermediate positions. The new bound on contacts of one off-path component within one short window is

\[
 \boxed{
 K'_{S,T}=2+(2R_0+S+1)
       \left(1+\left\lfloor(2T+W+R_0-1)/2\right\rfloor\right)
 }\quad(R_0\ge1),
\]
with K'=2 when R_0=0.

In particular 2R_0+S≤2W and 2T+W+R_0-1≤4W-1, so

\[
                        K'_{S,T}\le 4W^2+2W+2=:K_*'.          \tag{1}
\]

This quadratic bound includes all contacts of a single exceptional component, without requiring ordinary degree conditions in that body. As before partition Q into consecutive blocks of at most h vertices and use \(K'_B=K'_{S,T}\lceil(B+1)/h\rceil\). This is a genuine simultaneous detour budget, not a statement that one would obtain each indicated gain independently from the same shared route.

## 2. Noncrossing powered-ear projection has small endpoint zones

As in Pass 830 §5, assume g>S. Each ordinary component supplies one real powered clean passage; for a noncrossing one of fixed power p its actual Q span is in [p-T,p+S], is unequal to p, and the endpoint pair is unique at that price. Separate by the sign of the deviation p-span. Vertex-disjoint families have size at most T for the lengthening sign and at most S for shortening. For two intervals with strictly interleaved endpoints, the real backtracking route gives overlap≤(T+2S)/2≤W.

Fix one interval I=[i,j] of a given power and sign. All other such intervals intersecting I have their actual endpoints in the union of only **four** short windows:

* For a nested or containing interval, both its endpoints lie within W of i and j respectively (span difference≤W).
* An interval crossing to the right has first endpoint in [j-W,j], and hence second endpoint in [j-W+p-T,j+p+S].
* An interval crossing to the left has last endpoint in [i,i+W] and first endpoint in [i-p-S,i+W-p+T].

Endpoint touches are included with zero overlap, and containment includes shared ends. Thus the four windows are [i-W,i+W], [j-W,j+W], and the two translated windows just written. Each contains at most 2W+1 integer sites. Their union has at most 8W+4 actual labels.

Project all the selected same-price passages whose intervals meet I as ordinary edges on these labels. They have private open interiors in distinct original off-Q components. Duplicate projected edges would make a real dyadic 2p-cycle, and any projected dyadic circuit lifts to a real dyadic cycle (because p is a power). Therefore this projection is simple and dyadic-free. It has fewer than N vertices and every subgraph is 2-degenerate by minimality, so it has at most 16W+8 edges. This bounds not just the number of potential endpoint pairs but their actual simultaneous occupation.

For each sign take a maximal vertex-disjoint interval subfamily. Every chosen interval of that sign meets one of the retained intervals, so the number of noncrossing ordinary components at fixed p, over both signs, is at most

\[
                       \boxed{U'_W=W(16W+8).}                \tag{2}
\]

This replacement of the cubic endpoint-pair count by a quadratic projection count is valid even at large degrees and arbitrarily high p. It uses the same physical dyadic-free/minimality reasoning as the crossing projected graph.

## 3. Improved explicit terminal price inequality

Let Z_0 be the crossing endpoint-zone size of Pass 830, at most 2a+S, and keep its other notation. One can also use the more specific power count J_c=#\{p a power≥2: max(2,M-B)≤p≤a\} for crossing passages. The entire upper path degree bill becomes

\[
 \boxed{B-1\le Z_0+S(3S+4)+K'_B(2Z_0 J_c
                         +U'_W\lfloor\log_2 P\rfloor+1)+1.}   \tag{3}
\]

The crossing and chord accounts are unchanged; (1),(2) improve the two finite-headroom factors.

As in Pass 830, if g≤W then P≤a+2W already. Otherwise g>W≥S. If B<2(a+W+1), then P≤2(a+W+1)+W. In the remaining case h>(B+1)/2, use K'_B≤2K_*', Z_0≤Z_*=2a+W, and J_c≤floor(log_2 a). Set

\[
 \begin{split}
 A_0'&=Z_*+W(3W+5)+2+
          2K_*'(2Z_*\lfloor\log_2 a\rfloor+1),\\
 A_1'&=2K_*'U'_W.
 \end{split}
\]

Then \(P\le A_0'+A_1'\log_2 P\). Rather than square this inequality, solve its growth directly. For A_1'≥1, at X=4A_1' log_2(4A_1') the inequality A_1' log_2 X≤X/2 holds, since log_2 log_2(4A_1')≤log_2(4A_1'). For P>X it holds strictly, because P/log_2 P is strictly increasing for P>e. Consequently P cannot also exceed 2A_0'. For A_1'=0 the logarithmic term is zero. We obtain

\[
 \boxed{ P\le\max\{2(a+W+1)+W,\ 2A_0',\
        4A_1'\log_2(4A_1')\},}                               \tag{4}
\]
interpreting the last term as zero if A_1'=0. In asymptotic form this unconditional inequality for the actual receiver is

\[
 P=O\left((a+W+1)(W+1)^2[1+\log(a+1)] +
                    (W+1)^4[1+\log(W+1)]\right).
\]

All constants are effective absolute constants, independent of the unknown vertex minimum. The sharper top-gap bound of Pass 830 (W=0) remains valid. For fixed W, the available maximum is O_W(a log(2+a)); for fixed a and unbounded P, (4) implies W+1 is at least a constant depending on a times (P/log(2+P))^(1/4). This is a numerical **terminal-tail** consequence from exact finite counting, not the earlier qualified graph-order or radial power estimates.

The price cutoff a and remaining tail W themselves may diverge in the series-class receiver. In particular (4) does not cap its order or the number of ordinary joining links. The intent is to make the needed upper-tail/lower-price expenditure explicit enough to combine with the absorbed bank and actual smaller-order comparisons.

[Controls](check_pass831.js) repeat the real gap-window geometry checks, use alternating return budgets and actual stretched ladder paths, and check the four endpoint zones for 25,869 selected interval instances. [Receipt](check_pass831.txt). These are synthetic controls of the finite geometry, not an exhaustive graph census.
