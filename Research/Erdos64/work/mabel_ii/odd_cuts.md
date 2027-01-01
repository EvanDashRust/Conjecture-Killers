# Sharp count of odd minimum cuts in a matching

1 January 2027 UTC. For \(d=3\) the formula agrees with [the earlier exact count](quartets.md#1-all-individual-triples). The cut count and construction need no prescribed-cycle theorem. The final interpretation for arbitrary odd d uses [Li, Liu and Ning, Corollary 1.4](https://arxiv.org/pdf/2612.20768#page=2), a December 2026 preprint. The independent [integral packing bounds](connectivity.md) do not depend on that preprint.

## 1. Exact formula

Let d be odd, \(d\ge3\), and let G be a finite simple d-connected graph. In any m designated edges, \(m=qd+r,\ q\ge1,\ 0\le r<d\), the number of distinct cuts of size d consisting only of designations is at most
\[
                  \boxed{\quad 3q-2+{\bf1}_{2r>d}.\quad}                   \tag{1}
\]
The bound is sharp even if the m edges are a matching.

Contract the components remaining after all m deletions, keeping parallel edges and discarding loops. Every counted cut separates whole components and every d-cut of this new graph lifts. The one-vertex case is trivial. Otherwise write s for its edge count. It is d-edge-connected. We use
\[
                  f(t)=3\lfloor t/d\rfloor+{\bf1}_{2(t\bmod d)>d}
                             \quad(t\ge0).
\]
This is nondecreasing and superadditive. With no carry at most one summand can have a bonus and it persists, and with a carry the gain of three pays for both possible bonuses.

If b is the number of its d-cuts, we prove \(b-1\le f(s-d)\). These cuts do not cross. Indeed if the four corners are nonempty, the sum of the two cut sizes equals the sum of the two opposite corner boundaries plus twice the number of edges between the other two corners. Each boundary is at least d, so both diagonals vanish and all four corner boundaries have size d. Side multiplicities alternate, making the original cut size even, impossible. Every d-cut has connected shores, since otherwise two components on a shore would already force size \(2d\).

At any such cut with both shores nonsingleton, contract either shore to one vertex to obtain two smaller graphs. Each stays d-edge-connected and every other d-cut survives in precisely one by compatibility of the partitions. Conversely every d-cut there lifts. Thus
\[
       s-d=(s_1-d)+(s_2-d),\qquad b-1=(b_1-1)+(b_2-1).
\]
Use superadditivity. With only trivial cuts and order h, the case \(h=2\) has at most one. At \(h=3\) at most two vertices can have odd degree d, and \(s-d\ge(d+1)/2\). At \(h\ge4\), \(b-1\le h-1\) and \(s-d\ge\lceil(h-2)d/2\rceil\). The latter costs at least \(3\lfloor(h-2)/2\rfloor+{\bf1}_{h\text{ odd}}\) in f, at least \(h-1\). This proves the claim and (1) since \(s\le m\).

## 2. Equality

If \(2r<d\), start with two vertices and d parallel edges. Otherwise start with a triangle of side multiplicities \((d-1)/2,(d+1)/2,(d+1)/2\). Its degrees are \(d,d,d+1\), it is d-edge-connected and it has two d-cuts. At any degree-d vertex split the external incidences among three new vertices in groups of sizes \(t_1,t_2,t_3\), positive, summing to d, each at most \((d-1)/2\). For example use \(1,(d-1)/2,(d-1)/2\). Join vertices i,j of the triangle by \(t_k\) edges for the remaining index k. Each new degree is d.

A cut splitting the triangle cannot get more expensive on moving its minority vertex to the majority side, since \(d-t_i\ge t_i\). The resulting cut has size at least d if nontrivial, and otherwise the original cut just isolated one new vertex. Connectivity is preserved. All old cuts persist, and the new three singletons give three further cuts at cost d edges. Perform \(q-1\) splits. The difference between the desired m and the present number s of edges is nonnegative and less than d.

Replace each resulting vertex by a clique with one distinct site per incident edge and use disjoint endpoints to restore all s edges as designations. In one clique include \(2(m-s)\) additional sites and designate a matching on them. The graph is simple and d-connected: deleting fewer than d vertices leaves each clique nonempty and connected and loses fewer than d connecting edges. Deleting all designations instead leaves each clique connected, so the original quotient is recovered exactly. The constructed d-cuts meet (1).

## 3. Prescriptions, separately from paying for their cycles

For a matching of \(m\ge d+1\), accept a d-subset if some single simple cycle contains it. Using the stated prescription input, the odd-d failures are precisely the counted cuts and for even d there are no failures. The number of admissible d-subsets in the odd case is therefore at least \(\binom md-(3q-2+{\bf1}_{2r>d})\), sharply. Among any \(d+1\) marks at most one d-subset fails, also directly from the symmetric difference of any two cuts. More generally the intersection of two failing d-sets has at most \(\lfloor d/2\rfloor\) entries, since their symmetric difference is a nonempty cut.

One can prescribe \(\lfloor m/d\rfloor\) disjoint admissible subsets. Greedily choose a subset as long as \(d+1\) remain. If the last d form a bad subset, swap a fixed edge of an earlier group with one of these last d. The last group becomes good for every choice, while in the earlier one at most one new choice can fail. This covers the integral assertion.

With nonnegative fractional weights on admissible d-subsets and capacity one at each matching edge, the largest total weight is \(m/d\), except at \(m=d+1\) when a bad set exists and the answer is one. In that case the single outside edge belongs to every good set. For \(m\ge2d\) average integral partitions on all subsets of size \(d\lfloor m/d\rfloor\) and rescale to unit loads. At \(d+2\le m<2d,\ d\ge5\), take a random cyclic ordering of the marks. The expected number of bad windows of length d is at most \(2m/\binom md\le4/(m-1)<1\), by (1). Some ordering therefore has no bad window. Give each of its m windows weight \(1/d\). At \(d=3,m=5\) use [the direct five-cycle proof](quartets.md#fractional-proof). In the absence of any bad sets uniform weights always work.

These are optima for **prescriptions only**. A witnessing cycle may use other marked edges or meet another witness on an outside edge. The capacity problem for physical cycles uses the different [graph packing proof](connectivity.md).

## 4. Formal upper bound

[OddCuts.lean](OddCuts.lean) proves the entire inequality (1) for any finite edge list with every nontrivial cut of size at least the given odd d. The theorem name is `markedOddCutBound`. In particular the predicate marking the edges can include other edges, so the count on its union need only have the given upper bound. Assign either orientation to each edge once. List the distinct cuts with either one of their two complementary sides. The distinctness hypothesis requires a pair of vertices, not necessarily an edge of G, separated by just one of the two partitions. The code does not assume laminarity or any induction on already contracted graphs.

Here is the direct proof used there. For a family A of different d-cuts let s count edges separated by at least one member. A cut a splits the family if there are members nonconstant on each of its two shores. These can be different members. Noncrossing means no one other cut varies on both shores. Form the two subfamilies of cuts varying on the corresponding shore, adjoining a to both. A different nonconstant partition cannot be constant on both shores. Thus the numbers of members add to \(|A|+1\). The two used edge sets meet precisely on the d edges of a, so their sizes add to \(s+d\).

With no splitting member, each cut has a shore on which all the others are constant. At most two members can separate one edge. Indeed otherwise two would have such a shore at the same endpoint, and by containment in both directions the shores would coincide. Hence if \(b=|A|\),
\[
                     b d+|\delta(\mathop{\triangle}_{a\in A}a)|=2s,
\]
where the last boundary uses the symmetric difference of the chosen vertex sides. For odd b the extra term is odd, hence at least d. For \(b=2\) it is nonzero by distinctness and the minimum cut hypothesis. This gives \(s\ge\lceil b/2\rceil d\) and \(2s\ge3d\) at \(b=2\), enough for (1). The arithmetic combination in the code retains a quotient and a possible half-price bonus. Both the counting and the induction operate on genuine cuts in the input graph. No cycle existence, extremal construction or external preprint is used by the Lean theorem.
