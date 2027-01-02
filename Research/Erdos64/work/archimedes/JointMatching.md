# Choosing demands and contacts together

In a simple 2-connected physical graph H use a separation \((A,S,B)\), with no A,B edge. A demand is an ordered pair in \(A\times B\). It is eligible at price R when one simple physical cycle of at most R edges contains both sites. The auxiliary graph on all sites is \(J_R\). Its connectivity is denoted by \(\kappa\). Counts below may be rounded down for requested lower bounds. Each physical contact has an integer capacity K at least one.

## 1. Do not fix an orientation prematurely

For an eligible demand e let \(C(e)\subseteq S\) be the union of **all** contacts over every eligible witness. Each cycle has at least two different contacts, since the two a,b arcs are internally disjoint and each meets S. A narrower list \(C_A(e)\) consists of first S sites along either arc starting at a, over all witnesses. Allowing first sites from either end gives an intermediate list. The cardinality bound \(|S|\ge M/K\) from assigning M distinct demands needs only a real site on a cycle for that demand. The broad list is valid for that purpose. A proper excursion through A requires its two bounding contacts on **the same cycle**, which is a different test. A contact chosen on a later excursion need not be eligible as a first contact. Excluding a site from the endpoint pool never prohibits a witness path from visiting it.

Bipartite matching between A and B gives
\[
                  M_0=\min\{|A|,|B|,(\kappa-|S|)_+\}
\]
as a lower bound on the maximum number of disjoint eligible demand endpoints. Indeed a smaller bipartite cover together with S would disconnect \(J_R\) with both sides still represented. This argument uses endpoint disjointness alone.

## 2. Exact capacitated Hall test

Fix any matching D of m demands. With any one of the contact lists above, the maximum number assignable is
\[
 \begin{aligned}
 p_K(D)&=m-\max_{F\subseteq D}\left(|F|-K|\bigcup_{e\in F}C(e)|\right)\\
       &=\min_{T\subseteq S}\left(K|T|+
                    |\{e\in D:C(e)\not\subseteq T\}|\right).   \tag{1}
 \end{aligned}
\]
Use K copies of each contact and a minimum vertex cover. Partial bundles can be omitted, since every demand seeing a missing copy must already be covered. Equivalently this is the unit-demand flow with contact-to-sink capacities K. For the first form, take all demands with their entire neighborhood in T, or conversely take the union of a proposed family's lists.

If the requested integer cardinality is l, failure is **exactly** existence of F with
\[
                       |F|-K|C(F)|\ge m-l+1.
\]
In particular at positive fraction l, a one-demand deficiency is generally insufficient. In the second form there is a T with \(K|T|\le l-1\) and at most \(l-1-K|T|\) exceptional demands. Every other demand has **all** eligible contacts in T.

## 3. All matchings, one shared obstruction

Let p be the optimum number of triples \((a,b,s)\) with distinct A sites, distinct B sites, \(s\in C(a,b)\) and load at most K. For \(T\subseteq S\) let \(m(T)\) be the bipartite matching number on the demands having at least one eligible site in \(S-T\). Put
\[
                        Z_K=\min_T (K|T|+m(T)).
\]
Then \(p\le Z_K\). In fact \(Z_K\) is exactly the cost of a minimum **integral cover** with prices one on endpoint sites and K on contact sites. Fix the contact part T and cover the remaining bipartite graph.

For **any maximal** packing of size j let \(D_A,D_B\) be its two endpoint lists, \(D=D_A\cup D_B\), and T its saturated contacts. We have
\[
        |D_A|=|D_B|=j,\qquad |T|\le j/K,\qquad
             m(T)\le 2j,\qquad Z_K\le3j.                        \tag{2}
\]
A triple avoiding all three lists could be added. Therefore every short cycle meeting \(A-D_A\) and \(B-D_B\) uses **only** T among S for the broad choice. In particular at least \(M_0-2j\) different pairs with disjoint endpoints remain with that restriction, by deleting affected pairs from an auxiliary matching. All remaining witnesses still exist in H and avoid every member of \(S-T\). Thus they survive physical deletion of \(S-T\), whereas deleting T physically destroys the short-cycle relation *between those unused endpoints*. With a first-only choice, this conclusion about avoiding \(S-T\) is not licensed. A surviving cycle avoiding T is still impossible because its first contacts would survive.

For an exact optimum, replace K by individual contact budgets if desired and use the zero-one system
\[
 \max\sum x_{abs},\quad
 \sum_{b,s}x_{abs}\le1,\quad\sum_{a,s}x_{abs}\le1,\quad
 \sum_{a,b}x_{abs}\le K
\]
on eligible triples. This is a three-part matching problem. The ordinary bipartite formula (1) need not hold for simultaneous optimization. Its fractional dual has nonnegative prices \(u_a,v_b,w_s\), objective \(\sum u+\sum v+K\sum w\), subject to \(u_a+v_b+w_s\ge1\) at each eligible triple. The integral cover from (2) also bounds the fractional optimum. Thus a fractional certificate loses at most a factor three for the exponent question, without any rounding of physical paths.

## 4. A sharp result when every cycle is available

Let S be **any minimum half-balanced vertex separator** with \(h=|S|\le n/4\). For every grouping into two shores each of size at least h,
\[
                             p_1=h                               \tag{3}
\]
whenever \(R\ge\operatorname{circ}(H)\). This even holds with the first contact from either endpoint allowed. With first contact only from the A end, the proof gives at least \(h/2\) for one naming of the shores.

For every \(U\subseteq S\), at least \(|U|\) distinct vertices outside S are adjacent to U. Otherwise replace U in S by those neighbors. The restored vertices form components inside U, each of size at most h, and all other components lie in old components of \(H-S\). This is a cheaper balanced separator. By Hall choose an injection \(s\mapsto x_s\) onto outside neighbors. Assign each s one unused opposite-shore partner for \(x_s\), keeping all \(x_s\) reserved. If j of the images are in A, then \(h-j\) are in B and at least j unreserved B sites remain, with the symmetric count in A. In a 2-connected graph every edge and every distinct other vertex lie on a common simple cycle, by subdividing the edge and taking a cycle through the two specified vertices. Use edge \(sx_s\) and its assigned partner. They give the desired triple and the actual first contact from \(x_s\). A cycle in the original graph is counted at its original length. The upper bound h is immediate.

One may take \(R=n\) unconditionally here. Under P, \(\operatorname{circ}(H)\ll n^{1-\delta}\) so \(r>1-\delta\) suffices. Mere completeness of \(J_R\) does not assert that every edge and prescribed vertex share a cycle within R. This distinction prevents replacing \(R\ge\operatorname{circ}(H)\) by a smaller scale in (3) without checking the actual witnesses.

The equality identifies a genuine limit of optimization. Even perfect endpoint flexibility at this radius can supply only the number of actual sites available. Proving \(p_1\gg n^{1/2+\epsilon}\) this way would already require that many contacts. The shorter-radius obstruction in [SeparatorCongestion](SeparatorCongestion.md) uses additional physical geometry.
