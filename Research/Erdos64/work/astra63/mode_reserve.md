# Positive addition with incompatible alternatives inside a local test

31 December 2026 UTC. This variant of [signed reserve growth](signed_reserve_growth.md) handles several **modes** per summand. The application can select one mode for each summand and translate the selected menus after seeing the entire list of modes. In particular no control on the price differences between the mode-dependent connectors is needed.

## 1. Statement

Fix positive integers h and k. At each i let \(A_{ij}\), \(1\le j\le k\), be nonempty finite integer sets. Subtract the individual minima, writing \(u_{ij}\) for the resulting maxima, \(u_i=\max_j u_{ij}\), \(H=\max_i u_i\), and \(U=\sum_i u_i\). Omit i with \(u_i=0\). Suppose for some fixed \(c>0\)
\[
 D_i=\sum_{j=1}^k h(A_{ij}-A_{ij}),\qquad
 |D_i|\ge c u_i,\qquad
          U/(H\log(2+H))\longrightarrow\infty.                \tag{1}
\]
Then one can select one mode \(j_i\) per i such that the true positive sum \(\sum_i A_{i j_i}\) contains a progression of bounded positive step and width \(\Omega(U)\). The constants may depend on c,h,k. We can add any fixed cost determined by the selected modes. It is not asserted that the elements of a single \(D_i\) are available choices at i.

A typical sufficient condition with \(k=2,\ h=1\) is \(|A_{i1}-A_{i2}|\ge c u_i\), since subtracting one fixed member of that difference set leaves a subset of \(D_i\). Another is the corresponding ordinary count on just one mode.

## 2. Common modulus reduction

Write \(g_i\) for the gcd of the union of the normalized menus at i. Since \(D_i\subset[-hku_i,hku_i]\cap g_i\mathbb Z\), the numbers \(g_i\) are bounded in terms of c,h,k. Indeed for \(cu_i\ge2\) use the cardinality bound, otherwise \(g_i\le u_i<2/c\). Retain a common gcd accounting for a positive fraction of U, fixing all other terms. Divide by it, renaming all quantities. Condition (1) still holds and each union now generates \(\mathbb Z\). After this reduction let \(C_0=(2hk+1)/c\), increasing it to at least one if necessary.

For \(2\le q\le H\) reduce modulo q. Then
\[
                d_i=|D_i\bmod q|\ \ge\ q u_i/(C_0 H).          \tag{2}
\]
Indeed the whole integer hull contains at most \((2hk+1)H/q\) points in one class. For any nonempty \(X\subseteq\mathbb Z/q\) of size \(x\le q/2\), some mode j has
\[
                   |X+A_{ij}|-x\ge \min(x,d_i)/(20hk).         \tag{3}
\]
To see this, suppose the largest gain over the modes is b. Every translation by an element of an individual normalized menu adds at most b new sites to X, and the same is true for the negative translation. Each translation in \(tD_i\) adds at most \(2thkb\) by the triangle inequality. For \(t=\lceil4x/d_i\rceil\), Kneser's inequality gives \(|tD_i|\ge2x\) in the cyclic group. In fact \(D_i\) generates the group, so unless the sum is full its projection modulo its stabilizer occupies at least two classes. The projected sum of t copies has at least t times half the number of classes of the summand. Lifting gives \(|tD_i|\ge td_i/2\). The overlaps of X with all its translates sum to \(x^2\), so at least one translation in \(tD_i\) adds at least \(x/2\) sites. Since \(t\le1+4x/d_i\), this proves (3).


## 3. Simultaneous choices

Partition by prefix weights into four successive reserves of weight \(U/100+O(H)\) each and two final lists of weight \(0.48U+O(H)\) each. For each reserve we choose modes so the resulting sum occupies more than half the residues modulo **every** \(2\le q\le H\). The assertion is vacuous if \(H=1\).

Choose each mode independently uniformly from the k options. For a fixed q, start with the singleton zero and keep adding the resulting menus modulo q. Until the occupancy exceeds half, call a step successful when it meets (3) with X the previous sum. Declare all later steps successful. Each conditional success probability is at least \(1/k\). If \(I_i\) denotes success and S the total weight of this reserve,
\[
     \mathbb E \exp\!\left(-\sum_i I_i u_i/H\right)
                     \le \exp(-S/(2kH)).
\]
Indeed \(1-\exp(-v)\ge v/2\) for \(0\le v\le1\), and one can iterate the conditional estimate. Except with probability at most \(\exp(-S/(4kH))\), the successful steps carry at least \(S/(4k)\) weight.

If occupancy never exceeds half, successful steps with \(x<d_i\) give multiplicative growth by at least \(1+1/(20hk)\). Their number is \(O_{h,k}(\log(2H))\), so their total weight is \(O_{h,k}(H\log(2H))\). At all other successes (2) and (3) give gain at least \(qu_i/(20hkC_0H)\). Their total weight is \(O_{c,h,k}(H)\). This contradicts the lower bound \(S/(4k)\) for large instances. A union bound over q now works by (1). Fix one good mode selection on each reserve.

Two disjoint reserves together occupy every class modulo each q, by the pigeonhole principle. This is automatic modulo one. Give two reserves to each side and use one final list per side. Within both final lists choose maximum-width modes.

## 4. Interpolation

Each final list has weight at least \(0.45U\) eventually. A side thus has width at least \(0.45U\) after all additions. Appending each final menu of width u increases cardinality by at least u: translate a largest representative of each residue modulo u upwards by u. Those residues were present already and remain present by using zero.

Consequently each side misses at most the total width of its two reserves, at most \(0.02U+O(H)\), from its integer hull. All integers from \(0.1U\) to \(0.8U\) for large instances have more representations in the two integer hulls than the total holes, so every such integer lies in the actual positive sum. Restore the common divisor, the original minima and all fixed choices. This proves §1.
