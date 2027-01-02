# A price-width inequality in terms of the actual activated fan

2 January 2027 UTC. We allow a growing denied width k throughout [the clock test](shared_rank_clock.md). The local adjustments used by its waves are still of fixed size. In the preliminary rigid extraction, one count of ordinary lengths avoids a factor k at each restart.

## 1. Inequality

Use the assumptions of [the single internal receiver proof](shared_rank_clock.md#1-statement) with the extra inputs of [ordinary cardinality](../../astra63/linear_terminal_unbounded.md#1-statement), [ordinary unit change](../../astra63/spare_unit.md) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). Use an attained or lower price cap \(D\ge n^a\), \(0<a\le1\), with no initial width condition. Let w be the greatest width of an integer interval in the ordinary menu through D, using zero for an empty menu. Fix a positive integer h independently of w and D.

Write \(F_h\) for the largest number of short arms at one internal receiver as in [the arm conclusion](shared_rank_clock.md#1-statement). They start at different positions on one simple physical path, which can be taken off the receiver. Their supports and the path lie in U. The arms are internally off the path and have disjoint supports away from their final vertex, with h independent unit changes in each. Their support bound is the same \(r_0=n^{o(1)}\) as in the clock test at this h. We have
\[
          \boxed{\quad D\le (1+F_h)(1+w)^{J+4} n^{o(1)},
                                  \qquad J=\lceil 2/a\rceil .\quad}   \tag{1}
\]
In particular \(F_h\) can be replaced by the maximum degree inside U. At a polynomial degree margin \(D^\lambda\), \(0\le\lambda<1\), any fixed width exponent
\[
                         \kappa<\frac{1-\lambda}{J+4}
\]
is permitted. For the [two ending colors](shared_rank_colors.md#1-physical-statement) one can take exponent \(\lceil4/a\rceil+5\) in place of \(J+4\), using the maximum of the two **separate** widths. In both cases the \(n^{o(1)}\) loss is asymptotic, without an evaluated first order.

## 2. The extraction budget

Suppose at a fixed \(0<\kappa<1/(J+4)\) the price list has no interval of width \(k=\lceil D^\kappa\rceil\). Put
\[
 \eta=(J+1)\kappa,\qquad Q=\lfloor D^{1-\eta}\rfloor,
 \qquad L_j=\left\lfloor
             \frac{D}{\ln(2n)(C k)^j}\right\rfloor
                    \quad(0\le j\le J)
\]
with C a sufficiently large absolute constant. The following is a change of scales in [the rigid extraction §§2–5](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece). In particular, we still use its two cheap prices at cost \(R=n^{o(1)}\), initial threshold between \(L_j/4\) and \(L_j\), ordinary physical decomposition, and aligned counting on a long stack of parallel choices.

For \(j=0,\ldots,J-1\) the new requirements are
\[
  \sum_{i=0}^{J}(L_i+s)=o(D),\qquad
          k(Q+2)R=o(L_j),\qquad L_j/k\gg kR .
\]
Indeed the exponent of \(L_j\) at scale D is \(1-j\kappa+o(1)\), whereas \(k Q\) costs exponent \(1-J\kappa+o(1)\). Thus fewer than k visited leaves, fewer than k unary rigid steps and the \(O(kQ)\) price charge off the plain steps are available exactly as in the original proof unless we already kept a rigid occurrence at Q. These tests use the common D cap and all the indicated choices physically extend in the root. No threshold for a private lemma at this growing k is used.

If there is no such occurrence, the selected route has a plain run of length \(l\gtrsim L_j/k\). The [aligned test](radial_affordable_rigid.md#4-a-plain-run-produces-many-separate-children) gives at least \(l/20\) separate opposite branches of maximum at least \(l/128\). Each has minimum at most s, and has a fixed exterior of cost \(o(D)\). We verify that one individual block of each such branch has maximum at least \(c_1 l\) for a fixed \(c_1>0\).

In its block chain there are fewer than k ordinary bodies by the same cheap unit test. Thus the joins and leads together cost at most \(k+1=o(l)\). The ordinary maxima \(p_i\) sum to at least \(l/256\). Each body is of strict order, with a unit and excess cardinality \(\ge c p_i\) for one absolute c, by the cited inputs at both large and bounded orders. Suppose every \(p_i<c_1 l\). Take a sublist with summed maxima \(l/512\le P\le l/256\) by first crossing, taking \(c_1\le1/512\). Translate the selected price sets to minimum zero. Their summed width W and summed excess cardinality K obey \(W\ge K\ge cP\), and the greatest individual width is at most \(c_1 l\). Uneven addition loses at most \(12c_1 l W/K\le12 c_1 l/c\) at each endpoint. For instance \(c_1=c^2/10^6\) with \(c\le1\) leaves interval width \(\gtrsim l\) after rounding. This exceeds k. The branch price with all other bodies at their minima stays at most \(s+P=o(D)\), since \(l\le L_j\). All sums lift by the single serial order and the fixed exterior. This contradiction proves the individual claim.

In each of these opposite branches choose such a block. They are disjoint including their poles by the two leads of each opposite branch. Choose one of smallest order to continue. Increasing C ensures that its maximum exceeds \(L_{j+1}\), and its order drops by a factor at least \(l/20\). Across J transitions the product of the order drops would be at least
\[
               D^{\,J-J(J+1)\kappa/2-o(1)} > n .
\]
Indeed \(J-J(J+1)\kappa/2>J/2\ge1/a\). Hence we have the required rigid occurrence, with a route of length \(m\asymp Q\), exterior price \(o(D)\), and fewer than k marks on every logical terminal route through \(V=\lfloor D/(4R)\rfloor\). These are precisely the data used by the clock calculation.


## 3. Counting at variable k

Use just one interval pair allowance of size m. Put \(l_*=12k+1\) and \(t=\lceil10r_0^2\rceil=n^{o(1)}\). If a maximal disjoint packing of marked P ears through t has fewer than \(k(l_*^2+2)\) members, the whole transversal in [the sparse wave](shared_rank_arms.md#3-a-transversal-otherwise) costs \(O(k^3 t+k)=D^{3\kappa+o(1)}\), including the marker ends and the marked P ends. This is \(o(m)\) since \(1-\eta>3\kappa\). The lifted route uses at most \(kR=o(m)\) additional sites on marked links. The waves at fixed h are unchanged and give \(\gtrsim_h m/r_0\) short arms with the same endpoint and support rules. Thus
\[
                         F_h\ge D^{1-(J+4)\kappa-o(1)} .         \tag{2}
\]

Otherwise [the three-route test](shared_rank_three.md#3-only-the-marked-anchors-need-three-disjoint-repairs) gives the data for [the common clock](shared_rank_clock.md#3-a-common-clock-on-both-linkages) with
\[
     m_2\le R(m+l_*t)\le D^{1-\eta+o(1)},\qquad
     m_3\ge D^{1-2\kappa-o(1)}.
\]
The exponent gap \(\eta-2\kappa>0\) is fixed. Thus the absolute price M of the longest of the three routes satisfies the power margin of the [activated exit step](shared_rank_three.md#1-a-physical-angular-test-allowing-an-arbitrary-short-competitor) against \(m_2,z\) and the sizes of the labels and support. The \(O(m_2 r_0)\) discarded starts are \(o(M/r_0)\). The test of \(4k\) gates still fits, since the additional physical cost is at most \(4kr_0=o(V)\), the supporting graph F has \(O(m+l_*t)=o(V)\) edges, and \(m=o(V)\). Thus each band through \(V/20\) allows at most \(8k\) receivers. The final count gives
\[
              F_h\gtrsim_h \frac{M}{r_0 k(1+M/V)}
                                     \ge D^{1-3\kappa-o(1)}.
\]
This implies (2) too. In particular the original use of \(\eta<1/4\) in choosing two shorter bins was unnecessary with the present packing threshold.

To see (1), pass to any subsequence on which \(\ln(1+w)/\ln D\) tends to \(\alpha\). At \(\alpha\ge1/(J+4)\) the bound is automatic. Otherwise apply (2) at every fixed \(\kappa\) strictly between \(\alpha\) and \(1/(J+4)\), then let \(\kappa\downarrow\alpha\). The arm support threshold is chosen at fixed h and the ambient parameters independently of \(\kappa\). Thus (1) follows with uniform subpower losses.

## 4. Separate label lists

Use [the two-color reduction](shared_rank_colors.md#2-a-single-ordinary-block-and-the-two-ending-colors) at fixed \(\kappa<1/(\lceil4/a\rceil+5)\), with \(k=\lceil D^\kappa\rceil\) absent as a width in each actual list. Either there is an ordinary physical child at cap \(D_0\ge D/(5sk)\) with the same width denial, or the whole upper rigid test applies. Indeed use the split at logical circumference \(D^{1-3\kappa}\) in [the upper rigid case](shared_rank_colors.md#3-the-upper-rigid-case). The logical maximum route below that threshold still costs \(o(D)\) at link minima and the marked choices on it keep the last label fixed. Thus that proof extracts an ordinary child of the stated cap if this threshold is not reached. At earlier block or parallel reductions the allowed cap is at least as large.

In the child case \(D_0\ge n^{a/2}\) eventually. Apply (1) there with \(J'=\lceil4/a\rceil\), measured in the same n, and use \(w_0<k\). This gives \(F_h\ge D^{1-(J'+5)\kappa-o(1)}\). The chosen receiver and all supports are inside the open child and hence inside the original W. In the upper rigid case repeat §3 with \(\eta=3\kappa\), \(V=\lfloor D/(8R)\rfloor\), including the [formal marker check](shared_rank_colors.md#4-a-marker-used-only-for-connectivity-and-time). The gaps \(1-3\kappa>3\kappa\), \(3\kappa>2\kappa\) hold. We obtain \(F_h\ge D^{1-6\kappa-o(1)}\), which suffices. The same limiting argument proves the two-color inequality.

## 5. A growing count of derivation levels

There is a version measured entirely in D. It applies when \(D\to\infty\) and
\[
          \ln n=o((\ln D)^2),\qquad z+s+T=D^{o(1)}.              \tag{3}
\]
Here s gives full short rank and T ambient bisection. Require these bounds also on the ordinary blocks needed for the two-color proof. At bounded z the [quantitative rank inputs](expander_forward_spacing.md#5-a-quantitative-consequence) and [quantitative bisection](metric_damage.md#4-application-to-damage) suffice when \(\ln D/\ln^{3/4}(3n)\to\infty\). Both \(r_0=O_h(s\ln(2n))\) and the ordinary cheap-route cost R now have order \(D^{o(1)}\).

Under (3), even without any fixed \(D\ge n^a\), one has
\[
         D\le(1+F_h)(1+w)^{J+4}D^{o(1)},\qquad
                 J=\left\lceil 2\ln n/\ln D\right\rceil .       \tag{4}
\]
For the ending-color version replace \(J+4\) in (4) by \(\lceil4\ln n/\ln D\rceil+5\).

Suppose the right-hand product before its last loss in (4) is at most \(D^{1-\delta}\) at a fixed \(0<\delta<1\). Set
\[
     \kappa=\frac{\ln(1+w)}{\ln D}+\frac{\delta}{4(J+4)},
     \qquad\eta=(J+1)\kappa+\delta/8,\qquad k=\lceil D^\kappa\rceil.
\]
Thus
\[
     (J+4)\kappa\le1-3\delta/4,\qquad
              1-\eta-3\kappa\ge5\delta/8,\qquad
                        \eta-2\kappa\ge\delta/8 .
\]
The last extra margin matters when a single \(D^\kappa\) need not dominate R.

* In \(L_j\) the losses from C, rounding k and the initial logarithm are \(D^{o(1)}\) uniformly, since \(J=o(\ln D)\) gives \((2C)^J\ln(2n)=D^{o(1)}\). Thus \(kQR=o(L_j)\) through \(j=J-1\), and \(L_j/k\gg kR\). The frozen costs sum to \(o(D)\) by geometric summation and \(Js=D^{o(1)}\).
* The plain-run count, interpolation and per-step order reduction use fixed constants and the explicit inequalities above. The total order exponent lost in their product is \(o(J)\). The exponent \(J-J(J+1)\kappa/2\) exceeds \(J/2\) by a fixed positive multiple of J, so the product still exceeds n. The original n suffices throughout.
* In §3 the sparse packing and transversal estimates have fixed power room. In the dense case M exceeds the short support by a factor at least \(D^{\delta/8-o(1)}\). In [the sampling proof](shared_port_forest.md#2-sampling-the-branches) take \(H=\lceil D^{\delta/40}\rceil\), \(L=\lceil D^{\delta/4000}\rceil\) for its two local scales. They dominate the short fixed-wave costs while the endpoint and branch losses remain negligible. The cycle selected there has length p greater than \(D^{\delta/50}\), with activation windows through \(p^{1/50+o(1)}\). Apply [the first edit proof](expander_edit_ratio.md#1-the-edit) and [unit survival](expander_surviving_units.md#1-a-sparse-set-of-short-active-windows) measuring powers in p, with length exponent \(4/5\) and window exponent \(1/40\). Indeed bisection is \(p^{o(1)}\), the edited lengths before crossing are at least \(p/2\), and that proof after bisection uses only the path length and the stated metric scale. No upper bound by a fixed power of p on the host order is needed.
* The clock band count remains \(O(1+M/V)\) even for M larger than every fixed power of D. Thus in either case
\[
               F_h\ge D^{1-\eta-3\kappa-o(1)}
                  =D^{1-(J+4)\kappa-\delta/8-o(1)} .
\]
This contradicts the assumed power failure by the choice of \(\kappa\).

For the colored version take \(C_*=\lceil4\ln n/\ln D\rceil+5\), \(\kappa=\ln(1+w)/\ln D+\delta/(4C_*)\), and \(\eta=3\kappa+\delta/8\) in its upper rigid case. The two power margins and the single final-label convention are unchanged. For a child at cap \(D_0\ge D^{1-\kappa-o(1)}\) apply (4) with its original n. Since \(D_0\ge\sqrt D\), the exponent there is at most \(C_*-1\). Use \(1+w_0\le k\) and \(2^{C_*}=D^{o(1)}\) for rounding k. This also contradicts a power failure by \(\delta\).

For example under (3), \(\ln(1+w)=o((\ln D)^2/\ln n)\) forces \(F_h\ge D^{1-o(1)}\).

These estimates concern upper price caps and actual terminal-list widths. They give neither a location of the run near a specified dyadic nor a numerical first-failure order. [Checks](shared_rank_rate_check.py) and [receipt](shared_rank_rate_check.txt) test the competing exponent budgets and the interval interpolation constants.
