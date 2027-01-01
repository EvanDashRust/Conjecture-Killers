# Entropy of a disconnected weak side costs a moment at its actual labels

1 January 2027 UTC. This complements [ambient extremality](ambient_extremal.md). Disconnected private regions cost more than a count of their nonempty components. There is a simultaneous constraint at every scale on the **same boundary vertices**. No degree cap or internal path pairing is used.

## 1. A distributional bound

Let U be any [inclusion-minimal side](ambient_extremal.md#1-selection-and-the-internal-inequality) satisfying
\[
             b=|\partial_G U|\le h=u^{1-\gamma}/\lambda,
             \qquad u=|U|,\qquad 0<\gamma<1,\qquad b>0.
\]
Use \(\rho=1-\gamma\). Let \(C_i\) be the components of \(G[U]\), \(x_i=|C_i|/u\), \(x_*=\max_i x_i\). For a label \(v\in B=\partial_G U\), let \(m_v\) count the components it meets. This is at most its true number of incidences into U, even when many incidences go to one component.

For every \(0<p\le1\),
\[
 \boxed{\quad\frac1b\sum_{v\in B}(1-(1-p)^{m_v})
         \ \ge\ p\sum_i\frac{x_i}{(p+(1-p)x_i)^\gamma}
         \ \ge\ \frac{p}{(p+x_*)^\gamma} .\quad}                 \tag{1}
\]
Indeed keep each whole component independently with probability p. All exterior vertices of the new union are actual members of B. If its volume fraction is Y, its exterior size is at least \(bY^\rho\), by minimality on a nonempty proper union and by equality at zero and one. Take expectations. For the lower estimate write \(Y^\rho=Y Y^{-\gamma}\), assigning zero to the product at zero. The term from component i is \(p x_i\) times the conditional mean of \(Y^{-\gamma}\) given that i was selected. The conditional mean of Y is \(p+(1-p)x_i\). Convexity gives (1) with no concentration estimate.

## 2. Moment consequences

Use natural logarithms and \(H(x)=\sum_i x_i\ln(1/x_i)\). For every \(\rho<r<1\),
\[
 \begin{aligned}
 \frac1b\sum_v m_v^\rho
   &\ge 2^{-\gamma}\rho\gamma H(x)
                \ \ge\ 2^{-\gamma}\rho\gamma\ln(1/x_*),\\
 \frac1b\sum_v m_v^r
   &\ge\frac{2^{-\gamma}r(1-r)}{r-\rho}
                   \left(\sum_i x_i^{1+\rho-r}-1\right),\\
 \frac1b\sum_v m_v
   &\ge \sum_i x_i^\rho .
 \end{aligned}                                                    \tag{2}
\]
For the first two lines integrate (1) against \(p^{-1-r}\) on \((0,1]\), including \(r=\rho\). The left-hand contribution per label is bounded by
\[
              \int_0^1 \min(1,p m_v)p^{-1-r}\,dp
                                      \le m_v^r/(r(1-r)).
\]
For the term of i restrict to \(x_i\le p\le1\), where it is at least \(2^{-\gamma}x_i p^\rho\) before the integration weight. Divide (1) by p and take the limit at zero for the last line. In fact the last line follows by testing single components with b replaced by h when U is disconnected.

For example a bounded mean of the \(\rho\)-th powers **on B** gives a component containing a fixed positive fraction of U. A bounded mean at any higher moment in (2) gives a polynomial version since \(\sum_i x_i^{1+\rho-r}\ge x_*^{\rho-r}\). The bound on B is essential. A global mean over \(V(G)\) could give a factor \(|G|/b\). In applications the whole exterior of a large component may still be shared with numerous other components.

## 3. A separate charge using the comparison order

Suppose U consists of full sites of a dyadic-free graph and \(u+b<N\), where N is the [one-defect order](../../astra63/terminal_comparison.md#exact-reduction). Then among the labels seeing **any** nonempty collection of components, at least two different labels each have only one or two actual edges to that collection. Otherwise keep just that union, its exterior and the edges touching the union. Every vertex but at most one has degree at least three. Pruning a possible sole leaf leaves at most one bivalent, impossible. This uses the comparison below N for the entire tested graph.

Repeatedly choose one such label and remove all remaining components seeing it. Each batch has one or two components. At the last step another eligible label remains, so with k batches the number of components is at most \(2k\le2(b-1)\). For the first \(j<k\) batches the removed volume fraction \(s_j\) satisfies
\[
                     s_j> 1-\left(\frac{b-j}{h}\right)^{1/\rho}.
\]
Indeed all j selected labels are absent from the exterior of the nonempty remainder and its real exterior must exceed \(h(1-s_j)^\rho\). In particular the largest \(2j\) components together carry at least this fraction, including all components if there are fewer.

The moment bound also has a relative power consequence. At the stated order use [the count of all boundary names](../../astra63/all_boundary_names.md#1-result) in \(G[U\cup B]\) deleting B. All low sites in it belong to B and \(1/N\le 1/(u+b)\). For \(b\le u\) this gives
\[
                    \sum_i x_i^\rho\le \frac{1}{b}\sum_v m_v
                              \ll (u/b)^{1-\delta}
\]
for some absolute \(\delta>0\). Under \(u/b\to\infty\) this still permits increasingly many components with increasingly reused labels. Neither (1) nor (2) proves a connected interior or a ceiling.

[Finite checks](shared_components_check.py) and [receipt](shared_components_check.txt) screen 1,800 incidence profiles exactly at \(\gamma=1/2\) and test the moment estimates numerically on the 284 passing profiles. They model only the component and label incidences. Run `python -B shared_components_check.py` here.
