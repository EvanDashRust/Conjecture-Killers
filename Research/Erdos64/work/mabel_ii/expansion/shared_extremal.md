# Weighted extremal sides and a bounded sequence of attempts at one apex

1 January 2027 UTC. This provides a quantitative alternative to [the degree-band argument](shared_fold.md). The order of the final tests is polynomial in the inverse prescribed fractions, up to a logarithm. The initial fraction of labels allowed is singly exponentially small. No tail assumption on the other degrees is used. The tests remember a connected physical precursor with an internal expansion bound on **all** its subsets.

## 1. Extraction preserving a prescribed density

Let G be a nonempty finite simple dyadic-free graph of order \(g\le n\), where n is the ordinary minimum. Mark any set Z. For any nonempty V put
\[
 b(V)=|\{v\in V:v\in Z\ \text{or}\ \deg_G v<3\
                         \text{or}\ N_G(v)\not\subseteq V\}|.
\]
Call these sites exposed. Thus deleting exposed sites **only for defining the interior** gives an interior whose actual outside neighbors all belong to those exposed sites. Every interior site has its full star in \(G[V]\). The interior may be disconnected. Assign arbitrary fixed weights \(0\le w(x)\le1\), writing \(w(V)\) for their sum.

Fix \(0<\mu\le1/2,\ 0<\theta\le\mu/8\). With \(C=2^{340000}\) define
\[
 \begin{aligned}
 P&=\lceil4096C/(\theta\mu)\rceil,\quad L=\lceil\log_2 P\rceil,
 &S&=(P(1+L))^{12},\\
 \zeta&=\theta\mu/(8S^{1/4}),&
 f(s)&=1/(1+\ln s),\qquad \nu=\mu/2 .
 \end{aligned}
\]
Suppose \(g>S,\ w(V(G))\ge2\mu g\), G has at most one site below degree three, and \(|Z|\le\zeta g\). Then there is a connected induced \(G[V]\) of order \(m\le S\) satisfying
\[
 \begin{aligned}
 b(V)&\le\theta m^{-1/4}\big(w(V)-\mu m+\nu m f(m)\big)
                  \le\theta m^{3/4},\\
 w(V)&\ge\mu m/2,\\
 |\partial_{G[V]} A|&\ge
    \frac{\theta\mu\ln2}{6m^{1/4}(1+\ln m)^2}|A|
              \qquad(1\le |A|\le m/2).                         \tag{1}
 \end{aligned}
\]
The parenthesis on the first line is positive. The graph \(G[V]\) is inclusion-minimal for this first test with positivity. In particular the internal expansion lower bound is independent of vertex degrees.

**Existence at scale S.** Use [the full-star partition](expander_partition.md#1-partition-statement) on G with only its original low sites as marks. The order test holds since \(n\le2N-1\) for the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N when finite. Write \(I_i,A_i,Y\) for the output and \(W_i=I_i\cup A_i\). The partition bill \(B_0=|Y|+\sum |A_i|\) satisfies
\[
                 B_0\le 2 C g S^{-1/3}\ln(2S)\le\zeta g .
\]
Indeed \(\ln(2S)\le1+24L,\ S^{1/12}=P(1+L)\). The sum of \(b(W_i)\) is at most \(B_0+|Z|\), since any exposed site in the private part belongs to Z. This charges each extra mark only once in private parts. Marking Z in the partition itself could incur a factor depending on \(g/S\).

We have
\[
        \sum_i (w(W_i)-\mu |W_i|)\ge \mu g-(1+\mu)B_0
                                            \ge\mu g/2 .
\]
On the positive terms only, multiplying by \(\theta |W_i|^{-1/4}\) gives at least \(4\zeta g\) in total. Thus one \(W_i\) passes the first test with positivity. Take an inclusion-minimal qualifying subset V of it. Its order and weight satisfy the first two lines of (1).

**Minimality and internal expansion.** Write
\[
                F(W)=|W|^{-1/4}
                  \big(w(W)-\mu |W|+\nu|W| f(|W|)\big)_+ .
\]
Every proper nonempty W in V satisfies \(b(W)\ge\theta F(W)\), strictly if \(F(W)>0\). For \(A\subset V\) of size \(s\) in the tested range put \(Y'=\partial_{G[V]}A,\ y=|Y'|\). If \(s+y=m\), the desired bound is immediate. Otherwise use \(W_1=A\cup Y'\), \(W_2=V-A\). In these two tests together each site of \(Y'\) costs at most two, and every other site can be exposed only if it was originally exposed in V. Hence
\[
 \begin{aligned}
   b(V)+2y
    &\ge b(W_1)+b(W_2)\\
    &\ge\theta (F(W_1)+F(W_2))\\
    &\ge\theta F(V)+\theta m^{-1/4}
                         (\nu s(f(s)-f(m))-\mu y).
 \end{aligned}
\]
Here the weight lost on double counting is zero by nonnegativity. To see the last line first lower each coefficient to \(m^{-1/4}\) while the positive part is still present, then drop the clipping. Use that \(x f(x)\) is nondecreasing and \(f(m-s)\ge f(m)\). Finally \(f(s)-f(m)\ge\ln2/(1+\ln m)^2\), giving (1) and connectivity. This argument concerns internal expansion in the **closed** induced region. It gives no expansion estimate on its private part after removing the exposed sites.

For any fixed original Z of order at most \(\zeta g/4\), repeat the construction adding all vertices of each chosen V to Z. Stop when the total marked count exceeds \(\zeta g\). Each step adds new sites since \(b(V)<m\). The sum of the selected orders is at least \(3\zeta g/4\). The interiors are pairwise disjoint and nonadjacent since an earlier interior has its whole neighborhood in its selected V and the next interior avoids that V. Shared exposed sites are allowed.

## 2. The single-apex test

Suppose G is the ordinary order minimum, minimizing edges second, or an edge-minimized one-defect minimum. High sites have degree at least four. They are independent by edge deletion. Let H be any h high sites, with
\[
            \sum_{x\in H}\deg_G(x)\ \ge\alpha g,\qquad
                         0<\alpha\le1 .
\]
Choose \(0<\gamma\le1\) and use §1 with
\[
    \mu=\alpha/8,\quad\theta=\gamma\mu/8,\qquad
    D_*=\lfloor\theta S^{3/4}\rfloor,\qquad
    K=(4S+5)^{D_*+1}.
\]
If
\[
                            h\le\zeta g/(4K),                    \tag{2}
\]
then there are bounded connected induced regions satisfying (1), each admitting the following test. There is a simple connected dyadic-free graph \(X\) consisting of some of the actual vertices of that region with one added apex y, using actual ordinary edges and real incidences for the edges to y before their renaming. One may require all high vertices of X independent. Write m for the order of the precursor V, t for the ordinary order of X, q for the number of different ordinary neighbors of y, and d for the number of ordinary vertices below degree three in X. Then
\[
 \boxed{\quad
  \frac{\mu m}{4}\le q\le t\le m-1,\quad
      2\le d\le\theta m^{3/4}\le\gamma t,\quad
          (3/\theta)^{4/3}\le m\le S,\qquad |X|<N .
        \quad}                                                  \tag{3}
\]
The designated incidences witnessing the lower bound on q can be required to come from edges directly into **the original H** in G. These lower-bound neighbors are in the nonadjacent private interiors of §1. Over the family their total is at least \(3\mu\zeta g/16\). In particular the initial physical labels can be shared among all these tests, without paying a factor for their degrees.

**Obstructing paths in the original graph.** Put \(H_0=H\). For \(j=0,\ldots,D_*\), in G take a maximal family of simple paths between different members of \(H_j\), missing \(H_j\) internally, with disjoint open interiors and lengths among powers \(2,\ldots,S+1\). Write \(T_j\) for the union of the open interiors and \(H_{j+1}=H_j\cup T_j\). As in [the global fold](shared_fold.md#1-uniform-folding-over-all-the-remaining-components), for each price there are at most \(2|H_j|\) members. Indeed a parallel pair or a projected dyadic would lift to a genuine simple dyadic and every nonempty projection is strictly below the ordinary minimum. Consequently
\[
                |T_j|\le4(S+1)|H_j|,\qquad
                |H_{D_*+1}|\le K h\le\zeta g/4 .               \tag{4}
\]
The \(T_j\) are disjoint. The folds certify absence of cycles in a separate finite test. They supply no paths between different actual labels in G.

**Selecting a stage in each V.** Since \(h\ge1\), (2) implies \(g>2S+2\). Use weights equal to one on \(N_G(H)\), zero elsewhere. Each such site has degree at most three by high independence, so the weight sum is at least \(\alpha g/3\ge 2\mu g\). Apply §1 with \(H_{D_*+1}\) as the original additional marks. In each selected V we have
\[
                  |V\cap H_{D_*+1}|\le b(V)\le D_* .
\]
There is an index \(0\le j\le D_*\) for which \(T_j\cap V\) is empty. The stage can depend on V. Replace all the labels \(V\cap H_j\) by one site y, omitting their internal edges. There are at least \(\mu m/2-b(V)\ge\mu m/4>0\) unexposed ordinary sites with a true neighbor in H. Such neighbors are present in V by full stars. Thus \(V\cap H_j\ne\varnothing\) and the renaming leaves a connected graph.

A duplicate at y would give a length-two path in G avoiding \(T_j\) internally, contradictory to maximality. A dyadic using y would open between two actual labels of \(H_j\) unless already forbidden in G. Its price would be at most S and its open interior disjoint from \(T_j\), again impossible. Paths are tested in **G** at every stage. There is no reuse of a quotient as an ordinary subgraph of G.

At this point \(b(V)\ge1\) and \(m\ge\theta^{-4/3}\). In particular the displayed lower bound on q is at least three, by \(\theta\le\mu/8\), \(\mu\le1/8\) and the stronger \(\mu m/2-b(V)\ge3\mu m/8\). Every unexposed vertex still has all its incidences. To enforce independence of high sites, delete any edge from y to an ordinary vertex of current degree at least four. This never removes a designated H incidence, since those other ends were cubic or lower. No new low sites are made. Keep the component containing y. It retains every designated neighbor. Ordinary edges are unchanged among the retained vertices. The graph has order at most \(m\le S<N\) since \(g\le2N-1\) and \(g>2S+2\).

There are at most \(b(V)-1\) low ordinary sites, since a label was removed. If at most one such low site occurred, X itself or the result of pruning a possible sole leaf would violate N. There are at least four vertices by the degree at y, so pruning leaves a nonempty graph. Thus \(b(V)\ge3\), giving the lower order bound in (3). Finally \(\theta m^{3/4}\le\gamma\mu m/8\le\gamma t\). Summing the selected lower bounds over the private interiors proves the stated total.

## 3. Paying a small amount of degree damage instead of avoiding every hit

There is a considerably weaker sparsity requirement if we relax the middle inequality on d. Keep the parameters from §§1–2, but now take
\[
              r=\lceil 4/\theta\rceil,\qquad K'=(4S+5)^r.
\]
Assume only
\[
               h\le\zeta g/(4K').                               \tag{5}
\]
All conclusions of §2 hold with
\[
                      2\le d\le 2\theta m\le\gamma t             \tag{6}
\]
in place of the corresponding d bound in (3). Some exposed sites may be deleted before the fold.

Construct (4) only for \(j=0,\ldots,r-1\), and initially mark \(H_r\). As before select the family V. In each V the \(T_j\) are disjoint and lie entirely among the exposed sites when present. Inside \(G[V]\) they satisfy
\[
                  \sum_{j<r}\sum_{x\in V\cap T_j}
                           d_{G[V]}(x)\le4m .
\]
Indeed \(m\le S<N\), giving 2-degeneracy by the ordinary minimum. Thus for some stage j the total **internal degree** of \(V\cap T_j\) is at most \(\theta m\). It is unnecessary to bound the ambient degrees of these vertices.

Delete \(V\cap T_j\), then fold just the remaining \(V\cap H_j\). The maximality argument applies now that all the possible interior hits at that stage are absent. Every designated ordinary neighbor of an original H label in the private interior still meets that same actual label before renaming, since the deleted set is exposed and misses H. Thus the count of different designated y neighbors is unchanged. A loss of an incidence by a surviving private vertex requires an actual edge into \(V\cap T_j\), creating at most \(\theta m\) further low sites. Apply the high-neighbor trimming and take the component at y as in §2, whether or not deletion already disconnected the ordinary part. This proves (6), since \(t\ge\mu m/4\).

For the lower limit on m, already in the precursor the designated count is at least \(3\mu m/8\), at least \(3b(V)\). These are edges to at most \(b(V)\) distinct H labels, all exposed in V. One such label has degree at least three **inside V**. Also \(G[V]\) has at least two low sites by the strict comparison, pruning a possible sole leaf as before. Therefore \(b(V)\ge3\) even before using (6). The surviving designated neighbors again contribute at least \(3\mu\zeta g/16\) in total across the family.

## 4. Rates and limit

For fixed \(\alpha\), the order ceiling S for the tests is \(O_\alpha((\gamma^{-1}\ln(2/\gamma))^{12})\). The factor \(4K/\zeta\) in (2) is at most \(\exp(O_\alpha(\gamma^{-8}\ln^{10}(2/\gamma)))\). For (5) the factor \(4K'/\zeta\) is just \(\exp(O_\alpha(\gamma^{-1}\ln(2/\gamma)))\). Consequently if \(R=g/h\to\infty\) at a fixed positive incidence fraction, choose \(\gamma=C_\alpha\ln\ln R/\ln R\) with the constant sufficiently large. The graphs in §3 satisfy
\[
            |X|=O_\alpha(\ln^{12}R),\qquad
            d/t=O_\alpha(\ln\ln R/\ln R),\qquad q/t\ge\alpha/32 .
\]
The constants in the prescription of S itself are explicit. The order dependence of this argument uses the effective physical partition and the equal-price projection. No search through all such X has been conducted.

### Smaller ceiling at fixed defect fraction

If only the fraction d/t is needed, the power \(1/4\) in the minimality test can be replaced by **zero**. Use
\[
                  S=(P(1+L))^3,\qquad \zeta=\theta\mu/8.
\]
Use \(m^0=1\) in place of \(m^{-1/4}\) and \(S^{-1/4}\) throughout the proof of §1. The partition bound now follows from \(S^{1/3}=P(1+L)\). The expansion rate becomes \(\theta\mu\ln2/(6(1+\ln m)^2)\). In §2 use \(D_*=\lfloor\theta S\rfloor\) and \(b(V)\le\theta m\). The lower bound \(m\ge1/\theta\) gives \(3\mu m/8\ge3\), so the designated degree and the comparison still work. The final order floor is \(3/\theta\). In §3 the number r and the degree payment are unchanged. Thus in (5) one obtains the stronger order bound
\[
         |X|=O_\alpha(\ln^3 R),\qquad
         d/t=O_\alpha(\ln\ln R/\ln R),\qquad q/t\ge\alpha/32 .
\]
Here \(R=g/h\to\infty\), and all explicit constants are obtained by the indicated substitutions. The earlier form retains the stricter \(d\le\theta m^{3/4}\) in (3) when no hits are deleted.

The expansion in (1) holds on the physical precursors, with q guaranteed from private stars. It need not persist after the fold. Moreover (1) alone has too small an expansion rate relative to its allowed count of low sites for the [finite expanding-region exclusion](expander_finite.md#1-the-finite-result). A proof that one bounded test class (3) is empty for each prescribed positive \(\alpha\), with \(\gamma\) chosen afterwards, would exclude degree concentration. Low-defect regions with no concentration remain a separate issue.

[Finite controls](shared_extremal_check.py) and [receipt](shared_extremal_check.txt) verify 24,669 internal split tests, 28,349 stage choices through stage three, 11,401 nonempty deletion tests including 5,204 positive incidence losses, and exact integer parameter estimates. The split fixtures allow \(\theta=1\) to realize small nontrivial witnesses. The proof of the internal bound needs only \(\theta\le1\). The stage fixtures use dyadic-free graphs through order seven. Run `python -B shared_extremal_check.py` here.
