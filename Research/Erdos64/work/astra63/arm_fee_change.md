# A change of penalty for approaches to labels on the old rims

29 December 2026 UTC. This is a finite counting comparison in a physical graph. No power test on the arms is assumed. It includes an entire family landing at **one site of an existing rim**. The price of changing the penalty is explicit; a growth bound on the optimum is still needed to use the comparison in isolation.

For a family \(\mathcal C\) of simple physical cycles put \(m=\sum_{C\in\mathcal C}|C|\), \(b=m-|\bigcup V(C)|\) and \(q=|\mathcal C|\). For \(f\ge2\), write
\[
                  \Phi(f)=\max_\mathcal C \{m-f(q+b)\}.
\]
Allow the empty family. Repetition of a whole cycle is useless at this penalty. Fix any maximizing family at \(f\), dropping ties of zero contribution. Its individual cycle lengths exceed \(f\), and \(q+b\le m/f\).

An arm here is a simple path from a retained rim site to a label in a set \(Z\), \(|Z|=h\). Its interior misses all original rims and all labels. Tips are distinct, avoid the labels, and the arms are otherwise disjoint except for possible repetitions of the endpoint label. The labels can be on any old rims. Let k such arms have price at least \(D\), in actual unit edges, and let \(2\le g\le f,\ D\ge16g\).

**Claim.** With an absolute constant,
\[
          k \ \le\
          O\left(h+q+b+\frac{mg}{D}\right)
               +\frac{2}{D}\Big(\Phi(g)-\Phi(f)-(f-g)(q+b)\Big).      \tag{1}
\]
In particular \(b+q\) in the first term costs only \(m/f\). At a fixed penalty this is a forest comparison. Lowering the penalty tests arms much shorter than the shortest original cycle.

To prove (1) remove all repeated sites and all labels from the ordered lists on the old rims. That removes at most \(2b+h\) occurrences, with loss at most \(2b\) arms. The remaining lists split into \(O(q+b+h)\) paths. Make disjoint bins of at most \(\lfloor D/(8g)\rfloor\) consecutive sites on those paths. There are \(O(q+b+h+mg/D)\) bins. Keep one abstract edge per remaining arm between its bin and its label. Repeated pairs retain different identities.

Remove edge-disjoint simple circuits of this bipartite multigraph until it is a forest. Include digons. At most the number of bins plus h edges are left. Each removed circuit gives a genuine additional simple cycle. Use the arms once apiece and the original rim subpath joining the two selected tips in each bin. The bin paths are pairwise disjoint and avoid all the labels. Each label on the circuit occurs just once. The cycle can meet old rims and previously added cycles at labels and bin sites, since disjointness is required **within** one circuit. No arm interior can be repeated even between these cycles.

For a removed circuit on a edges, the new cycle contributes at least \(aD\) to the length term. The number of newly repeated sites is at most
\[
                       a/2+(a/2)\lfloor D/(8g)\rfloor,
\]
covering the labels and all the used bin sites. Including the one extra cycle fee, the net gain at penalty g is at least \(aD/2\). Adding the gains to the old value \(m-g(q+b)\) proves (1).

## A range of available lengths

At the unchanged penalty \(g=f\) the estimate rules out a fraction \(\epsilon\) of such arms with \(D\gg f/\epsilon\) whenever \(h=o(\epsilon m)\). For \(D<f\), if
\[
             f^{-1}+h/m+g/D=o(\epsilon)
             \quad\text{and}\quad k\ge\epsilon m,
\]
it gives \(\Phi(g)\ge\Phi(f)+\epsilon Dm/3\) eventually. This statement uses no assumption on the order of the arms, nor that the label is off the original rims.

For any list \(f_0>f_1>\cdots>f_s\ge2\), a useful obstruction to repeated failure is
\[
   \Phi(f_0)\prod_{i=0}^{s-1}(1+\epsilon_i D_i/3)
                                           \ \le\ |V(G)|.
\]
Here it is enough to have \(k_i\ge \epsilon_i m_i\) at the optimum for \(f_i\), and to pay the stated discarded count in (1) with at most \(\epsilon_i m_i/3\), using \(g_i=f_{i+1}\). This follows by iteration since \(m_i\ge\Phi(f_i)\) and every objective is at most the order. For example a polynomial upper bound on \(|V(G)|/\Phi(f_0)\) and \(s\) sufficiently large favorable scales would force a sparse level if each \(\epsilon_iD_i\) dominates a prescribed power of that parameter.

The number of occupied sites can be much smaller than the ambient order a priori. A separate argument would be needed either to control this ratio, to localize the product estimate to a region with its own upper bound, or to derive an incompatible structure directly in the arms. Treating a high label on a cycle as a free external endpoint at the same fee is not justified.
