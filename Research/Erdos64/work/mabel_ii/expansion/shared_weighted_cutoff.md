# Weighted finite extraction at arbitrary degrees and orders

1 January 2027 UTC. This strengthens [direct star extraction](../../astra63/direct_star_cutoff.md) to preserve a positive density of an **arbitrary target weight**. The purpose is to make local density arguments effective even at arbitrarily slow decay of the initial defect fraction. Only real induced subgraphs are extracted. We use the explicit stable expansion, two-round skeleton and bounded-spoke calculations of that proof. No marked slot loss, path exponent or limiting argument is an input to this extraction.

## 1. Finite lemma

Let X be finite, nonempty, simple and dyadic-free. Take any Z including the sites below degree three. Give vertices weights in \([0,1]\) and write \(w(W)\) for their sum in W. Put
\[
 D(W)=(W\cap Z)\cup\{v\in W:N_X(v)\not\subseteq W\},\qquad c(W)=|D(W)|.
\]
Fix an integer \(s\ge2^{20}\) and \(\mu\in[1/s,1/2]\), and set
\[
   \theta=s^{-5},\qquad B=s^9,\qquad K=2^{s^{40}}.
\]
Assume there is no one-defect witness of order at most \(B+3\). Suppose \(w(X)\ge2\mu |X|\) and \(|Z|\le\theta\mu |X|\). Then some nonempty W satisfies
\[
        \boxed{\quad |W|\le K,\quad w(W)\ge(\mu/2)|W|,
                       \qquad c(W)\le 2|W|/s .\quad}                \tag{1}
\]
All stars off \(D(W)\) in W are the actual X stars. Missing star means any incidence lost, irrespective of remaining degree.

For a nonempty set V of size v put
\[
      p(V)=w(V)-\mu v,\qquad
      g(V)=\theta p(V)+
             \frac{p(V)_+}{s\log_2(2v)}
                      +\frac{\theta\mu v}{2\log_2(2v)} .           \tag{2}
\]
Take an inclusion-minimal W satisfying \(c(W)\le g(W)\), starting with X. Necessarily \(p(W)\ge-\mu |W|/2\) and \(g(W)\le 2|W|/s\). The last term of (2) gives expansion even when the weight is concentrated almost entirely outside the smaller side of a cut. The middle term is important for small pieces with a large weight surplus. It prevents a single high-weight but undamaged piece from using a large negative credit in the final count.

## 2. Expansion and actual comparison sets

Write \(n=|W|\). Suppose \(n>K\), with
\[
          L=\lceil\log_2(2n)\rceil,\qquad
          R=1000s^3(L+2),\qquad \ell=\log_2 R.
\]
Thus \(L\ge s^{40}\), \(R\ge2^{71}\), \(\log_2 L\le\ell\le2\log_2 L\), and \(n\ge2^{L-2}>R^{1000}\). All comparisons of logarithms with powers below hold already at \(s=2^{20},L=s^{40}\), using monotonicity of \(x^\alpha/\log_2 x\) in the indicated ranges.

For a U in W with \(1\le u=|U|\le n/2\) and y external neighbors inside W, suppose \(y\le u/2\). Use \(V_1\) equal to U with these neighbors and \(V_2=W-U\). Both are proper. The split increases the summed damaged count by at most \(2y\). Since \(p(V_1)+p(V_2)\ge p(W)-\mu y\), the first two terms of (2) together lose at most \((\theta+1/s)\mu y\) compared with W. For the second term first replace the two smaller-set denominators by the full one. The last term gains at least \(\theta\mu u\log_2(4/3)/(2L^2)\) by \(u+y\le3n/4\). Hence
\[
       (2+(\theta+1/s)\mu)y>\theta\mu u\log_2(4/3)/(2L^2).
\]
This gives expansion at least \(1/R^2\).

Use [the explicit stable ledger](../../astra63/explicit_core_cutoff.md#making-sufficiently-large-in-the-stable-inputs-explicit) under these numerical hypotheses. Use exactly the [private pieces of the star proof](../../astra63/direct_star_cutoff.md#proper-tests-at-the-actual-stars). There is a retained working graph E with \(q\le R^{325}\) omitted sites Q and a simple 3-connected skeleton of order \(a>R^{490}\) and expansion at least \(1/(4R^2)\). The modulus H has a nontrivial odd factor, so no power-length passage including one or two joins two different anchors in E. In particular all links have nonempty interiors. The off-anchor pieces P partition the remaining sites, have order \(v_P\le20 R^2\), and see at most two exterior anchors each. Link interiors include the groups attached at their internal sites. The other pieces are the groups at individual anchors. Omit pieces having a site seeing two Q labels at total cost at most \(20R^2\binom q2\) by square exclusion. Each other piece sees a set \(Q_P\subseteq Q\) of at most \(v_P\) labels.

For any nonempty list I of different remaining pieces take V to be their union with all their adjacent anchors and Q sites. Write \(t=\sum_I v_P,\ j=|I|,\ b=|V|-t\), and
\[
          d_P=|D(W)\cap P|,\qquad x_P=d_P-\theta p(P).
\]
Then
\[
 \begin{aligned}
        b&\le2j+|\bigcup_I Q_P|,\qquad c(V)\le\sum_I d_P+b,\\
        p(V)&\ge\sum_I p(P)-\mu b .
 \end{aligned}
\]
All formerly undamaged interior stars have their actual neighbors in V. Thus whenever \(|V|<n\), minimality gives
\[
   \sum_I x_P+(1+\theta\mu)b >
       \frac{(\sum_I p(P)-\mu b)_+}{s\log_2(2|V|)}
                        +\frac{\theta\mu t}{2\log_2(2|V|)}.       \tag{3}
\]
This uses the true number of different extra sites and makes no assumptions on the weights there apart from nonnegativity.

## 3. Charging high weight and low damage

Use \(h=\lceil\sqrt L\rceil>B\), \(l_v=\log_2(2(v^2+3v))\) and
\[
                    \kappa=1/(10^4 s^{10}\ell).
\]
Further exceptional pieces are set aside in three cases.

* At \(v=v_P\le B\), set aside any piece with \(x_P<1\) and \(p(P)>10 s l_v\).
* At \(B<v<h\), set aside those with \(x_P<1/2+\kappa v\).
* At \(v\ge h\), set aside those with \(x_P<1/2+\kappa v\).

In either of the first two cases, there are fewer than v exceptional pieces at a given size v and common \(Q_P\). Otherwise take v of them in (3), so \(j=v,\ t=v^2,\ b\le3v,\ \log_2(2|V|)\le l_v\) and \(|V|<n\). In the first case the left side is less than \(5v\), while the first right term exceeds \(8v\). In the second the left side is at most \(4v+\kappa v^2\), less than \(\theta\mu v^2/(2l_v)\). For the latter inequality use \(l_v\le 4\log_2(2v)\le 4\ell\), \(\theta\mu\ge s^{-6}\) and \(v/(8s^6\log_2(2v))>10\) for \(v>B\). The bound \(\kappa\le \theta\mu/(4l_v)\) leaves enough room for \(4v\). This proves the claimed multiplicity. The total order of these two families is at most \(h^3(1+q)^h\).

In the last case there are fewer than \(R^{400}\) such pieces. With \(R^{400}\) of them one has \(|V|\le R^{404}<n\), \(\log_2(2|V|)\le405\ell\), \(b\le 2j+q\le3j\). The left side is at most \(4j+\kappa t\), strictly below \(t/(810s^6\ell)\) by \(t\ge hj\) and \(\sqrt L/(1620s^6\ell)>4\). This contradicts (3). This family's total order is at most \(20R^{402}\).

The quantity e counting Q and all pieces set aside so far satisfies
\[
     e\le q+20R^2\binom q2+h^3(1+q)^h+20R^{402}<2^{L/2}.
\]
For example \(3\log_2 h+h(1+325\ell)<L/4\). Call the remaining pieces of order at most B and \(d_P=0\) good. All other remaining pieces are called bad. Put \(\xi=10 l_B/s^4\). We have
\[
      \text{good: } x_P\ge-\xi,\qquad
      \text{bad: } x_P\ge1/2+\kappa v_P .                       \tag{4}
\]
Indeed in the small-size range either \(x_P\ge1\) or \(\theta p(P)\le\xi\). Thus positive damage gives \(x_P\ge1-\xi\), enough since \(\kappa B\le1/(10^4s)\). The weight on the good volume itself need not be distributed uniformly.

## 4. Enough good links

Write \(g_*\) for the number of good pieces, j for the number of bad pieces, \(b_*= \lfloor\log_2(B+1)\rfloor\). We have
\[
                           g_*\le b_*(a+q^2).                     \tag{5}
\]
Use [the small-piece projection](../../astra63/direct_star_cutoff.md#from-these-charges-to-an-exact-cycle). Every good piece is full at all its ordinary sites with its actual exterior incidences. Merging all exterior labels gives a duplicate or a one-defect comparison through order \(B+1\), with the zero or one contact cases impossible. Thus there is a proper power passage of length at least two between different labels. Since an anchor-to-anchor power in E is forbidden, at least one end is in Q. At any one price the projected pairs are distinct and their graph has no square, by simple lifting on the disjoint interiors. Edges inside Q cost at most \(\binom q2\); among the anchor-to-Q edges the number beyond one per anchor is at most \(\binom q2\) as well. Summing gives (5).

By minimal qualification of W, or just \(c(W)\le g(W)\) from (2), the total damage minus \(\theta p(W)\) is at most \(2n/(s(L-1))\). The omitted sites and anchors can each contribute at worst \(-\theta\). Using (4) and (5),
\[
 \tfrac12 j+\kappa\sum_{\rm bad}v_P
       \le \frac{2n}{s(L-1)}+\theta(a+e)+\xi b_*(a+q^2)
       \le \frac{2n}{s(L-1)}+\epsilon(a+q^2+e),                \tag{6}
\]
where \(\epsilon=\theta+\xi b_*<10^{-6}\). Here \(b_*\le10\log_2 s,\ l_B\le 40\log_2 s\). Hence
\[
       n\le a+e+B b_*(a+q^2)+
              10^4s^{10}\ell\left(\frac{2n}{s(L-1)}
                                     +\epsilon(a+q^2+e)\right).
\]
Since \(2\cdot10^4s^9\ell/(L-1)<1/2\), this gives \(a+q^2+e\ge n/(10^5s^{10}\ell)\). Since \(q^2+e\le 2^{1+L/2}\), we obtain
\[
               a\ge n/(10^6s^{10}\ell)>R^{998},
                 \qquad e/a<1/1000,\quad j/a<1/1000 .
\]
For the last inequality use (6), with \(4\cdot10^6s^9\ell/(L-1)+4\epsilon<1/1000\).

The remainder is the [matching, spoke and return proof](../../astra63/direct_star_cutoff.md#from-these-charges-to-an-exact-cycle). Its comparisons have the same through-order guard \(B+3\). For completeness, at most \(e+j\) links are not good. Expansion of the skeleton gives a matching of good links of size at least \(a/(24R^2)>R^{995}\). Indeed otherwise a half of the anchors avoiding matching ends and endpoints of nongood links could reach only the matching ends, violating the expansion bound. A good link has a through price at most \(B+1\), so \(H\le 2(B+1)\). Fold Q on the matched links, losing at most \((B+3)q^2\) of them to repeated labels and dyadic openings. The remaining links have the [power spoke](../../astra63/bounded_spoke.md) ending at a true Q label and giving a power price c with \(2c\) divisible by the two-part of H. If Q is empty this already contradicts the spoke assertion. The number of records for the label, the two pole potentials, the chosen through length, position and spoke cost is at most \(4q(B+3)^3\). Since \(B+3\le L\), there are more than \(R^{10}\) copies of one record.

Select two compatible links with this record as in [two-round skeleton](../../astra63/trunc_skeleton.md#choosing-two-links). Approaches to their common real label and a return missing both open parts give the [corrected residue \(2c\)](../../astra63/outside_residues.md#two-slots-and-an-actual-shared-label). Only two **actual** disjoint approaches off that label are used. The power progression from \(2c\) with period the order of two modulo the odd part of H includes an available target. Indeed
\[
                 2^{2(B+1)}(R^{40}+3(B+3))< n/R^{14}
\]
by \(2B+3+54\ell<L-2\). The stable simple return gives a forbidden physical cycle. These last size comparisons, including \(B=s^9\), use \(L\ge s^{40}\). This contradiction proves (1).

The finite test on the order \(B+3\) is explicit. In a comparison graph of order below N it is automatic for \(n>B+3\) in the contradiction, and no such test is needed if the whole graph is already of order at most K. The role of the weight was only selection of an induced graph, never assignment of prices to edges.

[Arithmetic and geometry checks](shared_weighted_check.py) with [receipt](shared_weighted_check.txt) cover 118 outer budgets, 944 piece inequalities, 6,239 weighted split tests, 3,826 reconstructed unions and 8,757 path restrictions. The large exponents are checked by bounding binary logarithms using integers. The samples check finite implications only. They do not evaluate an empty-round threshold.
