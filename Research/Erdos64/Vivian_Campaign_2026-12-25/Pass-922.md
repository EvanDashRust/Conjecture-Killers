# Pass 922 — Leviathan: preserve the class incidence cycles under literal boundary compression

Pass920 compressed one prescribed color cut by an actual vertex cover. Here perform the compression simultaneously for **all** cuts of a fixed partition into genuine terminal classes. Instead of keeping one new open component, keep a connected cover of the old class star by real smaller components. The underlying incidence-cycle obstruction survives. This extends Mabel II radial_banks to polynomial *physical matching rank* even when the original number of label names is superpolynomial.

## 1. Replace each actual multi-class star by a connected physical incidence network

Use the hypotheses of radial_banks §1 for a family of actual disjoint connected open regions Z_i and common label classes, **except** for the bound on each original number of labels. Retain its bounds D_i<=p<=R D_i on all proper paths between distinct classes in Z_i; z_i actual low sites; labels belong to the original exterior, which misses every Z_i. Assume D_i>=4. Let tau_i be the matching number in the actual incidence graph on the original labels L_i and ordinary sites Z_i. Take a minimum vertex cover U_i union V_i of this bipartite graph, with U_i among the labels and V_i ordinary.

Use the deletion and promotion of Pass920: retain U_i, promote V_i, discard the other original label incidences and omit the new label-label edges. Any promoted foot v sees old labels from just ONE class (otherwise an old cross-class proper price two would exist); give v that class. Fix one of its old adjacent labels as an exterior anchor. Remaining ordinary sites keep all their original degree incidences. Connected components C of Z_i minus V_i receive their full retained boundary labels. Use only components meeting at least two classes. Their proper interclass minimum is >=D_i-2 and maximum <=R D_i, via the very same at-most-two-edge extension to true old different-class labels as Pass920. All their open low counts are individually <=z_i and together <=z_i. Their actual individual strict-order condition is inherited. None is a virtual folded graph.

Put R_i for the bipartite incidence graph of these new component indices and the original classes represented at i. Then R_i is connected and contains all those classes. For every two old classes take an actual proper path between any one label of each through the connected old region. If an endpoint is deleted, remove it and start from the adjacent promoted foot of its own class. List the new labels along the resulting path in order. Every change of class between successive new labels lies through a nonempty ordinary segment: an edge directly between distinct classes would lift to an old cross-class path of length at most three. That segment is in a retained multi-class component and gives a two-edge class-component-class route in R_i. The whole list of class changes proves connectedness on classes. Every retained component meets classes and thus belongs to that same connected graph.

This handles arbitrary cover vertices and repeated visits to one class; there is no assertion that all old pairs retain a proper path in one new component. For each original i we may keep **all** those component tests, or choose a tree of R_i containing all its class nodes and no component leaves. Such a tree uses at most m_i-1 component nodes, since each component node has degree at least two (m_i original classes). If choosing a tree, retain the actual full label set of each chosen test; extra incidences do not disconnect it. All actual new open sets across the family are disjoint and miss the entire new label union. For exterior class distances take the old common actual exterior and adjoin all the used promoted sites by their one fixed original edge to the original exterior label. Its class distances increase by at most two. It misses all new open sets. This requires no purely arithmetic class connection.

## 2. Exact incidence-cycle accounting

Let J be the original class-region incidence graph; for each old region node i replace its star by the connected graph R_i (or the connected retained subnetwork just described), with exactly the same neighboring class nodes and with new private component nodes. Call the resulting class-region incidence graph J'. Every original connected component is still connected, and no old disconnected components merge. The change in the cycle rank is
```
r(J')-r(J) = sum_i (e(R_i)-v_comp(R_i)-m_i+1)
           = sum_i r(R_i) >= 0.
```
A class appearing at two or more old regions still appears at two or more new regions, because every R_i contains all the old classes. There are no new classes, so the number lambda' of classes occurring at exactly one new test is <= the old lambda. If a subnetwork is selected its own incidence graph (including all actual incidences in retained tests) has precisely the same inequalities. Thus any bound r(J')<=epsilon*lambda' implies the old bound, without assuming that actual proper paths for the different tree edges can be installed simultaneously.

## 3. Polynomial matching rank substitutes for polynomial arity

Fix R,s>=1 and 0<epsilon<1. Assume tau_i<=D_i^s instead of |L_i|<=D_i^s. From §1 the number of labels in each new test is <=tau_i, its interclass minima >=D_i-2 and maxima <=R D_i, and its low count <=z_i. Use Mabel's guarded radial_banks with ratio 2R, exponent s+1, epsilon, and scale D_i'=D_i-2. At sufficiently large D_i (in the fixed data), D_i^s<=(D_i-2)^(s+1), D_i' >=D_i/2, and exterior diameter bD_i+2 is <= b' D_i' by choosing the original b small enough and absolute threshold large enough relative to the new coefficient b'. All constants are chosen in the fixed parameters of the cited theorem, independent of N. Increase the original low-site threshold by a factor of two. The genuine exterior graph and all disjointness requirements of that theorem now hold. Consequently
```
                   r(J) <= r(J') <= epsilon*lambda' <= epsilon*lambda.
```
The same applies to any nonempty original sublist. In particular the original incidence graph has a class present in only one region in each sublist, and is a forest under the bounded-class-count choice of epsilon from radial_banks.

This is a strict strengthening when many original label names share actual sites. It also applies to the poor-class situation in Pass919: if only poor classes are present, tau_i<=23m_i (Pass920), and the polynomial matching criterion follows whenever the number of classes is polynomially bounded in D_i. The old labels need not be polynomial in that scale. This is conditional on the stated guarded class-incidence theorem, with no circular Broken Chain input. The literal compression and cycle rank inequality are finite unconditional facts.

## 4. Limits

This preserves the original class cycle rank, rather than only selecting one cut in which price growth is forced. It rules out attempting to meet the guarded class incidence constraint cheaply using huge multiplicities of labels on few physical feet. But a rich class with genuinely superpolynomial incidence matching rank is still not covered. Long exterior class diameter, unbounded price ratio, and linearly damaged regions remain outside the comparison. No uniform series-class bound follows yet. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass922.js) and [receipt](check_pass922.txt) independently test the physical all-class network and the incidence-rank replacement formula, including multiple actual components per original region.
