# An effective cutoff for the strand period test

31 December 2026 UTC. Finite version of [periods at a marked strand](branch_access_law.md). It bounds the largest exponent needed for the stationary test without first passing to a local limit. There is no dependence on the number of vertices, the maximum degree or a mixing-time estimate.

Use the same walk on the subdivided kernel with positive integral strand lengths at most B and kernel minimum degree at least three. Suppose a set of oriented designated strands of one length d has the same two signed mark positions and the same two pendant distances, through fourteen. As before, repeated choices in one strand are permitted. Write \(c_1,c_2\) for the two actual distances from the ends determined by the signs, reversing all orientations if both signs were negative. Thus the first distance is taken from a head and the other from a tail for opposite signs, and both are from tails otherwise. Let \(a=d\) for opposite signs and zero otherwise. Suppose
\[
                    \kappa=c_1+c_2+a+2
\]
is a residue of arbitrarily large powers modulo \(2d\). Let \(\alpha>0\) be a lower bound on the number of designations divided by twice the total edge count after subdivision. Use at most one designation per original edge.

## 1. A recurrence involving integers only

Set \(m=0\). Repeat the following operation \(\lceil2/\alpha\rceil+1\) times.

* Find the first \(q\) exponents j in increasing order with \(2^j> 4m+100(B+1)\) and \(2^j\equiv\kappa\pmod{2d}\), where \(q=\lceil 10^6(m+1)/\alpha^4\rceil\).
* If J is the last such exponent, put \(m=2^J\).

The final m is a sufficient distance cutoff, however large. If the kernel neighborhoods are treelike out to radius \(m+2\), some two different marks are joined by a simple path of length \(2^j-2\le m\). It is enough that the proportion of directed edges of the **subdivision** arriving at a kernel vertex with a bad neighborhood, including possible exceptional strands in that radius, is at most \(\alpha^2/100\). Only starting states at kernel vertices are tested. The required prohibition on mark paths is confined to good neighborhoods.

## 2. Finite correlation estimates

Use \(g,f,\pi,P,G_h\) of [the walk proof](branch_access_law.md#2-the-local-period-of-a-nonbacktracking-walk). Write \(g'\) for the indicator of arriving at the chosen **head** along a designation when \(a=d\), and take \(g'=g\) when \(a=0\). Use
\[
  c_h=\langle f,P^h f\rangle,\qquad
  b_h=\langle g',P^h f\rangle,\qquad
  e_h=\sqrt{\|P^{h-1}f\|^2-\|P^hf\|^2}\quad(h\ge1).
\]
Thus \(\sum_h e_h^2\le1\). Put \(\omega\) for the mass under \(\pi\) of one directed edge and \(D_h=\omega\sum_s G_h(v_s)\), summing over the designated oriented strands s with their own tails and heads. Then for \(h\ge1\),
\[
 \begin{split}
  |c_h-D_h|&\le 2e_h,\\
  |b_{h+a}-c_h|&\le 8(e_h+e_{h+d}),\\
  |c_{h+2d}-c_h|&\le 8(e_h+e_{h+d}+e_{h+2d}).                 \tag{1}
 \end{split}
\]
Indeed the total mean absolute error, summed over arriving edges at kernel vertices with weight \(\omega\), between \(P^h f\) and \(G_h\) is at most \(2e_h\) by the conditional variance calculation. The same bound holds on departing edges for \(P^{h-1}f\) against \(G_h\). The incoming averages of f at the tails give the first line. Summing the two errors on the two ends of a fixed orientation, using deterministic travel through the subdivision, gives
\[
        \omega\sum_s|G_{h+d}(w_s)-G_h(v_s)|\le 2(e_{h+d}+e_h).
\]
This proves the second line, including \(a=0\) by the simpler incoming test. Use the same inequality in the reverse orientation for the third.

## 3. Avoiding positive correlations becomes impossible

Suppose there is no required marked path. At every exponent requested by §1, \(n_j=2^j-\kappa\) is a positive multiple of \(2d\) and
\[
                                b_{n_j+a}\le\alpha^2/100
\]
by the same first-step and last-step path test as in [the strand proof](branch_access_law.md#3-recurrent-lengths-and-a-real-path). At one operation with the current m, the q intervals
\[
                                  [n_j-m,n_j+d]
\]
are disjoint and start above zero. Thus on one such interval I, \(\sum_{h\in I}e_h^2\le1/q\). Take that \(n_j\) as a new index. For every multiple z of \(2d\) in \([0,m]\), apply (1) and telescope with step \(2d\). Each error appears at most three times, and at most \(m+2\) different indices occur, all in I. Hence
\[
            c_{n_j-z}\le \alpha^2/100+24\sqrt{(m+2)/q}
                                       <\alpha^2/2.
\]
The selected index exceeds all earlier ones and is at most the updated m. Starting with zero, this constructs more than \(2/\alpha\) indices with all pair correlations less than \(\alpha^2/2\). For a stationary trajectory the square of the sum of f over these indices contradicts that bound, since \(\mu=\pi(f)\ge\alpha\) and with l indices one would have
\[
                         l^2\mu^2\le l\mu+l(l-1)\alpha^2/2 .
\]
This proves the finite implication.

For applications with a fixed fraction of bad strands one may take the maximum m over all possible choices of d, signs and witnesses, decreasing \(\alpha\) by the finite pigeonhole factor. This does not give a useful numerical threshold for a first Erdős–Gyárfás obstruction.
