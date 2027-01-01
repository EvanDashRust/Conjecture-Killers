# A linear bill for disjoint visits to a short class

1 January 2027 UTC. This finite argument uses no minimum-order comparison. It works with genuine nonnegative edge weights, allows a number of prescribed pairs, and pays for contacts that a replacement is forbidden to use. In particular one need not pay a squared circumference for each visit to a 2-connected class.

## 1. The linkage lemma

Let C be a finite connected simple graph with nonnegative edge weights, weighted circumference at most A and weighted diameter at most B. Prescribe m pairs of distinct endpoints and p further forbidden vertices, all \(2m+p\) sites different. Suppose the pairs can be joined by mutually vertex-disjoint simple paths avoiding the forbidden vertices. Then the same pairing has such a realization of **total** length at most
\[
                      m B+2(m+p-1)A                             \tag{1}
\]
when \(m+p>0\). At \(m=0\) no linkage is needed. A slightly sharper bound uses the sum of the m unrestricted endpoint distances in place of \(mB\). In a 2-connected class one may take \(B=A\), even \(B=A/2\), by a cycle through each pair of sites. For a singleton edge use its weight as B.

Choose a minimum total weight linkage in the stated feasible class. Include the p forbidden vertices as p constant one-site paths. Call the whole disjoint list \(P_i\). Construct a graph J on these indices, adjacent when there is an actual connecting path in C missing all the list paths internally, direct edges allowed. This graph is connected by reading consecutive visits to the paths. For each i the components of \(C-V(P_i)\) containing other listed paths correspond exactly to the components of \(J-i\). Indeed the same argument by consecutive visits works after deleting \(P_i\), and conversely any chain in \(J-i\) can be joined inside the intermediate paths avoiding \(P_i\). For a spanning tree T of J, each such component count is at most \(\deg_T(i)\). Their sum is at most \(2(m+p-1)\).

Fix a nontrivial \(P_i\). For each component D just counted, all its contacts on \(P_i\) lie in an interval of weighted length at most A. If two extreme contacts differ, a joining path through D forms one simple cycle with the corresponding \(P_i\) subpath. No joint feasibility of the different component paths is used.

Now take an unrestricted shortest path Q between the ends of \(P_i\), splitting at every visit to \(P_i\). A portion between consecutive such visits which avoids all other listed paths pays at least the corresponding distance **along \(P_i\)**. Otherwise replace that interval of \(P_i\) by the portion. This keeps the same pairs disjoint and avoids the forbidden sites, contradicting minimum cost. If instead it meets another listed path, the two contacts lie in the interval of one of the counted components. The intervals of all these successive portions cover the whole coordinate interval of \(P_i\), since the coordinate list starts at zero and ends at its full length. The coordinates need not occur in increasing order. Taking the length of the union therefore gives
\[
                          |P_i|\le |Q|+A\deg_T(i).
\]
In particular several visits to the same component cost its contact span only once. Sum over the nontrivial paths to prove (1).

## 2. Substitution on one prescribed cycle

Partition the edges of a simple graph into classes with pairwise disjoint edge sets. A shared site of a class is a vertex incident to another class. Suppose a real simple cycle has some fixed portions and all its remaining runs within classes of circumference and diameter at most A. Take the runs maximal between visits to shared sites or to fixed endpoints. If a single class already contains the entire cycle, its length is at most A and no change is needed. Otherwise each such run has different endpoints. An internal visit to a shared site can be split into two runs.

For one class, one way to make all its runs mutually vertex-disjoint is to merge consecutive runs in that same class, keeping the merged portion as a single run, since **internal** contacts not required by the exterior need not be visited. Where splitting at a prescribed internal contact is required, one can instead subdivide its two required incidences, fix them and forbid the old contact. This extra operation needs its own diameter check, so we use only merging in the following consequence.

In particular suppose a simple cycle alternates maximal stretches of fixed heavy edges and light runs, splitting a light run at any change of class. The visits to each one light class are mutually disjoint and the endpoints are shared with the exterior of that class, treating heavy edges as separate. Apply §1 inside each visited light class, marking as constant paths **all other shared sites of that class that must be avoided**, including any deleted anchors of the cycle search. For an unused shared site between two light classes it suffices to forbid it in both. At a shared site used internally in one original run, exempt that class from the prohibition and forbid the site everywhere else. Otherwise the original linkage might not be feasible under the new constraints. Original simplicity makes the exempted class unique. All replacements now have pairwise disjoint interiors and can meet another class only at the prescribed successive ends. They give a single real simple cycle with every prescribed heavy edge unchanged. If a deleted anchor lies strictly inside just this class, add it separately as a forbidden vertex. A singleton light edge can be used unchanged. The total light bill is at most
\[
       3A\sum_{\text{visited light }C}
                     (s_C+p_C) ,
\]
where \(s_C\) counts distinct shared sites including heavy contacts, and \(p_C\) counts any additional forbidden sites inside C. No multiplicative factor for repeated excursions is needed. Whole logical edges can subsequently be lifted with their own selected private representatives.

If a visited original class has many shared sites outside a particular subregion under analysis, count only sites actually used by another retained part, or forbidden for an independent reason. One can process classes successively, forbidding sites of runs of other classes and all fixed exterior sites. Any prescribed deletions must still be included. Alternatively forbid every shared site of just the participating family. The attachment count pertains to the actual class being used.
