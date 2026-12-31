# A component with prescribed residues between all its contacts

31 December 2026 UTC. This attacks the exact alternative of [simultaneous changes](simultaneous_changes.md). The first step uses just fixed residues on each distinct contact pair, with no consistency required between different pairs. The second uses ordered positions, including when a contact has several incidences. It is important that **every interior vertex is full** counting just the component and the actual contacts listed. There is no charge-free omission of an incidence to an additional exterior label.

## 1. The residue test

Let W be a nonempty finite connected graph with a set of boundary contacts A outside it. Use the graph consisting of W and its incidences to A, with no edges within A. Assume this graph is simple, dyadic-free and of order strictly below N, the one-defect order minimum (infinity allowed). Each site of W has degree at least three in this graph. Drop any contacts without incidences. A proper passage joins two different contacts with every intermediate vertex in W.

Let \(g\ge11\) be an integer. Suppose that for each distinct pair of contacts all proper passages joining it have the same length modulo g. **Then W is a tree.**

If in addition the contacts are partitioned into bins, each with an integer linear coordinate, suppose the required lengths modulo g are
\[
  \begin{cases}
    \text{absolute coordinate difference}, &\text{in the same bin},\\
    0, &\text{in two different bins}.
  \end{cases}
\]
**There is no such W.** The test includes a single bin. All the hypotheses are on the physical incidences and passages. It is not necessary that the whole graph including the arcs between contacts be below N.

## 2. Two classes of bivalents

There are at least two contacts by the one-defect comparison. With one contact retain it, pruning it if it is a leaf. The same argument rules out a nonempty internal part behind just one vertex if that part has no contact. In each pruning the neighbor retains degree at least two.

Suppose W has a nonbridge block B. For each site v of B denote by \(A_v\) the contacts reachable from v by a path whose open interior stays in \(W-B\). Distinct sites of B cannot approach contacts through the same component of \(W-B\), by maximality of the block. The sets \(A_v\) cover A. Every vertex of degree two in B has \(A_v\ne\varnothing\) by fullness and the one-vertex observation. There are at least two v with nonempty sets, since otherwise B on its own contradicts the one-defect order. We can thus take \(p,t\in B\) distinct and \(c\in A_p,\ d\in A_t\) distinct. All simple p,t paths in B have one length modulo g by appending those two fixed approaches.

Each bivalent \(v\ne p,t\) in B has one of the following properties.

* If \(A_v\) contains a label other than c, then all p,v paths in B have a common length modulo g by the same extension.
* Otherwise \(A_v=\{c\}\) and v is actually adjacent to c. In fact any nonempty component hanging from v sees precisely c and has its full internal stars with v and c restored. It would give two v,c lengths differing by one. They extend via a fixed v,t path inside B and the approach to d, contrary to the hypothesis at c,d. Thus the needed incidence must be direct.

For the unit assertion in the second case keep the hanging component with just its incidences to v and c. If either pole is a leaf, remove it and use its neighbor as the new pole. If both are leaves with the same neighbor, their component is either just that neighbor, of insufficient degree, or contains a nonempty part attached solely there, impossible. Hence the adjusted poles are distinct, their degrees are at least two, and all other vertices are full. Apply [the unit theorem](spare_unit.md) and restore the removed edges. No edge directly between v and c was used in this calculation.

Two bivalents of the first type cannot be adjacent. A p path can approach either avoiding the other by two-connectivity. Appending the edge would give both residue differences equal to one, impossible. And no two bivalents of the second type have distance two by the square through c. Consequently a consecutive string of bivalents of B avoiding p,t has at most four sites. Indeed if two second-type sites occur at distance two along the string, their common neighbor already gives the square, regardless of any chord. A five-position word with no two consecutive first-type symbols and no second-type symbols two positions apart does not exist.

## 3. Last branching in the block

Root [the reduced two-terminal decomposition](clean_strands.md#decomposition-and-clean-pieces) of B at an additional p,t edge and keep that edge outside the actual paths. There must be a node other than a series node, since B is two-connected. At a deepest nonseries node every link expands to an actual path with bivalent interior in B missing p,t. Its length is therefore at most five. All paths through the node have the required common residue by substitution.

For a rigid node at least one link is internal to a band. Twice its length is zero modulo g by [the interior-weight argument](interior_weights.md) applied to the bands of the cited decomposition. This is impossible.

For a parallel node the paths have the same actual length w since \(1\le w\le5\). Simplicity excludes \(w=1\). Approach the two poles from p, stopping at the first pole reached, called u. This prefix avoids every open branch since p is not inside the opened node. For an internal vertex v on a branch at distance j from u there are two simple p,v routes. Take the direct prefix of that branch or use another whole branch and return to v on the first. The price difference is
\[
                               2(w-j)\in[2,8],
\]
impossible for a first-type site. Thus all internal sites of these branches are of the second type. The two first internal sites of two branches are neighbors of both c and u, a square. This excludes B and proves the tree assertion.

## 4. End of a tree

Any three distinct contacts at the same site of W would be in one bin and have all pairwise separations congruent to two, impossible by ordering them. A singleton W is therefore excluded. In a tree of order at least two, each leaf has exactly two different contacts a,b, in one bin with separation two modulo g.

No neighbor of that leaf inside W can have a contact, and it cannot have another leaf neighbor either. Indeed either would give a contact z with passages of cost \(j=3\) or \(j=4\) to both a and b whenever the ends differ. If z equals one of them use the other to contradict price two. Otherwise z lies in the same bin. Outside the a,b interval its two separations would differ by two modulo g up to sign. Inside, their sum would give \(2j\equiv2\bmod g\), also impossible.

This already excludes the two-vertex tree. Otherwise take a longest path of W. The neighbor of its first leaf has no contact, so has at least three tree neighbors. Any neighbor off that longest path must itself be a leaf, since otherwise one can extend the path after removing its first edge. This is the forbidden second leaf.

## 5. Consequence in the exact case

Use the exact alternative of [the simultaneous restriction](simultaneous_changes.md#2-physical-setup) on the final cycle, with divisor e and \(g=e/\gcd(e,4)\ge11\). Take a full component with all contacts in unprotected intervals of that cycle. Partition the unprotected runs into bins whose lengths, added to \(|W|+2\), stay below both V and \(n^{1-\beta/20}\) as defined there. Use W disjoint from the entire cycle and all protected sites, with its edges and incidences in the surviving graph. For contacts in one bin every proper passage costs the intervening separation modulo e by a single-arc test. Consequently there are two contacts in different bins with a proper price p satisfying \(e\nmid4p\). This is a real path claim. It gives no such conclusion if W also requires uncounted edges to exterior sites. The test in §1 licenses the size of W with the contacts, which for such a small W can also be bounded by the size of the small components with a degree cutoff in [the many-bin setup](many_fresh_bins.md#1-scope-and-reduction).

An independent audit checked the path congruences, the deepest node and the terminal cases. The [checks](check_contact_tree.txt) test the underlying string restrictions, small simple blocks with repeated labels and the terminal configurations of a tree. The full proof uses the written order, unit and band inputs.
