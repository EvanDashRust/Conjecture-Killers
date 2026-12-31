# A discrete variable-radius sign test without a regularity assumption

31 December 2026 UTC. This generalizes the [two-halo theorem](reflection_halos.md) to an arbitrary word of signs. No bound on the number of neighboring sign changes is needed. In particular the result applies to either sign in [the price reduction](variable_reflections.md) without first changing signs at alternate sites.

## 1. Statement

Let \(f:[1,n]_{\mathbb Z}\to\{-1,1\}\) be any word. In any sequence with \(b_*\to\infty,\ \epsilon\to0\), the number of x admitting an integer \(b\ge b_*\) with \([x-b,x+b]\subseteq[1,n]\) and
\[
             \#\{a:1\le a\le b,\ f(x+a)=f(x-a)\}\le\epsilon b     \tag{1}
\]
is \(o(n)\). The radius need not be comparable with n or with radii at other positions. It can be specified after viewing the entire word.

The continuous input is [Lacey, Theorem 1.1](https://arxiv.org/pdf/math/0008019#page=1) at \(3/2,3/2,3/4\). We use both the [real-line conclusion of the halo proof](reflection_halos.md#1-the-real-line-estimate) and this discrete inequality for finite sets of integers A,B:
\[
  \sum_{x\in\mathbb Z}
   \left(\sup_{r\ge1}\frac{1}{2r+1}
      \sum_{|j|\le r} {\bf1}_A(x+j){\bf1}_B(x-j)\right)^{3/4}
                                      \le C\sqrt{|A||B|}.        \tag{2}
\]
For (2), replace each integer by the interval of radius \(1/4\) about it. At any real center within \(1/16\) of x and variation parameter within \(1/16\) of j the two memberships hold when they do at \(x\pm j\). Integrate with symmetric radius \(r+1\). The continuous maximal average dominates the discrete one up to an absolute factor. Integrate its \(3/4\) power on the disjoint center intervals, giving (2) by the cited theorem with \(\alpha=-1\).

## 2. Positions without a small period

Fix \(0<\delta<1/100\). Use a fixed \(0<q<1\), to be made small depending on \(\delta\). Choose a sufficiently large fixed integer \(K\ge 1000/(q\delta)\), and put
\[
                        d=K!,\qquad h=2d .
\]
At a site z with the full window in the word let \(W_z=(f(z+i))_{-h\le i\le h}\). Call this site irregular if its window has no period in \([1,K]\), in the ordinary finite-word sense of equality on the overlap. Sites without the full window are left unclassified. Each particular irregular word occurs at positions separated by more than K. Let \(\iota\) reverse a word and negate every sign. This preserves irregularity.

Consider the centers satisfying (1), choosing one such radius per center. Write \(I=[x-b,x+b]\). Take first the centers for which at least \(\delta|I|\) sites in I are irregular. At all but \(o(|I|)\) sites z of I,
\[
                            W_{2x-z}=\iota W_z.                    \tag{3}
\]
Indeed trim h sites at either end and exclude every window containing one of at most \(2\epsilon b+1\) reflection errors. Here h is fixed **before** the limits.

Independently select each irregular word with probability q. Use as A all sites whose word was selected, and as B all sites whose reversed and negated word was selected. The same selections define both sets on the entire original axis. For a fixed tested x, there are at least \(\delta |I|/2\) eligible irregular sites satisfying (3). The number selected among them has mean \(\mu\ge q\delta |I|/2\) and variance at most
\[
                      (1+|I|/K)\mu
\]
by independence between different words and the separation of equal words. Thus with probability at least \(1/2\) at least \(q\delta |I|/4\) of them are selected, by Chebyshev's inequality for large enough \(b_*\). Each such z lies in A with \(2x-z\in B\). Taking expectation in (2), the right side is \(O(qn)\) since each set has expected size at most qn. Hence the number of these centers is
\[
                          O(q^{1/4}\delta^{-3/4} n).             \tag{4}
\]
The sparsity and separation are required only for the chosen window labels, not for the original signs.

## 3. The periodic part and the cell transfer

For each remaining center x take only the progression \(x+jd\), \(-m\le j\le m,\ m=\lfloor b/d\rfloor\). Test it as a section of the full word on the residue class \(x\bmod d\). Its number of same-sign reflection errors at positive j is at most \(\epsilon b=o(m)\), since d is fixed. Its number of changes of sign is at most
\[
                              \delta |I|/d+6 .                   \tag{5}
\]
In fact if \(f(u)\ne f(u+d)\) at one of these steps, every site of \([u,u+d-1]\) with a full window is irregular. Otherwise some period dividing d gives equality between the two positions, both in that window. The charged intervals for different steps are disjoint. At most \(2h=4d\) sites lack a full window. This proves (5). In particular the change fraction is \(O(\delta)+o(1)\) with an absolute coefficient even when d is very large.

Extend the signs in each full residue-class word to constant signs on unit cells, with that progression rescaled to consecutive integers. At every real center in the cell about x use radius m. The interval is in the corresponding class word. The reflection error about x itself covers at most \(2\epsilon b+1\) cells. Moving the center in that cell moves a reflected point by at most one unit. Except for a null set the sign can change only in one of the at most twice (5) cells touching a change. Thus the continuous error is \(O(\delta)+o(1)\), using only the **local** estimate on this center's own interval. No uniform condition across the rest of its residue class is needed.

Apply [the continuous halo bound](reflection_halos.md#1-the-real-line-estimate) with parameter a large absolute constant times \(\sqrt\delta\), taking \(\delta\) sufficiently small. Every remaining good center contributes a whole cell. Sum over the d residue classes, whose lengths add to n. This gives
\[
                            O(\delta^{1/8} n)                   \tag{6}
\]
centers. In (4) choose \(q=\delta^5\). First take limits with these fixed choices, then send \(\delta\) to zero. This proves §1.

## 4. A useful two-set formulation

Let F and G be finite sets in an integer interval of length \(O(n)\), with their intersection and all the uncovered positions totaling \(o(n)\). Use positions x of bounded multiplicity in the interval. At each x take a menu \(C_x\subseteq[1,b_x]\) with both \(x+C_x\subset F\) and \(x-C_x\subset G\), allowing the membership tests to have errors at \(o(b_x)\) distances uniformly. Assume \(b_x\to\infty\) uniformly and the whole test intervals lie inside. If
\[
          |C_x|\ge b_x/2-o(b_x)
\]
and F on the right half and G on the left half each have at most \(b_x/2+o(b_x)\) positions, then there are only \(o(n)\) such x. Indeed by deleting \(o(n)\) centers every interval at a remaining center contains only a vanishing fraction of intersection or uncovered points by the same maximal interval estimate as [in the price test](variable_reflections.md#3-seeing-the-same-cap-from-the-left-and-right). The assumed inequalities give (1) for the sign of membership in F. More generally it suffices that the **sum** of the available F and G counts in the indicated halves be at most \(2|C_x|+o(b_x)\). This formulation makes the needed saturation explicit even if the individual half bounds are unavailable.

The [integer checks](check_discrete_reflections.py) and [output](check_discrete_reflections.txt) verify local spacing, charge and witness identities. They do not prove the analytic estimate or the asymptotic statement.
