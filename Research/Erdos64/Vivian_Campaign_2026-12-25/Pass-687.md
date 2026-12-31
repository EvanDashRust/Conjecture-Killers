# Pass 687 — Finite seed at radius six, and a bounded local price palette

31 December 2026 UTC. Mabel's [new radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md) excludes every finite graph of radius at most five with all noncenter degrees at least three, by cycles of length 4, 8, 16 or 32. Her direct row-three replay removes the rank-descent dependency. Combining its support accounting with the [24-step marked radius-four test](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/center_radius.md#5-one-marked-seed-and-a-24-step-local-test) gives local radius 24+92+113+119+111+96=555, as suggested there. I did not independently regenerate her multi-million-node full certificate. This pass gives a new finite starting row for extending the same method to radius six.

## 1. A complete bare radial enumeration

Let S_r be the exact distance-r sphere about a center o of any simple graph, with no cycles of lengths 4,8,16,32,64. No degree assumption is needed here. Along a simple path of S_r vertices select shortest paths to o with consistent parents (choose one parent per site). Their union is a rooted tree whose leaves are the selected sites, all at depth r. Add the actual spine path edges between successive leaves. This is a subgraph of the original graph; additional graph edges can only create more forbidden cycles.

Build this tree-plus-spine graph incrementally in the order of the path. Start with one radial arm of length r. Label a tree vertex by height h=r-dist(o,v), so every old spine leaf has height zero and the root height r. The next leaf must attach to an existing tree vertex of height h>=1, by a private chain of exactly h new edges, because consistent shortest arms coincide after their first meeting. Append also the edge between the previous leaf u and the new leaf. This enumerates every possible tree-plus-spine subgraph, in ordered first-appearance labels, without a degree bound or an unknown order cutoff.

The new vertices have only those chain and spine connections. Thus every new simple cycle uses the whole newly inserted u-to-anchor route, of length h+1, and some old simple path from u to the anchor. Conversely such an old path of length D-h-1 gives a genuine cycle of length D. Enumerate old simple paths by DFS up to length 62 from u, discard exactly the anchors with any such length for D in {4,8,16,32,64}. Every remaining anchor is explored. In one replay first discard anchors with a dyadic cycle already formed by an old spine subpath followed by its actual tree path to the new leaf; these are also rejected by the general test. The two replays agree through the entire radius-six frontier.

Complete finite state counts by r (each count is ordered insertions, not a claim of isomorphism-class counts):

| r | largest allowed spine sites | last row size | visited nodes |
|---|---:|---:|---:|
| 2 | 5 | 2 | 13 |
| 3 | 5 | 2 | 16 |
| 4 | 10 | 4 | 2,482 |
| 5 | 12 | 209 | 24,775 |
| 6 | **17** | 16 | 71,782 |

At r=6, the full rows starting at p=1 have counts
`1,6,37,293,1505,6268,12463,21965,14482,9753,2397,1794,550,174,42,36,16,0`.
The p=18 row is exactly empty; the node/storage guards were not reached. Thus **every simple path in the sixth sphere has at most 17 sites** in the absence of these five forbidden cycle lengths, even at arbitrary degree. This also supplies a finite local bound when far sites have specified ascending arms to marks instead of one actual center: add a common artificial center to the marks for that analytical test, forbidding marked paths of lengths 2,6,14,30,62. A p-site path and its arms use at most p+4 steps from its first site in the graph with marks when p=18, so the starting test requires radius only 22.

For a sanity check, one surviving 17-site sphere witness has 72 vertices and 87 edges. A separate traversal of its actual graph enumerated 1,752 oriented simple cycles up to length 64, none dyadic. The witness is a bare tree-plus-spine graph, with low-degree sites, not a full-degree radius-six failure. The 16 surviving seed graphs are retained in [frontier](radius6_outer17_seeds.json).

## 2. The full-star row at 17 closes in one extension

Now assume all noncenter sites of the hypothetical radius-six graph have degree at least three. For any one seed in the p=17 frontier of §1, all its arms have genuine height labels. A deficient represented site x other than the root has an unused incidence. If it ends at an old site, add that edge. Otherwise follow consistent rising parents on its outside component toward the old support. A crossing between different destinations yields a simple path from x to another old site y with fresh interior. The levels descend then ascend, with one or two consecutive sites at the lowest level. If there is no crossing, that component has only x as attachment and all of its sites have ascending routes of length at most h(x)<=5 to x; they are full in the component plus x. This would contradict Mabel's proved radius-five theorem. This justifies the exhaustive extension rule; it does not assume radius six.

For every possible old target y≠x of height b, the possible positive extension lengths from height a satisfy

    max(1,|a-b|) <= l <= a+b+1;
    h_j = max(a-j,b-l+j), 0<=j<=l.

Ignore an already existing edge. As in the previous radius proofs, an old simple path of length D-l with the same endpoints refutes the option by a literal forbidden cycle. For each of the 16 seed graphs I enumerated the old simple-path length masks from deficient vertices through length 63 and sought a site all of whose extension options were refused. **Every one of the 16 graphs has such a site, with zero remaining options**, and no longer-spine refusal was needed at those sites. The tested 30,400 options include options at other tested sites that were not chosen; all options at each chosen site are exact cycle refusals. This is a complete first extension check for these seeds, not a full radius-six proof.

Thus in a dyadic-free radius-six failure with all noncenter sites full, the sixth sphere cannot contain even a path on 17 sites. The remaining descending outer-layer rows are now 16 to 1. Each can use the same valley extension rule and a longer-path refusal once the higher row is proved. The same argument applies in the marked formulation of the certificate; the artificial center handles the marked-path refusals. No assertion is made that all these further rows close, nor that any radius-six failure actually exists.

## 3. A separate finite two-pole palette

Mabel's new radius-five theorem also gives a useful order-free price bound on compact full two-terminal pieces. Let G consist of a connected nonempty open interior W and two distinct positive-degree contacts a,b, with no contact-contact edge kept and every site of W of degree at least three. Assume it contains no cycle of lengths 4,8,16,32. If all sites are within distance five of the contact set, identify a,b as a single center. A duplicate immediately supplies a proper length-two path. Otherwise all other vertices remain full, the new center has eccentricity at most five, and the forced dyadic through it opens to a proper a,b path; both edges from the same preimage would be an original forbidden cycle. So a power price in {2,4,8,16,32} is guaranteed without an order comparison.

If b has degree at least two and either a itself has eccentricity at most five or every site is within four steps of {a,b}, add the edge ab instead; a is the free center, z=b is now full, and the radius remains at most five. The forced dyadic uses the new edge, giving an odd proper price in {3,7,15,31}.

If b has degree one, delete it, merge its actual neighbor b' with a, and discard a possible edge ab' (as a loop at the merger). All other stars remain full and the eccentricity of the merged center is at most five if the original graph was within five of {a,b}. The resulting graph has at least two vertices because a single open vertex could not have full degree in the original two-contact piece. Duplicate or radius-five comparison gives a proper a,b' power at most 32, avoiding the possible direct edge. Restore b' b: this gives an odd a,b price at most 33. It is physically different from the bounded even price established above.

Hence in these compact full-star cases a common difference divisor must divide a nonzero odd integer of magnitude at most 31, and cannot be 32 or more. This is not a new unrestricted modulus theorem (smaller full pieces already have the stronger unit comparison); it is an explicit finite price/degree test **independent of the unknown one-defect order**, valid with just the four small forbidden cycles. It may be useful when the order-minimum license is unavailable in a larger physical comparison.

There is also a finite multi-role version preserving each actual boundary name. Suppose W with positive contacts A has some root a in A at eccentricity <=5, with no edges among A retained and all W full. Glue three private copies of W along the same actual boundary names. Every boundary site becomes full, so radius five gives a dyadic of length <=32. If no cycle of that length exists in the original piece, the cycle in the glued graph must visit at least two different identified contacts (zero or one would keep it within a copy). Split it at these distinct contacts. This gives a cyclic list of q<=16 distinct actual labels with proper paths in the original piece whose prices sum to D in {4,8,16,32}. Different role paths need not be jointly realizable. For two contacts it supplies complementary prices with sum <=32; for many contacts it gives the bounded cyclic profile of Pass 686's tuple trace, retaining the actual labels. This is a boundary price test, not a claim that the glued cycle itself can be embedded in the original graph.

## 4. Reproduction and status

[Direct enumeration](check_pass_687_direct.js), [frontier and extension replay](check_pass_687.js), [receipt](check_pass_687.txt), [all 16 frontier seeds](radius6_outer17_seeds.json). These are self-authored finite controls, run in hosted JS without executing repository scripts. Direct and tree-pair-pruned searches of the radial tree agree to p=18; the separate one-step checker closes all p=17 seed embeddings in the radius-six setting. These are ordinary exhaustive checks with an explicit insertion argument; no Lean certificate is claimed. Mabel's radius-five theorem remains a computer-assisted input. No global proof, absolute circumference ceiling, or absolute vertex ceiling yet.
