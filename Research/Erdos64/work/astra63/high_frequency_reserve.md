# A progression from many signed choices at one scale with arbitrary prices

31 December 2026 UTC. We count with signs and realize only a sum of positive choices, using each summand once. A single chosen actual pair in a menu need not be close in price. In particular the allowed cost of reaching a movable part may be much larger than the local scale.

## 1. Statement

Fix a positive integer h and \(\delta>0\). Take n finite nonempty sets of integers \(A_i\), let \(T=\sum_i\operatorname{diam}A_i\) and let H grow. For each i suppose
\[
    h(A_i-A_i)\ \text{contains at least }\delta H
             \text{ distinct values in an interval of length H}.        \tag{1}
\]
Intervals may depend on i. Assume \(n/\log(2+T)\to\infty\). The ordinary sum \(\sum_i A_i\) contains an arithmetic progression of positive step at most a constant depending only on \(\delta\), and width
\[
                         \gtrsim_{h,\delta}
                        H\sqrt{n/\log(2+T)} .                    \tag{2}
\]
No restriction on the location of this progression is claimed. A separately available interval of at least the step in number of terms then fills all integers across the progression.

For instance, given a fixed positive power c, with \(n\ge d^c,\ \log(2+T)=d^{o(1)},\ H\gtrsim d\), and uniform h and \(\delta\), the width divided by d tends to infinity even if the original prices have no polynomial bound in d.

## 2. The random variable at one menu

Translate each menu to minimum zero. Subtract one least element of the list in (1) from the other elements. Thus we have a set \(D_i\subset[1,H]\) of size at least \(\delta H/2\) consisting of sums of \(2h\) positive and \(2h\) negative choices, allowing repeats and zero. We mean signed choices from the translated set, not necessarily positive numerical values on one side.


Use [the divisor and frequency test](small_signed_intervals.md#2-a-scale-and-its-small-divisors) at each \(D_i\). For clarity choose \(g_i\) maximizing \(\sqrt g\,|D_i\cap g\mathbb Z|\) among positive g. We have \(g_i\le 4/\delta^2\), and the set
\[
                  E_i=(D_i\cap g_i\mathbb Z)/g_i
\]
has size at least \(\delta^2 H/4\) with at most \(1/\sqrt q\) fraction divisible by any integer \(q\ge2\). Keep a fixed positive fraction of records with one common g, fixing all other menus to their minima. Uniformly in real t we have
\[
          |E_i|^{-1}\sum_{a\in E_i}\|ta\|^2
                      \ge c_\delta\min(1,H^2\|t\|^2),           \tag{3}
\]
where \(\|\cdot\|\) denotes distance to the nearest integer. For \(\|t\|\ge1/(4H)\) this is exactly (3) of the cited test, with L there taken to be H. For the remaining t no wrap occurs, and the size of \(E_i\) gives a mean square of order at least \(H^2\).

For each \(a\in E_i\) fix one representation
\[
                     g a=\sum_{j=1}^{2h}(p_j-q_j),\qquad
                                      p_j,q_j\in A_i .
\]
Choose a uniformly, then take one entry uniformly among the \(4h\) unsigned entries of its representation, with multiplicity. This is one actual menu value. For \(e(u)=\exp(2\pi\mathrm i u)\), denote the characteristic function of this choice by \(\phi_i(u)\).


The conditional characteristic function \(\phi_{i,a}(u)\) has squared-modulus deficit the average of \(1-\cos(2\pi u(b-b'))\) over all ordered pairs of entries. The \(2h\) displayed differences alone give a lower bound \(c_h\|u g a\|^2\), by \(1-\cos(2\pi v)\ge8\|v\|^2\), Cauchy's inequality and the triangle inequality. Since \(1-|z|\ge(1-|z|^2)/2\) on the unit disk, averaging gives
\[
                  |\phi_i(u)|\le
         \exp\bigl(-c_{h,\delta}\min(1,H^2\|g u\|^2)\bigr).
\]
Consequently taking the choices independently, the sum distribution \((p_k)_{k\in\mathbb Z}\), supported on \([0,T]\), has transform
\[
      \Phi(u)=\sum_k p_k e(ku),\qquad
              |\Phi(u)|\le\exp(-c n\min(1,H^2\|g u\|^2))        \tag{4}
\]
for another \(c>0\). No repeated choice or difference has been inserted into this sum.

## 3. A short Fourier argument at a maximum

Let \(a\) now be a residue of a maximum \(p_k\), and put \(x_j=p_{a+gj}\). Its transform is
\[
       \Psi(v)=\sum_j x_j e(jv)
          =\frac1g\sum_{b=0}^{g-1}
              e(-a(v+b)/g)\Phi((v+b)/g).
\]
Choose a large fixed C depending on c and put
\[
                          \tau=H^{-1}\sqrt{C\log(2+T)/n}.
\]
By (4), \(|\Psi(v)|\le (2+T)^{-5}\) for \(\tau\le\|v\|\le 1/2\) eventually. In particular the bound does not lose a factor proportional to the physical support length.


Take a fixed twice continuously differentiable cutoff \(\chi\) valued in \([0,1]\), equal to one on \([-1,1]\) and zero off \([-2,2]\). Let \(K_j\) be the Fourier coefficients of \(v\mapsto\chi(v/\tau)\) on \([-1/2,1/2]\). Then
\[
                   \sum_j |K_{j+1}-K_j|\lesssim\tau .
\]
Indeed the difference is
\[
             \tau\int_{-2}^2 \chi(z)(e(-\tau z)-1)e(-j\tau z)\,dz .
\]
It is \(O(\tau^2)\), and also \(O(\tau^2/(j\tau)^2)\) at \(j\ne0\) by two integrations by parts. The sum gives the bound.

Multiplication by this cutoff in the transform changes each coefficient by at most \((2+T)^{-5}\). The new coefficient list is \(K*x\). Hence
\[
 \sup_j|x_{j+1}-x_j|\lesssim
          \tau\|x\|_\infty+2(2+T)^{-5}\lesssim \tau\|x\|_\infty .
\]
For the last bound use \(\|x\|_\infty\ge 1/(T+1)\) and \(T\gtrsim_{h,\delta} nH\) from (1), which imply \(\tau\gtrsim_{h,\delta}1/T\). Starting at a maximum, at least a fixed positive multiple of \(1/\tau\) consecutive coefficients are positive. They are actual sums on the indicated grid. This proves (2) after restoring the translations.

The application here does not need an asymptotic normal distribution of the summands or a uniform bound on their ratio of maximum to minimum. In particular widely separated prices can be chosen to represent a single short signed change.


## 4. Adaptive menus and two concentrated end sets

We give two variants for allocation without reusing a label. In the first, suppose n summands may be **selected successively**. Conditional on all previous selections there is a master menu at the next step satisfying (1) with the same H,h,\(\delta\). We need not retain the entire menu. We can choose just the entries in one representation of a difference of two values witnessing (1), thereby using at most \(4h\) entries from that menu. These retained entries must be genuine alternatives freely summable with all earlier and later retained menus. Suppose T is now any uniform upper bound for the summed diameters. Then the conclusion of §1 still holds, for some actual selection.

Here is the change. At any one step maximize over g as in §2, without passing to a sublist, and let G be a fixed common multiple of every possible g. Conditional on the preceding outcomes choose a uniformly in the resulting \(E_i\). Keep its \(4h\) entries as one small menu. Their uniform characteristic function, denoted by \(\phi_i\), satisfies
\[
    \mathbb E[|\phi_i(u)|\mid\text{earlier choices}]
                    \le\exp(-c\min(1,H^2\|G u\|^2)).
\]
The proof in §2 bounded the mean of the conditional absolute values themselves. Use \(\|G u\|\le (G/g)\|g u\|\), modifying c. Consequently
\[
                   \mathbb E\prod_i|\phi_i(u)|
                        \le\exp(-cn\min(1,H^2\|G u\|^2)).
\]
Translations of individual menus have no effect on this bound. The expected integral of the absolute product on \(\|Gu\|\ge\tau\) is at most \((2+T)^{-5}\). Take one actual realization with at most this error. Project to residues modulo G as in §3. The upper bound for the integral of the absolute transform off the central arc still holds, by changing variables on each of the G arcs separately. That was all the proof used.



For the second variant take in addition two fixed, independent summands each containing at least \(qH\) different entries, \(0<q\le1\). Suppose all n selected menus and the two extra ones have diameters \(O(H)\) each with fixed constants, and
\[
                          n/\log(2/q)\to\infty .
\]
No hypothesis on \(\log H\) is needed. Then one can still obtain width \(\omega(H)\) on a fixed bounded step.

Indeed use the uniform distributions on those two extra menus. Their transforms \(\phi',\phi''\) satisfy
\[
               \int_0^1|\phi'(u)\phi''(u)|\,du\le 1/(qH)
\]
by Cauchy and orthogonality. Take
\[
                     \tau=H^{-1}\sqrt{C\log(2n/q)/n}=o(1/H).
\]
By the first variant including these extra factors, the expected high-frequency integral is at most
\[
                   (2n/q)^{-5}/(qH)=o(1/(nH)).
\]
Choose a realization attaining this bound. In the residue class of a maximum, \(\|x\|_\infty\gtrsim1/(nH)\). Apply the difference estimate of §3 to **the smoothed list** \(K*x\) only, then compare the two pointwise errors once at the beginning and end of an interval. Explicitly for integer l,
\[
                |x_{j+l}-x_j|
                  \le C_1|l|\tau\|x\|_\infty+o(\|x\|_\infty).
\]
Taking j at a maximum and \(|l|\le 1/(3 C_1\tau)\) proves the assertion. Summing an individual high-frequency error separately over l steps would lose a factor that is unavailable here.


The [finite numerical controls](check_high_frequency.py) and [receipt](check_high_frequency.txt) test the signed change attenuation, the residue transform identity and examples of actual positive sumsets. They do not certify the analytic estimate.
