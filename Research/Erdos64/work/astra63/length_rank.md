# Substitution of rank layers for growth phases

Use the definitions and hypotheses of Sections 1–3 of length_growth.md.
This replaces Section 4 of that proof and improves (4) to
\[
                  |D|\le L^{C/e}q(D)^{1+e},
                       \qquad 0<e\le1.                    \tag{R1}
\]
In particular (1) there also admits \(L^{C/\epsilon}\), and the
resulting loss for \(k+z\) is
\(\exp(O(\sqrt{\log m\log\log(4m)}))\).
This improvement is for integer counts, with the same physical
hypotheses as the growth lemma. It does not assert intervals.
The proof works with the bounded-signature hypotheses of
parity_virtual.md as well.

Precisely, retain the tie budget b and the elementary bounds on
one y class and on \(|D|\le2q(D)^2\). A nonempty family has positive
weight. Use a monotone nonnegative integer weight q superadditive
over strict nesting. It must bound the cardinality of the **union**
of all signatures (5), including zero, using at most
\(2\lceil3/e\rceil+4\) selected records. In (6)–(9) one only
needs the stated low-growth estimate (6), and closure under
choosing any one ordered sequence of strictly separated inverted
pairs before the two final anchor records. The sequences before
those two records may vary. All those signatures are physical
members of E in the ordinary setting. Work throughout with the
ambient L fixed. We can treat \(q(D)=1\) or \(q(D)\ge |D|\) immediately and so
assume \(2\le q=q(D)< |D|\le m+1\) in the main step.

## The rank and a low-cost rectangle

Write \(c\prec f\) for strict increase in both coordinates.
Take \(\rho=e/3\), \(H=\lceil1/\rho\rceil\).
For each record i with a strict successor let \(U_t(i)\)
be the set of sums of the \(\delta_{cf}\) of at most t inverted
pairs, strictly increasing **from pair to pair** in both coordinates
and all strictly preceding i. Include zero. Then
\[
                   |U_t(i)|\le q\qquad(0\le t\le H).
\]
Indeed choose one fixed strict successor and use i and that
successor as the final two records in (5). In particular there
is a \(t_i<H\) with
\[
              |U_{t_i+1}(i)|\le q^\rho |U_{t_i}(i)|.
\]
Otherwise the H increases from \(U_0(i)=\{0\}\) overshoot q.
Classify these records by \(t_i\) and the dyadic size of
\(|U_{t_i}(i)|\). There are \(O(L/e)\) classes.

In one class suppose \(g\prec B\prec h\), where both g and h
are in that class. Set \(t=t_g=t_h\) and \(Z=U_t(g)\).
Then
\[
 \begin{split}
 Z+\Delta(B)&\subseteq U_{t+1}(h),\\
 |Z+\Delta(B)|&\le 2q^\rho |Z|,\qquad
 |Z+A(B)|\le q .
 \end{split}
\]
The first inclusion uses at most one new inversion from B.
For the last bound use (5) with g and the chosen member of B
as the final two records. The argument of (9), including (6),
therefore gives
\[
                         |B|\le C_1 L q^{1+\rho}.           \tag{R2}
\]

## A polylogarithmic decomposition into nested bins

An antichain means a family with no strict ascent. Its y's
are nonincreasing in x order. The constant-y portions are
strictly nested, each of size at most its weight plus one.
The whole antichain thus costs at most \(2q\).
Charge this once for records with no strict successor globally,
and twice per class for those with no predecessor or no successor
**within** that class, testing in the full class before any
removal.

For every remaining point i let \(a_i,b_i\) be the maximum
distances **in x** from i to a strict predecessor and a strict
successor in its class, respectively. Fix dyadic scales a,b
such that \(a\le a_i<2a,\ b\le b_i<2b\). Put \(d=\min(a,b)\)
and partition x into bins of d consecutive integer coordinates.
For each nonempty bin B at these scales choose g of minimum y
among all points of the full class strictly left of the bin
and h of maximum y among those strictly right. Every point
of B has a predecessor at least d to its left and a successor
at least d to its right. Thus \(g\prec B\prec h\) and (R2) applies.

Bins of a fixed index modulo three are strictly nested.
Indeed for i in an earlier bin and j in a later one of that
color, \(x_j-x_i\ge2d\). If \(y_i\le y_j\), every predecessor
of i is a predecessor of j and every successor of j is a
successor of i. Thus \(a_j,b_i\) are both greater than \(2d\),
impossible since a or b equals d. This argument includes y ties.

There are \(O(L^3/e)\) nested families over the classes,
scale pairs and colors. In particular the weight sum of all
bins is at most \(Uq\), \(U=C_2L^3/e\). The antichains already
charged cost \(O(Uq)\) records in total. No phase branching
or iterated bisections are required.

## Induction

For \(e>1/2\) start with this full range. Then pass to successive
halved e ranges, using strong induction on q at each fixed e.
Keep only \(e\ge1/L\), since for smaller e (R1) is immediate
from \(|D|\le m+1\) and \(q(D)\ge1\). Thus \(U\le C_2L^4\).

Bins of weight greater than \(q^{1-\rho}\) are at most
\(Uq^\rho\) in number. By (R2) these and the antichains
cost at most \(C_3ULq^{1+2\rho}\). All remaining bins are
charged inductively at cost at most
\[
                      L^{C/e} U q^{1+(1-\rho)e}.
\]
Choose \(A\) absolute such that \(L^{A/3}\ge 4U\).
For \(q>L^{A/e^2}\) the latter cost is at most a quarter
of the target. Taking C large, the former cost is also at
most a quarter. For \(q\le L^{A/e^2}\) and \(e>1/2\)
the crude \(2q^2\) bound suffices, enlarging C.
For \(e\le1/2\), use (R1) at \(2e\), giving
\[
 L^{C/(2e)}q^{1+2e}
       \le L^{C/(2e)+A/e}q^{1+e}\le L^{C/e}q^{1+e}
\]
for \(C\ge2A\). This induction also works under the
bounded-signature hypothesis because the number of required
records decreases as e grows. This proves (R1).

The two applications with \(e=\epsilon/3\) in the ordinary
length-growth theorem absorb all fixed powers of L. Take
\(\epsilon=\sqrt{\log L/L}\) to obtain the stated loss.
