# Pass 145 — Independent ordinary connector poles cannot complete the fixed N6 control

**Restricted physical completion theorem, not Erdős #64.** Pass 144 ruled out adding edges directly between the four remaining exterior ports of the explicit N6 module. A parallel research check independently recovered its A/B residual turns and extended the obstruction to direct edges mixed with fresh independent cubic singleton connectors. The argument below verifies that extension and strengthens it substantially: the additional connectors may be *any disjoint ordinary three-port module in the corrected catalogue*, including triangles, seven- and fifteen-site poles. No assumption is made on how ports 0 and 1 of the N6 copies were previously connected.

## 1. Hypotheses and exact length data

Take a nonempty finite family of disjoint copies of the fixed 14-vertex six-port N6 of [Square22PoleWitness.json](Square22PoleWitness.json). Consume ports 0 and 1 in any earlier connections. Complete the four residual ports 2,3,4,5 of every copy using:
- direct edges joining two residual ports; or
- a set of pairwise disjoint ordinary three-port modules, each attached by one physical connector at each of its three boundary ports to residual N6 ports.

No other contacts of the newly added ordinary modules are permitted; all four residual labels of every N6 and all three ports of each new ordinary module are consumed. Direct edges may be mixed with ordinary connector modules. In particular the new components do not connect directly to one another. If the proposed completion is simple and dyadic-free, all of the following necessary conditions hold.

The N6 residual turn menus, directly checked in Pass 144 and independently rechecked, are
```
A = {2,3,4,10,11,12} for pairs 2,3 and 4,5;
B = {5,6,7,8,9,10,11,12} for all four cross pairs.
```
For a chosen route between two N6 sites through one connector, the physical connector length set is the direct cost {1} or the actual internal ordinary turn plus 2 (one edge at either end). From the exact degree-three catalogue, the possible cost sets are
```
D       {1}
S       {2}
T       [3,4]
P7a     [5,8]
P7b     [4,8]
P15a    [5,16]
P15b    [7,16]
```
All intervals here are full integer intervals. The labels a/b distinguish the two possible turn forms, not a conjecture about physical module equivalence. Every connector cost interval [u,v] has v-2u >= -2. We use only the actual chosen pair in each connector, so no unproved simultaneous multiple-turn realization is assumed.

## 2. Cycles in the bipartite incidence graph

Make an incidence graph I: its module-class vertices are the N6 copies, its connector-class vertices are the actual three-port connectors or a formal degree-two vertex for a direct edge. One incidence edge represents one residual port contact. In a dyadic-free host I must be simple; if a single connector attaches twice to the same N6, choose a residual turn and a matching cost from the data to close a physical dyadic cycle entirely within that module and connector. The exhaustive exact scan of the 14 (A/B, cost) possibilities finds no exception. This also excludes a formal direct edge from an N6 to itself.

Consequently module vertices have degree four and connector vertices degree two or three. A simple alternating incidence cycle with k distinct module vertices and k distinct connector vertices lifts to a physical simple cycle. Each selected residual turn lies in one physical N6; each selected connector route lies in its own distinct component (or is a direct edge). They have disjoint physical interiors. The physical length menu is exactly the Minkowski sum of the k residual turns and k cost sets.

For k>=4 there is always a dyadic in this sum:
- If at least one residual turn is B, its full interval [5,12] of width7 absorbs every A gap (max gap6). For s A-turns and t B-turns, s+t=k, obtain the exact contiguous local sum [2s+5t,12k].
- If all turns are A, the sum is the union of [2k+8j,4k+8j], 0<=j<=k. For k>=4 these intervals overlap or touch, so the exact union is [2k,12k].

Adding all k cost intervals preserves contiguity. In the first case the final interval surplus (upper minus twice lower) is at least 8s+2t-2k=6s>=0; in the second it is at least 8k-2k=6k. The positive length interval therefore contains a power of two >=4. In fact the first argument works for any k whenever t>0.

Thus I has no simple cycle of length at least eight. The short alternating cycles are checked exactly by [OrdinaryConnectorObstruction.js](OrdinaryConnectorObstruction.js), which evaluates all 84 unordered connector/turn combinations for k=2 and all 336 for k=3. There are precisely these exceptions:
- A C4 of I may exist only with connector types S and T and both N6 turns A. The allowed physical spectrum is [9,14] union [17,22] union [25,30].
- A C6 of I may exist only with all three connectors direct (D,D,D) and all three residual turns A. Its physical spectrum is [9,15] union [17,23] union [25,31] union [33,39].
All other short incidence cycles are forbidden. These tests are exact set sums, not interval approximations.

For the smaller direct-plus-singleton subset, this already proves the independent research check's stronger C4-free condition. In that subset one can use its short proof: a longest path in I with module endpoints starts at x; each of x's four connector neighbors yields another module on the path (otherwise extend; if connector already lies on path, take its successor). The four module sites are distinct by C4-freeness, and the furthest site closes a simple incidence cycle visiting at least four modules. That circuit lifts to a physical dyadic by the preceding k>=4 argument. The full ordinary catalogue needs a different argument because the S/T C4 exception is real at the local menu level.

## 3. The full ordinary case: block obstruction

Assume I exists without producing a physical dyadic. Its only possible cycles are the restricted four- and six-cycles just classified.

**A block containing a 6-cycle must be exactly that cycle.** Every connector node on this cycle is a formal direct node of degree two, so an extra ear of a larger 2-connected block cannot end at one. Any ear must end at two distinct module vertices of that cycle, which have arc distances two and four along the cycle. If its length is at least four, the longer arc plus the ear creates a cycle of length at least eight; if its length is two, it creates a C4 with one direct connector node, forbidden. The ear length is even by bipartiteness. For completeness, an ear exists whenever the block is larger than the cycle: either an extra edge has both ends in the current subgraph, or a component outside has two distinct attachments to it (otherwise the unique attachment is a cut vertex). Therefore the whole block is C6, with three module vertices of degree two in the block.

**A nontrivial block containing only 4-cycles is K_{2,r}, r>=2.** To verify rather than presume this standard shape, start from a C4 and add ears within its 2-connected block. Any new ear must connect opposite vertices (adjacent endpoints have arc lengths one and three) by a path of length two, since both new cycles have length4. This gives K_{2,3}. With r>=3, the only possible further ear endpoints are the two hubs: a hub and an internal vertex have existing simple paths of lengths one and three, while two distinct internal vertices have existing paths of lengths two and four (use a third internal vertex). Either choice would give at least two different lengths for the new cycles, impossible. An ear between the two hubs must have length two. Induction gives the claimed shape.

If the two hubs of K_{2,r} belong to the module class and r>=3, every pair of the r connector vertices makes a C4. Every such pair must have one S and one T, impossible for three connector vertices. Hence r=2 in that orientation. If the two hubs are connector vertices, their degrees are at most three, hence r<=3. In every permitted K_{2,r} block there are at least two module-class vertices of internal block degree two.

Now take a connected component of I. The block-cut tree of a finite connected graph has a leaf block (or one block); a leaf block has at most one shared cut vertex. A leaf bridge would give a full-graph degree-one vertex, contrary to minimum degree two. Any leaf four- or six-cycle block as classified above contains at least two module vertices of internal block degree two, so at least one is not a cut vertex and has full-graph degree two. This contradicts module degree four. An isolated vertex is also impossible. Thus I cannot exist.

## Conclusion and scope

The fixed N6 ring family of Pass 144 cannot be converted to a dyadic-free cubic graph by **any mixture of direct edges and independent ordinary corrected three-port connector modules** at its four remaining ports. The theorem is more general than the ring because it never uses the already consumed ports 0 and 1. It includes completions that introduce arbitrarily many new vertices, with independent components of the specified ordinary types. It does not cover a connector component with four or more ports, an arbitrary large three-port component outside this catalogue, new connectors joined to each other, other N6 turn signatures, or changes to the original physical modules. The unrestricted Erdős problem remains open.

The short-cycle incidence method offers a concrete next step for enlarging the connector repertoire: use the actual port menus, classify all surviving incidence blocks and exploit the actual minimum-order constraints, rather than assuming the new-square high-forest lemma extends.
