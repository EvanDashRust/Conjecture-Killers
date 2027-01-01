# A third set on the logical scale, independent of the absolute half loss

1 January 2027 UTC. This argument concerns **genuine** large menus using the prior [unclipped windows](../astra63/unclipped_windows.md) and [many runs](../astra63/linear_consecutive.md). It also applies abstractly with their numerical hypotheses. Here \(K\to\infty\) is the common logical price scale. In a genuine derivation strictly below N one can use the maximum sum of true slot minima, \(M\le K=O(M)\). Write \(p\gg K\) here only for \(p/K\to\infty\).

## 1. Translation obstruction

Let J be an interval of \(O(p)\) integers and \(Y\subseteq J\), where \(p\gg K\). Suppose every subinterval I of J with \(|I|\gg K\) has
\[
                        |Y\cap I|\le (1-\delta)|I|
\]
eventually for some fixed \(\delta>0\). It suffices to have this along arbitrary sequences of intervals. Suppose for every fixed positive r there are \(\Omega_r(p)\) starts of r consecutive entries of Y. These two properties preclude the following one:
\[
 |Y\triangle(Y+d-d')|=o(p)\quad\text{uniformly for }d,d'\in D,
 \qquad |D|\ge\eta K,\quad\operatorname{diam}D\le C K,            \tag{1}
\]
where \(\eta,C>0\) are fixed.

To prove it translate D to start at zero, and take \(g=\gcd D\le 2C/\eta\). For every fixed A, all multiples of g of absolute value at most AK are sums of a bounded number of differences from D, with bound depending only on \(A,C,\eta\). Indeed apply [uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test) to a fixed sufficiently large number of **numerical** copies of \(D/g\). Its diameter h is at least \(|D|-1\), at most \(CK/g\). Endpoint losses are at most \(12h^2/(|D|-1)+1=O_{C,\eta}(h)\). The filled interval, subtracted from itself, gives the assertion. Thus (1) and the triangle inequality imply
\[
                  \sum_{\substack{|v|\le L\\g\mid v}}
                         |Y\triangle(Y+v)|=o(Lp)                 \tag{2}
\]
for some \(K\ll L=o(p)\). Here take \(L=\lfloor AK\rfloor\) with A tending to infinity sufficiently slowly. A fixed upper bound for g is enough even if g changes.

Let \(r=\lceil 2C/\eta\rceil+1\). There are \(\Omega_r(p)\) starts x of r-runs at distance at least \(2L\) from the ends of J. In \([x,x+L-1]\) each of the at least \(\delta L\) missing points has the residue of one of the first g run sites. Match it to that site. This contributes to (2) with positive difference at most L. A pair of sites is counted for at most g starts. The resulting \(\Omega(Lp)\) lower bound contradicts (2).

This obstruction uses **no bound of order \(o(K)\)** on the original total number of missing prices. In particular an error of \(o(p)\) on the long overlap suffices.

## 2. An exact cycle length at two possible powers

Take genuine proper raw or whole nonbare slot menus A and B of maxima \(p\le q\) with \(p\gg K\). Let V be a set of at least \(\eta K\) distinct integers in \([0,CK]\). Suppose every \(a+b+v\), \(a\in A,\ b\in B,\ v\in V\), is a simple cycle length. The underlying cycle may depend on v if each v still admits **every** choice on those same two positions. This is impossible for large K. In fact
\[
             (A+B+V)\cap\{P,2P\}\ne\varnothing,\qquad
                            P=2^{\lfloor\log_2 p\rfloor}.         \tag{3}
\]

Assume both powers missed. For \(D=P,2P\) use
\[
                   J_D=[0,p]\cap[D-p,D] .
\]
Discard \(O_C(K+1)\) positions near either endpoint of each window, enough to accommodate all shifts. An overlap of size \(o(p)\) can simply be discarded. The two original windows together cover \([0,p]\): the first ends at P and the second starts at \(2P-p\le P\). For every retained overlap put \(Y_D=A\cap J_D\), using the trimmed version of \(J_D\). The set \(D-v-B\) misses A for every v. On that overlap both sets have size at least half its size minus \(o(p)\) by the ordinary window estimates. Thus
\[
                |Y_D\triangle(J_D\setminus(D-v-B))|=o(p)
\]
uniformly in v. The same lower bound on \(D-v-B\) on every subinterval of length \(\gg K\) gives the upper bound required in §1 on \(Y_D\), say with \(\delta=1/3\). Comparing at two v's and dropping \(O(K)\) boundary sites gives (1) for \(Y_D\) with \(D\) there replaced by V.

To use §1 one needs only its **single fixed run size** \(r=\lceil 2C/\eta\rceil+1\). The union of the two original windows covers all starts in A except for \(O(r)\) starts straddling the join. Hence at least one of the two retained windows contains \(\Omega_r(p)\) full runs by [linear consecutive starts](../astra63/linear_consecutive.md), passing to a subsequence. That contradicts §1 and proves (3). No parity assumption on V is required, and no middle step in the numerical sumset argument is concatenated physically.

The same proof allows any common shift \(v_0=o(p)\) of V. The losses at boundaries then become \(o(p)\). If a larger shift has to be paid, the precise condition is that the available powers give reflected overlaps covering a linear number of starts of the required fixed run in A, with room to spare at the endpoints. The number of overlaps used must be bounded.

## 3. A star much more expensive than its rail

Let \(x_1<\cdots<x_j\) be distinct integer coordinates in an interval of length at most \(CK\). At i take an actual menu \(A_i\) of the types in §2, with maximum \(p_i\gg K\) uniformly. Allow nonnegative extra fixed prices \(u_i\le CK\). Suppose that for all \(i<l\),
\[
 (A_i+A_l+u_i+u_l+x_l-x_i)\cap\{4,8,16,\ldots\}=\varnothing .   \tag{4}
\]
Then \(j=o(K)\). The large prices need **not** be comparable to one another. In particular one may use a single real rail to a repeated hub, with private arms reaching its distinct sites, without requiring a third visit to the hub. A pair of rungs on disjoint ordered rails also gives (4) using the sum coordinate. All prices in \(u_i\) must be simultaneously available with the indicated two whole menus and the specific rail portions.

Suppose \(j\ge\eta K\). Translate the first position to zero and put \(p=\min p_i,\ P=2^{\lfloor\log_2 p\rfloor}\). For \(D=P,2P\) use the same overlap \(J_D\) as in §2, trimming by \(4CK+4\) sites at each end. Ignore overlaps of size \(o(p)\) after subselection. Within the trimmed interval define
\[
          B_i=A_i+u_i-x_i,\qquad C_i=D-A_i-u_i-x_i ,
\]
restricting both to that interval. By (4), \(B_i\cap C_l=\varnothing\) for \(i<l\). Both sets in every such comparison are half full up to \(o(p)\) by [the window theorem](../astra63/unclipped_windows.md#1-scale-and-conclusion), even when individual maxima are much larger than p.

Write \(Y=B_1\). Every interior \(B_i\) differs from Y in \(o(p)\) sites, since both avoid the half-full \(C_j\). Each \(C_i\) for \(i>1\) agrees with the complement of Y up to \(o(p)\) sites, since it avoids \(B_1\). Within boundary losses \(O(K)\) the reflection \(z\mapsto D-2x_i-z\) exchanges \(B_i\) and \(C_i\), with **no** \(u_i\) in the center. Hence for each interior i this reflection exchanges Y with its complement up to \(o(p)\) sites. More explicitly, restriction of a reflected word back to the interval changes at most \(O(K)\) further sites by the displacement of its ends. Composing two reflections gives (1) with the set \(\{2x_i:1<i<j\}\). Both Y and its complement have the required upper density bound on every interval of length \(\gg K\), by the lower window bounds on \(B_1,C_j\).

Choose i with the smallest **maximum** \(p_i=p\). Its \(B_i\) or \(C_i\) agrees up to \(o(p)\) with Y or the complement, respectively, including when i is an extreme. The corresponding translates or reflections of the two windows cover its price range apart from \(O(K)\) sites. For the fixed run size of §1 the genuine run count therefore gives \(\Omega(p)\) starts in one word, since changing \(o(p)\) bits can destroy only \(o(p)\) starts at a fixed size. Apply §1 to that word, which may be the complementary word. This proves (4)'s assertion.

## 4. Inside the full-price half branch

Suppose \(R/K\to\infty\) in the terminology of [the half branch](../astra63/half_branch.md#1-statement). Use its proper raw X of maximum \(p=\Theta(R)\), upper and lower half on every interval of length \(\gg K\), and a maximizing chain as in that result. The **total** nonplain advance while the last retained child still has maximum \(q\gg K\) is
\[
                              o(K),                             \tag{5}
\]
improving the previous \(O(K)\) on this part of the descent.

Indeed all these advances together are \(O(K)\) by the cited result. If their sum is \(\Omega(K)\), their choice sets sum to a set of \(\Omega(K)\) distinct prices in an interval of length \(O(K)\). This follows from ordinary integer sumset addition and the [movement count](../astra63/half_linear_prices.md#2-the-total-cost-of-small-movements), including bounded variable steps with a change of two. All plain leads are fixed. Thus translates of the whole last child's menu A by all these choices lie in X. Each translate lies in an interval of length q up to endpoint rounding, contains at least \(q/2-o(q)\) prices and sits in a part of X of size at most \(q/2+o(q)\). The intervals differ by \(O(K)\) shifts. Therefore the translates differ pairwise by \(o(q)\) and (1) holds for A. The individual menu inherits the upper half bound on every interval of length \(\gg K\) from X by any fixed translation, and it has the linear run counts. This contradicts §1.

The same argument applies to **any** actual independent template of a single proper descendant of maximum \(\gg K\) and an additional set in an interval of length \(O(K)\), within X. It does not require that the movement itself be a whole slot.

## 5. Scope

At price comparable to K the translation argument need not have room for the expanding length L. At prices much smaller than K, neither its upper-density input nor the required fixed-run count on a truncated prefix has been established this way. See [the hub tests](obstructions.md) for finite-scale controls. Formula (5) permits long uninterrupted plain stretches. It does not by itself prove \(R=O(K)\).
