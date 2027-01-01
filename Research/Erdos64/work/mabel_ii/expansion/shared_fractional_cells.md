# Overlapping carriers and a second selection that can be iterated

1 January 2027 UTC. This gives two complements to [matching unions](matching_union.md). The first tests a true cut using crossing carriers, which may overlap and may extend outside the candidate. The second selects an **induced** region while discounting incomplete old cells. Its output is itself suitable as a new cell. The constants depend on one slope choice, not on the number of rounds, if the coefficient is decreased as specified at each round. A cell used in either argument may simply be a connected set of bounded order.

## 1. A physical cut certificate

Work in a finite connected graph G. A carrier has actual support \(V_i\), nonempty terminals \(C_i\subseteq V_i\) of order \(k_i\), and weight \(s_i\ge0\). Assume \(\sum_{i:x\in V_i}s_i\le1\) at every x. For a subset U set \(t_i(U)=|C_i\cap U|\), and let \(\nu(U)\) be the size of a maximum matching of actual edges between U and its complement. Use any nondecreasing nonnegative functions \(f_i\) with \(f_i(0)=0\) such that, for each partition of \(V_i\) into two parts with terminal counts \(a,b\), every vertex cover of the edges crossing there has at least \(f_i(\min(a,b))\) sites. Then
\[
                \boxed{\nu(U)\ge
                    \sum_i s_i f_i(\min(t_i(U),k_i-t_i(U))).}   \tag{1}
\]
Indeed, restrict one minimum vertex cover of the physical cut to each support. Sum using the load bound. Equality of cover and matching sizes uses just the bipartite cut graph. There is no assumption that pairs selected on different carriers admit simultaneous paths.

For instance any connected carrier permits \(f_i(j)=1\) for \(j>0\). If after deletion of \(q\le k_i/(10C)\) sites one component within the support retains at least \(k_i-Cq\) terminals, then \(f_i(j)=j/(5C)\) works at \(C\ge1\). For small q one side misses the surviving component and for larger q use \(j\le k_i/2\). If \(C_i=V_i\) and the induced graph has outside expansion profile at least \(l\, x^\rho\) on all sides of order \(x\le k_i/2\), with \(0<\rho<1,\ 0<l\le1\), use \(f_i(j)=l j^\rho/2\). Indeed on the smaller side remove its q or fewer cover sites. All remaining outgoing edges of that side end at cover sites, so \(l(j-q)_+^\rho\le q\), giving the claim.

There is also a linear transport test. For \(0<\gamma<1,\ \rho=1-\gamma\), set
\[
            Q(U)=\sum_i s_i \frac{t_i(U)(k_i-t_i(U))}{k_i}.
\]
On supports of terminal size at most T with \(f_i(j)\ge l j^\rho\), (1) gives
\[
             \nu(U)\ge l\, Q(U)/\min(T,|U|)^\gamma .            \tag{2}
\]
Here \(Q(U)\) has a direct interpretation. From each site assign mass \(s_i\) uniformly to the \(k_i\) terminals whenever the site is in \(C_i\). Unassigned mass stays at the site. The total moved from U to the outside is \(Q(U)\).

For \(0<\gamma<a<1\), put \(\lambda=T^{-\rho}/B\) for a fixed \(B\ge8\). A sufficient lower test through order \(R=T^{\rho/(a-\gamma)}\) is that the right side of (1) exceed \(\lambda |U|^\rho\) for every nonempty U of order below R. The sufficient condition via (2) when \(l=T^{-\rho}\) is
\[
                Q(U)>\frac{|U|}{B}
                             \min(1,T/|U|)^\gamma               \tag{3}
\]
at those orders. The carriers may even depend on the tested U. Indeed the [matching theorem](matching_union.md#2-the-union-theorem) with singleton cells then returns an induced graph of order \(w\ge u\ge R\), expansion \(\gtrsim_\gamma\lambda w^{-\gamma}\gtrsim_{\gamma,B} w^{-a}\), and actual low count at most \(1+\lambda u^\rho\) at a physical minimum. It has a linearly large block as in §3 there since \(\lambda R^\rho\to\infty\). The required exponents are attained without any hypothesis for larger cuts, but the test itself is additional. In (3) the required transported **fraction** can decrease with scale.

## 2. Selecting an induced set with discounts on every partial cell

Use \(0<\gamma<1,\ \rho=1-\gamma,\ c=1-2^{-\gamma},\ \omega=c/16,\ B=100/c\), and \(0<\lambda\le1/B\). Take a fractional cover by old cells \(C_i\) with \(\sum_{i:x\in C_i}s_i=1\) at **each** site. Take \(V_i=C_i\) in this part. Singletons are allowed and cells need not be disjoint. Require
\[
         |\partial_{G[C_i]} A|\ge B\lambda |A|^\rho
                  \qquad (0<|A|\le k_i/2).                      \tag{4}
\]
No old boundary size is stipulated. At each i choose any nondecreasing 1-Lipschitz function \(m_i\) on \(0,\ldots,k_i\) with
\[
                 (t-\omega k_i)_+\le m_i(t)\le t .
\]
Thus slices occupying at most \(\omega k_i\) old sites may be ignored by that cell. Set \(M(U)=\sum_i s_i m_i(t_i(U))\) and
\[
      D(U)=\{x\in U:\deg_G(x)<3\ \text{or}\ N_G(x)\not\subseteq U\}.
\]
When a nonempty set exists with \(M(U)>0\) and
\[
                             |D(U)|\le\lambda M(U)^\rho ,       \tag{5}
\]
take any inclusion-minimal such set. One can minimize inside an eligible set. Then
\[
 \boxed{\begin{gathered}
         M(U)\ge(1-c/4)|U|,\\
         |\partial_{G[U]} A|\ge(3c/16)\lambda |A|^\rho
                                 \quad(0<|A|\le |U|/2),\\
         |D(U)\cap A|\le
              |\partial_{G[U]} A|+2\lambda |U|^{-\gamma}|A| .
 \end{gathered}}                                                 \tag{6}
\]
The last inequality is at the same orders as the second. In particular the new region has a bounded ratio of actual low sites to its expansion times its order. It needs no addition of exterior vertices.

## 3. Localizing the loss of mass

Write \(u=|U|\). For arbitrary \(A\subseteq U\), write \(a=|A|\), \(z=|D(U)\cap A|\), \(T=\partial_{G[U]}A,\ q=|T|\). With \(a_i=|C_i\cap A|,\ z_i=|C_i\cap A\cap D(U)|\), the part of A in that cell outside \(D(U)\) has all its outgoing neighbors in the cell among those \(z_i\) sites and \(T\cap C_i\). At \(a_i\le k_i/2\) we have
\[
           B\lambda(a_i-z_i)^\rho\le z_i+|T\cap C_i|,\qquad
                B\lambda a_i^\rho\le 2z_i+|T\cap C_i|.
\]
Use subadditivity, \(z_i^\rho\le z_i\) for integer \(z_i\) and \(B\lambda\le1\). Thus
\[
              a-M(A)\le 2\omega a+
                     \frac{a^\gamma}{B\lambda}(2z+q) .           \tag{7}
\]
Indeed on cells where \(a_i>k_i/2\) we lose at most \(2\omega a_i\). On smaller parts use \(a_i\le a^\gamma a_i^\rho\) and sum the actual weights. Formula (7) counts old-cell damage **on A alone**, even when the split is highly unbalanced.

Apply (7) first to U. Since \(q=0,\ z\le\lambda u^\rho\), the relative loss is at most \(2\omega+2/B<c/4\). Next take \(0<a\le u/2\). The 1-Lipschitz condition and the fractional cover give \(M(U-A)\ge M(U)-a>0\). In the complement comparison only T can be newly damaged, hence
\[
             z < q+\lambda[M(U)^\rho-(M(U)-a)^\rho]
                        \le q+2\lambda u^{-\gamma}a .
\]
This proves the third line of (6). If \(q\le\lambda a^\rho\) we now have \(z\le3\lambda a^\rho\). Thus (7) gives \(M(A)\ge (1-c/4)a\), using \(2\omega+7/B<c/4\).

Take a partition \(A,T,D\) of U with no A to D edge and \(0<a\le |D|\). The same estimates hold with \(q=|T|\) as an upper bound on the actual exterior. Unless \(q>\lambda a^\rho\), compare \(A\cup T\) and \(U-A\). Their total damage is at most \(|D(U)|+2q\). Minimality and monotonicity now give
\[
 \begin{aligned}
       2q &\ge\lambda\{(1-c/4)^\rho a^\rho+(M(U)-a)^\rho-M(U)^\rho\}\\
          &\ge\lambda a^\rho\left[(1-c/4)^\rho-
                                   (2(1-c/4))^{-\gamma}\right]\\
          &\ge(3c/4)\lambda a^\rho .
 \end{aligned}
\]
For the second line use \((M-a)^\rho\ge M^\rho-a M^{-\gamma}\). The bracket equals \((3c/4)(1-c/4)^{-\gamma}\). For an arbitrary A up to half order take its actual exterior for T. If \(q\le a/2\) the opposite side has at least \(a/2\) sites, so applying this calculation to the smaller side gives the second line of (6). Otherwise it already holds.

## 4. Repetition and the surviving size gap

Starting with disjoint selections satisfying (6), add residual singletons, or take a convex combination of several such partitions. These are admissible old cells at the next coefficient whenever
\[
                   \lambda_{\rm next}\le(3c/(16B))\,\lambda .
\]
The constants in (6) are unchanged at every round. After j equal reductions the coefficient is \((3c/(16B))^j\lambda_0\). This allows arbitrary prescribed discounts in the stated range and counts a shared site with its total weight one. It gives no claim that taking successive selections makes every small cut disappear. In particular (5) can still hold on a full old cell with few true losses.

At a physical minimum, whenever \(\lambda u^\rho\to\infty\), the argument for [the actual block](matching_union.md#3-the-actual-block-and-the-exponent) applies verbatim to \(G[U]\) using (6). It supplies a block of order \(u-o(u)\). The coefficient test for the desired contradiction is \(\lambda u^{a-\gamma}\gtrsim 1\), as before. A moving-scale proof still needs a lower order criterion, for example a sufficient small-set test like (1) with \(\nu(U)\le|D(U)|\). None of the inequalities here implies that criterion in the unrestricted problem.

[Finite controls](shared_fractional_cells_check.py) and [receipt](shared_fractional_cells_check.txt) check weighted cut covers, local outgoing-edge placement and the slack constants.
