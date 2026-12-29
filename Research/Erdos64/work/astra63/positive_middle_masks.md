# A physical incidence bound in which every odd high degree cancels

29 December 2026 UTC. Written finite proof. It uses the order licenses of [weighted capacity](capacity_stars.md#physical-license-for-a-free-branch) and [two-loss packing](incidence_packing.md#the-projection-and-its-budget), keeping them distinct. The new point is to change the distribution on all branch masks together, using a nonnegative Fourier sum on each middle. The resulting factor at a degree-five middle is six, in place of five.

## Statement

Use disjoint sets A of branches and B of middles in a finite simple dyadic-free graph. Choose any subset of their physical incidences. Remove isolated sites, and assume at least one incidence. All degrees in the formulas refer to the chosen relation. Define
\[
 R(d)=d+1+\mathbf1_{d\ {\rm even}},\qquad
 L(d)=\begin{cases}
          1 & d=1,\\
          d+\mathbf1_{d\ {\rm odd}} & d\ge2,
       \end{cases}\qquad
 F(d)=\begin{cases}
          1 & d=1,\\
          \dfrac{d\lfloor d/2\rfloor}{\lfloor d/2\rfloor+d-1} & d\ge2 .
       \end{cases}
\]
Let \(P(A,B)=\prod_{v\in A}R(d_v)/\prod_{w\in B}L(d_w)\) and let \(e_A\) count even degrees in A, including two.

* Under the **one-free license**, \(P(A,B)\ge\max_{v\in A}R(d_v)\). This applies when there is no smaller unrestricted minimum-degree-three counterexample than the host order. It also applies at order at most the one-defect minimum N.
* Under the **two-loss license**,
\[
            \boxed{P(A,B)\ge 1+e_A+\sum_{w\in B} F(d_w).}                 \tag{1}
\]
Here, for instance, it suffices that
\(\min(|A|,\lfloor(2|B|+2)/3\rfloor)<M\) for the [two-defect minimum M](two_defect_hubs.md). It suffices in particular at order at most M.

The gain is simultaneous on all odd high degrees. Indeed
\[
               P(A,B)P(B,A)
                 =2^{n_1+n_2}
                      \prod_{\substack{d_v\ge4\\d_v\ {\rm even}}}
                                  (1+2/d_v),                       \tag{2}
\]
where \(n_i\) counts total degree-i sites on both sides. This is an equality of constants; the two orientations have separate physical comparisons.

## The physical licenses

An incidence word selects bits on the edges. If every used middle sees exactly two ones, pair its two branches. A nonempty selection gives a nonempty simple graph on the used branches by square exclusion, and each simple cycle lifts on distinct physical middle sites to twice its length. It is therefore dyadic-free.

The one-free license forbids such a selection if every used branch except possibly one has degree at least three. Prune a leaf at that one branch if needed. At order at most N this gives a smaller one-defect graph. At the unrestricted order comparison the number u of remaining sites has \(u\le|A|,\ 3u-1\le2|B|\), hence \(2u\le |A|+|B|\). If a bivalent remains, identify it in two copies, obtaining an unrestricted example on \(2u-1\) sites, with each cycle confined to one copy. With no bivalent use one copy.

The two-loss license forbids any such nonempty selection of total deficit at most two from degree three on its used branches. Their number u has \(u\le |A|,\ 3u-2\le2|B|\), so it is below M under the indicated condition. A leaf can be removed, leaving a nonempty graph with at most one bivalent. In particular the two-loss license also forbids a single free branch.

## A probability on the incidence masks

At each branch v first choose a mask \(S_v\) independently by the [pairwise independent law](capacity_product.md#proof). In odd dimension d put probability \(1/(d+1)\) on the empty mask. Otherwise take a uniform subset of size \((d+1)/2\). In positive even dimension use that construction on \(d+1\) sites, then erase one dummy. Each bit is fair, and each pair of different bits is simultaneously one with probability \(1/4\), by sampling without replacement. The probability of the empty mask is \(1/R(d)\). Let \(\mu\) denote this product distribution.

On a middle w of degree d put weight \(f_w(0)=1\) on the empty word, weight \(c_w=1/\lfloor d/2\rfloor\) on every pair when \(d\ge2\), and zero elsewhere. For an incidence mask with k ones there its character sum is
\[
     H_w(S)=\sum_x f_w(x)(-1)^{\langle S,x\rangle}
          =1+c_w\left(\binom d2-2k(d-k)\right)\ge0.                \tag{3}
\]
At degree one this is simply one. The inequality follows by maximizing \(k(d-k)\). At the empty mask the value is \(L(d)\).

Reweight the masks by
\[
                            \nu(S)=\mu(S)\prod_w H_w(S).
\]
This is a probability and **each individual branch still has its original distribution**. To verify both assertions, expand the product as a sum over incidence words x using at most one pair at each middle. Against \(\mu\) the character at x factors by branches. At any branch hit by exactly one or two ones, its expectation vanishes by the first two moments. Even if one branch carries any additional test function, no nonempty selection survives by the one-free license. Thus the total mass and any one branch marginal come from \(x=0\) alone.

Consequently \(\nu(0)=1/P(A,B)\). The all-empty event lies in each branch-empty event. This proves the one-free bound.

## Orthogonal contributions under the two-loss license

Write \(\chi_i=(-1)^{S_i}\) for an incidence i. For each even branch v use the function
\[
          B_v=R(d_v)\mathbf1_{S_v=0}-1-\sum_{i\text{ at }v}\chi_i .
\]
Under its marginal law the constant and the single-bit signs are orthonormal. The formula subtracts their projection from the first term. Thus \(B_v\) is orthogonal to each of them, has norm squared \(R(d_v)-1-d_v=1\), and takes value one at the empty mask.

We claim that under \(\nu\) the constant, the functions \(B_v\), and one normalized function per middle below form an orthonormal family. In detail,
\[
\begin{array}{ll}
 \mathbb E_\nu(\chi_i\chi_j)=0 &\text{at different middles},\\
 \mathbb E_\nu(\chi_i\chi_j)=c_w &\text{at distinct bits of the same middle }w,\\
 \mathbb E_\nu(B_v\chi_i)=0 &\text{for all }v,i,\\
 \mathbb E_\nu(B_v B_u)=0 &\text{for distinct even branches}.
\end{array}
\]

For the sign products expand (3) and toggle the specified two incidence bits in x. Every term with nonzero expectation must have all used branches at degree at least three in the toggled word. Within the middles, the two toggles can be corrected to occupancies zero or two by **dropping** at most two incidences. Indeed each odd middle of weight one or three takes one deletion; a middle of weight four takes two. If the toggled word was nonempty, no used branch could disappear, and total deficit is at most two. This is impossible. The zero word after toggling occurs only for a single pair at the same middle; its contribution is \(c_w\). Single-sign means vanish by the marginals.

For one \(B_v\) with a sign, use just one toggle. In a term of nonzero expectation branch v has at least two selected incidences if used, by orthogonality to the single signs at v. Every other used branch still has at least three. Drop one incidence at the odd middle. No branch disappears and the two-loss test applies. An all-zero toggled word is impossible. For two different \(B\)'s use no toggles. The same degree test already leaves at most two deficit units, and the empty word contributes zero by the separate marginal means under \(\mu\).

The sum of signs at w has norm squared \(d_w(1+(d_w-1)c_w)\), with norm one at degree one. Normalize this sum at each middle. The squared value of the resulting function at the all-empty event is \(F(d_w)\). Bessel's inequality applied to the indicator of that event now gives
\[
                  \nu(0)^2\left(1+e_A+\sum_w F(d_w)\right)\le\nu(0).
\]
This proves (1). No probabilistic independence under \(\nu\) across different branches was assumed.

### Extra contribution at a degree-four middle

At degree four one may improve \(F(4)=8/5\) to **2**. Replace the normalized sign sum at each such w by
\[
         \sqrt2\big(\mathbf1_{S|_w=0000}-\mathbf1_{S|_w=1111}\big).
\]
For any one four-coordinate middle, the law under \(\nu\) of its four bits is uniform reweighted by \(H_w\). To see this test a product of signs on any subset of its incidences. Expand (3), toggling that subset. Any middle occupancy there can be cut to zero or two by dropping at most two. As in the sign calculation, only the zero toggled word survives. Its value is \(f_w\) at that subset, the moment of the stated law. Thus the new function is centered and has norm one, since each of the two indicated events has probability \(4/16\).

Its sign expansion uses only products of one or three signs at that middle, since complementing the mask negates it. Each such term produces odd occupancy at the four-coordinate middle after toggling, correctable by dropping only one. Therefore the same orthogonality proof works with every other retained function, including the replacements at other degree-four middles. Its squared value at the all-empty outcome is two.

## Consequences for physical degrees

In a physical bipartite graph under the one-free license in both directions, with total truncated deficit z, take the largest degrees \(D_A,D_B\) on the two sides. Then
\[
      R(D_A)R(D_B)\ \le\ 2^z
              \prod_{\substack{d_v\ge4\\d_v\ {\rm even}}}(1+2/d_v).
\]
This counts no contribution from sites of arbitrarily large odd degree. It does not require exact capacity.

Under the two-loss license on both sides there is a simpler lower bound on the right side of (2). Since \(F(d)\ge d/3\), putting m equal to the number of selected incidences gives
\[
                  (1+e_A+m/3)(1+e_B+m/3)
                  \le 2^{n_1+n_2}
                        \prod_{\substack{d_v\ge4\\d_v\ {\rm even}}}
                              (1+2/d_v).
\]
For example in a graph attaining M with fewest edges second take any maximum cut, with b monochromatic edges. Every site has a positive crossing degree by the vertex flip. The total crossing deficit is at most \(2+2b\). Thus, writing E for the number of even crossing degrees at least four, \((1+m/3)^2\le 2^{2+2b}(3/2)^E\). This applies at every b without the three-edge hypothesis. It bounds growth when b and E are bounded, without requiring that either is bounded at a minimum.

The [three-edge application](six_even_cut.md) rules out \(E\le5\) and narrows the next case further.

The [finite arithmetic controls](check_positive_middle_masks.py) use all listed branch-mask choices on each of 96 synthetic incidence systems passing the two-loss bit tests. They check normalization, the mean and the exact second moment of the all-empty projection with the improved degree-four function. See the [receipt](check_positive_middle_masks.txt). They do not instantiate a minimum graph.
