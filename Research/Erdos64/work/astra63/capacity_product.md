# An all-degree product test for physical incidences

This is a finite companion to [weighted capacity](linear_pocket.md) and the [simultaneous high-star rank test](capacity_stars.md). It uses the distance idea of [incidence packing](incidence_packing.md) with a different local label distribution. It needs only the unrestricted order comparison, with no assumption about the one- or two-defect minima. No upper degree bound, high-site independence or exact saturation is assumed.

Take a dyadic-free physical simple graph G of order m with no smaller unrestricted counterexample. Use disjoint families A of branches and B of middles with arbitrary chosen incidences between them, \(A\ne\varnothing\). Write d for incidence degree. Put
\[
 L(0)=L(1)=1,\quad L(2)=2,\quad L(3)=4,\quad L(d)=d\ (d\ge4),
\]
\[
 R(0)=1,\qquad
 R(d)=\begin{cases}d+1&d\text{ odd},\\d+2&d>0\text{ even}.\end{cases}
\]
For **every** \(p\in A\),
\[
          \boxed{\quad \prod_{b\in B} L(d_b)
                            \ \le\ \prod_{a\in A-\{p\}}R(d_a).\quad}       \tag{1}
\]
Thus one may drop the largest branch factor, keeping the actual arities of all large middles. For example the factor at a degree-four branch is six, at degree five it is six, and at degree eight it is ten. The power-of-two tag method alone would use eight, eight and sixteen.

## Proof and order check

At each middle of degree at most three take all its even subsets of incidences. At larger degree take all singletons. The product gives \(\prod L(d_b)\) incidence words. Any two different words disagree in either zero or exactly two incidences at each middle. Therefore their difference gives a nonempty physical selection with middles used as distinct two-edge paths.

Some branch other than p must see one or two differences. Otherwise the selected pairs produce a graph on the used branches with at most p below degree three. There is no loop and a duplicate would give a physical square. A dyadic in that graph would lift to twice its length in G, on distinct branches and with private distinct middles. Prune p if it is a leaf. At least one vertex remains and the only new defect could be its neighbor of degree two. For q remaining sites one has \(q\le |A|\) and \(3q-1\le2|B|\), so \(2q\le |A|+|B|\le m\) as in [the free branch check](capacity_stars.md#physical-license-for-a-free-branch). Keep the graph if all sites have degree at least three. Otherwise identify the unique bivalent in two disjoint copies, obtaining a dyadic-free graph of minimum degree three on \(2q-1<m\) sites. This is the required strict descent.

At each branch \(a\ne p\), choose a random subset \(S_a\) of its incidences, independently across branches. For \(d=0\) use the empty set. For odd d give the empty set probability \(1/(d+1)\), and otherwise choose a uniformly random subset of size \((d+1)/2\). Each coordinate has probability \(1/2\) of inclusion, and two different coordinates have joint probability \(1/4\), by counting. For positive even d use the same distribution on \(d+1\) positions, then erase a dummy coordinate. The positive shell had size at least two, so the empty-set probability is \(1/(d+2)\). The marginal and pairwise probabilities persist. In all cases the probability of the empty subset is exactly \(1/R(d)\).

Assign every incidence word X the sign
\[
                          \chi_X=(-1)^{\sum_{a\ne p}|X\cap S_a|}.
\]
For two distinct words, at a branch seeing one or two differences the corresponding sign in \(\chi_X\chi_Y\) has expectation zero by the marginal and pair probabilities. Independence across branches gives \(\mathbb E\,\chi_X\chi_Y=0\). With P words this yields
\[
                 \mathbb E\left(\sum_X\chi_X\right)^2=P .
\]
When all subsets are empty the square is \(P^2\). Nonnegativity of the other terms proves (1). In particular if (1) is violated there is an actual pair of words giving the smaller comparison above. This proof uses finite rational probabilities only.

## Degree concentration in tight or nearly tight shores

For branches of degree at least two write \(H_A=\{a:d_a\ge4\}\), and analogously \(H_B\). With
\[
           \delta=2|A|-2-m_2-2m_{\ge3}
\]
on the middle side, (1) gives
\[
       \prod_{b\in H_B}\frac{d_b}{4}
                \le 2^\delta \prod_{a\in H_A-\{p\}}
                                   \frac{R(d_a)}4 .                 \tag{2}
\]
If some branches have degree below two, the right side can be reduced by a further factor \(2^{\sum_{a\ne p}(2-d_a)_+}\). For any bipartite physical subgraph of minimum degree at least two and total deficit z the slack parameters of the two orientations sum to \(z-4\). If each part has a high site choose largest degrees \(D_A,D_B\) at p,q in the respective parts. Multiplying the two tests and cancelling the common factors gives
\[
 \boxed{\quad
        \frac{D_A D_B}{16}\le
           2^{z-4}\prod_{v\in(H_A\cup H_B)-\{p,q\}}
                      \left(1+\frac{1+\mathbf 1_{d_v\ {\rm even}}}{d_v}\right).
       \quad}                                                        \tag{3}
\]
This cancellation uses the **two separate** comparisons and does not require any compatibility between their chosen word pairs.

At four defects both slacks vanish. A single high site in one part immediately forces every high site of the opposite part to have degree four, irrespective of the total order. More generally
\[
               \log(D_A D_B/16)
                        \le (z-4)\log 2+
                          \sum_{v\in(H_A\cup H_B)-\{p,q\}}\frac2{d_v}
\]
with natural logarithms. Thus paired high-degree hubs cannot be paid for only by increasing the other high degrees. For example if all other high sites have degree at least M then their number must be at least
\[
           \frac{M}{2}\big(\log(D_A D_B/16)-(z-4)\log2\big).
\]
When one side has no high branch, the one-direction formula (2) still applies. At four defects the [subcubic strict test](capacity_rainbow.md) already rules out that case.

## Equality in the product test

If (1) is tight, every nonempty choice of branch subsets in the support of the indicated distribution must make the sign sum zero. The sum factors by middles. A middle of degree two or three contributes zero exactly when its received bits are not all equal. A larger middle contributes zero exactly when its received ones and zeros have equal counts. Thus a simultaneous choice of allowed branch subsets, not all empty, which is constant on every small middle and avoids balancing every larger even middle, would force a descent. This equality obstruction differs from the rank obstruction, which concerns the additive weighted capacity.

As with that test, a four-edge shore can be used directly only when it supplies the indicated bipartite graph or an eligible bipartite subgraph. The result does not license treating the endpoints of an internal monochromatic edge as freely restored contacts.
