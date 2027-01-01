# Logical separators with a price cutoff or a short list of degrees

1 January 2027 UTC. These are bounds in **logical sites**, allowing arbitrary sizes of the private restorations. They use [the blocked trial](fresh_labels.md) and [the three-exit selection](fifth_power.md#3-three-exits-to-pay-for-two-distinct-links), with the induction of [the physical separator argument](third_separator.md). The result with a cutoff needs no upper bound on the original prices.

## 1. Two estimates

Let X be simple of order n. Require the genuine ordinary slot and comparison assumptions of [weighted reduction](fifth_power.md#1-weighted-reduction-to-the-bare-case), with full physical order strictly below N. Mark d logical vertices including all those below physical degree three. We impose neither expansion nor the three-neighbor property on X. All subgraphs keep their used slots whole.

For \(2\le s<n\) write \(\Lambda=\ln(2s)\) and fix \(0<\epsilon<1/5\). There is a logical vertex set Y containing the marks, and a partition of the remaining vertices into sets \(I_i\), with all their actual exterior sites \(A_i\subseteq Y\), such that \(|I_i|+|A_i|\le s\). Write \(D=|Y|+\sum_i|A_i|\). One may choose the following bounds separately.

* For any \(B\ge1\), let \(d_B\) be the number of sites incident to a slot of true maximum greater than B. Then
\[
        D\ \le\ C_\epsilon\left[
             n\left(s^{-1/5}\Lambda+\sqrt{B/s}\right)
                            +(d+d_B)(n/s)^\epsilon\right].        \tag{1}
\]
* If the largest true maximum is at most \(s^a\) for a fixed \(a\ge1\), write \(\Delta\) for the largest **logical** degree. Then
\[
        D\ \le\ C_{\epsilon,a}\left[
             n\left(s^{-1/5}\Lambda+\Delta\Lambda/s\right)
                                      +d(n/s)^\epsilon\right].    \tag{2}
\]
One can replace \(\Delta\Lambda\) here by the sum of the largest \(\lceil C_a\Lambda\rceil\) logical degrees of X, taking the entire list if shorter.

For example take \(s=\lfloor n/2\rfloor\). At a rigid opening with \(M=O(n)\) the [true price comparison](upper_forks.md) permits (2), with only the two marker ends initially marked. A balanced separator has size
\[
 O\left(n^{4/5}\ln(2n)
     +\min\left\{\sum_{i\le C\ln(2n)}d_i^\downarrow,\
              \inf_{B\ge1}\big(\sqrt{nB}+d_B\big)\right\}\right),  \tag{3}
\]
where \(d_i^\downarrow\) are the decreasing logical degrees, padded by zeros. This also bounds the union of boundaries with multiplicities in the indicated partition. The price-only version is meaningful even if \(M\) is not \(O(n)\). When \(n\ge M^{1+\delta}\) at fixed \(\delta>0\), (1) with the full price cap gives a power saving in (3), uniformly in the degrees. At order comparable to M and concentrated large degrees these tests can be weaker than the qualitative [fixed-rate result](../astra63/logical_separator_transfer.md).

## 2. Expanding graphs at any number of marks

Consider an induced region of size m above s with b current marks. In the bounded price mode assume all maxima are at most B. In the degree mode maxima are at most \(m^a\). Put \(L=\ln(2m)\) and
\[
       t=\begin{cases}
          \min(m^{1/5}/L,\ c_1\sqrt{m/B}) &\text{price},\\
          m^{1/5}/L &\text{degree}.
       \end{cases}
\]
Here \(c_1>0\) is sufficiently small. We may assume \(B/s\) is sufficiently small in the price mode, else the result is trivial. Thus \(t\ge1\), and \(t^5 L^4\le m/L=o(m)\). Suppose the current expansion is at least \(1/t\). Neither the weighted pruning in [fifth power §1](fifth_power.md#1-weighted-reduction-to-the-bare-case) nor the production of a stopping trial in [fresh labels](fresh_labels.md) needs a bound on b. Their graphs have growth parameters differing from t only by fixed factors. Take the K used in [fifth power §2](fifth_power.md#2-private-high-prices-on-a-matching), using the initial trial for \(H\le1000\). Thus \(H=O(t)\) has a nontrivial odd part. Let \(Q,U\) be all explicit and implicit removals respectively. We have
\[
               |U|=O_a(t^4L^4),\qquad
               q+|N(U)\cap V(K)|=O_a(t^3L^4),
                     \qquad q=|Q|.
\]
Take \(a=1\) for the price mode. Each link, including its hanging groups, has at most \(O(t)\) sites.

Charge any link containing a **mark** internally, including the groups there. This costs \(j\le b\) links and will require one extra endpoint apiece. Take the poles of links seeing U from an internal site, and of a maximal matching of remaining failed folds, as exceptional anchors. As in fifth power these cost \(O_a(t^3L^5)\), since each failed matching member projects a power between different Q sites. No old marked link has been used to pay this exceptional cost.

For \(A=c_2 m/(Ht)\) with small absolute \(c_2\), continue the bounded- or large-H proof there **before** extracting the long path. At bounded H discard the poles of at most \(qh_0^2\) clean links with a small offer at the selected bounded spoke, \(h_0=1000\). At large H discard the poles of \(O(qL)\) further links by the signature count, using constant multiple \(O_a(qL)\) if needed. Label a remaining link expensive if it has its high offer in the bounded case, or at least \(p/20\) offers above A on the chosen passage of length p in the large case. Every path off the exceptional anchors and the charged and expensive links has length \(O(m/(Ht))\) by the two-image count. In particular a depth-first forest of this remainder has height \(O(m/t)\).

Here is a bound on **a maximal matching** of expensive links.

* In the price mode, one arm with price above A at each matched link suffices. Its full fixed-route menu V has \(E(V)\le C tL\) with at most \(O(q)\) exceptions among the records, by the short two-arm join at each label. The individual-slot argument of [receiver return §7](receiver_return.md#7-where-the-high-prices-are-paid) then gives a true maximum at least \(c_3 A\) on that arm. This only uses \(tL=o(A)\), which holds here. Take \(c_1\) sufficiently small. Then \(c_3 A\ge c_4 m/t^2>B\). The matching has order \(O(q)\).
* In the degree mode take the \(\Theta(H)\) separate arms on each matched link as in [fifth power §2](fifth_power.md#2-private-high-prices-on-a-matching). Their open portions are private. Discarding large excesses costs \(O(qH)\) records in total. At each price range, [the three-entrance argument](fifth_power.md#3-three-exits-to-pay-for-two-distinct-links) gives at most \(C\) labels apart from \(O(Ht^3 L^2+qt)\) records. This is its finite estimate (5), which precedes its small-oh use of (4). There are \(O_a(L)\) ranges. Each retained record uses a different edge at its actual label. Thus for \(R_m\) the sum of the largest \(\lceil C_a L\rceil\) degrees in X, the matching size is
\[
          O_a(q+t^3 L^3+qtL/H+R_m/H)
                          =O_a(m^{4/5}L+R_m).
\]
The losses have been charged even on a matching too small for the concentration conclusion of that theorem.

Add the endpoints of this matching to the exceptional anchors. This hits every expensive link. Let F consist of Q, the vertices in K seeing U, and all exceptional anchors. In the price mode \(|F|=O(m/t)\); in the degree mode \(|F|=O_a(m^{4/5}L+R_m)\). Each estimate also pays for the height \(O(m/t+t)\) including private chains in the forest. All expansion tests concern actual subgraphs, and no removed high slot is silently assigned a capped price.

## 3. Repetition and induction

Put \(R_s\) equal to the degree tail sum of (2). For \(m\ge s\),
\[
                  R_m\le 2 R_s L/\Lambda
\]
by decreasing order. Use the profiles
\[
             f(x)=x^{-1/5}\ln(2x)
                  +\begin{cases}
                       \sqrt{B/x} &\text{price},\\
                       (R_s/\Lambda)\ln(2x)/x &\text{degree}.
                    \end{cases}
\]
The preceding errors and height cost \(O_a(m f(m))\). For large s these profiles are decreasing on \(x\ge s\), and we may assume \(f(s)\) as small as needed, by the trivial result with \(Y=V(X)\) otherwise.

Use a fixed large integer r and the windows of [third separator §2](third_separator.md#2-at-one-expanding-node), of target \(\lceil m/r\rceil\). Give U its own child together with F, since no surviving vertex off F in K sees U. Its size is \(O_a(m^{4/5}+m f(m))\) before any rounding. The other children have original windows of size at most \(m/r+O(t+1)\). Include the common F and preorder ancestors, plus at most one endpoint for each charged link. The ignored charges occur at most once per such link. As there,
\[
    m_i\le 3m/r,\quad m\le\sum m_i\le m+b+O_{r,a}(m f(m)),\qquad
                 \sum b_i\le3b+O_{r,a}(m f(m)).                   \tag{4}
\]
Here the individual bound uses the smallness of \(f(s)\) after fixing r, and one possible extra endpoint per charged interior in that particular window. Old marks and all repeated sites are marked in every copy. Every unmarked site keeps all physical incidences in the current graph. The true slots induced in each child stay private and their expansion remains strictly below N.

At a sparse cut of x sites with \(x\le m/2\) and \(y<x/t\) exterior sites, use both children with the exterior marked as in [third separator §3](third_separator.md#3-induction-including-small-cuts). Here \(y=O(x f(m))\). To see the induction quantitatively use that proof with \(g(x)=x^\epsilon f(x)\), the same w, and \(\Phi(m)=K_0m s^{-\epsilon}(g(s)-g(s+m))\). For \(x\ge s\) large the logarithmic derivative of g is between \(-1\) and a fixed negative constant depending only on \(\epsilon\), by checking each summand and taking a weighted average. In particular \(g(m+s)\gtrsim g(m)\) for \(m\ge s\). The saving at a sparse cut before payments is at least \(c_\epsilon K_0 x(m/s)^\epsilon f(m)\), and the derivative cost of each duplication is \(O(K_0 f(s))\). At (4) the saving is at least \(c_\epsilon K_0 m(m/s)^\epsilon f(m)\) less \(K_0f(s)(b+O_{r,a}(mf(m)))\). Choose r so the child weights are at most \(1/100\) of the parent weight, \(K_0\) large relative to the fixed duplication coefficients and \(f(s)\) sufficiently small last. This proves the leaf mark bound \(O_{\epsilon,a}(n f(s)+d(n/s)^\epsilon)\) and (2).

For (1) first delete all slots with maximum above B and mark their ends. This preserves every other star. Use the same induction with \(d+d_B\). All initially omitted logical edges have both ends in the final separator, so the groups have the asserted exterior property also in the original X. This proves (1). A balanced cut in logical order need not be balanced in physical order, and these profiles do not bound M.
