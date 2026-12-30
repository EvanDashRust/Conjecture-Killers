# A sparse graph of possible labels at large terminal decorations

30 December 2026 UTC. Work with a simultaneous collection of U's as in [the extra-pole calculation](extra_pole_prices.md). Assume disjoint open supports, distinct x, all x outside H. The possible extra v can be shared, but cannot belong to the open support of another record. We prove the count using connectors which do not need v. The through maximum \(s=s(U)\) may be different in every record.

For a direct slot or a hanging component attached at an interior site of F, restore the specified final label and **only** that label for its terminal menu. A hanging component can supply at most two distinct such label names, with one incidence to each. Call such a choice an end. Different labels on the same hanging component count as different ends but not as private passages. Let \(p_e\) be the maximum at an end e, including its leads. Define
\[
                 M_U=\max_e p_e .
\]
At an end qualifying as nontrivial at a sufficiently large maximum, [the fixed-label test](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece) gives a unit step, linear cardinality and positive relative margin at that maximum.

## A simultaneous ownership rule

There are absolute constants C and K as follows. On a dyadic class \(D\le M_U<2D\) take those \(U\) with \(M_U\ge C(1+s)\). Outside \(O(|H|)\) records there is one simple graph on H oriented with outdegree at most K such that, in **every remaining U of the class**,

* any two different labels occurring on different attachments, one of the ends having maximum at least D, are joined by an edge;
* consequently all labels available at price maximum at least D form a set of bounded size within U, whether or not lesser labels are numerous;
* if a label y is incident with more than K distinct other names by the preceding rule in this U, all but K of those names point to y.

The final point does not bound indegrees. The estimates count distinct neighbors, not incidence multiplicities. In particular the first claim is about possible pairs, without using all the witnesses of one record together.

For the proof put in the bipartite relation between U records and unordered pairs of labels exactly the pairs required in the first item. Take a maximal matching in that relation. On H consider the simple graph of its matched pairs. Each receives its two specified ends from the matched U, which is different from the records of the other edges.

Connect the two joints inside F for each edge at cost at most \(2s\), avoiding v. Indeed each is approachable in F from x along an x,v path, up to but not including v. In the union of two such approaches there is a simple connecting route, possibly trivial. Thus on any simple cycle in the matched graph we can take both terminal choices of each edge independently and join them by the indicated connector. This is a simple physical cycle. In particular each vertex in H is used once and in the actual chosen terminal roles. Possible shared extra poles v were avoided. If a v of one piece is x of a different piece, the latter may use it but there is still no other use.

Let \(\gamma>0\) be the relative margin at the large ends. Use all choices at every end of maximum at least \(\gamma D/16\). The indicated large end on each edge gives \(p-2d\ge\gamma D\), with d its minimum. Every other retained end contributes nonnegative margin for large D. Fix the cheaper ends, paying at most \(\gamma D/16\) per edge, and choose C so \(2s\le\gamma D/8\). For a circuit of r edges the resulting margin is at least \(\gamma rD/2\) before interpolation. With all varying maxima at most \(2D\), the whole-menu argument of [large final slots §3](occupied_tall_slots.md#3-distinct-represented-pairs) gives a consecutive interval after endpoint losses \(O(D)\) when r exceeds an absolute constant. Its positive margin forces a dyadic. Thus the matched graph has bounded circumference and hence bounded degeneracy. Orient in deletion order with maximum outdegree K.

There are \(O(|H|)\) matched pairs. Discard the corresponding U's. All pairs required of the remaining U's have already been matched, by maximality. To count high labels within one such U, choose one of its qualifying attachments at each high label. At most two labels may have chosen the same attachment. At least half the labels therefore have representatives on different attachments and must make a clique in the common bounded-degeneracy graph. This proves the rule. One may also apply it separately to each dyadic class with maximum at least \(C(1+s)\) inside a larger U, restricting to ends below twice that class's threshold. In the stopping application there are at most \(O(\log m)\) classes by the physical length bound.

The argument is not an incidence bound when all labels are small compared to s. A high value caused entirely by winding in F is not itself the maximum of an end in this test. Also a label reached after such winding can point to one common very large decoration label, with no bound on the number of such incoming choices.
