# A first high minimum needs a genuinely negative interval deficit

29 December 2026 UTC. Written extension of the [linear activation argument](linear_activation.md) using the true-minimum induction. The conclusion applies to arbitrary ordinary derivations. No interval predicate at any node is assumed.

## 1. Definitions

Use the [ordinary physical model](general_pole_geometry.md#physical-bodies-and-decomposition) strictly below the one-defect order N. For any individual proper raw term let \(d_i,p_i\) be its actual minimum and maximum. Write
\[
   s_i=\max\{u-2l:[l,u]\text{ is in its actual terminal menu}\},
   \qquad \delta_i=(1-s_i)_+ .
\]
A singleton is allowed, so \(0\le\delta_i\le d_i+1\). The V terms cost zero. The fixed absolute \(\gamma\) is as in [linear activation](linear_activation.md#statement).

Take any logical circuit C in any opening. In its j slots let k be the number of proper raw terms and u the number of actual unit edges, and write \(w=u-k\le j\). The **true minimum** on this circuit is
\[
                  S=u+\sum d_i=w+\sum(d_i+1).
\]
Use B for the largest of these circuit minima in the entire derivation. The [elementary switching proof](linear_activation.md#1-switching-between-activated-routes) applies with all baselines equal to true minima, even at parallel nodes. In particular B bounds every absolute gap, and every proper raw minimum is at most half the maximum circuit minimum in that term's own subtree.

Here is the quantitative obstruction. Let P be any power of two and put \(K=1.02P\). Choose any deepest opening containing a circuit of true minimum above K, and any such circuit C there. Thus every raw occurrence on C has maximum absolute gap at most K and minimum at most \(K/2\). Then
\[
                         j+\sum_{i\in C}\delta_i
                                \ge \gamma P/1000 .              \tag{1}
\]
The constant in this display is deliberately loose. The assertion concerns **this circuit**, including where the surrounding body has parallel branches. In particular if \(B\to\infty\) and \(P\) is chosen in \([B/3,2B/3]\), then \(K<B\), and (1) gives \(B=O_\gamma(M+\max_C\sum\delta_i)\) for M bounding all logical circumferences.

## 2. A direct proof

Assume (1) fails. Write \(R=j+\sum\delta_i<\gamma P/1000\). Choose for each raw term an interval attaining its surplus. In charged prices (one unit added) write its lower \(a_i\). Its upper is at least \(2a_i-\delta_i\), and \(a_i\le p_i+1\). All choices summed with w are actual cycle prices. Put
\[
                  A=\sum a_i,\qquad L=A+w.
\]
The interval starts at \(L\ge S>K\), and ends at or above \(2L-w-\sum\delta_i\). Thus for the preceding power D,
\[
                  D<L<D+R/2,\qquad -R<w\le R .
\]
In particular \(D\ge 2P\) and \(D-R<A<D+2R\).

Every subfamily U with \(\sum_U a_i\le D-K-2R\) has total maximum below \(R/\gamma\). Indeed the complementary terms, held at their chosen intervals, provide width
\[
                    \sum_{i\notin U}(a_i-\delta_i)\ge K .
\]
Their translates by all independent U choices therefore cover through both extrema. The full charged excess of one absorbed term is at least \(\gamma p_i\), so the negative surplus of the whole cycle gives \(\gamma\sum_U p_i<w+\sum\delta_i\le R\). It follows that all the terms individually meeting the cutoff have this same collective bound. Otherwise take a first partial sum of maxima reaching \(R/\gamma\), still below \(2R/\gamma\). Its charged sum is at most twice that and hence below \(D-K-2R\).

At most two terms exceed the cutoff since \(3(D-K-2R)>D+2R\). With at most one, the circuit minimum would be at most \(K/2+2R/\gamma+R+1<K\). In this estimate one can drop the added 1 by using the true unit count when there is no exceptional term. The assumed failure of (1) implies \(P>1000\).

If two exceed the cutoff, \(D<2K+6R<4P\) forces \(D=2P\), so each has \(a_i>0.978P\). Fix one such term i at its true minimum, retaining all other intervals. The new lower is
\[
                 A+w-a_i+d_i+1
                     <2P+R/2-0.978P+0.51P+1 <2P.
\]
Consequently its upper is strictly below \(2P\). The other large term alone contributes at least \(1.956P-\sum\delta_i\) to that charged upper. Thus \(d_i<0.046P\), using \(w>-R\) and \(R<P/1000\). Applying this separately to both terms puts the true minimum below
\[
                  R+2R/\gamma+2(0.046P+1)<K .
\]
This contradiction proves (1).

## 3. Removing bounded small failures

The same argument works with an improved charge. For \(T\ge1\) an integer put
\[
        E_T=2^{38} T (1+\lceil\log_2(T+1)\rceil),
        \qquad R=j+4E_T+\sum_{p_i>T}\delta_i .
\]
For terms with \(p_i\le T\) take \(a_i=d_i+1\) without requiring an individual activated interval. Any subfamily of these small terms admits one simultaneous interval with charged lower between \(\sum a_i\) and \(\sum a_i+E_T\) and upper at least \(2\sum a_i-E_T\), by [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) and the charged ordinary margin. This is used once for each independent sum, in particular on the complement of any proposed absorption family.

Now \(L=A+w+e\), \(0\le e\le E_T\), so still \(L\ge S>K\). Its upper is at least \(2L-w-\sum_{p_i>T}\delta_i-3E_T\). Hence \(D<L<D+R/2,\ -R<w\le j,\ D-R<A<D+2R\). The complementary width still exceeds K since it loses only \(\sum_{p_i>T}\delta_i+2E_T\) from the sum of its charged baselines. The resulting absorption cost is below R as required. The two large terms cannot be in the small packet since \(T+1<0.978P\). Keeping that packet fixed when lowering each large term gives the same inequalities as before. Therefore
\[
                    j+4E_T+\sum_{p_i>T}\delta_i
                             \ge \gamma P/1000 .                \tag{2}
\]

## 4. What a superlinear minimum would require

Take a contrary sequence to \(B=O(M)\), so \(B/M\to\infty\). Choose P in \([B/3,2B/3]\) and the circuit C of Section 1, so \(K<S\le B\). Take
\[
                      T=\lfloor cP/\log_2(2P)\rfloor
\]
with fixed c sufficiently small compared with \(\gamma\) and the displayed endpoint constant. Eventually \(M+4E_T\le\gamma P/2000\), whence \(\sum_{p_i>T}\delta_i\ge\gamma P/2000\) by (2). Also \(\sum_i(d_i+1)\le2S\le6P\). Thus the **same circuit** has a subfamily of proper raw occurrences with
\[
       p_i>T,\qquad \delta_i\ge\gamma(d_i+1)/24000,\qquad
                         \sum_{\text{subfamily}}d_i=\Omega(P).  \tag{3}
\]
Indeed removing terms below this relative deficit costs at most \(\gamma P/4000\), and \(\delta_i\le d_i+1\le2d_i\).

Only \(O(\log^2(2P_*))\) exceptions are needed in (3), where \(P_*\ge2\) bounds every proper raw maximum. For clarity the following is the raw-occurrence version of [the order-based donor trim](donor_trim.md#trimming). Use the bounded donor there with order v and raw minimum a, putting \(R=v/(a+1)\). All large terms satisfy \(p_i\ge4R(d_i+1)\) by [physical detour divergence](physical_detour_diverges.md), since the donor order is uniformly bounded.

For any selection U of these terms with \(p_i\le H\), apply explicit addition to the selected **uncharged** prices, and retain the other \(k-|U|\) whole raw bodies with all u paid units outside the selection. The excess units above one per retained body are at most \(j+|U|\). Thus [the general donor inequality](donor_trim.md#a-version-independent-of-slot-boundaries) gives
\[
        \sum_U(p_i-Rd_i)\le (R-1)(j+|U|)+(R+1)E_H+3v .
\]
The order lower bound is certified by the original circuit support with the selected bodies at maxima. For a vacuous trimmed interval the same inequality follows by the endpoint allowance. There is no assumption on the orders of donor copies outside that argument. Moving the \(|U|\) term to the left gives \(\sum_U p_i=O(j+E_H+1)\).

Apply this through \(\lfloor j/(1+\lceil\log_2(2P_*)\rceil)\rfloor\) if positive. This part costs \(O(j)\). In each higher dyadic shell, dividing by its lower price gives \(O(\log(2P_*))\) terms. This proves the exception count, since \(j\le M=o(P)\). By [unrestricted true pricing](no_raw_prices.md), take \(P_*\) with \(\log(2P_*)=O(\log^4(2M))\).

In particular some strictly smaller physical raw occurrence has simultaneously
\[
     p_i\gtrsim B/\log(2B),\qquad
     d_i\gtrsim B/\log^8(2M),\qquad
                  s_i\le -\gamma d_i/48000                     \tag{4}
\]
eventually. The last assertion uses \(d_i\to\infty\), since \(B/M\to\infty\) and bounded M would bound \(P_*\), hence also B (a slot with many bounded terms is controlled by (2), or take the true slot bound in the cited price theorem). The baseline may have been made large by many unqualified raw bodies, yet (4) indeed refers to one of them. Its own upper price has no imposed cap relative to B.

One consequence is the linear bound on absolute gaps whenever the negative part of every proper raw surplus is uniformly \(o(d)\) at growing actual minimum d. This condition is stronger than an \(o(p)\) loss at growing maximum p. It is not a proof of such a conclusion, and the smaller occurrence in (4) need not have the original absolute gap. Thus this is an isolating theorem rather than an infinite descent.

The structural proof is written and uses the cited earlier inputs. [Finite controls](check_signed_gap_descent.py) and [receipt](check_signed_gap_descent.txt) check the numerical inequalities and the absorption convention.
