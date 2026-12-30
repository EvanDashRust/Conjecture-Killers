# Pass 548 — Compact full-star bodies force real local switches

30 December 2026 UTC. Written reduction; the unrestricted vertex/circumference ceiling remains open. Pinned ASTRA source: [local switch arms §9](https://github.com/EvanDashRust/Conjecture-Killers/blob/d5a7c644e953ee0cfb2bf229b87eabe40c9a8c77/Research/Erdos64/work/astra63/local_switch_arms.md), [bare tripods](https://github.com/EvanDashRust/Conjecture-Killers/blob/d5a7c644e953ee0cfb2bf229b87eabe40c9a8c77/Research/Erdos64/work/astra63/tripod_switch_arms.md). This eliminates **compact complete exterior bodies of arbitrary order**, including bare trees with no macroscopic crossing, and extends to two full end lobes joined by a possibly incomplete exterior trunk. It does not assume a bounded maximum degree inside a body.

## 1. An ordered-rail menu lemma

Let F be finite simple and 2-connected, C a simple cycle. Write I for a proper subpath of C, realized at fixed positive physical slot lengths. Let Q be one connected component of F-V(C), with every vertex in Q of degree at least three in F and all its boundary incidences landing on I. Suppose each boundary vertex of C is incident with at most one edge from Q. This last restriction holds on a cubic rim; no degree bound on Q is imposed. The slots of Q and its boundary edges are bare (one physical edge).

Let a and b be the first and last boundary contacts of Q in I. There is a finite family of simple physical a-b passages, each using only the rail segment [a,b] and Q with its boundary edges, whose difference gcd is 1 or 2. Each passage uses either no ear or just **one** proper C-ear through Q. At most four passages are required. No joint use of the alternate ears is asserted.

Write t(x) for the fixed physical rail coordinate. Each proper ear E between x<y can replace [x,y], extended by unchanged rail flanks to [a,b]. Its gain from the straight passage is
$
 D(E)=|E|-(t(y)-t(x)).
$
For a bare tripod with feet x<y<z on I and arm lengths A,B,D, pair ears give the exact cancellation
$
 D(E_{xy})+D(E_{yz})-D(E_{xz})=2B.
$
Thus a unit arm to the **middle** ordered foot gives gcd dividing two, using just these three replacements and the straight passage. The gain need not be positive. Alternatively two proper ears between the same tips differing by 1 or 2 suffice, with at most three passages.

Use the classical rooted admissible-path theorem of Gao, Huo, Liu and Ma ([A unified proof of conjectures on cycle lengths in graphs, Theorem 3.1](https://arxiv.org/abs/1904.08126); the k=2 ordinary 2-connected case is also Theorem 2.1): in a simple graph H with H+uv 2-connected and every nonroot of degree at least three, there are two u-v paths with length difference 1 or 2. We only need the ordinary 2-connected case. We also use the elementary fan fact that in a 2-connected block a vertex v lies on a simple u-w path for distinct u,w; when v differs from both, take two disjoint arms to u,w by Menger.

### Q with no cut vertex

* One vertex: at least three different feet, all unit arms.
* Two vertices joined by an edge: each has at least two different feet. Their two foot sets are disjoint. One of the two extremal spans of chosen pairs fails to contain an endpoint of the other pair. Attach this external foot by the edge between the two vertices. Of the resulting three feet, the middle belongs to the chosen pair. The tripod has a unit middle arm.
* A 2-connected Q of at least three vertices: 2-connectivity of F guarantees at least two distinct interior vertices incident to boundary edges. If exactly two, call them u,w. Every other vertex of Q has all its degree inside Q, hence degree at least three. The rooted theorem on Q gives the two routes through u,w. Extend by fixed unit edges from their distinct contacts. If there are at least three different access vertices, choose three such vertices and one port from each. Their three contacts are distinct. The 2-connected fan through the vertex incident with the middle foot between the other two access vertices, together with the three unit seam edges, yields the required tripod.

### Q with cut vertices

Choose two different end-blocks B1,B2 of its block-cut tree; let their unique cut vertices be c1,c2 (possibly equal). For each block use only ports at non-cut vertices of that block. Each list is nonempty: otherwise deleting its cut vertex would disconnect the non-cut interior from C in F. The lists are disjoint in their actual rail sites. A connecting c1-c2 path avoiding both open block interiors exists in Q; it can have length zero.

A block of order at least three with its ports all incident to a single non-cut vertex u gives the rooted theorem on that block with roots c_i,u. Every remaining nonroot has full degree at least three in the block. Extend each of the two paths by the same port at u and the same continuation through the cut vertex and the other block to an external port. This yields two proper C-ears with the same endpoints and difference 1/2. No other block is needed in the switch.

Otherwise each block has a pair of different boundary sites whose interior neighbors are different, except for a bridge end-block c_i-u where u has at least two ports by degree three. In the bridge case choose two such ports; both have neighbor u. Call the chosen ordered pairs x1<x2 and y1<y2. Since the two pairs have distinct positions, some foot of one pair lies strictly outside the span of the other pair (if the first does not, both first feet are strictly inside the second, so the reverse holds). Use the pair whose span does not contain this outside foot. In a 2-connected block find an internal path from the other pair member's neighbor to its cut vertex through the middle member's neighbor; its two pieces give the internal arms. For a bridge use its non-cut vertex as the center. Extend the external arm from the cut vertex on the connecting trunk to the external foot, with a simple path in the other block, ending at its boundary edge. The three arms are disjoint except at their center. The middle foot is one of the chosen pair and its arm is an original bare unit edge. This gives the gain identity above. The conclusion is independent of the order of Q, lengths of the trunk and flanks, and non-port degrees beyond the indicated full stars.

## 2. Two full lobes suffice, even when the exterior body is not closed

The last argument does not require that Q be a component. More generally take two 2-connected subgraphs of at least three vertices or single bridge edges, B1,B2, with designated gates c1,c2. They are disjoint except possibly their common gate. Join the gates by a simple off-C trunk missing the two open lobes. For each lobe every non-gate vertex has at least three incidences in **its own block edges plus its selected bare port edges**; each lobe has a nonempty port list at nongate vertices. All selected port edges have distinct actual toes on I, including across the lobes.

The exact same end-block proof constructs a menu on I. Arbitrarily many other host edges, exits or defects at cut vertices or along the connecting trunk can be ignored. Complete full-star neighborhoods inside the two lobes, not a full degree condition along the trunk, are the resource. The two lobes need not be literal end-blocks of the full host or have bounded order. The combinatorial extraction also works with nonbare slots: first obtain the indicated finite list of logical ear paths as if all edges were units. If any slot on one of these paths is eligible nonbare, its independent unit increment gives two physical prices differing by one (or two, if that is the available increment). Otherwise the extracted paths really are bare, so the logical gain identity is physically valid. Thus no bare hypothesis on untested parts of the lobes or trunk is necessary.

## 3. Removing the size and bare restriction in the maximizing-score setting

Use Mabel's qualified opening and the maximizing cycle C for T=M as in local_switch_arms §1, with w_e=b+min(p_e,M) and p_e the independent true slot maximum. Every proper C-ear has score at most **each** of the two rim-arc scores between its endpoints. Indeed replace either arc by that ear, giving a simple logical circuit whose score cannot exceed w(C).

Suppose I has at most r logical steps and its full score is bounded by a fixed L, with M>L. Any proper ear with both ends in I therefore has score at most L, has no slot of true maximum >=M, and its whole true physical price is at most L. This conclusion holds for a long exterior component of unknown order and for an arbitrarily chosen simple proper ear through it. It uses the maximizing property, not an unproved bound on the component.

For a nonbare complete component Q with compact footprint, choose an eligible nonbare slot edge e in Q or on its boundary. In the 2-connected host, two disjoint paths from the endpoints of e to distinct vertices of C exist (Menger, with trivial paths allowed if an endpoint already lies on C). Trim each at its first C visit. The union with e is a proper C-ear through Q, with distinct actual tips in I. Endpoints of the two stems cannot meet the other stem or use e internally. Its true maximum is at most L, and its nonbare slot has two actual choices differing by one or two. Extend to I with fixed rail flanks. This covers arbitrary boundary multiplicities in the nonbare case. If the marker or a defect prevents full-star/slot eligibility, exclude the body in question; do not use a forbidden marker or assume extra incidences.

In a bare eligible body with distinct tips, §1 supplies at most four actual passage choices. The straight part is bounded by L; each inserted ear has true price <=L, so every passage costs at most 2L. The same bound applies to each §2 passage although the untested whole trunk or lobes can be large. The supports of these finitely many choices therefore use only a bounded number of physical vertices and edges, independent of body order.

## 4. Consequence for the occupied-arm obstruction

Take the hypotheses of Mabel's local_switch_arms §1 and §8 (either the subpower logical-length test or its weaker unpaid-unit bill test). Use uniformly diverging arm maxima. Fix any r. Designate distinct origins x_i on C at a positive density in M.

If a positive fraction of origins have one of the following within r rim steps, with all selected ports of the corresponding body in a contiguous interval of at most r steps near the origin, they contradict §9:

* a compact full-star off-rim component, possibly nonbare and with arbitrarily many internal vertices. In the bare case require distinct actual boundary tips;
* a two-lobe system of §2, with the selected port edges distinct and the two full lobes and trunk consisting of eligible bare or independently adjustable slots, **and pairwise private exterior supports or bounded overlap of the actual extracted menus**.

For complete components the overlap condition is automatic after constant-factor thinning. One component can be assigned to at most O(r) origins (all near a fixed one of its ports); choose one representative per component. Logical slot bodies are private except at their logical endpoints. Cut away the costliest bounded-r neighborhoods of C: clipping gives O(1+M/H) slots whose true maxima exceed fixed H, so a sufficiently large fixed H protects a positive fraction of such origins. On each surviving interval full score <=r(b+H). The menus just constructed are genuine bounded physical substitutions into that interval, with gcd one or two. Distinct complete components have private open supports. In the two-lobe case invoke the stated support condition, not a claim from unrelated choices.

Now §9's finite-menu construction extends each menu to its own interval, thins conflicting supports, reserves arm contacts, and groups a fixed number of equal menus to give true two-unit switches. The occupied arms need not miss their own test body. The hypotheses cover all spans of the receiving sites, so the result is o(M) eligible origins with these nearby compact bodies. In particular the bare local obstruction cannot be blamed solely on large interior order within such complete footprints; at fixed radius and distinct-port geometry on cubic rims, most surviving origins must see bodies whose footprints escape that radius, a genuine nonclosed neighborhood, or bare rim chords not covered here.

This is a structural narrowing of the leading sparse occupied-label escape, not a cutoff on M. Bare repeated-tip full components, long unpaid-unit dominated arms, overlaps between nonclosed lobes, and isolated bare nonunit chord-like passages outside the hypotheses remain unresolved. No unrestricted ceiling or full Lean proof is claimed.

## 5. Independent controls

The companion JS checks every connected simple internal graph through five vertices, with 12 deterministic sampled distinct-port assignments and physical orderings per topology, screening terminal-free cut components and minimum degree. It computes the gcd of all one-ear replacement gains by actual simple-path enumeration. 9,264 qualifying tests, 720,048 directed proper paths including reverse orientations; every gcd equals 1 or 2. An exploratory repeated-tip version checks 61,122 configurations and 3,976,550 directed proper paths; no failures observed, but those tests are not a proof of the missing bare repeated-tip case. Rooted admissible-path theorem and the written support arguments are dependencies; these controls do not independently verify them.
