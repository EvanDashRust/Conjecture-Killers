# A two-unit variant and the exact one-unit obstruction

29 December 2026 UTC. This gives two further forms of [linear activation](linear_activation.md), with the same order and physical decomposition hypotheses. Use the same constant \(\gamma\) in its raw inequality (1), and \(X=M/\gamma\). Require of all **proper** raw occurrences only
\[
                        [l,2l+q]\qquad(q=1\text{ or }2)
\]
as genuine prices. Use the same q throughout. The case \(q=1\) is the V test.

* At \(q=2\) the bound \(257X\) for activated circuit lowers and all absolute price gaps still holds.
* At \(q=1\), a violation of the bound on the activated circuit lower requires a precise physical two-contact configuration, stated below. The same holds if an absolute gap is above \(257X\), by the switching argument. We do not assume that the needed local equality is impossible.

## Charged calculation

Keep \(u\le k+j\) as the actual unit count on j slots with k raw terms. Put
\[
                  w=u-k\le j,\qquad a_i=l_i+1.
\]
The activated interval is
\[
       [S,2S+(q-1)k-w],\qquad S=w+\sum a_i .
\]
Consequently on a circuit \((q-1)k+3\le w\le M\), with \(P<S\le P+M/2\) as before. This allows arbitrarily many raw terms at \(q=1\) without first charging their number. In both cases a raw activation contributes width \(l_i+q\ge a_i\). Also \(a_i\le p_i\) where \(p_i\) is the actual raw maximum.

As before choose a deepest opening with preceding power above \(256X\) and take its largest such power D. We have the same \(K=D/2+M/2\) as in [the switching argument](linear_activation.md#1-switching-between-activated-routes). Given an external interval of deficit t, the absorption inequality for T with sufficient complementary width now reads
\[
                  \gamma\sum_{i\in T}p_i+(q-1)(k-|T|)-w-t<0 .
\]
Thus the same upper bound \(t+j\) on \(\gamma\sum_T p_i\) applies.

On the chosen circuit, subfamilies with a sum at most \(D/2-2M\) in the **charged lowers** \(a_i\) are absorbable, since \(S-w>D-M\). All terms with \(a_i\le D/2-2M\) together have total maximum at most X, by the same first-partial-sum argument. As \(3\le w\le M\), either one or two terms remain.

## Two remaining terms

For one such term Y, \(D/2-2M<a_Y\le D/2+5M/2\). Activate every other term. The exterior interval \([L,U]\) obeys
\[
                D/2-5M/2\le L\le D/2+3M,\qquad
     0<t=2L-U=w+1-(q-1)(k-1)\le M+1 .
\]
Hence \(r=D-U-1\le6M,\ s=D-L+1>D/2-3M\). The two classes are nonempty since Y has a price at most \(K/2<s\) and its activated lower gives an upper-class price.

Use [the deepest mixed occurrence](linear_activation.md#4-the-half-scale-pair) with nonnegative shift \(F\le r\), again yielding a high route of \(j\le7M\) slots. Let \(w'\le j\) be the charged unit count on that route. The shifted exterior has width at least \(D/2-5M\) and deficit at most \(7M+1\). The high route gives
\[
                         \sum a_i\ge s-F-w'>D/2-16M.
\]
Consequently a subfamily of charged sum at most \(D/4\) is absorbable, with summed maxima at most \(15X\). Another first-partial-sum test proves that all terms of charged lower at most \(D/4\) have this summed maximum bound, since \(30X<D/4\). Exactly one greater term is necessary, since two such terms would pay for one another's absorption.

Replace that one term by a true price at most \(K/2\). The shifted sum is at most
\[
                F+w'+1+15X+K/2<s ,
\]
where the extra one converts the replacement back to a charged entry. This contradiction works even if \(w'\) is negative.

## One remaining term

Writing l for its uncharged lower gives \(l>D-M-X-1\), so its width exceeds K. On any logical circuit through its slot the other terms have total maximum at most X by full absorption. In particular their number is at most X and the actual units on the circuit cost at most \(X+M\). Hence every physical return through the outside of the dominant occurrence costs at most \(2X+M\) by the projection argument of [the one-term case](linear_activation.md#3-a-single-dominant-occurrence).

Write \(r_0=D-l\) and use \(d',p'\) for this terminal minimum and maximum in the true outside graph. Testing the powers D and \(2D\) gives
\[
               d'\ge r_0+1,\qquad p'\le 2r_0-q-1
                                      \le 2d'-q-3 .             \tag{1}
\]
Its terminal deficit as in [site deficit](site_deficit.md) is at most four. A sharper comparison here is
\[
                             p'\ge2d'-4 .
\]
Indeed unless both poles are leaves the deficit is at most three, giving \(p'\ge2d'-3\). With two leaves and distinct inward neighbors, remove both leaves. The resulting graph has terminal deficit at most two at these two neighbors. For each neighbor the old internal deficit \((3-d)_+\) becomes the new terminal deficit \((2-(d-1))_+\), while the two former leaves disappear. Thus \(p'-2\ge2(d'-2)-2\). Coincident neighbors give \(d'=p'=2\), already impossible by (1).

For \(q=2\) this contradicts (1). For \(q=1\) **all equalities are forced**. Both poles are leaves, they have distinct neighbors, the outside graph after their removal has terminal deficit exactly two, and its true extrema are
\[
               d_0=d'-2,\qquad p_0=p'-2=2d_0-2 .
\]
In addition \(l=D-d'+1\). The two local extrema of the actual exterior and the indicated activation endpoints therefore leave exactly one integer of clearance at either end of the occupied band. In particular the selected interval cannot be enlarged even by one at either end on the same occurrence. For instance a price \(l-1\) there would combine with the minimum return to give D.

This conclusion does not require the residual two-deficit graph to be 2-connected. In the special four-bivalent 2-connected case with its two terminals bivalent one may apply [the equality reduction](four_bivalent_equality.md). Its hypotheses should be checked separately.

The incidence, ordering and interval calculations are written. The [activation controls](check_linear_activation.py) include the one- and two-unit endpoint comparisons. They do not check the signed margin or the existence of any such graphs.
