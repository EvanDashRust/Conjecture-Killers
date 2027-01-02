# Logarithmic growth of truncated prices by two shifts

2 January 2027 UTC. A second shift removes the square root from the [finite bound](inversion_flux.md). Work with the same fully matched strip on n positions per rail. The graph hypotheses are those of the [four-ear theorem](inversion_four.md#3-consecutive-powered-strips), with the same dyadic-free host, true matching, longest path and zero inversion savings. Write \(p_i\) for each selected price. For **every power of two** \(D\ge32\) with \(n\ge10^5 D^2\), we have
\[
            \boxed{\quad
                 D\,\#\{i:p_i>D/2\}
                     +D^{-1}\!\sum_{i:p_i\le D/2}p_i^2
                          \ \ge\ n/10^4 .\quad}                 \tag{1}
\]
In particular for any \(S\ge1\) let J count the powers in \([32,\min(S,\sqrt{n/10^5})]\). Then
\[
                 \boxed{\displaystyle
                    n^{-1}\sum_i\min(p_i,S)\ge J/50000 .}       \tag{2}
\]
This is a lower bound of order \(\log\min(n,S)\) at growing minimum. The argument compares only genuine single-path and single-cycle prices. It is effective without any limiting input.

## 1. Simultaneous shifts

Use the actual odd endpoint sets \(L_o,R_o\), and retain the **same** even positions \(E=\{x:p_x=2q_x\le D/2,\ x\text{ even type}\}\) with sets \(L_e,R_e\), as in [the endpoint calculation](inversion_flux.md#2-endpoint-sets-on-two-copies-of-the-integers). An even position here refers to the type of its singleton, independently of the parity of the coordinate. Put \(h=\#\{i:p_i>D/2\}\). For both \(d=D,2D\), consider the three disjoint unions from [the clean window](inversion_flux.md#3-one-clean-finite-window), using shifts d on the right endpoint sets.
Each row is separately disjoint. In particular \(q_x\le D/4\) assures both even tests. The number of missing sites over the rows, together with the high-price positions, is at most
\[
                              30D+10h
\]
by taking the two bounds of [the first calculation](inversion_flux.md#3-one-clean-finite-window) with h identical at both shifts.

If \(D h\ge n/10^4\) we are done. Otherwise at least \(n/2\) windows \([u,u+8D)\) are free of all these failures. Indeed we lose at most \(8D(30D+10h)\) starts plus a margin of \(8D\), within this allowance.

On such a window the odd endpoint sets have the same D-periodicity as before. More importantly the two shifted right even endpoint sets agree, being the complement of the **same** \(L_e\). At each k within the range \([u+D,u+6D)\), apply this agreement at \(k-D\). Thus
\[
                     {\bf1}_{R_e}(k)={\bf1}_{R_e}(k+D),
                \qquad {\bf1}_{R_e}(k)+{\bf1}_{L_e}(k)=1 .
\]
This assertion is only about the indicated finite window. It is not a general prohibition on collisions at unshifted coordinates.

## 2. Unshifted integer counts

Use the counts \(V(k),U(k)\) in [the earlier flux calculation](inversion_flux.md#4-the-finite-flux-contradiction), now with
\[
                              F_0(k)=V(k)-U(k).
\]
On the indicated range \(F_0(k)-F_0(k-1)=2{\bf1}_E(k)-1\), by the unshifted partition. The odd centers and sizes repeat at shift D and all intervening gaps are tight. Therefore the sum of \(F_0\) over the D successive cuts from \(u+3D\) through \(u+4D-1\) is a half-odd-integer times D, by the same telescoping \(l^2-j^2\) calculation. Its absolute value is at least \(D/2\).

A fixed x of price \(2q_x\) in E contributes on cuts \([x,x+q_x)\) with sign plus and \([x-q_x,x)\) with sign minus. Its contribution to the sum over the preceding D cuts is zero unless one of the two boundaries lies within distance \(q_x\) of x. There are at most \(4q_x\) integer starting positions u giving a nonzero contribution, since equality at distance \(q_x\) also cancels. Each such contribution has magnitude at most \(q_x\). Sum over the clean windows and use the triangle inequality to obtain
\[
                nD/4\le 4\sum_{x\in E} q_x^2
                                   \le \sum_{i:p_i\le D/2}p_i^2.
\]
This proves (1). In particular on any one scale, either there are many large-price sites or the **quadratic** contribution at smaller prices pays that scale.

## 3. All scales and omissions

Sum (1) over the J powers in (2). A single price p contributes at most \(4\min(p,S)\) in the first terms, and at most p in the second terms by summing \(p^2/D\) over \(D\ge 2p\). This latter contribution vanishes when \(p>S\). This proves (2).

In [the robust result](inversion_holes.md) one may now take
\[
           S_*=2^{\,\lceil100001 A\rceil+5},\qquad
                       n_*=10^5 S_*^2
\]
for its required strict bound at \(2A\). All later constants \(M,C_A\) there are \(2^{O(A)}\). In particular, with u,v as in its §4, we have the uniform result
\[
          \boxed{\displaystyle
               \frac1m\sum_i\min(p_i,S)
                 \gtrsim \ln\!\left(2+\min\!\left(S,
                           \frac{m}{1+h+uv(1+W)}\right)\right)}
\]
for \(S\ge1\). Indeed take A a sufficiently small fixed multiple of the logarithm once it is large. Below that threshold use the positive unit lower bound.

## 4. Reproduction

Run \(\texttt{python -B inversion\_check.py}\) with NetworkX for the [geometry and arithmetic controls](inversion_check.py) and [receipt](inversion_check.txt). These include 3,645 expanded four-ear traversals, 1,235 component checks on surviving permutation patterns through eight, 46,146 selections of positive boxes (1,941 with multiple simultaneous reversals), 3,364 half-integral period tests and 47,976 exact dyadic sums. The enumeration checks identities. The all-order assertions are proved above, in [the four-ear argument](inversion_four.md) and [the hole and headroom proof](inversion_holes.md). The large thresholds have not been used for graph enumeration.
