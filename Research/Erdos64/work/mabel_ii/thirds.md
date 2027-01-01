# The sum of the three densities need only exceed one

1 January 2027 UTC. A finite-threshold consequence of a compactness argument. This is an alternative to the [explicit deficit certificate](deficit.md). The latter is especially useful for a third diameter much smaller than the window. Here only the third list needs a residue condition. The first two need a mesh bound and one combined count. The application to the [layer proof](layers.md) is in §6.

## 1. A single exact target

Let \(t\to\infty\), \(A,B,C\subseteq[0,t]_{\mathbb Z}\). Fix \(0<\beta\le1,\ 0<\eta<\beta\). Suppose

* A and B have their largest gaps, including to 0 and t, equal to \(o(t)\). Each is nonempty.
* \(|A|+|B|\ge(1-\beta+\eta)t\).
* For each fixed \(0<\delta\le1\),
  \[
                    |C\cap[0,\delta t]|\ge \beta\delta t-o(t).
  \]
* For every \(2\le q\le\lceil 4/\eta\rceil\) all residues modulo q occur in C at cost \(o(t)\).

Then eventually
\[
                               t\in A+B+C .                    \tag{1}
\]
One may use just a run of \(\lceil 4/\eta\rceil\) consecutive cheap prices on the third support. No large cardinality is required on a **specified** residue class of C. The conditions on C allow an arbitrary tail after some fixed positive fraction of t if the prefix estimates are imposed only up to that fraction. The proof needs the estimates down to every smaller fixed positive fraction.

This is a strict inequality result. At equality take \(m\to\infty,\ q=3m,\ t=q^2-1\). Give all three menus the residues \(0,\ldots,m-1\bmod q\) throughout \([0,t]\). Every macroscopic window has density \(1/3+o(1)\), all fixed runs occur even at the bottom, and the mesh is \(o(t)\). The target residue \(q-1\) is missed. Without the cheap residue condition even-only menus and odd t fail at density one half.

## 2. A limit keeping the relevant frequencies and the residues

Assume a sequence of misses. Put the lists \(A,B-t,C\) in \(\mathbb Z/N\) with \(N/t\to8\) and N eventually divisible by each fixed positive integer. For example take \(N=j!\lceil8t/j!\rceil\) with \(j\to\infty\) sufficiently slowly. A zero sum would be the desired integer equality, with no wrap. Write \(f_{1,N}, f_{2,N}, f_{3,N}\) for their indicators, with Fourier coefficients normalized as averages over the entire group.

Use countably many frequency coordinates. Include 1, each \(N/q\) for fixed q when defined, and one list ordering **all** frequencies by decreasing maximum of the three Fourier moduli, with arbitrary tie breaking. At ranks beyond N put zero. Map a uniform integer x to the point of the countable product of circles with coordinates \(k_N x/N\bmod1\). Use an additive circle convention. Pass to a subsequence such that each finite integer combination of coordinates either has frequency zero modulo N eventually or never does eventually. Take weak limits of the uniform measures and their three restrictions by the indicators. This needs only compact metrizability.

The uniform limit is Haar probability on the closed subgroup H cut out by the eventually zero relations. Indeed it is supported there, and every coordinate monomial has integral 1 for such a relation and 0 otherwise, by orthogonality. Translation by any member of H preserves all these integrals, hence the measure by uniform approximation by trigonometric polynomials. The other three limits are \(f_i\,d\mu_H\) with \(0\le f_i\le1\), by domination.

The vanishing finite triple average passes to
\[
                \int_{H^2} f_1(x)f_2(y)f_3(-x-y)\,dx\,dy=0 .    \tag{2}
\]
Here weak convergence alone would not justify the step. By Fourier inversion the finite average is the sum over k of the three coefficients' products. Outside the first m ranked frequencies, each modulus is at most \(\sqrt{3/m}\) by Parseval. The entire remaining absolute sum is at most \(\sqrt{3/m}\) by Cauchy–Schwarz on two factors. For fixed m the first m coordinates give distinct characters of H, since their differences have zero uniform integral. Every monomial not equal on H to any of the ranked characters has all three coefficients zero by the same tail bound, taking m arbitrarily large. The monomials restricted to H form a complete system by uniform approximation, identifying equal ones. The Fourier identity for (2) follows by \(L^2\) approximation and Cauchy–Schwarz, with absolute summability of the threefold products. This proves (2).

The first (position) coordinate \(\pi:H\to\mathbb T\) is onto. Set \(L=\ker\pi\). For every fixed q the residue coordinate maps L onto the q equally spaced values, since position and residue converge jointly to independent uniforms. This last assertion follows by counting sites in each residue in each interval of positions. We will use a more precise fact.

**Every subgroup of index q open in L is the kernel there of that residue coordinate.** For any character of the finite quotient, its lift to L agrees with some coordinate monomial restricted to L, by density of their span and character orthogonality. If the monomial has frequency sequence \(k_N\), its q-th power on H is trivial on L and so factors as an integer character of the position circle. Thus \(qk_N\equiv a\bmod N\) eventually for some fixed integer a. The implication from equality on H to the eventual relation follows from the uniform integral test. Since \(q\mid N\) eventually, \(q\mid a\). After restriction to a subsequence,
\[
                         k_N\equiv a/q+jN/q\bmod N
\]
with j fixed. On L this monomial is a power of the residue character. The finite quotient characters separate points, so the kernel of the residue coordinate is contained in the subgroup. Their indices coincide. This proves the assertion. In using it one may pass to further subsequences for finitely many characters, with H and all limiting data unchanged.

## 3. The fiber calculation

Average on a fiber of \(\pi\) by translating Haar probability of L. The resulting outer measure on positions is uniform circle measure. Equivalently one can first average every function over translations by L and then integrate it on H. This identity follows from translation invariance and Fubini, and applies also to averages with a fixed residue. Use measurable representatives throughout. Let \(a(u),b(v),c(w)\) denote the three fiber means and let \(a_j^q(u), b_j^q(v)\) be the conditional means at residue j in the same fibers. Then a.e. \(a=q^{-1}\sum_j a_j^q\), and likewise for b. The second coordinate list was already shifted by \(-t\), including in all residue indices.

Here is the compact-group fact we need. In a compact metrizable abelian group with normalized Haar measure consider three functions in \([0,1]\) of positive means \(a,b,c\), with zero triple average as in (2) at a prescribed sum. Suppose \(a+b+c>1+\tau\) for some \(\tau>0\). Then there is an open subgroup of index \(2\le q\le1/\tau\) for which **some coset mean of the first function plus some coset mean of the second is strictly greater than one**. The cosets can be chosen independently.

To prove this, let U,V,W be the positive sets of the three functions. Replace U,V by subsets of the same measure such that their pointwise sum lies inside the positivity set of the convolution of the first two functions. For a proof, take symmetric shrinking open neighborhoods of zero and average the two indicators over them. The averages converge in \(L^1\) by translation continuity, hence pointwise almost everywhere on a common subsequence. At two points of density one along that sequence the neighborhoods overlap after reflection about their sum in a set of positive measure inside both positive sets. This gives the required convolution positivity. The reflected third function vanishes almost everywhere there, by the zero average.

Consequently the sum of the reduced U,V has inner measure at most \(1-c<a+b-\tau\). Apply [Kneser's compact-group theorem, Griesmer Proposition 1.1](https://arxiv.org/pdf/1112.6403#page=1). The sum is a union of cosets of an open subgroup, and if U,V meet r,s cosets respectively, its measure is \((r+s-1)/q\). Here \(q\ge2\) since \(c>0\), and
\[
        (r+s-1)/q\le1-c<a+b-\tau,\qquad r\ge qa,\quad s\ge qb .
\]
Thus \(q<1/\tau\). The largest coset means of the two functions are at least \(qa/r,qb/s\). If they summed to at most one then
\[
                 q(a+b)\le\max(r,s)\le r+s-1<q(a+b),
\]
impossible. This proves the fact. It works on translated fibers too, with the target translated accordingly.

## 4. Return to an integer, including sparse residue representatives

Almost everywhere on \(0<u<1/8\) the numbers a and b at \(u,-u\) are the limiting local proportions of A and \(B-t\) respectively. More precisely the integrals over position intervals give the limits of counts divided by N. Conditional residue integrals give the corresponding counts divided by \(N/q\). Interval boundaries have measure zero. The means vanish off the respective closed ranges. Hence
\[
                    8\int_0^{1/8}(a(u)+b(-u))\,du
                                        \ge 1-\beta+\eta .
\]
Choose an interior u with \(a(u)+b(-u)>1-\beta+3\eta/4\). Require u and \(-u\) to be Lebesgue points for the respective means and all the finitely many residue means through \(4/\eta\) (one can include their rounded upper bound). Require also the fiberwise zero average from (2) at \(u,-u-w,w\) for almost all w. The latter follows by Fubini on the two positions and the invertible linear substitution. All these full-measure requirements are compatible with the strict inequality.

If \(a(u)=0\), then \(b(-u)>1-\beta+3\eta/4\). Choose a price of A within \(o(N)\) of \(Nu\) by the mesh hypothesis. Subtract it and the initial C prices up to \(\delta N\) from zero in the shifted coordinates. This tests a length-\(\delta N\) interval of \(B-t\) ending within \(o(N)\) of \(-Nu\). For fixed sufficiently small \(\delta>0\) the two counts sum to more than the interval size by one-sided differentiation at \(-u\) and the C premise. This gives a hit. The case \(b(-u)=0\) is symmetric.

Now both are positive. Every sufficiently small interval \([0,h]\) has average c at least \(\beta\), by the prefix premise. Thus a fixed positive fraction of it has \(c(w)>\beta-\eta/8\). Choose \(w\downarrow0\) there with the fiberwise zero property and with \(b(-u-w)\) and all the indicated conditional means tending to their values at \(-u\), by differentiation. On these translated L fibers we can use §3 with \(\tau=\eta/4\). The subgroup is a residue kernel by §2. For some bounded q and two residue classes j,k the means \(a_j^q(u),b_k^q(-u-w)\) sum to more than one. There is uniform positive slack here: the displayed contradiction in §3 gives
\[
      a_j^q(u)+b_k^q(-u-w)
        \ \ge\ q(a(u)+b(-u-w))/\max(r,s)>1+\tau
\]
for the maximizing classes, since \(\max(r,s)\le q\). Fix q,j,k on a subsequence of w and pass to its limit.

Choose \(c_N\in C\) of residue \(-j-k\bmod q\) and size \(o(N)\). In a fixed sufficiently short interval centered at \(Nu\), the proportion in A among sites of residue j, plus the proportion in \(B-t\) among sites of residue k in the opposite interval, exceeds one by fixed slack, by differentiation and the limiting counts. Translating the latter interval by \(-c_N\) costs only \(o(N)\) sites. Reflection about the required sum \(-c_N\) identifies these two residue classes bijectively. Hence some integer pair adds to \(-c_N\). Undo the translation of B. This contradicts the miss and proves (1).

## 5. Using the result on actual slots

For fixed positive margin \(\eta\) the theorem gives a uniform finite tolerance by contradiction. For instance, require gaps at most \(\epsilon t\), residues by \(\epsilon t\), and \(|C\cap[0,w]|\ge\beta w-\epsilon t\) for every integer \(0\le w\le c_0 t\), where \(c_0>0\) is fixed. For sufficiently small fixed \(\epsilon\) and sufficiently large t the conclusion follows. Otherwise take \(\epsilon\to0\) and \(t\to\infty\). The price of translation of the third set can be retained separately when testing the two windows.

For example let two comparable main nominal intervals have lengths at least \(\gamma s\), and a third menu of maximum in \([s,2s)\) satisfy the prefix and cheap-residue hypotheses on the scale s. At any target in the pair's sum interval trimmed by \(t=\lfloor\gamma s/100\rfloor\) on both sides choose two windows \([x,x+t],[y,y+t]\) with \(x+y+t\) the target. Count **just that pair of windows**, using the actual two lists translated to start at zero. Their deficits may sum to nearly \(\beta t\). Their endpoint and internal gaps still need the indicated bound. Use C unchanged through t. There is no orientation or order requirement on the third menu. Every use takes exactly one true choice from each menu.

## 6. A one-third alternative for the layer theorem

In the [layer proof](layers.md), at a true price band s one can use the full nominal ranges \([1,p_e]\) for all designated edges and require, for any **fixed** \(\alpha>1/3\), just
\[
             |A_e\cap I|\ge\alpha|I|-\epsilon p_e
                    \qquad\text{on every subinterval }I\subseteq[1,p_e].
                                                                  \tag{3}
\]
Here \(\epsilon>0\) is sufficiently small and the starting threshold sufficiently large. The remaining star test, cutoff order, terminal qualifications and price accounting are unchanged. For bounded prices below T retain the same exact comparison alternatives as there. A single common tolerance can also enforce singleton coverage below T.

To see this, take three edges in one band. In §5 use \(\beta=\alpha\), a fixed \(\eta>0\) less than \(\min(\alpha,3\alpha-1)\), and a sufficiently small trimming fraction. The combined count and mesh hypotheses follow from (3) as \(\epsilon\to0\). The initial gap is also \(o(s)\) in that limit. The [fixed-run theorem for chains](../astra63/cheap_consecutive_prices.md#1-statements) gives each fixed residue by cost \(\min A_e+o(p_e)=o(s)\) on the third slot. Apply (1) by the same contrary-sequence argument to obtain the full pair range trimmed at both ends using the third slot as well. Its excess is at least \(2s-4-3t\). Each further designated menu of the band has small gaps and adds its whole hull apart from the initial loss, keeping the charge in [layers (5)](layers.md#2-why-three-are-enough). This proves the replacement. It needs no residue assertion near the high end.

This weakens the large-scale arithmetic in the **dispersed** class. It does not replace the near-half hypothesis in the single-label reflection theorem, nor the separate condition on uncorrected groups at a common hub. All uses of (1) are on actual independent choices. The finite controls accompanying this note do not certify the compactness proof.
