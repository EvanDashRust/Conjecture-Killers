# Polynomially many independent changes with polynomial savings

31 December 2026 UTC. The new [aggregate component estimate of Vivian 676 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md#1-a-summed-intrinsic-metric-estimate-on-disjoint-components) changes the scale of [protected switches](protected_switches.md). The essential distinction is between the **maximum length dropped in one edit**, g, and the **minimum total length of the ring needed to find an edit**, which may be much larger. After suppressing earlier changes, we can afford a bound on the latter that would have been far too large as a bound on the former. This gives a polynomial number of steps with **one fixed budget throughout**.

## 1. Result

Let \(0<\epsilon\le1\) be fixed. In a finite simple dyadic-free G of order \(n\le2N\), with N the least one-defect order (infinity allowed), suppose \(z=O(n^{1-\epsilon})\) vertices have degree below three. Delete any vertices and edges as long as the deleted vertices together with a vertex cover of the erased edges have size \(O(n^{1-\epsilon})\). Use only the resulting real graph F for cycles. There is a fixed \(\beta>0\) for which the following holds at sufficiently large n.

For **every** simple cycle C in F of length \(m\ge n^{1-\beta/100}\), with any \(O(n^\beta)\) prescribed vertices and edges on it, there is a base cycle of length b, and at least \(c n^{\beta/6}\) independent groups of changes with positive integer savings \(a_i\), satisfying
\[
             0\le m-b\le g,\qquad n^{\beta/100}\le a_i\le 2g,
               \qquad g=\lceil n^{1-\beta}\rceil .
\]
For **every subset** I of these groups there is a single simple cycle through every prescription in F of length
\[
                                b-\sum_{i\in I} a_i.
\]
These choices differ from C by \(O(n^{1-\beta/2})\) undirected edges in total, even taking the union of supports of the edits. A group replaces at most four intervals of C. No upper bound on original degrees is needed. The conclusion is about physical circuits. In particular for any integer \(0\le j\le\#\text{groups}\), at least one saving at least \(j n^{\beta/100}\) is available by changing j groups. There is no requirement that the sizes of the different savings agree.

## 2. A single edit at two distinct scales

Take one current ring as in [protected switches §2](protected_switches.md#2-a-rescaled-one-step-test), including the case of real paths joined in their **current** pairing by formal links. Let t cover all damage as above, and D bound the G-distance between sites on any one of those real paths, or between sites on the cycle for an actual cycle. Let u count all protected sites including formal ends and both ends of protected edges. Denote the real length by m'. For any integer \(200\le g\le n\), use
\[
 \begin{split}
        k&=1+u+\lceil m'/g\rceil,\qquad r=\lceil\sqrt n\rceil,\\
        A&=t+k^2(r+D),\qquad
        \delta=z/n+(A/n)^{1/3}.
 \end{split}
\]
For any integer \(s\ge1\), **either**
\[
                         m'\ll s n\delta^{1/6},                 \tag{1}
\]
**or** an operation from [the same list](protected_switches.md#2-a-rescaled-one-step-test) drops fewer than g old edges, avoiding every protected site, with each individual replacement or switch saving at least s. In this version the number of new edges is automatically less than g. We impose no further limit on the longest ear. At most one ear needs length greater than r.

If \(\delta\ge1\) or \(s>\delta^{-1/2}\), (1) holds trivially. Otherwise \(1\le s\le \delta^{-1/2}\le n^{1/12}\). Suppose no such operation is possible. Partition into \(O(k)\) bins of at most \(\lfloor g/100\rfloor\) unprotected sites as in [the contact proof](many_prescriptions.md#3-which-contacts-can-interact).

* A proper return to the same bin of cost v has displacement at most \(v+s\), for **every** v. If the bound fails its actual cost is smaller than the within-bin separation.
* For two proper rungs with strictly inverted tip orders in oppositely oriented bins, cost sum v and at least one rung of length at most r, their two within-bin gaps sum to at most \(v+2s\). Otherwise use the pairing change or, at an intersection, one of the two like-bin walks. The latter gives a single proper ear after loop erasure. Again any resulting saving already implies that the price inserted is below g.
* The two-witness rule is unchanged since \(s=o(r)\). In the four-jump move each separate switch saves more than \(20r-2r\).

This removes the need for an upper bound on a shortest path in an individual channel in order to apply either cost rule. By [the partition](many_prescriptions.md#4-intervals-with-just-one-opposite-partner) the unprotected sites are in \(O(k^2)\) pairs X,Y of disjoint intervals, allowing empty partners. There is one exceptional set H of size \(O(k^2r)\), including all protected sites. Every proper ear of length at most r with tips outside H in different bins joins partners. Intervals with nonempty partners lie more than \(50r\) inside their bins.

## 3. Two aggregate tests

Use the disjoint balls of [Pass 676 §§4–5](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md#4-make-all-the-off-ring-neighborhoods-disjoint-at-once), with end margins \(2r\) to allow the extra s. From the sources on X and Y outside H and these margins, reach off-ring sites up to distance \(\lfloor r/2\rfloor\) using no ring site after departure. If two different pairs have a common reached site we get a proper ear of cost at most r between their sources. This violates the contact rule in different bins or the displacement test in the same bin, since the source intervals in that bin are disjoint. In each ball choose one positive level through \(\lfloor r/2\rfloor-1\) minimizing the number of reached sites at that level. Stop there and induce on those reached up through that level and the two whole intervals. Denote the resulting disjoint regions by \(K_i\).

All their cuts together have a cover of size \(O(k^2r+n/r)=O(k^2r)\). Indeed take H, the margins and the final levels, whose sizes sum to \(O(n/r)\) by disjointness. An exit to the ring outside the pair from a reached site would give a proper ear of cost at most r, so its endpoint must be in H. This also accounts for direct off-ring edges from permitted sources.

Let \(p_i\) count a maximum set of vertex-disjoint paths between the partners in \(K_i\), zero if either partner is empty, and \(P=\sum p_i\). For \(p_i>0\) measure the distance across X in \(K_i\). These regions are connected, and can be made distinct components by cutting only the edges covered above. The ambient distances sum to \(O(k^2D)\), since each query stays on one real subpath. By the aggregate estimate, with total order at most n, the sum of the measured distances is
\[
                   O(k^2D+z+A^{1/3}n^{2/3})=O(n\delta).
\]

Trim each packing to proper rungs and retain those of length at most \(Q=\lceil\delta^{-1/2}\rceil\le r\), losing at most \(n/Q\) globally. Use the rank given by the count of retained tips in order along each oriented partner. On a shortest path for the measured distance split at each ring visit. Same-rail pieces of cost v change rank by at most \(v+s\). A rung of cost v changes rank by at most \(v+Q+2s+2\). Indeed the rank difference is bounded by counting retained rungs starting no later on the high side and ending strictly later on the low side. Apart from at most one tie, all invert the tested rung. Their distinct tips lie within \(v+Q+2s\) on the high side by §2. Nonempty partners in different bins cannot have adjacent ring sites. Hence
\[
          P\ll k^2+n/Q+(Q+2s+3)n\delta\ll n\delta^{1/2}.        \tag{2}
\]

Choose separators in the \(K_i\) of total size P, including tips if necessary. In each region with X nonempty take all components after separation meeting the remaining X, restore every X site and induce. This gives disjoint connected regions containing X and no other ring sites, with the common cut cover enlarged by at most P sites. For instance if X was wholly deleted take just X. Use the same aggregate estimate again for the ends of each X in its own such region. The distance sum is
\[
                   O(k^2D+z+(A+P)^{1/3}n^{2/3})
                            =O(n\delta^{1/6}).
\]
Each shortest path here has index displacement at most \(1+s\) times its length, by splitting at X visits. The sum of all X lengths is thus \(O(s n\delta^{1/6})\). Repeat **separately** for Y. Adding \(O(k^2+u)\) for endpoints and protected sites proves (1).

## 4. Fixed-budget iteration

By [the original block bound](many_prescriptions.md#2-two-distance-observations), \(D=O(n^{1-\lambda})\) suffices on all sites of C in G, with \(\lambda>0\) fixed. Choose
\[
   \beta=\tfrac1{10}\min(\epsilon,\lambda,1/4),\qquad
   l=\lfloor n^{\beta/2}\rfloor,\qquad s=\lceil n^{\beta/100}\rceil.
\]
Use [the iteration with protected formal links](protected_switches.md#3-iterating-with-the-correct-wiring) l times. After each operation delete all interiors of its **old and new** paths, keep formal links in the **new** pairing, and protect all their ends. Earlier marks stay protected throughout. Thus any new tested interval belongs to a real portion of C. The same D suffices, and uniformly
\[
    t=O(n^{1-\epsilon}+lg)=O(n^{1-\beta/2}),\qquad
    k=O(n^\beta),\qquad A=O(n^{1-\beta/2}),\qquad
    \delta=O(n^{-\beta/6}).
\]
In particular (1) would give
\[
         m'\ll n^{1-\beta/36+\beta/100}
                      =o(n^{1-\beta/100}).
\]
But \(m'\ge m-lg\ge m/2\) for large n. So every step succeeds. This is where summing **before** charging the common losses matters. Paying an extra factor \(k^2\) against all of t would not give this conclusion.

All supports are disjoint including their endpoints, and the assignment with every new state gives one physical circuit. Either at least \(l/2\) of the changes are independently usable single returns, or at least \(l/2\) are binary switches. In the latter case the joint selection has full binary rank. Apply [independent groups](switch_cubes.md), keeping at most one fixed switch in the base cycle. This gives the claimed number of groups and price bounds, since every individual replacement or switch costs fewer than g dropped old edges and saves at least s. Each step uses fewer than \(2g\) edges in its two states together.

An independent review checked the aggregate estimate, margin changes and exponents. The [controls](check_polynomial_switches.txt) concern the scale separation, support budget and aggregate estimates. [Physical ring tests](check_protected_switches.txt), [circuit checks](check_switch_cubes.txt) and [Vivian's component tests](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/check_pass_676.txt) concern the separate ingredients. There is no end-to-end formal verification.

Even with polynomially many independent choices, the savings can be large and need not fill the distance to a power. Also the theorem does not assert that a minimum graph has a cycle above the length threshold.
