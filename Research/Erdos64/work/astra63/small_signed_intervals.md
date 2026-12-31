# Bounded-step progressions from a linear total of local paired differences

31 December 2026 UTC. A supplement to [signed reserve growth](signed_reserve_growth.md#5-why-a-small-fixed-score-fraction-needs-additional-structure). The positions of **both** alternatives of a pair may be completely uncontrolled. Only the size and diversity of their difference matter. We choose one pair in each of a collection of different summands and use a Fourier estimate to make that same choice work for an interval of targets.

## 1. Statement

Let \(H\to\infty\) and let \(A_i\) be finite nonempty sets of integers. Give some of them integer scales \(r_i\ge1\) and assume with fixed \(c,\delta>0\)
\[
    \sum_i r_i\ge cH,\qquad
           |(A_i-A_i)\cap[1,r_i]|\ge\delta r_i .
\]
Unscaled sets may be fixed at an arbitrary choice. For some constant \(\kappa=\kappa(c,\delta)>0\), suppose also
\[
                          \max_i r_i\le\kappa H/\log(2H).          \tag{1}
\]
Then \(\sum_i A_i\) contains an arithmetic progression of width \(\Omega_{c,\delta}(H)\) and positive step bounded in terms of \(\delta\) only. Its translation is not prescribed. In particular an independent interval of diverging width makes the conclusion an ordinary interval. No dense bookend is needed.

In the scale condition one may instead certify the required lower bound on the sum just on occurrences meeting (1). In a rail application with disjoint summable bins, if the actual paired changes in bin i take \(\theta B_i\) distinct magnitudes at most \(C B_i\), use \(r_i=\lceil C B_i\rceil\) with \(\delta\) decreased. For instance \(2x-a-b-h\) in [the guard construction](many_distant_choices.md#4-two-dense-end-sets-and-many-signed-choices) works at varying widths \(B_i\) when the guard cost h and within-bin distances are \(O(B_i)\).


## 2. A scale and its small divisors

Consider n sets of possible positive increments \(D_i\subseteq[1,L]\) with \(|D_i|\ge\alpha L\), \(\alpha>0\) fixed. We prove that for \(n\ge C_\alpha\log(2L)\) some choice of one increment from each in a sublist gives subset sums containing a progression of width \(\gtrsim_\alpha nL\), step bounded solely by \(\alpha\).

For each i maximize
\[
                    \sqrt d\,|D_i\cap d\mathbb Z|
\]
over positive integers d. A maximizing d has \(d\le\alpha^{-2}\) and leaves at least \(\alpha^2 L\) increments divisible by d. Retain a fixed fraction having the same d. On those sets keep these multiples and divide by d. Renaming the new list size n and the new upper bound L, a typical resulting set E satisfies
\[
          |E|\ge \lambda L,\qquad
          |E\cap q\mathbb Z|\le |E|/\sqrt q
                       \quad\text{for every }q\ge2,                \tag{2}
\]
where \(\lambda=\alpha^2\) works. The second inequality follows by comparison with \(dq\) in the original maximization. The rescaling and number losses are bounded.

For any fixed \(a>0\) there is \(\eta>0\) depending only on \(a,\lambda\) such that for each E in (2) and \(a/L\le |u|\le 1/2\),
\[
                  |E|^{-1}\sum_{s\in E}\|su\|^2\ge\eta .          \tag{3}
\]
Here \(\|\cdot\|\) is distance to the nearest integer. For bounded L this follows by compactness since (2) implies \(\gcd E=1\). Otherwise pass to a sequence with \(L\to\infty\), \(u\ge0\) and all but \(o(L)\) of the integers s of E satisfying \(\|su\|\le\epsilon\) for some \(\epsilon\downarrow0\).


Two of these good integers have difference at most \(3/\lambda\), so after subselection \(u=b/q+v\) with b and q fixed coprime, \(q\ge1\), and \(v=o(1)\). Necessarily \(L|v|\to0\). Otherwise pass to \(L|v|\) bounded below. In each residue class modulo q, the successive real values before reduction modulo one vary in steps of \(q|v|\), after subtracting the obvious integral increments from \(b/q\). The number within \(\epsilon\) of an integer is at most
\[
          (L|v|+3)(1+2\epsilon/(q|v|))=o(L),
\]
a contradiction. Now all good s are divisible by q. This contradicts (2) for \(q>1\) and the frequency lower bound for \(q=1\), proving (3).

## 3. One choice works at every center

Select \(s_i\) independently and uniformly from the respective E sets. We can fix the choices so that
\[
   U=\sum_i s_i \ge c_\lambda nL,\qquad
   \int_{1/(4L)\le |u|\le 1/2}
          \prod_i\exp(-\|s_i u\|^2)\,du
                        \ \le\ \exp(-c'_\lambda n).               \tag{4}
\]
Indeed \(\mathbb E U\ge\lambda nL/2\), so \(U\ge\lambda nL/4\) with fixed positive probability by the deterministic upper bound \(nL\). By (3) and \(1-e^{-v}\ge v/2\) for \(0\le v\le1/4\), the expected integral is at most \((1-\eta/2)^n\). Markov's inequality proves (4) for large enough n.


For each integer \(j\in[U/3,2U/3]\), use now Bernoulli choices with common inclusion probability \(p=j/U\) from this **fixed** list. With \(e(t)=\exp(2\pi\mathrm i t)\) the probability of sum j is
\[
            \int_{-1/2}^{1/2} e(-ju)
                   \prod_i(1-p+p\,e(s_i u))\,du.
\]
This identity follows by expanding and integrating each integer frequency. Uniformly in p here each factor has modulus at most \(\exp(-\|s_i u\|^2)\), by the identity for its squared modulus \(1-4p(1-p)\sin^2(\pi s_i u)\). Thus (4) bounds the outer integral absolutely. On \(|u|\le1/(4L)\) the same estimate gives an integrand bounded by
\[
             \exp(-V u^2),\qquad
             V=\sum s_i^2\in[c_\lambda^2 nL^2,nL^2].
\]
Set \(x=u\sqrt V\). For fixed large A and \(|x|\le A\), the integrand is uniformly
\[
           \exp\big(-2\pi^2 p(1-p)x^2+O_{\lambda,A}(n^{-1/2})\big).
\]
Indeed expand each logarithm at zero to second order, using \(\max_i s_i/\sqrt V=O_\lambda(n^{-1/2})\) and \(\sum_i s_i^3\le L V\). The linear term cancels by \(p U=j\). The integral over this central portion has real part at least \(c_1/\sqrt V\) for an absolute \(c_1>0\) and n large depending on \(\lambda,A\). Choose A so the remaining integral in this variable bounded by the tail of \(e^{-x^2}\) costs at most \(c_1/(3\sqrt V)\) back in u units. Finally \(n\ge C_\lambda\log(2L)\) makes the outer error in (4) negligible compared to \(1/\sqrt V\), increasing the constant if necessary.


Thus every j in the indicated interval occurs as a subset sum, with the choices \(s_i\) fixed independently of j. Restoring d proves the single-scale claim, since \(U\gtrsim_\lambda n L\) and the prior losses were bounded.

## 4. Aggregate

For each dyadic upper bound L group the records with \(L/2<r_i\le L\). Their possible positive differences in that range **or below it** have cardinality at least \(\delta L/2\) per record. Discard whole groups of size below \(C_{\delta/2}\log(2L)\). Their total score is at most a constant depending on \(\delta\) times \(\max r_i\log(2\max r_i)\). Thus by (1) at least \(cH/2\) of the summed scales remain if \(\kappa\) is sufficiently small.

Use §2 on each remaining group and then select one common progression step over groups carrying a fixed positive fraction of the remaining summed scales. The progressions add with their widths. For every selected increment simply take one realizing pair in its original \(A_i\). Choosing the smaller or larger element yields that subset-sum decision up to a fixed translation. All other menus take one fixed term. This proves §1.

This result uses the **local magnitudes** of actual pairs. It makes no assertion for a dense set of signed changes occupying a window far from zero without an upper bound on those magnitudes. It also does not let one use the same label in multiple bins when such an assembly has not been established.


[Small finite samples](check_small_signed.py) and [receipt](check_small_signed.txt) check 10,000 divisor selections and actual chosen central blocks at four scales. All 100 sampled families supplied the indicated interval after division, including 70 at nonunit steps. These tests do not prove the uniform estimate or require a probabilistic guarantee at these finite sizes.
