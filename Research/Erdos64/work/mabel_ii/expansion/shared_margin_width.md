# An effective bounded-excess recurrence given the transport constants

1 January 2027 UTC. This replaces the subsequence and uniqueness steps in [bounded slack](../../astra63/bounded_slack.md) by finite arithmetic. Its physical inputs are the same local inputs as [the uniform slope proof](shared_margin.md), including the original finite chain, saturation and small-turn arguments. Given **any integer** \(a\ge2\) with \(c\ge1/a,\ C\le a\) in [transport (B)](../../astra63/pole_transport.md#integer-amortization-including-rungs), the proof supplies a computable function of a and q bounding the distance and maximum of every full block of excess q. It does not supply a numerical a.

The central point is that errors in dyadic matching need not be set to zero by a limit. Choose a large empty range **after paying for its small terms**. Each subsequent split can reduce the surviving dyadic divisor by a bounded power of two. The initial range is chosen to pay for every step that may be needed, including the climb from negative excess in the phase comparison.

## 1. A finite list of necessary relations

For a block X in the [local class](shared_margin.md#2-the-class-independent-of-n) with items 1–3 only, write \(d,b\) for minimum and maximum terminal prices, \(q=b-2d\ge3\). Set
\[
        R(q)=100(a+1)^2(q+2),\qquad P(q)=10^8R(q)^8 .
\]
The letters R and P here are numerical bounds, and P need not be a power. Use the following data at X.

There is a list of stages, each with two wires. A wire is represented by a nonempty list of **actual full block children**. Write \(d_i,b_i,q_i=b_i-2d_i\) for child data, and
\[
       l=\sum_i d_i,\qquad L=\sum_i b_i,\qquad u=\sum_i(q_i-1)
\]
on one wire. A selection chooses one wire in each stage. We require the following relations.

1. The sum of u over **all** wires is at most \(2q+2\), with each individual \(u\le q+1\). Hence there are at most \(q+1\) children in all and \(q_i\le q+2\). On every selection
   \[
          |d-\sum l|\le P(q),\qquad b\ge2+\sum L                 \tag{3}
   \]
   where the second bound is required only on a nonempty selection. An empty stage list is allowed with \(d\le P(q)\).
2. For **each** stage r, put \(Z_r=\sum l\) over both wires of every other stage. There is a dyadic \(p_r\ge4\) such that
   \[
           |p_r-d|\le P(q)+4 Z_r .
   \]
   With \(e=2p_r-b\), some wire in r satisfies \(b\ge e+2+L\). If \(e>0\), the sum of the two u values at r is at most \(2q\).
3. Suppose there are two stages, both wire weights u coincide within each stage, the total over all four is \(2q+2\), and in each stage one can select a wire with a single child. For such a selection call the two children 1 and 2. There are dyadics \(p_1,p_2\ge4\), possibly different from those in item 2, such that
   \[
     |p_i-d_i|\le P(q),\quad e_i=2p_i-b_i\le4,\qquad
     2(p_1+p_2)-b\le e_1+e_2-5 .                              \tag{4}
   \]

These relations are deliberately one-sided. The arithmetic proof in §§3–6 applies to any finite recursive family with these data at its nodes, using the indicated finite depth. In particular it does not require simultaneous realization of the various auxiliary comparison graphs.

## 2. Physical verification of the relations

Run [the stage decomposition](../../astra63/bounded_slack.md#1-decomposing-into-pairs) at slope two. If \(d\le P(q)\) use the empty list. Otherwise retain a stage whenever **both** entire private transits have minimum at least six. Count a stationary wait as zero. In a retained wire use **all** its nonbridge blocks as children, keeping their actual entrances and exits. The whole wire before trimming has extrema \(m=l+h,\ B=L+h\) where h counts bridges including any terminal leads, and \(h\le1+\#\{i\}\). Its surplus \(B-2m+1\) is at least u. Every nonbare transit has surplus at least two. Sum the surpluses over all transits, retained or otherwise, to get at most \(2q+2\) by the cited stage budget.

**Numerical size checks.** The following generous estimates give the first inequality of (3), with room for the later uses. In the disjoint-mark case use [the end budget (1)](../../astra63/pole_transport.md#consequence-for-a-proposed-multiplicative-induction) at slope two. The sum of the integer errors and short slacks is at most \(2q+2\), the final discrepancy \(\gamma_f\le2q+3\), and at most \(q+1\) nonbare movers and arms occur. Thus (B) bounds the sum of matching A, active D and bare gap movers by R. Indeed the starting potential is zero and the ending potential at most \(1.1\gamma_f\). The number of nonempty gaps is at most \(2R\). There are at most \(4R\) rungs since successive rungs have a nonempty gap or intervening active or disjoint interval. Hence at most \(12R+1\) transitions occur, including empty gaps.

Read the discrepancies backward and forward as [after that budget](../../astra63/pole_transport.md#consequence-for-a-proposed-multiplicative-induction). Going backwards a gap can cost at most \(\mathcal E+2\) in \(\gamma\), an active transition at most \(2D+\mathcal E+2\), a rung zero, and at a disjoint interval the input spread is at most \(2A+\mathcal E+2\) by clean extension. Hence \(\gamma\le100R^2\) throughout. The active proper moving maximum is at most \(2D+\mathcal E+2\). The smaller stationary proper maximum is bounded by the clean increment plus the new \(\gamma\), and the two differ by at most the moving maximum. Thus both are at most \(110R^2\). In a disjoint interval proper crossing maxima are at most \(2A+\mathcal E+2\) by extension from a clean input. Going forward, \(\theta\) increases by at most \(4R\) at an active step or rung, by at most \(\gamma\) at a one-rail gap, and resets to zero at a two-rail gap. A disjoint step has outgoing spread at most \(4R\). Thus \(\theta\le2000R^3\), starting at zero. Even a partly used rung has actual maximum at most \(4\theta/3\) in its partial-update case, and at most \(\theta+\mathcal E+1\) in the other.

Consequently the distance labels at either pair of a listed step differ by at most \(10^4R^3\), using the rung, a stationary contact or two proper crossings to one opposite port. Within any pair the two movement minima, including a possible wait, differ by at most \(3\cdot10^4R^3\) by the label increments and total short slack. There are at most \(2R+2\) nonempty pairs including the arms. Every omitted pair therefore has both minima below \(6+3\cdot10^4R^3\). Use
\[
               2d+\Lambda=\sum m+\sum(A+D)
\]
of the cited calculation. Replacing each retained pair by twice either l costs at most the pair discrepancy plus twice its selected bridge count. Summing gives
\[
                       |d-\sum l|\le10^6R^4.                   \tag{5}
\]
In the common-mark cases only the two arm pairs are used. The direct estimates of [the stage proof](../../astra63/bounded_slack.md#1-decomposing-into-pairs) give the same bound. For one common mark, each initial leg in the two prescribed orders costs at most \(2q+3\) and each opposite \(z_{ij}\ge-q-2\). Thus the two off-diagonal differences are at most \(2q+3\) and the remaining difference at most \(4q+6+(q+2)/2\). For two common marks the two diagonal differences are nonpositive and the off-diagonal ones have that same sum. For disconnected terminal deletion each of the two wire minima is between d and \(d+(q+1)/2\). These give (5) directly.

The second inequality of (3) uses the actual independent routing in the stage proof. A retained gap has two moving rails and separates the two sides. Between successive retained stages the intervening pieces connect all required contacts. At either terminal a leaf edge on a terminal arm, or an approach to the first or last chosen block, costs at least one edge. Thus for each selection one terminal traversal can take all selected maxima and pay the two extra edges. This assertion makes no joint choice of the two wires of any single stage.

**Four comparisons at a retained stage.** The normalization of [the one-pair calculation](../../astra63/bounded_slack.md#3-one-divergent-pair-including-possible-shared-vertices) applies at each retained stage individually. The other stages are retained in its two connected sides. The geometric inputs to the normalization are just the two moving wires with no other attachments, the connected intervening pieces and the two original terminal arms. In particular it requires no estimate on the prices of the other stages. Strip the terminal leaf edges of each of the two wires. The resulting full poles \(Y_i\) have distance at least four and at least five sites each. A shared contact of side degree one is put entirely in its pole and the last side edge serves as the join. A side still has its terminal and both attachments, possibly at repeated sites. In the four one-pole-to-one-side tests, the unused pole omits at least its order minus two private sites, while at most two common sites of the included pieces could have been duplicated before gluing. Hence the comparisons fit within X. The terminal distance excludes new parallel edges. Repeated hosts have at most one identification. The original phase tests apply at this finite threshold.

Write \(H_r\) for the largest of the four connector maxima including joins. By extending the pole and both connectors to a simple path,
\[
        H_r\le \max_i(b-b(Y_i))\le 2\cdot10^6 R^4+2Z_r+q .
\]
The second inequality uses \(b(Y_i)\ge2l_i\) and (5). Each of the four tests has a power price between \(d-2H_r\) and \(b+2H_r\). Opposite tests cannot use the same power since the two passages would close into a physical simple dyadic cycle. For the smallest chosen power \(p_r\), another is therefore at least \(2p_r\). This gives the required bound on \(|p_r-d|\).

With \(c_i(S),c_i(T)\) the nonnegative side charges, the individual estimate (6) there gives \(u_i\le q+1-c_i(S)-c_i(T)\), in particular the individual bound in item 1 above. The strongest test, say at \(Y_i,S\), gives on the other wire j
\[
     b-L_j\ge 2p_r-b+2
\]
by exactly [the high comparison (7)](../../astra63/bounded_slack.md#3-one-divergent-pair-including-possible-shared-vertices), since \(L_j\le b(Y_j)\). If \(2p_r>b\), the sum of the two charges at S is at least two by [the small-turn test](../../astra63/bounded_slack.md#a-finite-turn-test-for-the-small-charges). This proves item 2, even if some of the other stages are extremely expensive.

**Saturation.** In item 3 equality forces every omitted transit to be bare or stationary and every retained wire to use all its bridge allowances. These are precisely the hypotheses of [two-child saturation](../../astra63/bounded_slack.md#2-saturation-at-two-chosen-blocks). The elementary zero-error, triangle and single-edge arguments there compare the charges of **whole wires** and use no divergence. The surviving case has a common minimum m in each pair, common maximum \(M=2m+q_i-2\) there and the unit middle edge. Each stripped wire has distance at least four, and an opposite stripped wire alone supplies room for every single-wire test, including the three fresh sites of a triangle. The [local phase argument](../../astra63/bounded_slack.md#local-phase-bound-in-the-remaining-geometry) takes the next dyadic D above m. Either \(m\le D/2+1\) and use \(p_i=D/2\), or \(M+2\ge2D\) and use \(p_i=D\). The third alternative is excluded by the same shifted witnesses and physical closures. In both cases \(2p_i-M\le2\) and \(|p_i-m|\le1+q_i\). For the selected single block \(m=d_i+2,\ M=b_i+2\). The long crossed route supplies at least \(b_1+b_2+5\), proving (4).

## 3. Every distance has a finite approximation

Set \(k(2)=J(2)=0\). For \(q\ge3\) put
\[
        k(q)=2+(q+1)k(q-1),\qquad
        J(q)=3P(q)+(q+1)J(q-1).
\]
By induction d is within \(J(q)\) of a sum of at most \(k(q)\) dyadics, counting repetitions and permitting the empty sum. An empty stage list or a single stage uses item 1 or 2. With at least two stages, choose the lower weight wire at every stage. Then \(\sum(q_i-1)\le q+1\). If there are two selected children with equality we have exactly the saturation situation, so use (4) and (3). Otherwise each selected \(q_i<q\), since the other selected children cost at least two apiece, and integrality saves one if there are only two. Sum the inductive approximants and apply (3). This proves the assertion. For numerical records this argument uses at most q levels of data.

Fix one such representation at **every** block, including those of charges greater than the initial charge. They need not be chosen compatibly. A partial sum m obtained by dropping terms always obeys
\[
                       e=2m-b\le2J(q) .                       \tag{6}
\]

## 4. Binary carries and exact conservation in one descent

We will keep a positive sum m of terms of the current representation, each divisible by the dyadic T, with \(|d-m|\le B\). The symbols m,T,B in this section refer to this rounding rule only. Write
\[
   L_q=(q+1)k(q+2),\qquad
   E=B+P(q)+(q+1)J(q+2),\qquad T'=T/2^{L_q}.
\]
Require \(T'\ge64(E+1)\).

**Carry observation.** If a sum S of at most \(L_q\) dyadics is within E of m, its terms of size at least \(T'\) sum to **exactly m** and the rest sum to at most E. In fact \(S<m\) is impossible. The residue of S modulo T would lie strictly between \(T-T'\) and T. Its binary digits include the top \(L_q\) ones and a further one. But addition of \(L_q\) powers can produce at most \(L_q\) ones. Thus \(m\le S\le m+E\). Merging equal terms to the binary expansion, no input below \(T'\) can reach T, since that would take more than \(L_q\) successive merges involving it. No input at least \(T'\) can contribute to \(S-m<T'\). This proves the observation.

At every child retain the terms at least \(T'\), calling their sum \(m_i\), which may be zero. For every selection the sum of all the full child representations is within E of m by (3). Thus **every selection** has \(\sum m_i=m\), and each child satisfies \(|d_i-m_i|\le2E\). The stage list is nonempty since \(d\ge T-B>P(q)\). At each stage the two wire sums of the \(m_i\)'s agree by varying just that choice. Call a stage active if that common sum is positive. At least one is active. Below, keep only positive-mass children on selected wires. Their excesses satisfy
\[
                  \sum e_i\ge e+2,\qquad
                  e_i=2m_i-b_i,\quad e=2m-b .                 \tag{7}
\]
Indeed their maxima sum to at most \(b-2\).

With one active stage r, both wires of every other stage together contribute \(Z_r\le4E\). For a selection the sum of the original representations on those stages consists only of discarded terms, at most E, and the errors converting to actual distances total at most E. Apply twice with complementary choices. Hence \(|p_r-m|\le18E\). As m is a positive multiple of T and \(p_r\) a dyadic, \(p_r=m\). On the wire in item 2 we get the stronger
\[
                             \sum e_i\ge 2e+2 .                \tag{8}
\]

For two or more active stages choose the wire of smaller weight \(\sum(q_i-1)\) **on positive-mass children** at each active stage. Their total is at most \(q+1\). With just two chosen children at equality, all four wire weights must coincide within their stages, no inactive stage or zero-mass child is possible, and item 3 applies. Now \(|p_i-m_i|\le P(q)+2E<T'/2\) at both chosen children, so \(p_i=m_i\). In particular \(e\le3\), \(e_i\le4\) and \(\sum e_i\ge e+5\) at this saturation.

## 5. How many steps can be needed

If \(e\le0\), (7) gives a positive-mass child of strictly larger e. In any transition \(q_i\le q+2\). Hence from initial charge \(q_0\) and initial tolerance \(B_0\), after at most \(2B_0+q_0+1\) such steps e is positive, since initially \(e\ge-2B_0-q_0\). This argument is used with enough rounding accuracy for all those steps, as specified in §6.

For \(e>0\) strictly increase \(e/(q-2)\) by the following rules.

* With at least two active stages use the selection just made. At saturation some \(e_i\ge(e+5)/2>e\), and each \(q_i\le q\). Otherwise \(\sum(q_i-2)\le q-2\) by integrality and the count of children. Use (7). In either case q does not increase.
* With one active stage and \(e>2P(q)\), there is at least one other retained stage by item 2 and \(p_r=m\). Indeed without another, \(2p_r-b=2(p_r-d)-q\le2P(q)\). That other stage pays at least four in the total weight. The lower weight wire at r therefore has \(\sum(q_i-1)\le q-1\), so \(\sum(q_i-2)\le q-2\). Again use (7), without increasing q.
* Otherwise with one active stage take the wire in (8). Its positive-mass children have \(\sum(q_i-2)\le q\). For \(q\ge4\) the improvement is strict, and for \(q\ge5\) it is by a factor at least \(2(q-2)/q\ge6/5\). At \(q=3\) the same strict improvement works unless the sum of denominators exceeds two, forcing a single positive-mass child of charge five. Then this wire costs four. Since \(e>0\), item 2 bounds the other wire's weight by two. That wire has just one positive-mass child of charge three and (7) gives the improvement there.

Put
\[
         b_0=q_0+2(2B_0+q_0+1),\qquad
         Q\ge b_0+6 .
\]
Choose Q large enough that
\[
 \frac{(6/5)^{\lfloor(Q-b_0-5)/2\rfloor}}{b_0}
 >\max_{j=Q,Q+1}\frac{2P(j)}{j-2}.                             \tag{9}
\]
Such an integer can be computed since P is polynomial. When positivity begins the ratio is at least \(1/b_0\). On first reaching charge Q or more, it would be Q or \(Q+1\). Since every increase is by at most two and those starting at charges below five reach at most six, at least the indicated number of increases started at charge at least five. Thus the ratio exceeds \(2P(q)/(q-2)\). Thereafter q never increases by the second rule above and monotonicity of \(P(q)/(q-2)\) for \(q\ge3\). The monotonicity follows from \(P(q)\) being a constant times \((q+2)^8\). Consequently always \(q\le Q+1\).

By (6) there are at most \((Q+1)(2J(Q+1)+1)\) possible positive ratio values, counting integer numerators and denominators. Therefore the rules cannot be followed through
\[
              D=2B_0+q_0+2+(Q+1)(2J(Q+1)+1)                 \tag{10}
\]
steps with the stated rounding accuracy.

## 6. Choosing the first dyadic gap

For given \(q_0,B_0\) compute Q,D from (9)–(10). Put
\[
 M=(Q+2)k(Q+3),\qquad \Delta=P(Q+1)+(Q+2)J(Q+3),\qquad
 B_{j+1}=2(B_j+\Delta)\quad (0\le j<D).
\]
With initial divisor at least
\[
               F(q_0,B_0)=64(B_D+\Delta+1)2^{DM},              \tag{11}
\]
every transition in §4 is licensed for D steps. Indeed each loses a divisor factor at most \(2^M\), and the child error is at most \(B_{j+1}\) by the charge bound in §5. The charge bound holds for every partial descent by those same rules. This gives the contradiction whenever such an initial divisor and tolerance are available.

Finally take \(s_0=1\), and for \(i=0,\ldots,k(q_0)\) take
\[
          s_{i+1}=F(q_0,J(q_0)+k(q_0)s_i).
\]
These thresholds increase strictly. If \(d>J(q_0)+k(q_0)s_{k(q_0)+1}\), at least one dyadic term in the initial representation exceeds even the last threshold. One of the \(k(q_0)+1\) disjoint half-open intervals \([s_i,s_{i+1})\) contains no term. Drop the terms below \(s_i\). The retained sum is positive and divisible by its smallest term, a dyadic at least \(s_{i+1}\). The error is at most \(B_0=J(q_0)+k(q_0)s_i\). This is exactly the impossible starting pair of §5–6.

We have proved the computable bounds
\[
 \boxed{\quad d\le U_a(q)=J(q)+k(q)s_{k(q)+1},\qquad
                   b\le2U_a(q)+q .\quad}
\]
No evaluation of these very large integers is required for the proof. An upper bound on a in (B) remains an input to this quantitative form. The finite-test existence proof [in the main note](shared_margin.md) can equally use this argument with any fixed a whose existence follows from transport.

[Finite controls](shared_margin_width_check.py) and [receipt](shared_margin_width_check.txt) include 6,030 carry tests and 33 examples showing why a strict rounding tolerance is necessary, 120,729 positive denominator lists, 805,675 negative-increment rows, and 62,579 accuracy transitions. The computations test the local implications and reduced numerical recurrences. They do not instantiate the final iterated cutoff or certify (B).
