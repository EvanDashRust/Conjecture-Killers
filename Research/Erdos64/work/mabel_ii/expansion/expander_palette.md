# From dense signed shifts to actual adaptive switches

1 January 2027 UTC. At a hypothetical current stage we may count signed combinations with repeated use of any available increment. At an actual stage we must select one offered positive increment, using it or zero in the final length. The following transfer permits any future lists depending on all earlier support choices. It does not require that the virtual summands used in the count be simultaneously feasible.

## 1. Result

Fix \(0<c\le1\), integers \(1\le D\le R\) and \(k\ge1\). At each stage before stopping we have a list \(V\subseteq[1,10R]\) of integer increases with the following properties.

1. At least \(cD\) different integers in \([-D,D]\) are signed sums of at most k members of V, repetitions allowed. A sum can be empty. In the bounded-step assertion without a common gcd assume also \(D\ge 2/c\).
2. For every \(B=2^jD\le R,\ j\ge0\), some member of V lies in \([B/3,10B]\).

Assume actual selected switches admit all independent binary choices with the rest of the path fixed. If all current lists have a common value H for their gcd, then
\[
            O_c\!\left((k+\log(2R))^2\log^2(2R)\right)            \tag{1}
\]
actual selections suffice to give a baseline and **every multiple of H through \(4R\)** above it. If a structural stopping certificate can interrupt the procedure earlier, this is an alternative conclusion. Without prescribing any gcd one still gets a progression of width at least \(4R\) with a single step \(h\le4/c\). The constants do not depend on the individual lists, repeated signs, D or H.

Signed representations modulo M suffice in the first hypothesis when \(M>10Rk+D\). Then a signed sum representing a tested integer y differs from y by less than M in absolute value and hence equals y. In particular \(M\asymp R^2\) works for \(k=O(\log R)\) at large R. The power of the logarithm in (1) is four in that case.

## 2. Enlarge the signed count without paying for it

Fix the current V. Choose one \(v_j\) for each scale in hypothesis 2. For the count only, use 64 copies of every such value. The sums of these copies have gaps at most \(10D\) from zero to their maximum, which is greater than R. Indeed the first scale gives this gap bound, and after scale B the maximum is at least \(64B/3>20B\), at least the largest value at the next scale. Translating the preceding sums by 0 through 64 copies of that next value thus keeps overlapping integer hulls and cannot increase the gap bound.

Starting at zero, greedily take sums at least \(3D\) higher than the previous choice until first reaching R. Each step is at most \(13D\), since the ultimate maximum is above \(10R\). This gives more than \(R/(13D)\) centers. The translates of \([-D,D]\) at these centers are disjoint. Hence we have a set Z of at least \(cR/13\) distinct integers, each a formal signed sum of at most
\[
                      m=k+64\lceil\log_2(2R)\rceil
\]
members of the current V. Neither the virtual copies nor the signs are installed on the actual path.

## 3. Grow a batch using only one actual offer per step

Let S be the integer subset sums of the actual offers selected in this batch, starting at \(\{0\}\). For an integer x put \(d(x)=|(S+x)\setminus S|\). We have \(d(-x)=d(x)\) and \(d(x+y)\le d(x)+d(y)\) by the triangle inequality for symmetric difference. If \(|S|<cR/26\), recompute Z from the **current** list. Then
\[
          \sum_{z\in Z}|S\cap(S+z)|\le |S|^2< |Z||S|/2.
\]
Thus some \(z\in Z\) has \(d(z)>|S|/2\). By its signed representation at least one actual positive offer v in this list has
\[
                            d(v)> |S|/(2m).
\]
Select v and replace S by \(S\cup(S+v)\). No other offer from the list is used. This multiplies size by at least \(1+1/(2m)\), so within \(\lceil4m\ln(2R)\rceil\) steps \(|S|\ge cR/26\).

Take an initial actual offer even if the threshold was below two. When all lists have gcd H, the gcd h of the current batch is a multiple of H. Whenever \(h>H\) the next list has an offer not divisible by h. Select it. This decreases h at least by a factor two, so in at most \(\lceil\log_2(10R)\rceil\) more steps the batch gcd equals H. Without that assumption, a list cannot consist entirely of multiples of any \(h>4/c\). Its signed count would be at most \(1+2D/h<cD\), since \(D\ge2/c\). Use this test instead until \(h\le4/c\).

Consequently the actual subset-sum set S of the whole batch has minimum zero, at least \(cR/52\) positive members and maximum at most \(10R A\), where
\[
            A=1+\lceil4m\ln(2R)\rceil+\lceil\log_2(10R)\rceil .
\]
Its gcd is the final gcd of the selections. All counts, including the growth test, apply anew to any subsequent batch.

## 4. Interpolate genuine batch sets

Take \(b=\lceil10^5 A/c\rceil\) batches with one common gcd h, which is H in the common-gcd case. Without that hypothesis take \(\lceil4/c\rceil b\) batches first and retain b of one gcd by pigeonholing. Unused offers stay at their zero option. The independent sets \(S_i/h\) have gcd one, maximum at most \(J=10RA/h\) and summed cardinality minus the number of sets at least
\[
                     K\ge b cR/52\ge100J .
\]
With W the sum of their widths, \(W\ge K\). By [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) their sum includes every integer between \(12JW/K\) and \(W-12JW/K\). The width after rounding and restoring h exceeds \(4R\). The bottom actual sum is a permissible baseline. Every realization is a choice among the same already reserved binary switches. The count is (1).

## 5. Physical interface

If signed coverage is obtained from some family of activated short cycles, first verify the precise transfer to the actual list V. With three disjoint exits ending at distinct contacts on one cycle of price p, the three arc changes have signed sum p. Thus a signed expression using s such cycle prices and their negatives costs at most \(3s\) virtual offers, allowing a zero change to be dropped. For each individual positive offer the corresponding physical update is available. Only the one selected in §3 is ever committed. If the full geometric tests have gcd H by the provisional closure, **adding them to the current list** ensures the common-gcd premise when every individual change remains divisible by H.

At the scales of [the compressed estimate](expander_compressed.md) the medium-scale condition comes from [the class test](expander_multiscale_switches.md#2-an-actual-range-of-medium-test-cycles) whenever D is at least its rank-controlled threshold. At \(k=O(\log R)\) the short arithmetic phase would cost \(O(R\log^4(2R))\) in actual support. The extra ingredient is the stated dense signed count on every allowed trial. The step above proves no unlicensed route or simultaneous choice on the same cycle.
