# A local obstruction using all the price spreads, down to a unit

2 January 2027 UTC. This strengthens [the simultaneous choice test](serial_pressure.md). It produces an actual obstruction at a **comparable local price** if the initial menu lacks a large interval. Earlier or later powers of the physical order do not occur in the test. There is no limit on the number of simultaneous terms and no lower cutoff on their individual prices.

## 1. The single missing inequality

At an ordinary raw occurrence v of maximum p call a list admissible if its members are proper descendant raws whose passages can all be selected independently, in **one** terminal traversal of v with the remainder fixed. In particular one can take the immediate terms used by any specified opening route, including all members in series. Write
\[
       d_i=\max A_i-\min A_i,\qquad
       R(v)=\max_{\rm admissible}
                  \left(2\sum_i d_i-\max_i d_i\right).
\]
Use zero for the empty list. The \(d_i\) are spreads, not distances or physical orders. If the parent maximum is p, then \(\sum_i\max A_i\le p\) in each test. The terms can be at different depths. No arbitrary pair of distinct descendants is presumed compatible.

On the written inputs below, for each fixed \(0<\epsilon<1\) there are constants \(\delta>0\) and \(p_0<\infty\) with the following property. In a strict ordinary body of true maximum \(P\ge p_0\) with \(E(A)<\epsilon P/2\), some raw occurrence v, possibly the body itself, satisfies
\[
       \boxed{\quad \delta P\le p\le P,\qquad
          E(A_v)<\epsilon p/2,\qquad R(v)<(1+\epsilon)p .\quad}   \tag{1}
\]
Here E is the largest upper endpoint minus twice the lower endpoint of a full price interval. The input on the original body concerns only its own menu. Every admissible list fails at the **same** selected occurrence.

The finite numerical data needed are a unit change in each raw, a common \(0<c\le1/4\) with \(f(A_i)=|A_i|-1\ge c\,d_i\) at all orders, and gaps between consecutive prices of at most \(o(d_i)\) as \(d_i\to\infty\), uniformly on these bodies. Use [ordinary counting](../../astra63/linear_terminal_unbounded.md#1-statement), [unit variation](../../astra63/spare_unit.md) and [maximum-relative gaps](../../astra63/vanishing_gaps.md#theorem), with all their uniform comparison qualifications. To pass from maximum to spread, \(f\gtrsim\max A_i\) at growing maxima, hence \(d_i\gtrsim\max A_i\), and the bounded maxima use the unit change. The additive inputs are [integer series addition](../../astra63/series_density.md#series-addition) and [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). The only further price input, for the E restriction at the selected descendant, is the [proper exterior estimate](serial_pressure.md#3-uniform-physical-application) at the initial P. The numerical alternative in §3 before this extra restriction does not require it.

## 2. A bounded cost even with unbounded arity

In (1) and (3) of [the finite arithmetic argument](serial_pressure.md#1-an-additive-inequality-with-one-width-charge) one may use **one** in place of \(k-1\), also at arbitrarily many terms. After ordering the diameters decreasingly, the equal-diameter correction in the Lev–Smeliansky bound can be needed only when adding the second set. At every later addition the sum of the preceding positive diameters strictly exceeds the diameter being added. The proof with the sum of the two parity classes of neighboring widths is unchanged.

In particular whenever for all selected children \(f_i+Cw_i\ge\alpha d_i\), where w is consecutive width,
\[
          f(A)+(1+2C)w(A)\ge
                 \alpha(2\sum_i d_i-\max_i d_i)-1 .              \tag{2}
\]
No assumption on a cap for gaps or on a large density is made in (2). Both sets in each addition have difference gcd one. A translate inside the parent is enough for the bound.

## 3. Keeping all terms, including small terminal children

Suppose all raw occurrences of price at least \(\delta P\) satisfy \(R(v)\ge(1+\epsilon)p\), choosing \(\delta\) below. At each such occurrence choose an admissible list attaining this value or more. Write \(M=\max d_i\) in its list. Put
\[
 \begin{aligned}
     r&=c\epsilon/1000,\qquad \eta=\epsilon/16,\\
     m&=\min\{j\ge1:c(1+\epsilon/2)^j\ge 1+\epsilon/4\},\\
     \omega&=\min\{\epsilon/(4\cdot 2^m),\ \eta r^m/2\},\\
     l&=\left\lceil\log(1/(2\omega))/\log(1+\epsilon/2)\right\rceil,
             \qquad \delta=r^{m+l+2}.
 \end{aligned}
\]
A reduction to a child of diameter at least rp keeps its maximum at least rp. Thus there is room for \(m+l+1\) such steps from the root, and each tested parent maximum tends uniformly to infinity as P grows. We do not descend at the small terms.

First we show that the root and every required starting occurrence through \(l+1\) large-child steps have \(w(A)\ge\omega p\). At each such starting occurrence explore m more generations by retaining only children of diameter at least rp at each current parent, using its own p.

* If the omitted diameters at **any** tested parent sum to at least \(\eta p\), use the omitted sets together. With maximum diameter below rp and excess cardinality at least c times the summed diameter, the interpolation bound gives width at least \(\eta p-24rp/c-2\ge\eta p/2\) for large p. This interval lifts unchanged to the starting occurrence, using fixed other options at every step. It has width at least \(\eta r^m/2\) times the starting maximum.
* Otherwise at each tested parent the retained list still gives
\[
                  2\sum_{\rm kept}d_i-\max_{\rm kept}d_i
                             \ge (1+\epsilon-2\eta)p.
\]
It is nonempty, in fact it needs at least two terms. Apply (2) upwards from the bottom with \(\alpha_j=c(1+\epsilon/2)^j,\ C_j=2^j-1\). The loss of one fits since \(c(\epsilon/2-2\eta)p\ge1\) at all these parents. We get \(f+C_jw\ge\alpha_j p\) at each positive height j. At height zero only \(f\ge c\,d(A)\) is needed. At height m this gives the asserted width by \(f\le p\).

Now propagate width to the root over the first \(l+1\) levels. If \(M<rp\), apply the first calculation to the **whole** list, with diameter sum at least \((1+\epsilon)p/2\). This gives width at least \((1/2+\epsilon/4)p\). Otherwise choose one child with diameter M. If its width is at least z times its maximum, for \(\omega\le z\le1/2\), the width is at least \(zM\ge\omega rp\). Every other term's gaps are smaller than this for large P, uniformly. Indeed a bounded diameter gives a bounded gap and at unbounded diameter use the uniform gap hypothesis with fixed tolerance \(\omega r/2\), since no diameter exceeds p. Adding these terms individually therefore extends the interval by their **whole diameters**, even at bounded terms. Consequently
\[
            w(A)\ge zM+\sum_{d_i\ {\rm other}}d_i
                        \ge z(2\sum_i d_i-M)
                        \ge z(1+\epsilon)p.
\]
Choose z inductively starting at \(\omega\) and cap it at \(1/2\). The first l levels reach that cap and one more gives \(w(A)\ge (1/2+\epsilon/4)P\) at the root. Thus \(E(A)\ge\epsilon P/2\), impossible.

This proves the existence of a comparable occurrence failing the spread test. If it is proper, its exterior is \(o(P)\) by the input in §1, hence \(o(p)\) at the fixed \(\delta\) used here. Its signed excess must be below the cost of that genuine exterior by simple cycle closure. If it is the root the assumed E restriction applies. This proves (1).

## 4. At the scale of the actual physical circumference

Use the actual order minimum N in the **one-defect** class, with the edge preference and a bivalent preferred next. In the bivalent case take [the strict blocks of the chain](../../astra63/serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) after deleting that site. Let \(P_i,D_i\) be their raw maxima and minima, \(P_*=\sum P_i\), and L the physical circumference of the original graph. On adding back the bivalent the unit cost j outside the blocks is at most their number plus one. Every combination of block choices closes to one simple cycle. A cycle within any one block has length at most \(2P_i\) by two disjoint approaches and the longer arc. Thus
\[
                             P_*\le L\le 2P_*+1.
\]
Use also the [ordinary charged margin](../../astra63/cardinality_prices.md#2-uniform-data-including-at-a-turn)
\(P_i-2D_i\ge2+\gamma P_i\), with fixed \(\gamma>0\), on these strict blocks. Put \(\lambda=\min(\gamma,\epsilon/2)\) and choose \(0<\tau<c\lambda/200\).

For large \(P_*\) there must be a block with \(P_i\ge\tau P_*\) and \(E_i<\epsilon P_i/2\). Otherwise take an interval of that signed excess or better at every large term. There are at most \(1/\tau\) of them. At the small terms take their **whole independent sum**. After translating to minima, its diameter is W with total excess cardinality at least cW. Each individual diameter is at most \(\tau P_*\). The uneven bound gives a full interval of signed excess in the original prices at least
\[
                    \sum_{\rm small}(P_i-2D_i)
                                    -36\tau P_*/c-3 .
\]
Indeed the two endpoints each lose at most \(12\tau P_*/c+1\); when the guaranteed interval is empty use the minimum singleton, and use zero on an empty list. Restoring the large terms and j gives a true cycle interval of excess at least
\[
                  \lambda P_* -36\tau P_*/c -4-1/\tau ,
\]
positive at large \(P_*\). This is impossible. The argument did not pay for individual small terms by a separate negative error apiece.

Apply (1) inside the indicated block. Thus **at every fixed \(\epsilon>0\) below one, every sufficiently large minimum in this branch requires a raw v of price at least a fixed positive fraction of the actual circumference** satisfying both conclusions of (1). The fraction and the threshold can depend on \(\epsilon\) and the indicated local inputs. The graph of order N has one actual bivalent throughout this application. One may use [the treedepth conversion](../transfer.md#1-a-logical-order-bound-before-expanding-any-slot) for divergence of L, or the physical free path lower bound and \(L^2\) as a bound on simple path lengths by cutting at a shortest return.

Consequently the following is a sufficient **uniform lower test for a ceiling**. At one fixed \(\epsilon>0\), force \(R(v)\ge(1+\epsilon)p_v\) on every sufficiently expensive raw with \(E_v<\epsilon p_v/2\) in the genuine chain derivations. It suffices to cover just the range of prices above the fixed fraction of L from this proof. Without the E restriction one can omit the exterior estimate (7) of the preceding argument, since the first numerical contradiction already supplies a failed list test. The no-bivalent case uses the [separate 3-connected cubic comparison](../transfer.md#2-conditional-conversion-at-a-genuine-first-failure). With either branch of N bounded, the ordinary least order is at most \(2N-1\). No order comparison on logical sites replaces these tests. The required lower test has **not** been proved, and the constants above do not evaluate a first-failure cutoff.

## 5. Bare links or a large individual term

At the witness v of (1), take any opening route realizing its maximum p. Write b for the number of bare logical links, \(q_i\) for the maxima of all immediate raw terms on that route and \(D_i'\) for their minima. Put \(M=\max_i(q_i-D_i')\), zero for an empty list. The cost outside these terms is at most \(b+2k\) for k terms, since a nonbare slot with l terms has at most \(l+1\) units. Simultaneously realizing the maxima is legitimate. By (1) and the margin,
\[
  b+M+\epsilon p >\gamma\sum_i q_i
                         \ \ge\ \frac{\gamma}{2}(p-b).
\]
Indeed \(2\sum(q_i-D_i')-p\ge\gamma\sum q_i-b\) and \(q_i\ge2\). For \(\epsilon<\gamma/4\) this forces a linear number of bare links or a macroscopic child on **each** maximizing route. If there is a macroscopic term, the small-spread bill still applies after refining it and any of the other terms independently on the same template. This is an additional constraint, not permission to refine through an incompatible route.

[Controls](spread_obstruction_check.py) and [receipt](spread_obstruction_check.txt) test the one-correction bound, truncation and the full ring payment. The choice of a single compatible list with enough spread is the outstanding step.

## 6. Whole slots at the selected witness

The one-third and one-seventh conclusions can now be imposed on **whole slot prices, with no rank restriction**, at this one selected opening. For clarity fix \(0<\zeta<1/10\) and make the selection with \(\epsilon=\zeta/2\). Keep the full exterior-price inputs of §1. On any fixed number k of nonbare real slots occurring together on one terminal route of v, the sum of the spreads of **all** their raw terms is
\[
                        \sum_f (p_f-\min A_f)
                                  =\sum_f p_f-o(p),
\]
where \(p_f\) counts the true maximum with all joins. Indeed the sum of the raw spreads equals the slot spread exactly, and [the whole-slot minimum bound](../../astra63/signed_global_tradeoff.md#1-result) applies at v's own price p. One may also use the initial P since \(p\ge\delta P\). Every individual raw spread is at most its whole slot maximum. Thus by (1), for all sufficiently large orders at fixed k,
\[
                         2\sum_f p_f-\max_f p_f
                                      < (1+\zeta)p .              \tag{9}
\]
There is no need to add k different errors at the scales of the individual terms inside a slot.

Consequently, if this witness is rigid, at most two real slots have maximum at least \((1+\zeta)p/3\), and if there are two they are incompatible. All slots above \((1+\zeta)p/7\) have a bounded cover by [the marker theorem](marker_four.md#1-statement-and-graph-hypotheses). For the latter, four on one route give \(2\sum p_f-\max p_f\ge(1+\zeta)p\), since each maximum is at least the threshold. This applies directly at equality too. The [pairwise center test](marker_four.md#6-a-separation-of-the-marked-neighbors-at-any-two-centers) now applies to this designation, hence so does [isolation in one residual component](marker_four.md#7-a-single-active-center-per-remaining-region). There is no assumed bound on a whole slot's serial term count here.

The selection permits a parallel witness. There one has only two alternatives and (1) still tests all the serial terms and later refinements on either chosen branch. Neither this case nor a rigid opening with many bare edges is ruled out by (9). Also, this occurrence has been selected at a large **terminal price**, not at a prescribed logical order, an arbitrarily prescribed rigid node or a guaranteed positive fraction of N vertices.
