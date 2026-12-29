# The price obstruction reduces to a narrow two-path problem

29 December 2026 UTC. This strengthens [the logarithm-squared price bound](rounded_advances.md). Only [the ordinary comparison below N](general_pole_geometry.md#physical-bodies-and-decomposition) is assumed on the given physical derivation. No raw interval condition on any occurrence or fresh comparison is used.

## 1. The local parameter

Use the largest opened logical circumference M increased to at least three and take \(B=M^2+4\). In any rigid opening denote the marker by e. Take a nonbare slot g for which **every other nonbare slot** can be traversed together with g on some terminal route. It suffices to be able to do so separately for each other slot. Remove e and the whole g slot, keeping both pairs of ends. Let V be the set of total prices of two vertex-disjoint simple paths linking the e ends to the g ends, in either pairing, in the remaining physical expansion. A common end requires a trivial path there. Equivalently use all actual choices on a logical cycle through e and g with those two edges omitted. Put
\[
                    t=\max V,\quad w=\max V-\min V,\quad
                    J=\max\left(2,\ \max\frac{t}{1+w}\right)
\]
over just these problems. Both e and g here are labels for incidence pairs. We never pay a virtual closing cost.

**Theorem.** In this entire derivation every actual simple physical path or cycle of length p satisfies
\[
            \boxed{\log(2+p)\le C\big(\log(2M)+\log^2(2J)\big).}    \tag{1}
\]
All logarithms are binary. Thus a bound \(J\le 2^{O(\sqrt{\log(2M)})}\) would give polynomial physical pricing without raw interval hypotheses. In particular the obstruction cannot come from parallel strings alone, or from rigid layers with an incompatible nonbare slot.

The problem in (1) has a useful normalization. A pair of tracks uses at most B logical slots in total, by inserting g into the simple logical terminal path. At the maximum, every raw body on those tracks can be varied independently and has diameter at least half its own maximum. Therefore the sum of these raw maxima is at most \(2w\), and every slot with k children has at most \(k+1\) units. Hence
\[
                        t\le B+4w.                               \tag{2}
\]
The same calculation on a route through g together with any other given nonbare slot shows that the true maximum of that slot is at most \(1+4w\). Disjointness on that route suffices, even if the route does not realize t. If there is **no** other nonbare slot, the graph after deleting e,g is bare. The [three-neighbor order bound](embedded_loss.md) at their at most four endpoints bounds its order absolutely. Thus a growing t with small relative w would have to use many bare steps in an opening having other nonbare edges. In particular J itself is finite and \(O(B)\).

## 2. Consequences on a maximizing chain

Use [the original maximizing step facts](no_raw_prices.md#1-actual-menus-and-maximizing-steps). The advance set U through a chosen child has maximum \(\Delta\), the difference in raw maxima, and diameter b. It is independent of that child's menu. At every nonplain step \(b\ge1\) and a difference of one or two is available. At a nonplain step with an incompatible nonbare alternative
\[
                               \Delta\le 4b                     \tag{3}
\]
by \(2b\ge\Delta-2\). In the other case at a rigid opening the advance set is precisely V plus the two actual flanks of g, including their joins. The flank cost at maximum is at most \(2+4b\), again by the raw margin. Thus \(t\le J(1+w)\le 2Jb\) gives
\[
                              \Delta\le 6J b .                 \tag{4}
\]

For a nonplain parallel step with a unit opposite branch the flank bound alone gives (4). In all cases lacking an incompatible nonbare alternative, a connector of price at most \(B\Delta\) is available for any chosen movement, by [the two-track construction](general_pole_geometry.md#bounded-advance-positions-on-a-clock). Indeed the other compatible slots can each be maximized on their respective routes with the chosen child at maximum.

Write \(\Xi=\log(2B)+\log^2(2J)\). We use [whole-width counting](movement_width.md) repeatedly in the following form. On any maximizing chain with summed advances at most m, select nonplain steps with \(\Delta\le T\) and a connector at most P on a reference pair of difference one or two. If
\[
               \log m\ge C_1\Xi,\qquad P,T\le m^{\eta},
\]
then
\[
                 \sum_{\rm selected}\Delta
                           \le C_2 m\,2^{-c_2\sqrt{\log m}}.    \tag{5}
\]
Indeed (3),(4) cost only \(6J\) over the summed widths. Choose \(\eta>0\) small enough for the width estimate, then \(C_1\) sufficiently large that the factor J is absorbed by half of its saving. Constants here and below are absolute. Intervening unselected movements can be fixed at the original prices. They do not need cheap connectors.

## 3. A fixed positive density above the new threshold

For any body menu A of maximum m with \(\log m\ge C_3\Xi\), we claim
\[
                        |A|-1\ge \beta m                       \tag{6}
\]
for an absolute \(\beta>0\). To avoid threshold notation in this step, suppose there is a sequence with \((|A|-1)/m\to0\) and \(\Xi=o(\log m)\). We derive a contradiction. This proves (6) for some \(\beta,C_3\) by negation.

Set \(D=\lfloor m/\log^2(2m)\rfloor\). Starting at this body expand every raw term of maximum greater than D using its maximizing route, recording the forest as in [section pricing](section_prices.md#1-two-cutoffs-in-the-maximizing-forest). There are \(O(\log^2(2m))\) leaves, branching nodes, and maximal chains of steps from an expanded node to its unique expanded child. This follows by adding the leaf maxima and then counting branching incidences. Below, unary and branching refer to **expanded** children only. In each step to a unique expanded child keep the advance through that child. These advances sum to at most m over all chains.

The plain steps contribute \(o(m)\) in advance, since each contributes two in advance and at least one to \(|A|-1\) by [the plain gain](general_pole_geometry.md#a-maximizing-descent) and elementary addition throughout the tree. Nonplain steps of \(\Delta\le8B\) without an incompatible nonbare slot contribute \(o(m)\) in all by (5) on each chain, using \(T=8B,\ P=8B^2\). Fix all these movements back at the original maximizing prices. The test references in (5) need not have been maximizing.

At the remaining nonplain steps of \(\Delta\le 8B\) retain the **whole** advance choices. By the physical [three-edge cut calculation](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), these are sums of raw siblings and up to two one-spare shore turns with real unit joins. This also holds for a parallel step with an opposing nonbare branch, with no shore turns needed. The diameter is at least \(\Delta/4\) by (3), each variable term has maximum at most \(8B\), and each has a unit step. No occurrence on an alternative route through a shore is separately counted.

At unary steps above \(8B\) use the actual maximizing route with all its selected siblings. Their maxima sum to at least \(\Delta/4\), since the unit count is at most \(B+1\) plus their number. Their diameter sum is at least \(\Delta/8\). At leaves and branching nodes the cost exposed outside their expanded children is at most B plus the expanded child count plus twice the sum of the maxima of their unexpanded children. Summing the first two charges here costs \(O(B\log^2(2m))=o(m)\).

All retained terms are now of maximum at most D. They are simultaneously variable, by substitution into distinct raw occurrences, with any retained shore menus entirely outside the continuing slot. The accounted maximum is exactly m, so by the preceding bounds their summed diameter is \(\Omega(m)\). By [the explicit interval loss](route_trim.md#an-explicit-interval-loss) the whole resulting sum, including the fixed costs, gives an interval of width \(\Omega(m)\) in A, a contradiction. The loss \(O(D\log(2D))\) is \(o(m)\). For the one-spare terms use the same calculation with [the signed estimate](linear_signed_count.md) at three low vertices as in [additive gain](no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold). This proves (6).

We use charged menus \(X=1+A\), also allowing arbitrary unshifted numerical sums of them, with \(m(X)=\max X,\ f(X)=|X|-1\). For some fixed \(\beta_0>0\) we now have
\[
                      f(X)\ge\beta_0 m(X)-2^{O(\Xi)} .          \tag{7}
\]
Indeed terms above the threshold pay individually by (6), with a factor of two available for the charge. All smaller terms pool by the same interval loss at the common threshold, using the charged diameter at least half the charged maximum. Add the two sums by the elementary integer cardinality inequality.

## 4. Half density

The conclusion is that for sufficiently large absolute \(C_4\) and some \(c_4>0\),
\[
      \log m\ge C_4\Xi
          \quad\Longrightarrow\quad |X|\ge m/2-m2^{-c_4\sqrt{\log m}},
                              \qquad m=m(X).                   \tag{8}
\]
Repeat [the density ascent through (7) there](no_raw_prices.md#3-quantitative-ascent-to-near-half-density). Here are the precise substitutions. Use a current coefficient \(\beta\ge\beta_0\) with error \(E=2^{O(\Xi)}\), aiming for \(\alpha=\min(3\beta/2,1/2)\). The earlier sum and step calculations apply with \(c=\min(\beta,\gamma)/8,\ T=\lceil4(B+2)/c\rceil\), and its A and Q still \(2^{O(\Xi)}\). The binary comparison uses just \(\alpha\le3\beta/2\) and \(\alpha\le1/2\). At every split above \(2Q\) it retains a summand paying c times the omitted maximum. On descent from a body with \(F_\alpha=f-\alpha m<-4Q\) there is a retained child and
\[
              F_\alpha(X)\ge F_\alpha(X')+c\Delta-(B+1).
\]
There is no loss at a step of \(\Delta>T\), at a plain step, or at a nonplain step of \(\Delta\le T\) with an incompatible nonbare alternative, using the strict additive gain as there. At any remaining step the loss is at most \(\Delta\) since \(X\) contains a translate of the child. Those steps have connectors of price at most \(BT\).

Starting from any sum or body of maximum m, descend until \(F_\alpha\ge-4Q\), if necessary. The only losses occur on one maximizing chain, also when first descending through a numerical sum down to an actual body. Hence for \(\log m\ge C'\Xi\), (5) with \(P=BT\) gives
\[
                   F_\alpha\ge-4Q-C_2m2^{-c_2\sqrt{\log m}}.
\]
If \(\alpha<1/2\), this yields coefficient \(5\beta/4\) with error \(2^{O(\Xi)}\), by enlarging the threshold for m. Only an absolute number of increases is needed by the fixed starting coefficient in (7). At the last one absorb \(4Q\) by enlarging \(C_4\) and decreasing \(c_4\), proving (8). This avoids the old loss of a factor depending on B at each of a logarithmically growing number of increases.

As in the original proof (8) holds also for actual nonbare slots with an optional further positive translation of at most the square root of the slot maximum, changing constants. The maximum of the unshifted sum of charged menus lies between the true maximum minus one and twice the true maximum, and cardinality is unchanged by translation.

## 5. Counting interruptions by total advance

Let R be the greatest true maximum of any opened logical circuit. Suppose \(\Xi=o(\log R)\). Use the preceding heavy expansion starting with a circuit of maximum R, and \(D=\lfloor R/\log^2(2R)\rfloor\). We again obtain \(O(\log^2(2R))\) chains of steps having one expanded child each, even if there are multiple initial roots. Every such chain starts at maximum at most R. Choose absolute exponents
\[
                  0<a<b/4,\qquad 0<b<\eta/2,\qquad
                  T=R^a,\quad H=R^b .
\]
We claim that on each chain
\[
         \sum_{i\ {\rm nonplain},\ \Delta_i\le T}\Delta_i
                              = O(R\,2^{-c_5\sqrt{\log R}}).    \tag{9}
\]

Where there is no incompatible nonbare slot, or its true maximum is at most H, (5) suffices with \(P=H+2BT\). Here the chosen pair at each step gives the connector of this bound by [the compatible and incompatible constructions](no_raw_prices.md#the-clock-for-selected-positions). The remaining steps each have such an incompatible slot with true maximum above H.

Group these steps by dyadic floor t of \(\Delta_i\le T\). All advances in a group have diameter at least \(t/4\) by (3). Use the checkpoint argument of [rounded advances, §§3–4](rounded_advances.md#3-checkpoints-on-a-larger-advance-scale), replacing its sibling calculation as follows. Even at \(t\le4B\), every indicated movement is the sum with the genuine one-spare turns or raw siblings in Section 3 above, each term of maximum at most \(2t\). Pooling \(q=\lceil C_6(1+\log(2t))\rceil\) such intervening movements thus gives an interval of width at least \(10t\). Consequently at every \((q+1)\)-st step of this group starting with its first we can round the positions down and the cap prices up in units t. Every resulting pair test avoids dyadics. Indeed the two endpoint costs and the separation incur error below \(3t\), correctible using the intervening reserve of radius \(4t\).

Every tested cap has maximum at least H and at most \(R+4Bt\), and extra translation at most \(4Bt=o(\sqrt H)\). The rounded maximum is at least \(H/T\). By (8) and the rounding loss each rounded menu at maximum s still has
\[
                         |E_i|\ge s/2-s2^{-c_7\sqrt{\log s}}.
\]
Indeed each rounded element has at most t preimages and \(\log s\gtrsim\log R\gg\Xi\). The local [reflection count (9)](no_raw_prices.md#4-local-quantitative-three-reflections) on the \(O(R/t)\) position window gives \(O((R/t)2^{-c_8\sqrt{\log R}})\) checkpoints, summing over the dyadic floors of s exactly as in the rounded argument.

Multiplying by \(2t(q+1)\) and summing over the logarithmic number of groups proves (9) on decreasing the constant in the saving. No small-cap clock estimate is needed on the rounded axes here.

## 6. Many plain steps remain

Write U for the number of actual unit costs now exposed on the original maximizing forest including the initial circuit, f for the number of frontier raw terms of maximum at most D, and A for the sum of their maxima. We have \(R=U+A,\ f\le A\). By explicit interval loss \(O(D\log(2D))=o(R)\) and the charged margin, negativity of cycle excess gives
\[
                       U-f\ge\gamma A-o(R).
\]
Thus \(U-f=\Omega(R)\) since \(R\le(U-f)+2A\). Count this net cost **by expanded nodes**, subtracting at each node its number of unexpanded children. The initial circuit charge is at most M plus the number of expanded roots. The leaves and branching nodes contribute \(O(B\log^2(2R))\) in upper bound. Indeed the net charge at any such node is at most B plus the number of expanded children. At a unary step this gives at most \(B+1\), so the steps with \(\Delta_i>T\) together cost at most \((B+1)R/T=o(R)\). For the remaining nonplain steps use (9) summed over the chains. A plain step has net cost two. Consequently the forest has \(\Omega(R)\) **plain steps**.

## 7. The contradiction

Put \(S=R^{a/2}\). On each original chain count plain sites with opposing maximum at least S, using the position of the cumulative maximizing advance. The cap test for all pairs of plain sites is genuine. The same half-density and reflection argument as in Section 5 applies with no rounding, giving \(O(R\,2^{-c_9\sqrt{\log R}})\) such sites per chain. Indeed all tested maxima lie between S and R, and \(\Xi=o(\log S)\). Call these sites unserved.

Cut at all advances above T leaving \(O(\log^2(2R)+R/T)\) runs. At remaining interruptions use the actual pairs of difference one or two. Their summed larger prices and the total unserved count are \(o(R/\log^3(2R))\) by (9) and the preceding paragraph. Apply [interrupted alignment](interrupted_alignment.md#1-data-and-conclusion) on each run. It gives a total of at most
\[
           O(\log^2(2S))\left(S(\log^2(2R)+R/T)+
                                       o(R/\log^3(2R))\right)=o(R)
\]
plain sites, contradicting Section 6. Thus \(\log(2R)=O(\Xi)\). As in [the path conversion](rounded_advances.md#5-finish-by-alignment-across-small-interruptions), every physical path has length \(O((BR)^2)\), proving (1).

In particular, if the price scale is superpolynomial in M then some one rigid opening has
\[
                  \log(t/(1+w))/\sqrt{\log(2M)}\to\infty
\]
along such a sequence. This is a concrete two-path target in the original graph with the indicated incidences removed. An upper bound on t alone by \(O(M^2)\) in this regime already follows from (2) and would not resolve it. The proof does not bound M.

The [controls](check_narrow_prices.py) and [receipt](check_narrow_prices.txt) test the local reductions and frontier inequalities separately from the [width controls](check_movement_width.py). They do not certify the earlier graph comparisons or any asymptotic claim.
