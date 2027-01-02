# One simultaneous payment for a family of actual visits

2 January 2027 UTC. Conditional on [ApexSections](ApexSections.md). This uses neither a detour-ratio hypothesis nor a bound on the incidences at a deleted label. It is intended to complement, not replace, the marker-count demand in [Archimedes PairAllocation](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/PairAllocation.md). It bounds actual length on compatible visits. Repeated alternative passages over one ordinary support require a different count.

## 1. Objects

Take a simple dyadic-free host of order n through \(2N\), or a test of that order containing the following ordinary pieces with their true label incidences. Take a set Y of h sites, and different components \(F_i\) of its deletion. Count \(z_i\) sites in \(F_i\) below degree three **before** deleting Y. Let \(c_i=\max(3,\operatorname{circ}F_i)\). The lengths used in each test must be actual prices, with no links between labels in a proper test.

Prescribe k visits in total, \(k_i\) in \(F_i\). Each joins two different Y labels via a path with nonempty open part in that component. Repeated labels are allowed, at different visits and in different components. We require one simultaneous realization with disjoint ordinary interiors, and may fix the entry and exit edges of each visit. Choose the realization of **maximum total** in each component, retaining the prescribed labels, with any entry constraints imposed. Let \(p_e\) be the resulting individual prices. Use only components with at least one visit.

The following allocation exists. At each e choose a subfamily of paths giving a full interval of excess \(E_e\), with all choices simultaneous off Y, and nonnegative errors \(b_e\) satisfying, at fixed \(\epsilon>0\),
\[
                E_e\ge a p_e-b_e,\qquad
     \boxed{\quad \sum_e b_e/c_{i(e)}
                      \ll_\epsilon n^\epsilon(h+k+\sum_i z_i).\quad}       \tag{1}
\]
Here a is an absolute positive constant on the inputs. The subfamily is allowed to leave other prescribed marker sites. This assertion prices terminal pairs, not required internal visits within a replacement.

## 2. Allocation proof

Use \(0<\epsilon<1/4\), decreasing it first if necessary. If \(h\ge N\), then \(n\le2h\) and the original singleton prices suffice with \(b_e=(1+a)p_e\), since \(\sum p_e\le n+k\). Otherwise the fixed-power projection onto Y has the strict order guard.

After fixing the actual entries of the maximizing list, the interior paths are a maximizing linkage between their ordinary feet. A repeated foot within one visit gives a singleton, which remains occupied when testing changes elsewhere. Use the simultaneous section proof of [PuncturedCircumference §§2–5](PuncturedCircumference.md#2-disjoint-support-for-all-visits-at-only-linear-cost), separately for the geometric selection in each \(F_i\) at
\[
                                 T_i=\lceil c_i n^{\epsilon/3}\rceil .
\]
The paid gaps of the list in that component have length at most \(O(k_i T_i+\sum_{e\text{ in }i} p_e c_i/T_i)\). This includes the short paths with no full section, the two incidence edges per visit and the \(2k_i\) component exclusions. Each additional section discarded costs \(O(T_i)\). After the exclusions all sections are mutually disjoint, including across visits, and miss the other prescribed paths. Each eligible switch respects all prescribed entries.

There are at most \(\sum z_i\) sections with an original low, at most four with insufficient order slack and at most \(2h\lceil\log_2(2n)\rceil\) failed apex folds **over the entire list**. For the last count the power may vary by component scale. At a fixed power all the true openings have disjoint interiors irrespective of the scales and always give a simple dyadic-free projection onto the same Y. Denote the number of discarded sections on visit e by \(f_e\). This counts just these three additional reasons.

Apply ApexSections on every remaining section at exponent \(\epsilon/5\) with order parameter n. They all have physical maximum \(T_i+O(c_i)\) and strict comparisons. Thus their individual intervals have excess at least a fixed fraction of the length replaced, uniformly for large n. Keep uncovered portions fixed on the chosen paths. Per visit the cost not replaced is at most
\[
                    C T_i(1+f_e)+C p_e n^{-\epsilon/3}.
\]
Absorb the last term against the fixed fraction by reducing a once. Each visit now has an interval with excess at least \(a p_e-C' T_i(1+f_e)\). This also covers a fixed short visit by increasing \(C'\). All intervals are jointly available by disjointness. Sum after division by \(c_i\) to get (1), absorbing \(\log(2n)\) into the remaining exponent allowance. Bounded initial orders can be handled by taking singletons at increased cost.

## 3. Payment on cycles

Let Q be any actual exterior graph containing Y and wholly off the visited interiors \(F_i\). Omit any unwanted edges of Q. Let J consist of Q with an added edge for each visit between its two actual labels, allowing parallels. Use no exterior edge of a visit in Q. For every simple circuit in J the sum of the \(E_e\) on used visits minus the number of Q edges is negative. Otherwise expand **just that circuit**, using the independent choices. It is a true simple cycle family with a full integer interval reaching twice its bottom. A parallel pair gives at least three real edges and uses disjoint ordinary interiors.

For the nonbridge visit edges \(\mathcal C\) of J this gives
\[
                a\sum_{e\in\mathcal C}p_e
                      \le |E(Q)|+\sum_{e\in\mathcal C} b_e .
\]
Take a uniformly random binary even set. Every nonbridge edge appears with probability one half, by toggling a circuit through it. Sum the actual simple-circuit inequalities of its edge decomposition, then take expectations. Only nonbridge visits occur. In particular if all \(c_i\le L\),
\[
       \sum_{e\in\mathcal C}p_e
                  \ll_\epsilon |E(Q)|+
                      L n^\epsilon(h+k+\sum_i z_i).             \tag{2}
\]
With Q connected all chosen visits count, and Q can be a minimum connected representative. Since the choice was maximizing the sum, in this case (2) also bounds the price of the **original** physically disjoint list. With Q empty all but at most \(h-1\) visits count at positive h, for the maximizing list. One may fix exact previous endpoints and use a sublist with a newly chosen optimum if needed.

A sharper form without \(c_{\max}\) is available when each individual visit has a true exterior interval of nonnegative excess, missing its component internally. Use only one closure at a time. Then \(E_e<0\) at every e, and
\[
                    \sum_e p_e/c_{i(e)}
                       \ll_\epsilon n^\epsilon(h+k+\sum_i z_i). \tag{3}
\]
In that case contacts of other visits may occur on the exterior. This last conclusion holds also on the original list since the total was maximized separately in each component. A different independent exterior with signed debt \(d_e\ge0\) adds \(O(\sum d_e/c_{i(e)})\) to (3).

## 4. Every pair and every actual foot

For one demand in each component no other visit needs avoiding. For component i use \(\mathcal P_i\) for **all** terminal pairs inside the open graph, and also the true proper label pairs and their fixed-incidence restrictions. For each demand j denote its actual maximum by \(p_{ij}\) and its best signed excess by \(E_{ij}\). Then
\[
       \sum_i \frac{\max_{j\in\mathcal P_i}(a p_{ij}-E_{ij})_+}{c_i}
                  \ll_\epsilon n^\epsilon(h+\#\{i\}+\sum_i z_i). \tag{4}
\]
Indeed take a worst j independently in each component. For internal terminal pairs omit the two incidence edges and run exactly the section selection of §2 at those prescribed sites. For a label pair with free incidences choose the maximizing feet. Internal paths between them have the same maximum less two and an interval there translates by two. The singleton case costs a constant. The largest actual excess always dominates the selected one. The test therefore handles all the stated types even when component i has a different type from component j. In particular with \(h\) small it is impossible for an uncontrolled number of components to charge a fresh factor h each to unfavorable pairs.

## 5. Projection at a true separator

For the chambers opposite the largest component in PairAllocation §3, the common exterior is that component with its actual incidences, joining every used label. Take one actual most expensive proper pair per selected chamber. Their maxima sum under (2), with \(z\le1\) across chambers. In the true minimum the number of components behind h labels is at most \(3h\) by the deletion weights, so this is \(O_\epsilon(|E(Q)|+L n^\epsilon h)\) on a list of chambers with internal circumference at most L. More generally along a specified exterior path or cycle the number of visits is automatically \(O(h)\) when actual label multiplicity is bounded. A price much larger than this cost forces a large *internal* physical cycle before one can use those visits to support the demands. This conclusion includes chambers with unbounded same-pair ratios.

Neither k nor the price of these visits equals the number of marker requests using the same actual pair. Even the simultaneous statement (4) is a maximum over alternatives, not their sum. No strict improvement to the unrestricted moment exponent is claimed.
