# An auxiliary potential for active overlaps

The following is a partial result towards a multiplicative induction. It covers the large active steps, including arbitrarily unbalanced incoming data, without a three-connected host. Its correction is compatible with arbitrarily long private rails. Use the physical comparisons at orders below N, the setup and notation of active_overlap.md and the near-rigid observations and three-contact equality analysis in geodesic_poles.md.

At a pair use *any* actual 1-Lipschitz coordinates \(g_i\), for instance distances from the initial terminal in the full graph. Set
\[
 S=\max U+\min F,\qquad
 \gamma=\min U-\min F,\qquad T_i=U_i-F_i .
\]
Put
\[
 H(T,X)=-T+\tfrac65\operatorname{clip}(X,-3T/4,3T/4),
 \quad J=\min_{i\ne j}H(T_i,g_i-g_j),\qquad
 V=J+\tfrac{11}{10}\gamma .
\]
Thus H is nonpositive, Lipschitz, increasing in X and decreasing in T. In raw changes the coefficient of an increment of \(\gamma\) here deliberately exceeds one, and the slope in the unsaturated part of H exceeds both coefficients.

For an active step from \(a,w\) to \(z,w\) set
\[
 E=S'-S-2D,\qquad b_0=D-(g_z-g_a).
\]
Both are nonnegative by ordinary transport and the moving shortest route. We have absolute constants \(C,c>0\) and \(D_0\) with
\[
 V'-V\ \ge\ cD-C(E+b_0),\qquad D\ge D_0 .                 \tag{A}
\]
For smaller D the crude bound is \(-C(D+E+b_0)\). The resulting correction to \(S-2\sum g_i\) can be multiplied by any sufficiently small fixed coefficient. No cost depends on maximum degree or any upper bound for lengths in neighboring intervals.

## Physical facts used in the limiting cases

Use the whole step with pair resources omitted. Every component off a,z,w with a contact to w meets all three ports, by the moving-block geometry in overlap_run.md. For the proper maxima \(B,P,Q\) on az,aw,zw we have
\[
 |P-Q|\le B,\qquad M\le B+Q\le P+2B,\qquad N\le B+P\le Q+2B.
\]
For example, link z to the interior of a proper aw path through its component up to first contact and follow either direction. Split an unrestricted route at the other port for the remaining inequalities. Also \(N\ge2|g_z-g_w|-O(1)\) by site_deficit.md on the whole interval with only the three possible low sites.

In the following facts let \(D\to\infty\), divide prices by D, and assume \(g_z-g_a=1+o(1)\) in these units. In particular even a route using w must cost at least \(1-o(1)\) from a to z.

1. If \(P+Q=2+o(1)\), then \(M\ge 1+3Q/2-o(1)\), \(N\ge1+3P/2-o(1)\). In each mixed component off the three ports the same proper maxima hold up to vanishing errors, as its proper minimum az is at least one. Its proper aw,zw minima sum to at least one by concatenation and loop erasure. By the three-contact equality lemma in geodesic_poles.md each z approach to the chain of proper aw routes has minimum \(Q/2\) and maximum Q, to vanishing errors. A simple a,z,w route exists by a fan, and if its az leg lies in a component not seeing w, that leg can be replaced by a maximum at least two, followed by any independent proper zw route giving \(2+Q\ge1+3Q/2\). Otherwise the two z approaches used on this traversal can both be extended to maxima. In different mixed components this is immediate, and in the same one their attachments on the aw chain are distinct and their interiors private, as in that lemma. The az part initially costs at least one even if its z approach is shortened to minimum. The other z approach can be taken at maximum Q. This proves the bound for M, and reflection gives the other.
2. If \(B+P=2+o(1)\), then \(P=o(1), B=2+o(1)\). Indeed use any mixed component C and the proof of the first inequality in three_port_sums.md. For an arbitrary z approach of minimum q to a vertex v on the chain of proper aw routes, take such a route through v with prefix length k. We have \(k+q\ge1\), \(B\ge k+2q-o(1)\) and P at least k plus the remaining segment to w. Thus \(q\le B-1+o(1)\) and that remaining segment is negligible. A zw route costs at most \(1-P+o(1)\), so all aw routes cost at least \(P-o(1)\). If P stays positive, use the rigid channel with one protected terminal from geodesic_poles.md inside C on aw, with z protected. The proper az minimum is at least one. It gives \(Q\ge P+2-o(1)\), contrary to \(Q\le P+B=2+o(1)\). By reflection \(B+Q=2+o(1)\) forces \(Q=o(1)\).
3. Suppose \(B=1+o(1)\). If P,Q stay bounded in scaled units, apply that same rigid-channel result to az in a mixed component, now protecting w. Writing \(X=g_a-g_w,\ Y=g_z-g_w\), this gives
\[
                 P\ge1+2|Y|-o(1),\qquad Q\ge1+2|X|-o(1).
\]
If one of P,Q diverges then both do, and the cruder physical estimates above give \(2|Y|\le Q+O(1)\) and \(2|X|\le Q+O(1)\).

## Uniform control of transfer error

Use actual prefix families, omitting any optional rungs in the step. Translate all incoming and outgoing maxima so \(\min F=0\), write \(t=\max U,\ x=F_a,\ f=F_w,\ u=U_a,\ s=U_w\). Set \(j=\min F'\), \(l=\max U'-t\). The following are the ordinary extension rules. For unrestricted maxima only the lower bounds displayed are needed except at w.
\[
 F'_z=x+B,\quad F'_w=\max(s,x+P),\quad
 U'_w=\max(s,x+M),\quad U'_z\ge\max(u+B,s+Q,f+N).
\]
For the formula at w a route beginning in the prefix cannot leave the interval back into the prefix en route to w. Such a return would repeat a or hit w prematurely. The same separation gives the clean formulas.
In particular
\[
        j\ge x+\min(B,P),\qquad l\ge\min(B,Q),\qquad
        j+l=2D+E,\quad 0\le x\le E.
\]
The minimum sum uses the three-port inequalities, including \(2B\ge2D\). Both j and l are nonnegative. Also \(B=O(D+E)\). If \(u=t\) then \(B\le l\). If \(s=t\), either \(j=x+B\) or \(t\le j\), and in the latter case \(B\le t+l\).

We first check the crude lower bound on the change of V. Write \(K=D+E+b_0\). In all cases \(T'_w\le M-P\le2B\), and \(\gamma'\ge\gamma-j\). If \(u=t\) then \(T'_z\le T_a+O(K)\) and \(|Y-X|\le K\), so \(J'\ge J-O(K)\). If \(s=t\), then \(Q\le l,\ P\le Q+B\) and \(|X|+|Y|=O(K)\). We have \(J\le-\gamma+O(K)\) from \(T_a=\gamma-x\), while \(J'\ge-t-O(K)\), \(\gamma'\ge t-j\). This proves the crude estimate even if t is arbitrarily large.

## Proof of the linear gain

It now suffices by contradiction to work in a sequence with \(D\to\infty\), \(E+b_0=o(D)\). Return to units of D throughout this section, allowing t and the individual data to be unbounded. Errors below tend to zero in these units. We have \(x=o(1),j=\min(B,P)+o(1),l=\min(B,Q)+o(1),j+l=2+o(1),Y=X+1+o(1)\).

* If \(P+Q=2+o(1)\) and \(s=t\), then \(Q\le l\), hence \(l=Q+o(1),j=P+o(1)\). When \(j=B+o(1)\) we have \(B+Q=2+o(1)\), covered separately below. Otherwise \(j<B\) with a fixed positive margin after subselection, and \(s=t\le j\) by the clean minimum at w. Then \(M,N\le t+l+o(1)\le2+o(1)\), contrary to fact 1. If \(u=t\), \(B\le l\) gives \(B+P=2+o(1)\). This reduces to the next case.
* Suppose \(B+P=2+o(1)\). Fact 2 and the triangle upper bounds give \(B=Q=2+o(1),P=o(1)\). The two \(g\) differences are \(X=o(1),Y=1+o(1)\). By fact 1 and \(M\le B+Q\), \(M=4+o(1)\). Thus \(j=o(1),l=2+o(1), s=o(1), u=t\ge2-o(1)\). The two outgoing discrepancies \(T'_z,T'_w\) are \(t+o(1),4+o(1)\), respectively. Indeed \(U'_z\ge u+B\), and the w values use the exact formula. Consequently
\[
  J=-t+o(1),\quad
  J'-J\ge\min(6/5,t-4-6/5)-o(1),\qquad
  \gamma'-\gamma=4+o(1).
\]
This gives a strictly positive gain.
* Suppose \(B+Q=2+o(1)\). Then \(Q=o(1),B=P=2+o(1),N=4+o(1)\), \(X=-1+o(1),Y=o(1)\), \(j=2+o(1),l=o(1)\). Hence \(s=t,\ u=\gamma\le t-2+o(1),\ t\ge4-o(1)\). Here \(T'_w=o(1), T'_z=t-2+o(1)\). We obtain
\[
 J\le-\gamma-\tfrac65\min(1,3\gamma/4)+o(1),\quad
 J'=2-t+o(1),\quad
 \gamma'-\gamma=t-2-\gamma+o(1).
\]
The combined gain is at least \((t-2-\gamma)/10+(6/5)\min(1,3\gamma/4)-o(1)\), uniformly positive since \(t\ge4-o(1)\).
* In the only remaining case \(B=1+o(1)\), \(j=l=1+o(1)\). We may assume P,Q both exceed one by a fixed amount by fact 2. Thus \(u=t,\ s=\gamma,\ T_a=t+o(1),\ T'_z=t+o(1)\). Write \(V_w=T'_w\in[0,2+o(1)]\). Since \(U'_z=t+1+o(1)\) and \(U'_w=F'_w+V_w\),
\[
 t\ge \gamma+Q-1-o(1),\quad
 t\ge V_w+P-1-o(1),\qquad
 \gamma'-\gamma\ge V_w-1-o(1).
\]
If P,Q are bounded, \(t\ge 2|X|-o(1)\) and \(t\ge V_w+2|Y|-o(1)\) by fact 3. Thus the z candidate in J' exceeds the a candidate in J by \(6/5-o(1)\). The w candidate exceeds the old a candidate by at least
\[
 t-\tfrac65 X-V_w-\tfrac65|Y|
 \ \ge\ \tfrac65-\tfrac25 |Y|-o(1),
\]
and also by at least
\[
 t-\tfrac65 X-V_w-\tfrac9{10}V_w
 \ \ge\ \tfrac65+\tfrac45 |Y|-\tfrac9{10}V_w-o(1).
\]
The latter alone suffices after adding \((11/10)(V_w-1)\). If P,Q are unbounded, the two clips for the moving sites are again inactive, since \(t\ge Q-1-o(1)\) and \(2|X|,2|Y|\le Q+O(1)\). The w candidate stays bounded, whereas the a and z candidates tend to minus infinity. Again the gain is at least \(1/10-o(1)\).

Passing to a subsequence where each minimum uses a fixed argument yields precisely these possibilities. This proves (A).

## Private rails

For a gap with one or both rails moving, let \(d_i,B_i\) denote their actual minimum and maximum on each moved rail. Put \(b_i=d_i-(g'_i-g_i)\ge0\), and use the raw error
\[
              e=S'-S-\sum B_i .
\]
For a single move \(a\to z\) the exact unrestricted updates are \(U'_z=U_a+B,\ U'_w=U_w\); the clean updates are \(F'_z=F_a+B,\ F'_w=U_w\). With both rails moving all unrestricted prefixes extend cleanly, giving \(F'_i=U'_i=U_i+B_i\). Thus \(e\ge0\). Indeed the outgoing U sum increases by \(\sum B_i\), and \(S=\sum U-\gamma\), so \(e=\gamma-\gamma'\). Nonnegativity also follows by taking maxima and minima directly: if the moving U was larger then min F cannot decrease, and if the stationary U was larger the smaller clean output is at least the smaller of that stationary U and \(F_a+B\). In this latter case if the stationary U is smaller than \(F_a+B\), use the new maximum \(U_a+B\) and the stationary clean extension.

With both rails moving \(J'=0\). With a single move the only surviving discrepancy is exactly \(T_a\), and \(Y-X=d_a-b_a\). Monotonicity of H gives
\[
                  V'-V\ge-\tfrac65\sum b_i-\tfrac{11}{10}e .
\]
In particular the correction has **no cost proportional to a rail length**. This feature is needed to induct with the same multiplicative coefficient on private pieces. In a continuous comparison one may ignore optional rungs. To charge actual constants at individual bare moves requires additional bookkeeping.

# Integer amortization including rungs

Apply the comparison to a chain between two pairs under the degree and interval hypotheses of core_budget.md and \(|H|<N\). Use integer 1-Lipschitz coordinates g. The F,U data may be lower bounds carried by actual witnesses of at least these lengths, with \(F_i\le U_i\). Use just the indicated extensions. Thus the maxima formulas above may be used as **updates**, including the indicated lower bound as the update for the unrestricted active value at z.

Use \(S_I=S+\mathbf1_{\theta=0}\), where \(\theta=\max U-\max F\), before a listed step, and \(S_O=S-\mathbf1_{\gamma=0}\) afterwards. Write \(\mathcal E\) for the nonnegative integer increase after subtracting the following costs.

* On a listed step subtract \(2A\) at a disjoint step, \(2D\) at an active step and zero at a rung. Use I to O. On disjoint steps the strict result of geodesic_poles.md gives \(\mathcal E\ge cA\), including bounded sizes, with its own hypotheses.
* From O to I across a gap, subtract \(\sum(B_i+1)\) for the moving rails. Nonnegativity is paid_rails.md. If e is the raw error in the private-rail calculation above and n rails move, including n=0, then
\[
             \mathcal E=e+\mathbf1_{\gamma=0}+\mathbf1_{\theta'=0}-n.
\]
* In either direction take \(b_0\) to be the shortest movement cost (A,D,0 or \(\sum d_i\), respectively) minus the increase of \(\sum g_i\). It is nonnegative by the matching, moving or stationary comparison.

Let R count moving **nonbare** rails in the gaps. Let L sum A on disjoint steps, D on active steps, and the number of bare moving rails in gaps. Then with the rung updates below and absolute \(c,C>0\),
\[
 V_{\rm end}-V_{\rm start}\ge c L-C(1+R+\sum(\mathcal E+b_0)).       \tag{B}
\]
No cost proportional to the length of a nonbare moving rail is charged.

## Rungs and loose transitions

Write r for the longest rung, 1 or at least 14, so \(r\ge2|g_1-g_2|-1\). If \(\theta\ge3r/4\) retain F and put
\[
       U'_i=\max(U_i,\min F+\min(r,8)).
\]
This is legitimate by crossing from the opposite clean prefix. The maximum U is unchanged, \(\gamma'\ge\min(r,8)\) and \(\mathcal E=0\). The loss of V is bounded. Otherwise use the full update \(U'_i=\max(U_i,F_j+r)\) with F unchanged, so \(\mathcal E=r-\theta-\mathbf1_{\theta=0}\). This is positive and \(\Omega(r)\) except at a unit rung with \(\theta=0\). In all cases of full update \(V'-V\ge-O(r)\). Indeed gamma increases by the sum of both U increases minus the maximum U increase, the latter at most r. Since \(|g_1-g_2|\le r\), the drop of J is at most the larger individual increase plus \(O(r)\). Also \(\gamma'\ge1\).

At a disjoint step both incoming and outgoing spreads \(\max U-\min F\) are \(O(A+\mathcal E)\), so the loss of V is of this order. A longest incoming unrestricted family extends cleanly to each output by a proper route, hence \(\min F'\ge\max U\).

At an active step \(E\le\mathcal E+2\) and \(\mathcal E=0\) implies \(E=0\). Indeed with \(\theta=0\), strict_active.md gains at least two after the I adjustment. Otherwise \(\sum U'\ge S+2D+2\), so equality in the adjusted comparison requires equality in S. With \(\mathcal E+b_0>0\) use (A) or the crude bounded-D estimate.

Thus (B) holds transition by transition if \(\mathcal E+b_0>0\) or if there is a nonbare moving rail. For gaps use \(e\le\mathcal E+2\) and the private-rail estimate. On deleting these transitions there remain at most \(1+R+\sum(\mathcal E+b_0)\) strings of zero-error transitions with only bare movers in gaps. We need the bound there up to one additive constant per string.

## Exact active equality

At a zero-error active step
\[
                  B=D,\qquad P,Q>D,\qquad M,N\ge D+15.       \tag{C}
\]
Equality requires \(\min(B,P)+\min(B,Q)=2D\). If \(B+P=2D\), take any mixed component and any z approach to the aw chain. The proof of the first inequality in three_port_sums.md forces the approach maximum \(2q-1\) and an edge to w at its attachment. Since nonbare pieces have positive surplus, the approach is bare. Hence every z neighbor in every mixed component sees w by an edge, so there is at most one such neighbor by square exclusion. We have \(B=P=D\) by the same proof. As \(D=1\) is impossible, 2-connectivity of the moving block supplies a separate component missing w with az maximum at least \(2D+1\), a contradiction. Reflect for \(B+Q=2D\).

For \(P+Q=2D\) the same contact conclusion holds. In the last inequality of three_port_sums.md the initial mixed region would gain two, the remaining cases force the final approach to be bare and equality of the chosen continuation forces the edge to w. Again there is at most one z neighbor among mixed components and \(D=1\) is excluded. The separate pure component has an az maximum at least \(2D+1\). Appending a zw path from a mixed component gives \(M>2D\). But \(B>\max(P,Q)\) forces \(s=t\) and \(j=P\) realized at w by the transfer formulas, hence \(t\le P\) and \(M\le t+Q\le2D\).

Finally if all links from the moving block to w were bare, all internal bivalents of the block would see w. This contradicts the rigid case of apex_width_one.md. Take a link of length at least 14 and use either order through the two moving ends before it by two-connectivity. This proves (C). In the above normalization we have \(x=0,\ u=t>s=\gamma,\ j=l=D\). The output at z is the unique minimum F and a maximum U. The discrepancy between these values is still t. The other clean value exceeds the minimum by at least one, and the new \(\gamma\ge15\).

## Structure of a zero-error string

After an exact active follow its moving rail, with the opposite site remaining stationary. In the required state, translated to minimum F zero, the data are
\[
       F_a=0,\ U_a=t,\ F_w=f\ge1,\ U_w=s=\gamma .
\]
At a bare gap with \(s\ge2\), only a single move of a is possible at zero error. Both moving give \(e=s,\theta'=0\), hence positive slack. Moving w gives \(e=\max(t,s+1)+\min(t,f+1)-t-1\). For \(s<t\) this is at least one and \(\theta'=0\), giving positive slack. For \(s=t\) it is at least two. Moving a keeps the same t, with \(f'=s'=s-1\) by translating again. The new \(\theta\ge1\). At a zero-error rung with \(\theta>0\), the partial update applies, t is fixed, and s never decreases. At any next exact active the same rail must move since it realizes the minimum F, so the description renews. Empty transitions cause no change.

There are at most three such nonempty bare gaps between successive steps which are active or nonbare rungs. Indeed three consecutive unit rungs separated by single bare moves give two triangles sharing the middle rung and hence a square. A gap between successive rungs is nonempty since there is just one rung per pair. Thus \(s\ge2\) holds inductively, from 15 at each active and at least 8 at a nonbare rung. This proves that t and the stationary site are constant throughout this part.

For a string starting elsewhere, before its first active or nonbare rung there are boundedly many transitions. Indeed between unit rungs both rails moving would give a square, and two such successive single-move gaps again give two triangles. At the first nonbare rung \(\gamma'\ge8\). The next bare gap cannot move both rails. If its mover has maximum U it must have minimum F by \(e\le1\), and the output is of the displayed form with \(s'\ge7\). If the stationary site has strictly larger U, then \(\theta'=0\), and zero error requires the mover to have minimum F. Here the U difference is integral. A further zero-error step must be a unit rung with full update, or the string ends. After that rung, translating by the new minimum F, the mover has clean value zero and maximum U, while the other site has \(f=s\ge7\). If an active is the first such step, use its input to begin the persistent part. All the bounded initial or final moves before reaching this part cost only \(O(1)\) in V and in L.

Here the exact active output indeed has \(\theta'>0\), as required to rule out the exceptional full unit-rung update in the persistent part. The moving block minus a,z is disconnected. Otherwise two disjoint internal az routes could be cross-linked: switching separately between them produces two az routes with larger length sum. Thus a proper zw route of price Q can follow an az route of length D in a different component, so \(M\ge D+Q\). Moreover \(P<D+Q\). To check strictness, approach any proper aw path via its component from z to a first internal hit. The approach has positive length and adding the two separate continuations costs at most D and Q respectively, giving \(P+2\le D+Q\). This proves the strict claim.

## Paying a persistent string

Use X for the moving site's g-coordinate minus that of the stationary site. Each movement cost (one or D) adds exactly that much to X. Call the total L on this persistent part. At every transition the U and F at the moving site rise by its movement cost and \(\gamma\) decreases by at most that cost. At an active output we have the stronger
\[
                \gamma'\ge\gamma-D+T'_w.
\]
At a nonbare rung the partial rule implies \(|X|\le2t/3+1\), since \(r\ge2|X|-1\) and \(t\ge\theta\ge3r/4\).

At an exact active the precise uniform estimates needed are
\[
 \begin{split}
  |X_{\rm in}|,\ |X_{\rm out}|&\le3t/4+C,\\
  t &\ge T'_w+\tfrac65|X_{\rm out}|-\eta D-C_\eta
 \end{split}                                                   \tag{D}
\]
for any fixed \(\eta>0\). For bounded D these follow from \(M\ge2|X_{\rm in}|-O(1)\), \(N\ge2|X_{\rm out}|-O(1)\), \(M,N\le t+D\) and \(T'_w\le2D\). If D tends to infinity with P,Q bounded relative to D, use fact 3 for exact \(B=D\), in original units. It gives \(t\ge2|X_{\rm in}|-o(D)\) and \(t\ge T'_w+2|X_{\rm out}|-o(D)\). In this regime \(t\ge cD\), since otherwise \(P\le t+D\) and fact 2 excludes \(B+P=2D+o(D)\). If P,Q are unbounded relative to D, t is too. The crude bounds used for bounded D then have errors \(O(D+1)=o(t)\), absorbed by the spare coefficients in (D). This proves (D) by taking subsequences.

The first and last X thus fit the clip of half-width \(3t/4\) up to an additive constant. Between the nearest active or nonbare rung and the relevant endpoint there are only boundedly many bare steps. A string with neither step has bounded length and the individual lower bounds suffice. At the end \(T_w\) is zero after a bare move, and at most 8 after a partial rung if it was zero before. If the string ends immediately after an active with possibly one partial rung, \(T_w\) is at most its value at that active output plus 8. In this latter case use (D) at that last active. The stationary candidate for J at the end is at least the moving candidate minus
\[
                 .9T_w+\eta L+O_\eta(1).
\]
Indeed it is at least \(-1.9T_w\) whereas the moving candidate is at most \(-t+1.2|X|\). The additional term of the gamma estimate at the last active includes the final stationary discrepancy up to an additive eight. Therefore with \(\eta=1/20\)
\[
 \begin{aligned}
 J_{\rm end}-J_{\rm start}&\ge 1.2L-.9T_w-.05L-O(1),\\
 \gamma_{\rm end}-\gamma_{\rm start}&\ge -L+T_w-O(1).
 \end{aligned}
\]
This gives \(V_{\rm end}-V_{\rm start}\ge .05L-O(1)\). This proves (B), including the bounded transitions discarded before the persistent part.

# Consequence for a proposed multiplicative induction

Here is a reduction to paired, divergent pieces. It does not assume the individual near-critical graphs were first reduced by the additive-margin proof.

Fix \(c=2.95\). If the desired multiplicative conclusion fails, take \(\delta\downarrow0\), put \(\mu=2+\delta\), and for each parameter minimize order and then size of a violation
\[
 b<\mu d+c
\]
among ordinary terminal graphs below N. The three-edge theorem implies \(d\to\infty\). Both terminals are bivalent since otherwise N applies to the whole graph. As usual the graph is 2-connected. A hanging component gives a one-defect graph after keeping its joint and deleting the joint again if a leaf. With \(k\ge2\) nonbridge blocks the longest length minus \(\mu\) times the distance is at least \(kc-(k-1)(1+\delta)>c\). On any proper private piece of minimum m and maximum B use the adjusted surplus
\[
                    s_i=B-\mu m+1 .
\]
It is \(-\delta\) for a bare edge. On any nonbare private piece with the usual two-contact completion and ordinary interior, the block count gives
\[
 s_i\ge kc-(k+1)(1+\delta)+1
       \ge c-1-2\delta+(k-1)(c-1-\delta),
\]
where k counts the nonbridge blocks. This also applies if the piece contains one old terminal as its pole.

Assume the connected terminal deletion and the disjoint-mark 2-connected core case, and take its separator chain exactly as in core_budget.md. Each extreme has two marks by the terminal degrees. The calculation applies also with just one listed step. Set \(g_i\) to actual distance from s. Start with \(F_i=U_i=B_i\) on the two arms from s. Let \(\Lambda\) sum the nonnegative movement errors \(b_0\) of (B), and include \(m_i-g_i\) on initial arms and \(m_i+g_i-d\) on final arms. Telescoping the g-sums gives
\[
 2d+\Lambda=\sum m_i+\sum(A+D),
\]
where i includes all four end arms and all individual moving rails across gaps. At the end both unrestricted families can be extended separately by the corresponding last arm. Thus with \(\gamma_f\) the final discrepancy,
\[
 2b\ge S_{O,\mathrm{end}}+\max(1,\gamma_f)+\sum_{\rm final}B_i .
\]
The initial input is \(\sum_{\rm initial}B_i+1\). Telescoping the adjusted step budgets gives
\[
 2(b-\mu d)\ \ge\
 \sum_i s_i -2+\sum\mathcal E+\max(0,\gamma_f-1)+\mu\Lambda
                    -\delta\sum(A+D).                              \tag{1}
\]
The initial V is zero, and the final V at most \(1.1\gamma_f\). Thus (B), writing M for the number of nonbare pieces among i, gives
\[
             L=O(1+M+\sum\mathcal E+\Lambda+\gamma_f).
\]
Substitute this into (1), noting that the number of bare end arms is at most four, and L already counts the bare movers. It follows that every term on the right in the bound on L is bounded. So are L and all the adjusted surpluses of nonbare pieces. Moreover \(M\le4\) for large indices since \(5(c-1)-2>2c\).

The whole number of listed steps is bounded. Indeed the number of gap moves and the number of active and disjoint steps are bounded, and two successive rungs require an intervening move. All the intermediate \(\gamma\)'s are bounded too, working backwards from the end. Rungs cannot decrease \(\gamma\), the drop at gaps is at most \(\mathcal E+2\), at an active step at most \(j\le2D+\mathcal E+2\), and the incoming spread at a disjoint step is \(O(A+\mathcal E)\). At each active step \(B=O(1)\), and \(\min(P,Q)\le j+\gamma'\) by \(U'_w\ge x+M,\ U'_z\ge s+Q\) in the displayed normalization. Hence \(P,Q,M,N\) are bounded. At a disjoint step each proper maximum is bounded too, by extending the corresponding clean prefix to an unrestricted output, since the increase of S is bounded and neither of its two terms decreases.

Now all intermediate \(\theta\)'s are bounded, starting at zero and working forward. At an active step \(\max F\) cannot decrease, and the increase of \(\max U\) is bounded. At a rung the latter increase is at most \(\mathcal E+1\) and F is fixed. A disjoint step has bounded outgoing spread. At a single move the stationary discrepancy \(U_i-F_i\) becomes zero, and the moving one stays fixed, at most \(\theta+\gamma\). Indeed for either i the two discrepancies sum to \(\theta+\gamma\). Both moving reset both discrepancies. This proves the bound. Thus the actual r of every rung is bounded by the full or partial threshold and its error.

Consequently **the two g-values at every listed interface differ by \(O(1)\)**. At a rung use its physical length, at an active step P or Q, and at a disjoint one the proper crossing lengths via a common opposite port. By bounded \(\Lambda\) each of the two arms at either end has minimum within \(O(1)\) of the other. In a gap the two minima likewise differ by \(O(1)\), counting no move as zero. After subselection all divergent terms \(m_i\) therefore form **one or two paired groups**, each group being the two end arms on one side or the two simultaneous moving rails in a gap. In particular a serial accumulation of unboundedly many bare moves or bounded private pieces between these pairs cannot account for an asymptotically minimal violation. Each divergent piece itself has \(B=\mu m+O(1)\) and a bounded number of nonbridge blocks. All other pieces have bounded maxima.

If there are four divergent terms, \(\Lambda=\sum\mathcal E=0,\ \gamma_f\le1\), since \(2c+2-4(c-1)=.1<1\). Each nonbare piece is then one block with two compulsory leaves. There can be no disjoint interval. These conclusions are only for the stated branch of the induction. The argument still needs a way to rule out the paired groups themselves and to treat the other core cases.

# Removing the width bound in the binary obstruction at bounded additive error

The following is an extension of binary_poles.md. The hypotheses are expressed for a sequence, and *do not require a common bound for the widths*. The applications would require a recurring binary decomposition, so this does not settle serial mixtures or arbitrary sublinear error.

Suppose full poles (using that file's terminology) have distances tending to infinity and \(b\le2d+C\) for an absolute constant C. Suppose at every fixed depth they admit the indicated binary splits, consistently from the root, where **each fixed node has bounded split width along the sequence**, possibly growing arbitrarily rapidly with the depth. Then this is impossible. We use (B) at coefficient 2, its disjoint-step input, and the physical comparisons below N. In an unbounded sequence of actual graphs below N we have \(N=\infty\), so fixed-size order savings for auxiliary gadgets are automatic.

## The low-cost side lemma

Let S be a side of a split with side terminal s and two distinct contacts x,y off s. First assume \(S+xy\) is 2-connected. In S these three specified sites have degree at least two, s exactly two, and the others at least three. Write \(P_i,d_i\) for its maximum and minimum s-to-i prices and \(w_i=P_i-2d_i\ge0\) for \(i=x,y\) by spare_detour.md. Write h for the longest x,y price. The following are uniform assertions under \(w_x,w_y\le2\).

* If \(w_y\le1\), then \(h-P_x=O(1)\) as an upper bound.
* If \(h-\max(P_x,P_y)\) tends to infinity, then eventually both charges are 2. Moreover S has a central part either s alone or a triangle s,u,v. From s,s or respectively u,v run two separate links out to x,y. Each is a full pole with a single edge to its near end at the central part. At its far end either x,y are the respective far terminals and have **no** edge xy between them, or each link has an additional final edge to its own x or y and these sockets have the edge xy. There is no other material. In both cases the full poles have diverging distance after subselection.

Here and below asymptotic classifications may be read along any contrary sequence after subselection.

If \(S-s\) is disconnected, the two parts each contain a contact by the completed connectivity and are joined to s by one edge each. Stripping that edge leaves an ordinary full pole (both specified terminal degrees must be two by N), giving \(w_i\ge2\), with equality only at ordinary margin three. This is the stated singleton case. We record another elementary fact. If S has a cut v separating a y part away from s and x, then \(w_y\ge2\). The v-to-y part is ordinary after stripping at most one leaf at v, hence has margin at least 2 or 3 according as v is or is not a leaf there. The s-to-v remainder has x as the only extra possible bivalent, giving margin at least zero by spare_detour.md, or at least minus one if v is a leaf in the remainder. In that case strip it first. Its neighbor cannot be s by connectivity after removing s, and cannot be x since removing that leaf and then x if necessary gives a one-defect graph. Both sides cannot have a v leaf. A component after removing v missing both x,y would violate completed connectivity. This proves the fact, in particular for a nonbare private y arm in the following pruning.

Assume now \(S-s\) connected. Add a formal terminal t joined just to x,y. The augmented graph is 2-connected, with connected deletion of s,t. Weight each terminal edge \(ti\) by \(\lambda_i=\max(d_x,d_y)-d_i\), adding this amount to shortest prices and twice this amount to longest prices. Thus the new weighted minimum d and maximum b have
\[
                       b-2d=\max w_i-1\le1.
\]
Apply the core-and-arms pruning of core_detour.md. Both sides have exactly two marks. The two private t arms each contain exactly one terminal edge. Their weighted minima and maxima have the ordinary surplus, and all private estimates on a nonbare one hold by regarding the artificial terminal as a leaf. No cycle exclusion involving t is assumed. The core graph K is physical, each component after one deletion meets both surviving sides, and every K vertex outside the marks is full.

Write \(a_i,\sigma_i\) for the minimum and surplus on the s side, \(b_j,\tau_j\) for those on the t side, including the weights. Each core i,j path of length l obeys
\[
        z_{ij}\le l\le 2z_{ij}+3-\sigma_i-\tau_j,\qquad
                      z_{ij}=d-a_i-b_j .                   \tag{2}
\]
Every nonbare arm has surplus at least two. For a right mark j let \(D_j\) denote the longest *physical* part of its t arm after deleting t and the terminal edge, so \(D_j=0\) for a bare arm. As above, \(w_y\le1\) implies \(D_y=0\), using the socket as subscript.

### Common marks

For two common marks summing (2) over the crossed choices and using the two direct lower bounds gives \(2l\le6-\sum(\sigma_i+\tau_i)\) for each path between the two marks. Thus K is just an edge by the private bound with all interior sites full, applied to any component off the pair. Such a component sees both sites by the one-deletion property and gives a nonbare completed piece. The two s-arm minima differ by at most one by the direct lower and crossed upper bounds in (2) (an absolute bound suffices). Write \(A_x,A_y\) for their maxima, so
\[
                          h=D_x+D_y+A_x+A_y .
\]
If both s arms diverge, their surpluses are each at least two and the direct tests force the t arms bare. Now \(P_x\ge A_y+1\), \(d_x\le a_x\), and the reverse. Since \(w_i\le2\), the two minima must coincide and both surpluses equal two. Thus both charges are two and we obtain the claimed singleton s with the xy edge. If the s arms stay bounded, then \(h-P_x\le D_y+O(1)\), and unbounded excess over both P's requires two divergent t arms. Then each \(\tau_i\ge2\). The direct comparisons give \(\sigma_i+\tau_i\le3\), so both s arms are bare. The s triangle supplies lengths 1 and 2 to each socket-side mark. Thus \(w_i=\tau_i\), forcing both surpluses two, each t arm a full pole with a leaf at either end. This is the claimed triangle with no edge xy.

For one common mark v, denote the other left and right marks by i,j. Write \(p=z_{iv}, q=z_{vj}, m=z_{ij}\), so \(m=p+q+\epsilon\) with \(\epsilon=-z_{vv}\ge0\). Let P,Q be the longest i,v and j,v prices in K. Both are at least the shortest i,j price plus one, in particular at least two and at least \(m+1\). Indeed K minus v is connected since each component contains i and j. If i,j are in one block, an entry from v at an internal position gives both orders by a two-fan. If there is no such entry then both endpoint entries exist by the one-deletion condition, and we can use the block path between. In a multiblock chain use the two end-block entries of critical_common.md, approaching i avoiding the first junction and then traversing the chain to j, or the reverse. Hence (2) gives \(P+Q\le2m+6\), so the initial legs v to i and v to j in the two ordered paths each cost at most five, since their last legs cost at least m. Thus \(p,q\le5\). Also \(\epsilon\le1\), giving bounded m and bounded i,j prices. The right arm at v must be bare, since otherwise the direct comparison forces \(a_v=1\), giving \(p=a_v-a_i-\epsilon\le0\) and \(P\le1\).

The s arms stay bounded. Indeed p is bounded below by (2), so they could only diverge together. If both are nonbare then \(P\le2p+1,\ Q\le2q+1\) and \(P,Q\ge m+1\) force \(p=q,\epsilon=0,P=Q=m+1\). The ordered paths give edges vi,vj and an i,j path avoiding v of length m. We have \(p=q\le1\) by those edges, while \(m=2p>0\), so the path and the two edges give a square. Thus all the s prices to the two right marks, before their private t arms, are bounded. The price between the right marks, even allowing a visit to s, is also bounded by approaching from s to first hit of such a path and following either direction. Consequently \(h-P_x\le D_y+O(1)\) and likewise after reversal. Both right arms cannot diverge as the one at v is bare. This proves both assertions here.

### Disjoint marks

Here K itself need not be 2-connected. For **two marks on each side**, the interval argument above works directly. The auxiliary graph adding the two ordering terminals is 2-connected since each component after one core deletion meets both surviving sides, and K is connected. Hence the maximal separating pair chain, the two open sides and the omission of components touching only a pair all work as in pair_pockets.md. In disjoint_core.md#the-intervals the completion test for a disjoint interval uses only the auxiliary graph being 2-connected and the maximal chain. The physical interval is connected since disconnected crossing components would permit a mixed pair separator. In overlap_run.md#geometry-of-an-overlap an extra component hanging from the moving block after removal of w sees w by 2-connectivity of the **auxiliary graph**, since no internal vertex is a mark. The same argument certifies all rail and pair-resource completions. An extreme two-mark pair lacking a rung must abut a listed interval. Otherwise deletion of the arriving site of the first private overlap strands the departing site without an opposite mark, contradicting the one-deletion condition. These verifications suffice for (B) and (1), with (1) at \(\delta=0\), independent of any further minimality hypothesis. They also remove the need to assume a 2-connected K in the earlier disjoint-mark induction reduction when there are two marks on each side.

Use distances from s for g, and weighted t arms at the final join. The final distance slack is nonnegative since a shortest approach to a mark and its arm give a walk of at least the terminal distance, even if they overlap, and in fact the interiors of t arms are reached only through their base. Now \(2(b-2d)\le2\) gives
\[
        \sum \sigma_i+\sum\mathcal E+\max(0,\gamma_f-1)
                         +2\Lambda\le4
\]
counting ordinary surpluses on every moving rail and arm. The boundedness proof after (1) applies. In particular the whole listed part apart from nonbare rails has bounded size in *prices*, including all proper and unrestricted crossings and rungs. Divergent s arms occur in pairs and divergent movers likewise, as the argument there uses g at actual interfaces, not the virtual edge weights. If neither diverges then the x,y mark-to-mark price in K is bounded. Indeed a crossing from a left mark to a right mark extends to an actual s-to-socket path. Subtract the maximum on the final physical arm from (2) or from the bound \(P_i\le2d_i+2\), using a bounded s-to-mark route to each right mark by the chain, to bound all such crossings. Approaching any right-to-right path from s to first hit and following either direction bounds that path too, including paths visiting s. It follows that \(h-P_x\) can be unbounded only if the physical y arm diverges, giving \(w_y\ge2\). For h to exceed both P's by an unbounded amount, both physical t arms must diverge.

Thus the only unbounded cases still to check have exactly two nonbare pieces, both divergent, and each of surplus two. All transition errors vanish. In particular there is no disjoint step. The first listed step from s is a unit rung since initially \(\theta=0\). The next listed step, if separated only by bare movers, has \(\theta\le2\) at its input. Indeed after a unit rung the two U's differ by at most one, and the next single move makes the stationary clean value its old U. A double move resets both. Thus that next step must also be a unit rung, by the partial threshold and the bound \(\theta\ge15\) at an exact active step in geodesic_poles.md. Between unit rungs only one bare move is possible by square exclusion, and two consecutive such gaps give two triangles sharing an edge. After a full unit update at the second rung the two U values differ by at most two since before the update they differ by at most two and the new maximum is at most one above the old one (if it increases the opposite value was already at that old maximum). A partial unit update raises both U's to at least the old clean minimum plus one but does not change the larger U. The next single move then gives \(\theta\le3\), still below either threshold. Consequently all-bare motion cannot reach the disjoint opposite extremes. This excludes the two divergent s arms or the two divergent t arms.

For two divergent moving rails, s starts in a physical triangle. No bare gap to a second unit rung is possible, by the square through s even for a single move. Thus the two divergent rails follow immediately. After these two moves F equals U, so the next listed step is a unit rung. There can be at most one further gap, a single bare move followed by a unit rung, by the preceding argument. If that occurs, call the sites after the long moves v,y, with v moving by the edge to x. We have the physical triangle v,x,y. Let the two rail minima be m,n, their maxima \(2m+1,2n+1\). Then
\[
 d_x=\min(m,n)+2,\qquad P_x\ge2\max(m,n)+5 .
\]
Thus \(w_x\le2\) requires \(m=n\), but \(d_y\le n+1,\ P_y\ge2m+5\), impossible. Only the single final rung remains. Then \(d_x\le m+1,\ P_x\ge2n+4\) and conversely, hence \(m=n,\ w_x=w_y=2\). Surplus two forces one ordinary block with both leaves on each rail. This is the claimed triangle with the edge xy. It proves the low-cost side lemma.

### If the side completion has a cut

Retain the chain F of all x,y paths of S. Every component off it has just a single joint and must contain s, by N after keeping the joint and pruning it if a leaf. So if \(S+xy\) is not 2-connected there is just one such branch, with joint v. The two parts are the branch from s to v and F. There is no single-edge F since the socket different from v would have degree one. The graph \(F+xy\) is 2-connected, as its chain has no hanging component. The s-to-v branch contributes at least two to \(w_i\) at either socket by the ordinary bound, allowing a terminal leaf at v. If \(v=x\) or \(v=y\), the nontrivial additional price in F also has charge at least two by the same rule, impossible. Thus v is interior in F. It has degree at least two there, and must be bivalent. Otherwise removing the hanging branch from the **full parent** leaves only its opposite terminal as a possible bivalent, contradicting N. Apply the side lemma already proved to F with v as its side terminal. Both charges there must vanish, since both original charges are at most two. Its first conclusion bounds h above by either of the two v prices plus a constant. Adding back the branch only improves this conclusion. This removes any requirement of 2-connectivity on the parent.

## Applying the lemma to the split tree

Pass to any fixed finite depth first. All distances there tend to infinity and every passage in a child lifts to the root, so the powers in the bounded comparisons below are among just two possible values \(P,2P\). More precisely, at the root the four cap gluing tests of pole_phases.md give two distinct powers since opposite entries in the table cannot coincide. All lie in \([d-O(1),2d+O(1)]\), so \(d=P+O(1)\), and the root maximum is at most \(2P+C_0\) for a fixed \(C_0\). At any depth J the maximum is at most \(2P+C_0-2J\), since each upward lift adds at least two. Distances at fixed depth are at least \(P-O_J(1)\), since any shorter route lifts with bounded overhead. All these powers and lengths refer to actual physical comparisons.

At each side define charges \(w_x,w_y\) as above, with value zero for a trivial route. These are nonnegative also at coincidences by the connected assertion in spare_detour.md, or by stripping a leaf when needed. In particular when \(s=x\ne y\) the nontrivial charge is at least two by stripping s, as its neighbor and y are then ordinary terminals. In this case \(h=P_y\), so the two conclusions of the side lemma also apply. A repeated socket has h zero. The cost at a child i is the sum \(W_i\) of its two connector charges, one per side. A child with additive error \(E_i=b_i-2d_i\) and parent error E satisfies
\[
                              E_i\le E+2-W_i .              \tag{3}
\]
This follows by choosing minimum and maximum connectors on that child separately.

Hence at arbitrarily large depths J there is a node with \(W_1,W_2\le2\). Otherwise from some fixed depth onward one could repeatedly choose a child with charge at least three, reducing E by at least one at each step, impossible by the ordinary margin three and the bound \(E\le C+2J\) at the starting depth. Formally take this argument through depth \(3J+\lceil C\rceil+5\), starting at J. For increasing J choose original graphs large enough that at all these levels every bounded-overhead comparison in use is within \(o(P)\) of \([P,2P]\). This is a diagonal choice, not a uniformity claim on the widths. The additional tests below use at most the sum of the current two widths plus a constant, since they follow subpaths in the same sides. The selected node has \(b\le2P-L\) with \(L\to\infty\).

Use the four cap tests there. Writing \(h_S,h_T\) for the maximum socket-to-socket costs, the test attaching child i to S can reach \(2P\) only if
\[
                     h_S\ge P_i(S)+P_i(T)+L .             \tag{4}
\]
Indeed use the true maximum through i in the original node. Opposite tests have different powers, so exactly two tests are high. They cannot be those on the same child i. Otherwise both sides have \(h-P_i\to\infty\), so the other child has charge at least two on each side by the first conclusion of the lemma, impossible. The two high tests therefore use the same side S. By (4) the second conclusion of the lemma applies there. In particular both charges on T are zero. The first conclusion then implies
\[
                        h_T\le P_i(T)+O(1)
\]
for either child i, including coincidences. For each S link let \(X_i\) be its full pole and \(Y_i\) the corresponding large child of the split. The two \(X_i\) have distances tending to infinity by the classification. Denote the possible lengths between the two link origins in the small central part of S by \(H=\{0\}\) or \(H=\{1,2\}\).

If there is no xy edge in S, each \(X_i,Y_i\) in series with their physical joining edge forms a new full pole. Use opposite tests with the new central part and T. Both are below \(2P\), since the T test exceeds a true parent maximum by at most \(h_T-P_i(T)=O(1)\), and the central test by at most two. Both are above \(P/2\) by the diagonal choice. Thus both give P, impossible.

If the edge xy is present, omit it. Each series route now has two attachment edges at the joint socket, plus one outer attachment at each end, so it costs a price of \(X_i\) plus one of \(Y_i\) plus four. Use one pair, say \(X_2,Y_2\), in a test giving these pole prices plus \(4+r\), with \(r\in[1,4]\) for \(H=\{0\}\), or \(r\in[2,5]\) otherwise. Indeed use a direct join at one end and the seven-site graph with three bivalents of mask 439472 in spare.md at the other, with socket distances three through six. Use one attachment edge and one identification in the first case, two attachment edges in the second. Only the unused socket can be bivalent, and any forced dyadic traverses both poles. This comparison lies strictly between \(P/2\) and \(2P\) by the diagonal lower bound and \(b+5\) upper bound, hence gives P.

Write \(r=l+j\) with \(l\in H,\ 1\le j\le4\). Test \(X_1,Y_1\) with T, using a direct join or an identification at their joint and independently an edge or identification at each of the two T sockets, to realize outside cost \(4-j+h'\) with \(h'\) an actual socket-to-socket length in T. These three independent costs can sum to any value from zero to three. Identifications preserve simplicity since the two pole distances tend to infinity. Even at repeated sockets or a singleton T the restored degrees are sufficient, with at most the old side terminal bivalent. Each forced cycle again uses both poles and gives P since its price is at most \(b+h_T-P_1(T)\). The two witnesses joined in the original graph with all eight physical attachments and costs \(l,h'\) form a simple cycle of length \(2P\). This is the final contradiction.
