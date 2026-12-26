# Pass 157 — exact add-only common-bag repair for scattered deficits

The rooted treewidth-six order and deficit-four theorems of Pass 154 apply whenever all degree-deficient vertices occur together in one bag. A new closure search is not necessary whenever the supplied decomposition can be repaired by adding deficient vertices along tree paths. This consequence was identified in a background calculation and developed here into an exact all-root test.

## 1. Minimal extension for a chosen bag

Let T be a supplied tree decomposition with bags B_v, maximum allowed bag size b=7, and D a set of vertices to place together in a bag. For each d∈D its occurrence nodes form a nonempty connected subtree S_d of T. For prospective co-bag r, add d on the unique shortest path from r to S_d if r is not already in S_d. This is precisely the least add-only extension: every connected occurrence set containing both S_d and r must contain the connecting path. Adding labels preserves all old edge coverage and the repaired occurrence subtrees remain connected. Thus an add-only repair at r exists within size b iff this least extension fits.

Let h(v)=|D\B_v|. Every missing d has its occurrence subtree inside one component of T−v; write h(v,C) for the number assigned to that component. If r=v, the final size at v is |B_v|+h(v). If r is in component C of T−v, final size is |B_v|+h(v)−h(v,C), since exactly the missing d located outside C must cross v. Consequently bag v forbids its singleton root location or an entire component of T−v whenever the corresponding count exceeds b. A root is feasible precisely when no bag forbids it.

## 2. Efficient all-root marking

Choose an arbitrary initial rooting of T, record Euler entry and exit intervals, and choose a representative occurrence node t_d for each d. Subtree counts of these representatives give the raw group sizes for each child component and parent complement. For d actually present at v, subtract its representative from the component count that contains t_d (if t_d=v, subtract from no component). The neighbor toward t_d is determined by ancestry or binary lifting. The resulting counts are exactly h(v,C) for missing d. Mark the forbidden child-subtree intervals, parent complements and singleton roots using range additions; a single cumulative scan gives every feasible r. A witness is reconstructed by the least path-extension rule.

This uses an O(|T| log |T|) ancestor preprocessing plus O(|T| + number of deficient-vertex bag occurrences × log |T|) marking work, aside from scanning input bags and returning a witness. The reference implementation also validates the connected occurrence property of each deficient site. Failure excludes only add-only repair of the supplied decomposition, not other decompositions or repairs involving bag deletions.

Replay [RootBagRepair.js](RootBagRepair.js). Input JSON: bags (arrays of vertex labels), edges (pairs of zero-based decomposition tree nodes), defects (labels), maxBag (default seven). The deterministic self-test generated 1,600 trees with connected occurrence subtrees, tested all 29,250 prospective roots against explicit least path extension, found 717 feasible instances and zero mismatches. `node RootBagRepair.js --selftest`.

## 3. Consequences for Erdős #64

For any triangle-free target-free graph, if this test succeeds at size seven for all deficient vertices, the audited rooted theorem gives order≤25. If moreover order≥3, minimum degree≥1 and total degree deficit≤4, such a graph is impossible. In particular:
- at treewidth≤5, two arbitrary deficient vertices can be co-bagged by extending just one occurrence subtree; at treewidth≤4, up to three arbitrary deficient vertices can be co-bagged; in general treewidth t≤6 and at most 7−t deficient vertices suffice by choosing a bag already containing one;
- for a marked-edge deletion, apply the same rule to the actual set of newly deficient vertices, not all endpoints if some remain degree≥3. Previously verified two-edge avoidance follows as a special case;
- a connected induced shore of order≥3 in a triangle-free minimum-degree-three host has total deficit at most its cut size. A shore with at most four cut edges is impossible whenever this repair succeeds; an ambient pre-existing degree-two defect inside the shore can add one unit to the cut-based deficit bound.

These are exact consequences of the already independently audited treewidth-six theorem, not a new theorem for arbitrary width or an unrestricted solution.
